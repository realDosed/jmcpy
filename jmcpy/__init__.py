"""jmcpy - Python-синтаксис для кода JustMC Creative+: компилятор и декомпилятор JSON.

В файле кода: `from jmcpy import *`.
"""
from .dsl import *  # noqa: F401,F403
from .api import *  # noqa: F401,F403
from . import api as _api, dsl as _dsl

__all__ = list(_dsl.__all__) + list(_api.__all__)  # без подмодулей api/dsl
del _api, _dsl

__version__ = "0.1.0"
