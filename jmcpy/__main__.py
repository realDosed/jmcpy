"""Командная строка jmcpy.

    python -m jmcpy decompile world.json [-o world.py] [-f] [--trust-source]
    python -m jmcpy decompile world.json --split [group] [-o папка] [-f]   # по файлам
    python -m jmcpy compile world.py|папка [-o world.json] [-f] [--pretty] [--no-source] [-O] [--compile-time]
    python -m jmcpy optimize world.json [-o out.json]       # оптимизировать готовый JSON
    python -m jmcpy roundtrip world.json [--split]           # JSON -> py -> JSON, сравнение по смыслу
    python -m jmcpy update [--check]                         # свежие данные действий/событий
    python -m jmcpy find сообщение чат                      # поиск действий, событий и значений
    python -m jmcpy init [папка]                             # настройки редактора для папки с кодом

Коды выхода: 0 - успех, 1 - ошибка или расхождение (update --check: есть обновление),
2 - неверные аргументы или ошибка update.
"""
import argparse
import gc
import json
import os
import sys
from pathlib import Path

from .compiler import CompileError, Compiler, compile_project
from .consts import SKIP_DIRS
from .decompiler import SPLIT_LEVELS, decompile, decompile_split
from .normalize import diff, normalize


MAX_ERRORS = 15  # сколько ошибок сборки показать за раз


def main(argv=None):
    # разбор создаёт миллионы мелких объектов без циклов: обход их сборщиком мусора - до четверти времени
    gc_was = gc.isenabled()
    gc.disable()
    try:
        return _main(argv)
    except (ValueError, OSError, RecursionError) as e:  # плохой JSON, нет файла и т.п.
        print(f"ошибка: {e}", file=sys.stderr)
        return 1
    except (AttributeError, TypeError, KeyError) as e:  # JSON читается, но это не мир
        print(f"ошибка: некорректный JSON мира ({type(e).__name__}: {e})", file=sys.stderr)
        return 1
    finally:
        if gc_was:
            gc.enable()


def load_world(path) -> dict:
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    hs = data.get("handlers") if isinstance(data, dict) else None
    if not isinstance(hs, list) or not all(isinstance(h, dict) for h in hs):
        raise ValueError(f"{path}: не мир JustMC (нужен объект с handlers - списком обработчиков)")
    for h in hs:
        if not isinstance(h.get("operations") or [], list) or not isinstance(h.get("values") or [], list):
            raise ValueError(f"{path}: у обработчика operations/values не список")
    return data


def check_free(path: Path, text: str, force: bool) -> None:
    """Не затирать правки молча: существующий файл с другим текстом - только с -f."""
    if not force and path.exists() and path.read_text(encoding="utf-8", errors="replace") != text:
        raise ValueError(f"{path} уже есть и отличается (правки затрутся); -f - перезаписать")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")  # при ошибке прежний файл остаётся целым
    try:
        tmp.write_text(text, encoding="utf-8")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def check_export(path: Path) -> None:
    """compile без -o не затирает выгрузку мира, из которой получен код: в ней нет исходника jmcpy."""
    from .embed import has_source
    if path.exists():
        try:
            ours = has_source(json.loads(path.read_text(encoding="utf-8-sig")))
        except (ValueError, OSError):
            ours = False
        if not ours:
            raise ValueError(f"{path} уже есть и собран не из этого кода; -o файл - другое имя, -f - перезаписать")


def project_files(root: Path) -> list[tuple[str, str]]:
    """.py проекта без __init__.py, скрытых папок, сборки и виртуальных окружений (pyvenv.cfg)."""
    out = []
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        dirs = rel.parts[:-1]
        if f.name == "__init__.py" or any(x.startswith(".") or x in SKIP_DIRS for x in dirs) \
                or any((root.joinpath(*dirs[:i + 1]) / "pyvenv.cfg").exists() for i in range(len(dirs))):
            continue
        out.append((rel.as_posix(), f.read_text(encoding="utf-8-sig")))
    return out


