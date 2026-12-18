"""Перегенерировать справочник docs/ из jmcpy/data (см. jmcpy/gen_docs.py).

    python tools/gen_docs.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.gen_docs import gen  # noqa: E402

if __name__ == "__main__":
    for p in gen():
        print(p.relative_to(ROOT))
