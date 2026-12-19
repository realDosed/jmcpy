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


def _blank(text: str) -> str:
    """Текст settings.json с пробелами вместо комментариев: позиции остального не меняются."""
    return re.sub(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?(?:\*/|\Z)',
                  lambda m: m[0] if m[0][0] == '"' else " " * len(m[0]), text, flags=re.S)


def _parse(text: str):
    """JSON с комментариями и запятыми в конце, как его пишет VS Code."""
    return json.loads(re.sub(r'("(?:\\.|[^"\\])*")|,(?=\s*[}\]])', lambda m: m[1] or "", _blank(text), flags=re.S))


def read_settings(path: Path) -> dict | None:
    try:
        text = path.read_text(encoding="utf-8-sig")
        data = _parse(text) if _blank(text).strip() else {}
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
        if s and "reportUndefinedVariable" in (s.get("python.analysis.diagnosticSeverityOverrides") or ()):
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
    old = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    if not _blank(old).strip():  # файла нет, он пустой или в нём только комментарии
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text((old.rstrip() + "\n" if old.strip() else "") + "{\n    " + _HEADER.replace("\n", "\n    ") + "\n" + _entries(SETTINGS) + "\n}\n",
                        encoding="utf-8")
        return [path]
    current = read_settings(path)
    if current is None:
        raise ValueError(f"{path}: не удалось прочитать JSON, настройки jmcpy не добавлены")
    missing = [k for k in SETTINGS if k not in current]
    if not missing:
        return []
    code = _blank(old)
    end = code.rindex("}")
    last = len(code[:end].rstrip())  # после последнего значения - запятая, даже если дальше комментарий
    comma = "" if code[last - 1] in "{," else ","
    text = f"{old[:last]}{comma}{old[last:end].rstrip()}\n{_entries(missing)}\n{old[end:]}"
    try:
        _parse(text)
    except ValueError:
        raise ValueError(f"{path}: не удалось дополнить, настройки jmcpy не добавлены") from None
    path.write_text(text, encoding="utf-8")
    return [path]
