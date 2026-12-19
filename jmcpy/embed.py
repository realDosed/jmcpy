"""Исходник в мире: файлы проекта, сжатые и разложенные по custom_data строк.

Так декомпиляция возвращает код таким, каким его писали: с комментариями, постоянными, именами
и разбиением на файлы. Сжатые байты пишутся по 14 бит в знак (иероглифы CJK с U+4E00), кусок -
`jmcpy:` + метка (2 знака) + номер + всего + данные, не длиннее 256 знаков.

Строки, у которых есть свой custom_data, кусков не несут. Если свободных строк не хватает, добавляются
скрытые пустые функции `__jmcpy_src.N` (не больше четверти строк проекта, минимум 8) - декомпилятор
их убирает. Если код в мире потом меняли, исходник не совпадёт со строками и код переводится заново.
"""
from __future__ import annotations

import hashlib
import json
import zlib

from .consts import DEVICES

LIMIT = 256
MAX_SOURCE = 16 * 1024 * 1024  # исходник проекта после распаковки, байт
MARK = "jmcpy:"
HEAD = len(MARK) + 4
BODY = LIMIT - HEAD
BITS = 14
SPAN = 1 << BITS
ZERO = 0x4E00
CARRIER = "__jmcpy_src."


def _encode(b: bytes) -> str:
    out, acc, n = [], 0, 0
    for x in b:
        acc = (acc << 8) | x
        n += 8
        while n >= BITS:
            n -= BITS
            out.append(chr(ZERO + ((acc >> n) & (SPAN - 1))))
        acc &= (1 << n) - 1
    if n:
        out.append(chr(ZERO + ((acc << (BITS - n)) & (SPAN - 1))))
    return "".join(out)


def _decode(s: str) -> bytes:
    out, acc, n = bytearray(), 0, 0
    for c in s:
        v = ord(c) - ZERO
        if not 0 <= v < SPAN:
            raise ValueError("не знак исходника")
        acc = (acc << BITS) | v
        n += BITS
        while n >= 8:
            n -= 8
            out.append((acc >> n) & 0xFF)
        acc &= (1 << n) - 1
    return bytes(out)


def _num(i: int) -> str:
    return chr(ZERO + i)


def pack(files: dict[str, str], optimize=False, compile_time=False) -> tuple[str, str]:
    """-> (данные знаками, метка из 2 знаков). В данных - файлы и настройки сборки."""
    payload = {"files": dict(sorted(files.items())), "optimize": bool(optimize)}
    if compile_time:
        payload["compile_time"] = True
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    z = zlib.compress(raw, 9)
    body = _encode(len(z).to_bytes(3, "big") + z)
    return body, _tag(raw)


def _tag(raw: bytes) -> str:
    """Метка - хеш несжатых данных: сжатие в другой сборке zlib может дать другие байты."""
    h = int.from_bytes(hashlib.sha1(raw).digest()[:4], "big") & ((1 << 2 * BITS) - 1)
    return _num(h >> BITS) + _num(h & (SPAN - 1))


