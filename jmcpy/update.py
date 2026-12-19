"""Обновление данных jmcpy/data (действия, события, значения, русские описания) и jmcpy/api.py.

    python -m jmcpy update            # скачать свежие данные, показать изменения, перегенерировать api.py
    python -m jmcpy update --check    # только сообщить, есть ли обновление (код выхода 1 - есть)
    python -m jmcpy update --assets ../justmc-assets --loc ../justmc-localization   # из локальных копий

Источники - открытые репозитории justmc-assets (GitHub) и justmc-localization (GitLab).
"""
from __future__ import annotations

import ast
import http.client
import json
import os
import re
import shutil
import urllib.request
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
ASSETS_URL = "https://raw.githubusercontent.com/realDosed/justmc-assets/master/data/{name}.json"
LOC_URL = "https://gitlab.com/justmc/justmc-localization/-/raw/master/creative_plus/ru_RU.properties"
NAMES = ("actions", "events", "values")
KEEP = re.compile(r"^creative_plus\.(action|trigger|game_value|selection|category|menu\.game_values)\.")
TIMEOUT = 60


class UpdateError(Exception):
    pass


# ---------- чтение ----------

def _fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "jmcpy"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return r.read()
    except (OSError, ValueError, http.client.HTTPException) as e:
        raise UpdateError(f"не скачать {url}: {e}") from e


def _unescape(s: str) -> str:
    """Экранирование файлов .properties Java: \\uXXXX, \\t, \\n, \\:, \\=, \\\\."""
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c != "\\" or i + 1 >= len(s):
            out.append(c)
            i += 1
            continue
        n = s[i + 1]
        if n == "u" and re.fullmatch(r"[0-9a-fA-F]{4}", s[i + 2:i + 6]):
            out.append(chr(int(s[i + 2:i + 6], 16)))
            i += 6
            continue
        out.append({"t": "\t", "n": "\n", "r": "\r", "f": "\f"}.get(n, n))
        i += 2
    r = "".join(out)
    # \uD83D\uDE00 - пара суррогатов -> один символ
    return r.encode("utf-16", "surrogatepass").decode("utf-16", "replace")


_WS = " \t\f"  # пробелы в .properties Java


def _logical_lines(text: str):
    """Логические строки .properties: комментарии пропущены, продолжения через \\ склеены."""
    buf = None
    for raw in re.split(r"\r\n|\r|\n", text):
        line = raw.lstrip(_WS)
        if buf is None and (not line or line[0] in "#!"):
            continue
        tail = len(line) - len(line.rstrip("\\"))
        if tail % 2:  # нечётное число \ в конце - строка продолжается
            buf = (buf or "") + line[:-1]
            continue
        yield (buf or "") + line
        buf = None
    if buf is not None:
        yield buf


def _split_pair(line: str) -> tuple[str, str]:
    """Ключ и значение по правилам Java: разделитель =, : или пробел (не экранированные)."""
    i, n = 0, len(line)
    while i < n:
        c = line[i]
        if c == "\\":
            i += 2
            continue
        if c in "=:" or c in _WS:
            break
        i += 1
    key = line[:i]
    while i < n and line[i] in _WS:
        i += 1
    if i < n and line[i] in "=:":
        i += 1
        while i < n and line[i] in _WS:
            i += 1
    return key, line[i:]


def read_properties(text: str) -> dict[str, str]:
    """Нужные ключи creative_plus.* из .properties (как читает Java)."""
    out = {}
    for line in _logical_lines(text.lstrip("\ufeff")):
        k, v = _split_pair(line)
        k, v = _unescape(k), _unescape(v)
        if KEEP.match(k):
            out[k[len("creative_plus."):]] = v
    return out


def check_names(file, v, key=""):
    """Имена из данных попадают в api.py как код: в них не должно быть ничего постороннего."""
    if isinstance(v, dict):
        for k, x in v.items():
            check_names(file, x, k)
    elif isinstance(v, list):
        for x in v:
            if isinstance(x, dict) and key == "" and not re.fullmatch(r"[A-Za-z_]\w*", str(x.get("id")), re.A):
                raise UpdateError(f"{file}.json: недопустимый id {x.get('id')!r}")
            check_names(file, x, key)
    elif isinstance(v, str) and key not in ("defaultValue", "name") and not re.fullmatch(r"[\w:./-]*", v, re.A):
        raise UpdateError(f"{file}.json: недопустимое значение {key}: {v!r}")


def load(assets: str | None = None, loc: str | None = None) -> dict[str, object]:
    """Новые данные: {"actions": [...], "events": [...], "values": [...], "ru": {...}}."""
    new: dict[str, object] = {}
    for name in NAMES:
        try:
            raw = (Path(assets) / "data" / f"{name}.json").read_bytes() if assets \
                else _fetch(ASSETS_URL.format(name=name))
        except OSError as e:
            raise UpdateError(f"{name}.json: {e}") from e
        try:
            v = json.loads(raw.decode("utf-8-sig"))
        except ValueError as e:
            raise UpdateError(f"{name}.json: не JSON ({e})") from e
        if not isinstance(v, list) or not v or not all(isinstance(x, dict) and "id" in x for x in v):
            raise UpdateError(f"{name}.json: ожидался непустой список объектов с id")
        check_names(name, v)
        new[name] = v
    try:
        raw = (Path(loc) / "creative_plus" / "ru_RU.properties").read_bytes() if loc else _fetch(LOC_URL)
        ru = read_properties(raw.decode("utf-8-sig"))
    except (OSError, ValueError) as e:
        raise UpdateError(f"ru_RU.properties: {e}") from e
    if not ru:
        raise UpdateError("ru_RU.properties: нет ключей creative_plus.*")
    new["ru"] = ru
    return new


