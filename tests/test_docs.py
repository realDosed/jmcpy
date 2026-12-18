"""Документация: каждый пример в docs/*.md собирается (или, с пометкой `# не соберётся`, даёт ошибку сборки),
справочник совпадает с тем, что генерирует jmcpy/gen_docs.py."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.compiler import CompileError, compile_source  # noqa: E402

DOCS = ROOT / "docs"
BLOCK = re.compile(r"```python\n(.*?)```", re.S)
TOP = re.compile(r"^(@|def |class |import |from |[A-Za-z_]\w*: |config\()", re.M)


def program(code: str) -> str:
    """Пример -> программа: целый файл как есть, кусок кода - внутрь обработчика события."""
    if TOP.search(code):
        return code if "from jmcpy import" in code else "from jmcpy import *\n" + code
    return "from jmcpy import *\n@event.player_join\ndef _doc():\n" + "".join(
        "    " + ln + "\n" for ln in code.splitlines())


def pages():
    """Страницы документации: docs/ и README.md."""
    return [ROOT / "README.md", *sorted(p for p in DOCS.rglob("*.md") if p.name != "ROADMAP.md")]


def examples():
    for p in pages():
        if p.name == "ROADMAP.md":
            continue
        text = p.read_text(encoding="utf-8")
        for m in BLOCK.finditer(text):
            line = text.count("\n", 0, m.start()) + 2
            yield f"{p.relative_to(ROOT)}:{line}", m.group(1)


def test_examples_compile():
    bad = []
    n = 0
    for where, code in examples():
        n += 1
        src = program(code)
        fail = code.lstrip().startswith("# не соберётся")
        try:
            compile_source(src, where, compile_time="@compile_time" in src)
            if fail:
                bad.append(f"{where}: собралось, а должна быть ошибка")
        except CompileError as e:
            if not fail:
                bad.append(f"{where}: {e}")
    assert n > 0
    assert not bad, "\n".join(bad)


def test_reference_fresh():
    from jmcpy.gen_docs import render
    stale = [str(p.relative_to(ROOT)) for p, text in render().items()
             if not p.exists() or p.read_text(encoding="utf-8") != text]
    assert not stale, "справочник устарел, python tools/gen_docs.py: " + ", ".join(stale)


def test_links():
    """Ссылки между страницами docs/ ведут на существующие файлы и якоря."""
    from jmcpy.gen_docs import slug
    anchors = {}
    for p in pages():
        seen, out = {}, set()
        for h in re.findall(r"^#+ (.+)$", p.read_text(encoding="utf-8"), re.M):
            s = slug(h)
            n = seen.get(s, 0)
            seen[s] = n + 1
            out.add(s if n == 0 else f"{s}-{n}")
        anchors[p.resolve()] = out
    bad = []
    for p in pages():
        for target in re.findall(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            file, _, frag = target.partition("#")
            dest = (p.parent / file).resolve() if file else p.resolve()
            if not dest.exists():
                bad.append(f"{p.name}: нет файла {target}")
            elif frag and dest.suffix == ".md" and frag not in anchors.get(dest, set()):
                bad.append(f"{p.name}: нет якоря {target}")
    assert not bad, "\n".join(bad[:30])


def test_editor_config(tmp_path=None):
    """jmcpy init: .vscode/settings.json и main.py; свой settings.json дополняется, вложенная папка - без копии."""
    import tempfile
    from jmcpy.__main__ import main
    from jmcpy.editor import SETTINGS, has_config, read_settings, write_config
    folder = Path(tmp_path or tempfile.mkdtemp()) / "proj"
    assert main(["init", str(folder)]) == 0
    assert {p.name for p in folder.iterdir()} == {".vscode", "main.py"}
    compile_source((folder / "main.py").read_text(encoding="utf-8"))
    settings = folder / ".vscode" / "settings.json"
    assert read_settings(settings) == SETTINGS
    assert main(["init", str(folder)]) == 0 and read_settings(settings) == SETTINGS
    assert has_config(folder / "sub") and write_config(folder / "sub", inherit=True) == []
    own = Path(tempfile.mkdtemp()) / "own"
    (own / ".vscode").mkdir(parents=True)
    (own / ".vscode" / "settings.json").write_text('{\n    // своё\n    "editor.tabSize": 2 // отступ\n}\n',
                                                   encoding="utf-8")
    write_config(own)
    got = read_settings(own / ".vscode" / "settings.json")
    assert got["editor.tabSize"] == 2 and all(got[k] == v for k, v in SETTINGS.items()), got
    assert "// своё" in (own / ".vscode" / "settings.json").read_text(encoding="utf-8")


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("OK", name)
