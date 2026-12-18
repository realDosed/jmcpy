"""Перегенерировать jmcpy/api.py из jmcpy/data (см. jmcpy/gen_api.py).

    python tools/gen_api.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.gen_api import gen  # noqa: E402

if __name__ == "__main__":
    gen()
