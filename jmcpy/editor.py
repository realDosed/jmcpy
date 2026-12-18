"""Настройки редактора для папки с кодом jmcpy: .vscode/settings.json (Pylance и Ruff в VS Code).

Код jmcpy - Python по синтаксису, но не по смыслу: `x: game` - объявление переменной, имя без присваивания -
строчная переменная, `param(...)` - в значении параметра. Обычные проверки Python на это ругаются, поэтому
здесь они выключены; подсказки и описания при наведении остаются. Настоящая проверка - `jmcpy compile`.

Настройки лежат в одном файле .vscode/settings.json: VS Code читает его из корня открытой папки, Pylance
и Ruff берут оттуда свои параметры. Существующий файл дополняется недостающими ключами, остальное в нём
не меняется.
"""
from __future__ import annotations

import json
import re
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

RUFF_SELECT = ["E4", "E7", "E9", "F"]
RUFF_IGNORE = [
    ("F821", "имя без присваивания: в jmcpy это переменная (`x: game` или строчная)"),
    ("F823", "чтение до присваивания: пустая переменная в jmcpy - обычное дело"),
    ("F403", "from jmcpy import *"),
    ("F405", "имена из from jmcpy import *"),
    ("F841", '"не используется": в jmcpy переменная остаётся в мире'),
    ("E741", "имена l, O, I"),
    ("F541", 'f-строка без вставок: в объявлении `x: game[f"..."]` она нужна, чтобы Pylance не разбирал имя'),
]

SETTINGS = {
    "python.analysis.typeCheckingMode": "off",
    "python.analysis.diagnosticSeverityOverrides": {r: "none" for r in PYRIGHT_OFF},
    "ruff.lint.select": RUFF_SELECT,
    "ruff.lint.ignore": [code for code, _ in RUFF_IGNORE],
}
SETTINGS_PATH = Path(".vscode") / "settings.json"
_HEADER = ("// Код jmcpy проверяет `jmcpy compile`. Pylance и Ruff нужны для подсказок и описаний,\n"
           "// а их проверки, которые спорят с jmcpy, здесь выключены.")

STARTER = '''from jmcpy import *

coins: save                                   # сохраняемая переменная

@event.player.join
def on_join():
    player.communication.send_message("Привет, %player%!")
    coins += 10
    player.communication.send_message(f"Монет: {coins}")
'''


def _strip_jsonc(text: str) -> str:
    """JSON с комментариями и запятыми в конце (как settings.json VS Code) -> обычный JSON."""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            out.append(text[i:j + 1])
            i = j + 1
        elif text.startswith("//", i):
            while i < n and text[i] != "\n":
                i += 1
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            i = n if end < 0 else end + 2
        else:
            out.append(c)
            i += 1
    return re.sub(r",(\s*[}\]])", r"\1", "".join(out))


def read_settings(path: Path) -> dict | None:
    try:
        data = json.loads(_strip_jsonc(path.read_text(encoding="utf-8")) or "{}")
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def _entries(keys) -> str:
    body = json.dumps({k: SETTINGS[k] for k in keys}, ensure_ascii=False, indent=4)
    return body[1:-1].strip("\n")  # без внешних скобок


def has_config(folder: Path) -> bool:
    """Настройки jmcpy для редактора уже есть в этой папке или в одной из папок выше."""
    for d in [folder.resolve(), *folder.resolve().parents]:
        s = read_settings(d / SETTINGS_PATH) if (d / SETTINGS_PATH).is_file() else None
        if s and "reportUndefinedVariable" in s.get("python.analysis.diagnosticSeverityOverrides", {}):
            return True
        if (d / "pyrightconfig.json").is_file():  # прежний вид настроек или свои настройки pyright
            return True
    return False


def write_config(folder: Path, inherit: bool = False) -> list[Path]:
    """Записать настройки редактора в folder/.vscode/settings.json. -> изменённые файлы.
    inherit: ничего не делать, если настройки уже есть здесь или выше (папка внутри проекта)."""
    if inherit and has_config(folder):
        return []
    path = folder / SETTINGS_PATH
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("{\n    " + _HEADER.replace("\n", "\n    ") + "\n" + _entries(SETTINGS) + "\n}\n",
                        encoding="utf-8")
        return [path]
    current = read_settings(path)
    if current is None:
        raise ValueError(f"{path}: не удалось прочитать JSON, настройки jmcpy не добавлены")
    missing = [k for k in SETTINGS if k not in current]
    if not missing:
        return []
    text = path.read_text(encoding="utf-8")
    end = text.rstrip().rfind("}")
    before = text[:end].rstrip()
    if not _strip_jsonc(before).rstrip().endswith(("{", ",")):  # запятая после последнего значения,
        head, _, last = before.rpartition("\n")                 # до комментария в конце строки
        code = len(_strip_jsonc(last).rstrip()) if "//" in last else len(last)
        before = f"{head}\n{last[:code]},{last[code:]}" if head else f"{last[:code]},{last[code:]}"
    path.write_text(f"{before}\n{_entries(missing)}\n{text[end:]}", encoding="utf-8")
    return [path]
