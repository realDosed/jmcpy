"""Обновить jmcpy/data и jmcpy/api.py (то же, что `python -m jmcpy update`).

    python tools/update_data.py [--check] [--assets ../justmc-assets] [--loc ../justmc-localization]

Без --assets/--loc данные скачиваются из открытых репозиториев.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from jmcpy.__main__ import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(["update"] + sys.argv[1:]))
