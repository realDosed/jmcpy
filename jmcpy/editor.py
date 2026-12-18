"""Настройки редактора для папки с кодом jmcpy: pyrightconfig.json (Pylance в VS Code) и ruff.toml.

Код jmcpy - Python по синтаксису, но не по смыслу: `x: game` - объявление переменной, имя без присваивания -
строчная переменная, `param(...)` - в значении параметра. Обычные проверки Python на это ругаются, поэтому
здесь они выключены; подсказки и описания при наведении остаются. Настоящая проверка - `jmcpy compile`.
"""
from __future__ import annotations

from pathlib import Path

# Проверки pyright/Pylance, которые спорят с jmcpy
PYRIGHT_OFF = [
    "reportInvalidTypeForm",          # x: game, x: local, hp: game[number]
    "reportUndefinedVariable",        # функция из другого файла проекта, переменная из объявления
    "reportUnboundVariable",          # чтение пустой переменной, coins += 1 у объявленной
    "reportPossiblyUnboundVariable",
    "reportAttributeAccessIssue",     # l.append_value(...), поля объектов
    "reportGeneralTypeIssues",
    "reportCallIssue",
    "reportArgumentType",
    "reportAssignmentType",
    "reportOperatorIssue",
    "reportIndexIssue",
    "reportInvalidTypeArguments",
    "reportRedeclaration",
    "reportOptionalMemberAccess",
    "reportCallInDefaultInitializer",  # param(...) в параметрах
]

PYRIGHTCONFIG = "\n".join([
    "{",
    "    // Код jmcpy проверяет `jmcpy compile`. Pylance нужен для подсказок и описаний,",
    "    // а его проверки, которые спорят с jmcpy, здесь выключены.",
    '    "typeCheckingMode": "off",',
    *(f'    "{r}": "none",' for r in PYRIGHT_OFF[:-1]),
    f'    "{PYRIGHT_OFF[-1]}": "none"',
    "}",
    "",
])

RUFF_IGNORE = [
    ("F821", "имя без присваивания: в jmcpy это переменная (`x: game` или строчная)"),
    ("F823", "чтение до присваивания: пустая переменная в jmcpy - обычное дело"),
    ("F403", "from jmcpy import *"),
    ("F405", "имена из from jmcpy import *"),
    ("F841", '"не используется": в jmcpy переменная остаётся в мире'),
    ("E741", "имена l, O, I"),
    ("F541", 'f-строка без вставок: в объявлении `x: game[f"..."]` она нужна, чтобы Pylance не разбирал имя'),
]

RUFF_TOML = "\n".join([
    "# Код jmcpy проверяет `jmcpy compile`. Здесь только правила, которые ему подходят.",
    "[lint]",
    'select = ["E4", "E7", "E9", "F"]',
    "ignore = [",
    *(f'    "{code}",  # {why}' for code, why in RUFF_IGNORE),
    "]",
    "",
])

FILES = {"pyrightconfig.json": PYRIGHTCONFIG, "ruff.toml": RUFF_TOML}

STARTER = '''from jmcpy import *

coins: save                                   # сохранённая переменная


@event.player_join
def on_join():
    player.send_message("Привет, %player%!")
    coins += 10
    player.send_message(f"Монет: {coins}")
'''


def write_config(folder: Path) -> list[Path]:
    """Положить настройки редактора в папку; существующие файлы не трогаются. -> созданные файлы."""
    folder.mkdir(parents=True, exist_ok=True)
    made = []
    for name, text in FILES.items():
        p = folder / name
        if not p.exists():
            p.write_text(text, encoding="utf-8")
            made.append(p)
    return made
