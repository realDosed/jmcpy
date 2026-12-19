"""JSON -> Python -> JSON на примерах из json_examples: результат совпадает с исходным по смыслу.

    python -m pytest tests  или  python tests/test_roundtrip.py
"""
import ast
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.compiler import compile_project, compile_source  # noqa: E402
from jmcpy.decompiler import decompile, decompile_split  # noqa: E402
from jmcpy.normalize import diff, normalize  # noqa: E402

EXAMPLES = sorted((ROOT / "json_examples").glob("*.json"))
# ещё папки с выгрузками (например клон github.com/unidok/modules): JMCPY_WORLDS=путь1;путь2
for _d in filter(None, os.environ.get("JMCPY_WORLDS", "").split(os.pathsep)):
    EXAMPLES += sorted(Path(_d).rglob("*.json"))


def roundtrip(path: Path):
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    src = decompile(data)
    ast.parse(src)
    back = compile_source(src, path.stem + ".py")
    d = diff(normalize(data), normalize(back))
    # второй круг: исходник должен быть неподвижной точкой
    src2 = decompile(back)
    if src != src2:
        return d, False
    # по файлам
    files = decompile_split(data)
    for name, text in files.items():
        ast.parse(text, name)
    back2, _ = compile_project(list(files.items()))
    d2 = diff(normalize(data), normalize(back2))
    return d or (d2 and f"[по файлам] {d2}"), decompile_split(back2) == files


def test_examples():
    if not EXAMPLES:
        print("json_examples/ нет - пропуск (положите туда выгрузки миров)")
        return
    for p in EXAMPLES:
        d, stable = roundtrip(p)
        assert d is None, f"{p.name}: {d}"
        assert stable, f"{p.name}: повторная декомпиляция дала другой текст"


if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    bad = 0
    order = sorted(EXAMPLES, key=lambda p: -p.stat().st_size)  # большие миры - первыми
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) // 2)) as pool:
        done = dict(zip(order, pool.map(roundtrip, order)))
    for p in EXAMPLES:
        d, stable = done[p]
        print(f"{p.name}: {'OK' if d is None else d}{'' if stable else '  [нестабильно]'}")
        bad += d is not None or not stable
    sys.exit(1 if bad else 0)
