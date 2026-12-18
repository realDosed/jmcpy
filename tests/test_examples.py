"""Примеры из examples/: собираются, проходят круг decompile -> compile, исходник в мире возвращается как был.

    python tests/test_examples.py
"""
import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.compiler import compile_project  # noqa: E402
from jmcpy.decompiler import decompile_split  # noqa: E402
from jmcpy.normalize import diff, normalize  # noqa: E402

EX = ROOT / "examples"


def projects():
    for f in sorted(EX.glob("*.py")):
        yield f.name, [(f.name, f.read_text(encoding="utf-8"))]
    for d in sorted(p for p in EX.iterdir() if p.is_dir() and not p.name.startswith("__")):
        yield d.name, [(f.relative_to(d).as_posix(), f.read_text(encoding="utf-8")) for f in sorted(d.rglob("*.py"))]


def check(files):
    for n, src in files:
        ast.parse(src, n)
    ct = any("@compile_time" in src for _, src in files)  # свои примеры: выполнять Python можно
    data, warnings = compile_project(files, compile_time=ct)
    assert not warnings, warnings
    back, _ = compile_project(list(decompile_split(data).items()))
    d = diff(normalize(data), normalize(back))
    assert d is None, d
    emb, _ = compile_project(files, embed_source=True, compile_time=ct)
    assert decompile_split(emb, trust_source=True) == dict(files)
    if ct:  # без доверия исходник с @compile_time не проверяется и не берётся
        assert decompile_split(emb) != dict(files)
    opt, _ = compile_project(files, optimize=True, compile_time=ct)
    assert opt["handlers"]


def test_examples():
    for name, files in projects():
        check(files)


if __name__ == "__main__":
    for name, files in projects():
        check(files)
        print("OK", name)