def _main(argv=None):
    ap = argparse.ArgumentParser(prog="jmcpy", description="Python-синтаксис для кода JustMC Creative+")
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("decompile", help="JSON -> .py")
    d.add_argument("input")
    d.add_argument("-o", "--output")
    d.add_argument("--split", nargs="?", const="handler", choices=SPLIT_LEVELS,
                   help="разложить по файлам (папка): handler - каждая строка кода в своём файле (по умолчанию), "
                        "group - файл на префикс имени функции")
    d.add_argument("-f", "--force", action="store_true", help="перезаписывать изменённые .py")
    d.add_argument("--flat", action="store_true",
                   help="без категорий: player.send_message вместо player.communication.send_message")
    d.add_argument("--trust-source", action="store_true",
                   help="проверить и исходник с @compile_time из мира (выполнит Python из мира)")
    c = sub.add_parser("compile", help=".py -> JSON")
    c.add_argument("input")
    c.add_argument("-o", "--output")
    c.add_argument("-f", "--force", action="store_true", help="перезаписывать любой .json")
    c.add_argument("--pretty", action="store_true")
    c.add_argument("-O", "--optimize", action="store_true", help="убрать лишние блоки (optimize.py)")
    c.add_argument("--compile-time", action="store_true",
                   help="выполнять Python при сборке (@compile_time); выключено по умолчанию")
    c.add_argument("--no-source", action="store_true",
                   help="не класть исходник (с комментариями) в custom_data строк")
    o = sub.add_parser("optimize", help="JSON -> JSON без лишних блоков")
    o.add_argument("input")
    o.add_argument("-o", "--output")
    r = sub.add_parser("roundtrip", help="проверить JSON -> .py -> JSON")
    r.add_argument("input", nargs="+")
    r.add_argument("--split", nargs="?", const="handler", choices=SPLIT_LEVELS)
    u = sub.add_parser("update", help="скачать свежие действия/события/описания и перегенерировать api.py")
    u.add_argument("--check", action="store_true", help="только проверить (код выхода 1 - есть обновление)")
    u.add_argument("--assets", help="локальная копия justmc-assets вместо скачивания")
    u.add_argument("--loc", help="локальная копия justmc-localization вместо скачивания")
    i = sub.add_parser("init", help="настройки редактора (Pylance, Ruff) для кода jmcpy")
    i.add_argument("folder", nargs="?", default=".")
    q = sub.add_parser("find", help="найти действие, событие, игровое значение или цель по словам")
    q.add_argument("words", nargs="+")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if a.cmd == "find":
        from .find import find
        rows = find(a.words)
        print("\n".join(rows) or "ничего не найдено: попробуйте одно слово или id")
        return 0 if rows else 1
    if a.cmd == "update":
        from .update import UpdateError, run
        try:
            return run(a.check, a.assets, a.loc)
        except (UpdateError, OSError, ValueError) as e:  # ошибка - 2, "есть обновление" - 1
            print(f"ошибка: {e}", file=sys.stderr)
            return 2
    if a.cmd == "init":
        from .editor import write_config
        root = Path(a.folder)
        try:
            made = write_config(root)
        except ValueError as e:
            print(f"ошибка: {e}", file=sys.stderr)
            return 1
        for p in made:
            print(f"записан {p}")
        if not made:
            print(f"{root}: всё уже есть")
        return 0
    if a.cmd == "decompile" and a.split:
        files = decompile_split(load_world(a.input), a.trust_source, a.split, a.flat)
        inp = Path(a.input)
        root = Path(a.output) if a.output else (inp.with_suffix("") if inp.suffix else inp.with_name(inp.name + "_py"))
        base = root.resolve()
        for rel, src in files.items():  # сначала проверить всё, чтобы не оставить папку наполовину
            if base not in (root / rel).resolve().parents:  # путь из мира не должен выходить из папки
                print(f"ошибка: путь {rel!r} вне папки {root}", file=sys.stderr)
                return 1
            check_free(root / rel, src, a.force)
        for rel, src in files.items():
            write(root / rel, src)
        extra = [rel for rel, _ in project_files(root) if rel not in files]
        if extra:
            print(f"предупреждение: в папке есть и другие .py, они тоже войдут в сборку: {', '.join(extra[:10])}"
                  + (f" и ещё {len(extra) - 10}" if len(extra) > 10 else ""), file=sys.stderr)
        from .editor import write_config
        try:  # чтобы VS Code не подчёркивал то, что в jmcpy правильно; если настройки есть выше - не нужно
            made = write_config(root, inherit=True)
        except ValueError as e:
            print(f"предупреждение: {e}", file=sys.stderr)
            made = []
        print(f"{root}: {len(files)} файлов" + (", настройки редактора: " + ", ".join(str(p) for p in made)
                                                 if made else ""))
        return 0
    if a.cmd == "decompile":
        src = decompile(load_world(a.input), a.trust_source, a.flat)
        out = Path(a.output) if a.output else Path(a.input).with_suffix(".py")
        check_free(out, src, a.force)
        write(out, src)
        print(f"{out}: {len(src.splitlines())} строк")
        return 0
    if a.cmd == "compile":
        inp = Path(a.input).resolve()
        try:
            if inp.is_dir():
                data, warnings = compile_project(project_files(inp), embed_source=not a.no_source, optimize=a.optimize,
                                                 compile_time=a.compile_time)
            else:
                data, warnings = compile_project([(inp.name, inp.read_text(encoding="utf-8-sig"))],
                                                 embed_source=not a.no_source, optimize=a.optimize,
                                                 compile_time=a.compile_time)
        except CompileError as e:
            for x in e.errors[:MAX_ERRORS]:
                print(f"ошибка: {x}", file=sys.stderr)
            if len(e.errors) > MAX_ERRORS:
                print(f"и ещё ошибок: {len(e.errors) - MAX_ERRORS}", file=sys.stderr)
            return 1
        except SyntaxError as e:
            print(f"ошибка: {e.filename}:{e.lineno}: {e.msg}", file=sys.stderr)
            return 1
        for w in warnings:
            print(f"предупреждение: {w}", file=sys.stderr)
        text = json.dumps(data, ensure_ascii=False, indent=2 if a.pretty else None,
                          separators=None if a.pretty else (",", ":"))
        out = Path(a.output) if a.output else (inp.with_name(inp.name + ".json") if inp.is_dir()
                                               else inp.with_suffix(".json"))
        if not a.output and not a.force:
            check_export(out)
        write(out, text)
        print(f"{out}: {len(data['handlers'])} обработчиков")
        return 0
    if a.cmd == "optimize":
        from .optimize import optimize
        from .wrap import fit_lines
        data, stats = optimize(load_world(a.input))
        data, failed = fit_lines(data)
        for name in failed:
            print(f"предупреждение: строка {name} шире 67 блоков и не делится", file=sys.stderr)
        out = Path(a.output) if a.output else Path(a.input).with_name(Path(a.input).stem + ".opt.json")
        write(out, json.dumps(data, ensure_ascii=False, separators=(",", ":")))
        print(f"{out}: " + (", ".join(f"{k}: {v}" for k, v in stats.items()) or "нечего оптимизировать"))
        return 0
    if a.cmd == "roundtrip":
        from .embed import extract
        bad = 0
        for f in a.input:
            data = extract(load_world(f))[1]  # без вложенного исходника: его custom_data - не код
            try:
                if a.split:
                    back, _ = compile_project(list(decompile_split(data, split=a.split).items()))
                else:
                    back = Compiler(decompile(data), f).run()
            except (CompileError, SyntaxError) as e:
                print(f"{f}: не собирается: {e}")
                bad += 1
                continue
            dd = diff(normalize(data), normalize(back))
            print(f"{f}: {'OK' if dd is None else dd}")
            bad += dd is not None
        return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