def embed(data: dict, files: dict[str, str], optimize=False, compile_time=False) -> tuple[dict, str | None]:
    """Разложить исходник по свободным строкам (и носителям). -> (данные, предупреждение или None)."""
    body, tag = pack(files, optimize, compile_time)
    need = max(1, -(-len(body) // BODY))
    free = [h for h in data["handlers"] if "custom_data" not in h]
    extra = need - len(free)
    allowed = max(8, len(data["handlers"]) // 4)
    if need >= SPAN or extra > allowed:
        return data, (f"исходник не положен в мир: нужно {need} строк без custom_data, есть {len(free)}, "
                      f"добавить можно {allowed}")
    pos = max((h["position"] for h in data["handlers"] if isinstance(h.get("position"), int)), default=-1)
    for k in range(max(0, extra)):  # носители для недостающих кусков
        pos += 1
        h = {"type": "function", "position": pos, "operations": [], "name": f"{CARRIER}{k + 1}",
             "values": [{"name": "is_hidden", "value": {"type": "enum", "enum": "TRUE"}}]}
        data["handlers"].append(h)
        free.append(h)
    for i, h in enumerate(free[:need]):
        h["custom_data"] = MARK + tag + _num(i) + _num(need) + body[i * BODY:(i + 1) * BODY]
    return data, None


def _chunk(cd):
    if isinstance(cd, str) and cd.startswith(MARK) and len(cd) >= HEAD:
        i, n = ord(cd[len(MARK) + 2]) - ZERO, ord(cd[len(MARK) + 3]) - ZERO
        if 0 <= i < n < SPAN:
            return cd[len(MARK):len(MARK) + 2], i, n, cd[HEAD:]
    return None


def safe_path(p: str) -> bool:
    """Относительный путь вида dir/file.py без .., скрытых папок и того, чего не бывает в именах Windows."""
    if not p.endswith(".py") or "\\" in p or ":" in p or p.startswith("/") or len(p) > 255:
        return False
    parts = p.split("/")
    return all(x and x[0] != "." and x[-1] not in ". " and x.split(".")[0].strip().lower() not in DEVICES
               and not any(ord(c) < 32 or c in '<>"|?*' for c in x) for x in parts)


def has_source(data) -> bool:
    """Мир собран jmcpy вместе с исходником."""
    hs = data.get("handlers") if isinstance(data, dict) else None
    return isinstance(hs, list) and any(_chunk(h.get("custom_data")) for h in hs if isinstance(h, dict))


def extract(data: dict) -> tuple[dict | None, dict]:
    """-> ({"files": ..., "optimize": ...} или None, данные без кусков исходника и носителей)."""
    hs = data.get("handlers")
    if not isinstance(hs, list):
        return None, data
    groups: dict[str, dict[int, str]] = {}
    totals: dict[str, int] = {}
    for h in hs:
        c = _chunk(h.get("custom_data")) if isinstance(h, dict) else None
        if c:
            tag, i, n, part = c
            groups.setdefault(tag, {})[i] = part
            totals[tag] = n
    if not groups:
        return None, data
    # копируются только меняемые обработчики (без custom_data), остальное - общее с data (его не меняют)
    stripped = dict(data)
    stripped["handlers"] = [
        {k: v for k, v in h.items() if k != "custom_data"} if isinstance(h, dict) and _chunk(h.get("custom_data"))
        else h
        for h in hs if not (isinstance(h, dict) and isinstance(h.get("name"), str) and h["name"].startswith(CARRIER)
                            and not h.get("operations") and _chunk(h.get("custom_data")))]
    for tag, parts in groups.items():
        n = totals[tag]
        if sorted(parts) != list(range(n)):
            continue
        body = "".join(parts[i] for i in range(n))
        try:
            b = _decode(body)
            size = int.from_bytes(b[:3], "big")
            dz = zlib.decompressobj()
            raw = dz.decompress(b[3:3 + size], MAX_SOURCE)  # мир может быть чужим: не больше MAX_SOURCE
            if dz.unconsumed_tail or not dz.eof:
                continue
            if _tag(raw) != tag:
                continue
            payload = json.loads(raw.decode("utf-8"))
        except (ValueError, zlib.error, RecursionError):
            continue
        if not isinstance(payload, dict):
            continue
        files = payload.get("files")
        if not (isinstance(files, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in files.items())):
            continue
        if not all(safe_path(k) for k in files):  # мир может быть чужим: только пути внутри папки проекта
            continue
        return payload, stripped
    return None, stripped


def source_of(data: dict, trust=False):
    """Исходник из мира, если он в точности даёт строки мира. -> (файлы или None, данные без кусков).

    Исходник с @compile_time проверяется только при trust=True: проверка - это сборка, а она выполнит
    Python из мира. Без trust такой исходник не берётся (код восстанавливается из строк)."""
    payload, stripped = extract(data)
    if not payload:
        return None, stripped
    ct = bool(payload.get("compile_time"))
    if ct and not trust:
        return None, stripped
    files = payload["files"]
    from .compiler import compile_project
    from .normalize import diff, normalize
    try:
        back, _ = compile_project(list(files.items()), optimize=bool(payload.get("optimize")), compile_time=ct)
    except Exception:  # исходник из мира может быть любым: при любой ошибке - перевод из строк
        return None, stripped
    if diff(normalize(stripped), normalize(back)) is not None:
        return None, stripped
    return files, stripped