def current() -> dict[str, object]:
    cur: dict[str, object] = {}
    for name in NAMES + ("ru",):
        f = DATA / f"{name}.json"
        cur[name] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else ([] if name != "ru" else {})
    return cur


# ---------- сравнение ----------

def changes(cur: dict, new: dict) -> dict[str, tuple[list, list, int]]:
    """{раздел: (добавлены id, удалены id, сколько изменено)}; для ru - ключи."""
    out = {}
    for name in NAMES:
        a = {x["id"]: x for x in cur[name] if isinstance(x, dict) and "id" in x}
        b = {x["id"]: x for x in new[name]}
        out[name] = (sorted(set(b) - set(a)), sorted(set(a) - set(b)),
                     sum(1 for k in set(a) & set(b) if a[k] != b[k]))
    a, b = cur["ru"], new["ru"]
    out["ru"] = (sorted(set(b) - set(a)), sorted(set(a) - set(b)),
                 sum(1 for k in set(a) & set(b) if a[k] != b[k]))
    return out


TITLES = {"actions": "действия", "events": "события", "values": "значения", "ru": "описания"}


def report(ch: dict, limit=15) -> list[str]:
    lines = []
    for name, (added, removed, changed) in ch.items():
        if not (added or removed or changed):
            continue
        lines.append(f"{TITLES[name]}: +{len(added)} -{len(removed)} ~{changed}")
        if name == "ru":
            continue
        for sign, ids in (("+", added), ("-", removed)):
            for i in ids[:limit]:
                lines.append(f"  {sign} {i}")
            if len(ids) > limit:
                lines.append(f"  {sign} ... ещё {len(ids) - limit}")
    return lines


# ---------- запись ----------

def installed_guard():
    """update пишет в папку пакета: это для копии исходников (git clone, pip install -e .).
    В установленном пакете (site-packages) запись испортит установку, а переустановка её откатит."""
    pkg = DATA.parent
    if (pkg.parent / "pyproject.toml").exists():
        return
    if any(x.lower() in ("site-packages", "dist-packages") for x in pkg.parts):
        raise UpdateError("jmcpy установлен как пакет: обновите его через pip (pip install -U jmcpy) "
                          "или работайте с копией исходников (pip install -e .)")


def save(new: dict):
    """Записать всё или ничего: данные и api.py; при ошибке - вернуть как было."""
    from . import gen_api
    texts = {DATA / f"{name}.json": json.dumps(new[name], ensure_ascii=False, indent=2) for name in NAMES}
    texts[DATA / "ru.json"] = json.dumps(new["ru"], ensure_ascii=False, indent=0, sort_keys=True)
    targets = list(texts) + [gen_api._api]
    backups = {}
    try:
        for path in targets:  # копии старых файлов
            if path.exists():
                backups[path] = path.with_suffix(path.suffix + ".bak")
                shutil.copyfile(path, backups[path])
        tmps = {}
        for path, text in texts.items():  # сначала всё во временные (ошибка кодировки - здесь, до замены)
            tmps[path] = path.with_suffix(path.suffix + ".tmp")
            tmps[path].write_text(text, encoding="utf-8")
        for path, tmp in tmps.items():
            os.replace(tmp, path)
        gen_api.gen()
        ast.parse(gen_api._api.read_text(encoding="utf-8"))  # иначе сломанный api.py не дал бы запустить и update
    except BaseException as e:  # и Ctrl+C
        for path, bak in backups.items():
            os.replace(bak, path)
        backups.clear()
        from .meta import meta
        meta.cache_clear()
        if not isinstance(e, Exception):
            raise
        raise UpdateError(f"обновление не записано, файлы возвращены: {type(e).__name__}: {e}") from e
    finally:
        for path in texts:
            path.with_suffix(path.suffix + ".tmp").unlink(missing_ok=True)
        for bak in backups.values():
            bak.unlink(missing_ok=True)


def run(check=False, assets=None, loc=None, out=print) -> int:
    """-> код выхода: 0 - всё свежее или обновлено, 1 - (--check) есть обновление."""
    new = load(assets, loc)
    ch = changes(current(), new)
    lines = report(ch)
    if not lines:
        out("данные свежие")
        return 0
    for line in lines:
        out(line)
    if check:
        out("есть обновление: python -m jmcpy update")
        return 1
    installed_guard()
    save(new)
    out("обновлено: jmcpy/data и jmcpy/api.py")
    from . import gen_docs
    if gen_docs.DOCS.is_dir():  # копия исходников со справочником
        gen_docs.gen()
        out("обновлено: справочник docs/")
    return 0
