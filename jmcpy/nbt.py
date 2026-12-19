"""Бинарный NBT (как в Minecraft): чтение и запись с сохранением типов тегов.

Предмет JustMC - base64 от gzip-сжатого NBT (Paper ItemStack.serializeAsBytes):
{DataVersion: int, id: string, count: int, components: {...}}.
"""
from __future__ import annotations

import ast
import base64
import functools
import gzip
import io
import struct
import zlib

from .consts import EMPTY_ITEM

END, BYTE, SHORT, INT, LONG, FLOAT, DOUBLE, BYTE_ARRAY, STRING, LIST, COMPOUND, INT_ARRAY, LONG_ARRAY = range(13)


class Tag:
    """Число с явным типом тега (byte, short, long, float). int и double пишутся обычными числами Python."""
    __slots__ = ("type", "value")

    def __init__(self, type_: int, value):
        self.type, self.value = type_, value

    def __eq__(self, o):
        return isinstance(o, Tag) and o.type == self.type and o.value == self.value

    def __hash__(self):
        return hash((self.type, self.value))

    def __repr__(self):
        return f"Tag({self.type}, {self.value!r})"


class TypedList(list):
    """Список NBT с типом элементов (нужен для пустых списков и однотипности)."""

    def __init__(self, elem_type: int, items=()):
        super().__init__(items)
        self.elem_type = elem_type


class ArrayTag(list):
    """Byte/Int/Long array."""

    def __init__(self, type_: int, items=()):
        super().__init__(items)
        self.type = type_


def tag_type(v) -> int:
    if isinstance(v, Tag):
        return v.type
    if isinstance(v, bool):
        return BYTE
    if isinstance(v, int):
        return INT
    if isinstance(v, float):
        return DOUBLE
    if isinstance(v, str):
        return STRING
    if isinstance(v, ArrayTag):
        return v.type
    if isinstance(v, list):
        return LIST
    if isinstance(v, dict):
        return COMPOUND
    raise TypeError(f"не NBT: {v!r}")


# ---------- чтение ----------

class _Reader:
    def __init__(self, data: bytes):
        self.b = io.BytesIO(data)

    def take(self, fmt):
        n = struct.calcsize(fmt)
        return struct.unpack(fmt, self.b.read(n))[0]

    def string(self):
        n = self.take(">H")
        # Java пишет modified UTF-8: \0 как C0 80, символы вне BMP - суррогатными парами
        s = self.b.read(n).replace(b"\xc0\x80", b"\x00").decode("utf-8", errors="surrogatepass")
        try:  # суррогатные пары -> обычные символы
            return s.encode("utf-16", "surrogatepass").decode("utf-16")
        except UnicodeDecodeError:
            return s

    def payload(self, t):
        if t == BYTE:
            return Tag(BYTE, self.take(">b"))
        if t == SHORT:
            return Tag(SHORT, self.take(">h"))
        if t == INT:
            return self.take(">i")
        if t == LONG:
            return Tag(LONG, self.take(">q"))
        if t == FLOAT:
            return Tag(FLOAT, self.take(">f"))
        if t == DOUBLE:
            return self.take(">d")
        if t == BYTE_ARRAY:
            n = self.take(">i")
            return ArrayTag(BYTE_ARRAY, struct.unpack(f">{n}b", self.b.read(n)))
        if t == STRING:
            return self.string()
        if t == LIST:
            et = self.take(">b")
            n = self.take(">i")
            return TypedList(et, [self.payload(et) for _ in range(n)])
        if t == COMPOUND:
            out = {}
            while True:
                ct = self.take(">b")
                if ct == END:
                    return out
                k = self.string()
                out[k] = self.payload(ct)
        if t == INT_ARRAY:
            n = self.take(">i")
            return ArrayTag(INT_ARRAY, struct.unpack(f">{n}i", self.b.read(4 * n)))
        if t == LONG_ARRAY:
            n = self.take(">i")
            return ArrayTag(LONG_ARRAY, struct.unpack(f">{n}q", self.b.read(8 * n)))
        raise ValueError(f"неизвестный тег {t}")


def read(data: bytes):
    """Корневой тег (обычно compound). Возвращает (имя, значение)."""
    r = _Reader(data)
    try:
        t = r.take(">b")
        name = r.string()
        v = r.payload(t)
    except (struct.error, RecursionError) as e:
        raise ValueError(f"повреждённый NBT: {e}") from None
    if r.b.read(1):
        raise ValueError("лишние байты после NBT")
    return name, v


# ---------- запись ----------

def _w_string(out, s: str):
    if s and not s.isascii() and max(s) >= "\U00010000":  # modified UTF-8: символы вне BMP - парой суррогатов
        s = "".join(c if ord(c) < 0x10000 else
                    chr(0xD800 + ((ord(c) - 0x10000) >> 10)) + chr(0xDC00 + ((ord(c) - 0x10000) & 0x3FF))
                    for c in s)
    b = s.encode("utf-8", errors="surrogatepass").replace(b"\x00", b"\xc0\x80")
    out.write(struct.pack(">H", len(b)))
    out.write(b)


def _w_payload(out, v, t=None):
    t = tag_type(v) if t is None else t
    if isinstance(v, Tag):
        v = v.value
    if t == BYTE:
        out.write(struct.pack(">b", int(v)))
    elif t == SHORT:
        out.write(struct.pack(">h", v))
    elif t == INT:
        out.write(struct.pack(">i", v))
    elif t == LONG:
        out.write(struct.pack(">q", v))
    elif t == FLOAT:
        out.write(struct.pack(">f", v))
    elif t == DOUBLE:
        out.write(struct.pack(">d", v))
    elif t == BYTE_ARRAY:
        out.write(struct.pack(">i", len(v)))
        out.write(struct.pack(f">{len(v)}b", *v))
    elif t == STRING:
        _w_string(out, v)
    elif t == LIST:
        et = v.elem_type if isinstance(v, TypedList) else (tag_type(v[0]) if v else END)
        out.write(struct.pack(">b", et))
        out.write(struct.pack(">i", len(v)))
        for x in v:
            if tag_type(x) != et:
                raise TypeError("элементы списка NBT разных типов")
            _w_payload(out, x, et)
    elif t == COMPOUND:
        for k, x in v.items():
            out.write(struct.pack(">b", tag_type(x)))
            _w_string(out, k)
            _w_payload(out, x)
        out.write(b"\x00")
    elif t == INT_ARRAY:
        out.write(struct.pack(">i", len(v)))
        out.write(struct.pack(f">{len(v)}i", *v))
    elif t == LONG_ARRAY:
        out.write(struct.pack(">i", len(v)))
        out.write(struct.pack(f">{len(v)}q", *v))
    else:
        raise ValueError(t)


def write(value, name: str = "") -> bytes:
    out = io.BytesIO()
    try:
        out.write(struct.pack(">b", tag_type(value)))
        _w_string(out, name)
        _w_payload(out, value)
    except (struct.error, OverflowError, RecursionError) as e:
        raise ValueError(f"значение не помещается в NBT: {e}") from None
    return out.getvalue()


# ---------- предметы ----------

def decode_item(b64: str):
    """base64 предмета -> NBT-compound или None (пустой предмет / не NBT)."""
    raw = base64.b64decode(b64)
    if raw == b"\x00" * 8:
        return None
    try:
        raw = gzip.decompress(raw)
    except (zlib.error, EOFError, OSError) as e:
        raise ValueError(f"повреждённый предмет: {e}") from None
    name, v = read(raw)
    if name != "" or not isinstance(v, dict):
        raise ValueError("корень предмета не compound")
    return v


def encode_item(tag) -> str:
    if tag is None:
        return EMPTY_ITEM
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as g:
        g.write(write(tag))
    return base64.b64encode(buf.getvalue()).decode("ascii")


# ---------- NBT <-> литерал Python ----------
# byte 0/1 -> False/True, иначе byte(n); short(n), long(n), float32(x); int -> int; double -> float;
# строка, словарь, список; byte_array([...]), int_array([...]), long_array([...]); пустой типизированный
# список - empty_list("string").

TYPE_NAMES = {BYTE: "byte", SHORT: "short", INT: "int", LONG: "long", FLOAT: "float32", DOUBLE: "double",
              BYTE_ARRAY: "byte_array", STRING: "string", LIST: "list", COMPOUND: "compound",
              INT_ARRAY: "int_array", LONG_ARRAY: "long_array"}
TYPE_IDS = {v: k for k, v in TYPE_NAMES.items()}


def _float_repr(x: float) -> str:
    r = repr(x)
    if r in ("inf", "-inf", "nan"):
        return f"float({r!r})"
    return r


def render(v) -> str:
    if isinstance(v, Tag):
        if v.type == BYTE and v.value in (0, 1):
            return "True" if v.value else "False"
        if v.type == FLOAT:
            return f"float32({_float_repr(v.value)})"
        return f"{TYPE_NAMES[v.type]}({v.value!r})"
    if isinstance(v, bool):
        raise TypeError("bool")
    if isinstance(v, int):
        return repr(v)
    if isinstance(v, float):
        r = _float_repr(v)
        return r if ("." in r or "e" in r or "(" in r) else r + ".0"
    if isinstance(v, str):
        return repr(v)
    if isinstance(v, ArrayTag):
        return f"{TYPE_NAMES[v.type]}({list(v)!r})"
    if isinstance(v, list):
        if not v and isinstance(v, TypedList) and v.elem_type != END:
            return f"empty_list({TYPE_NAMES[v.elem_type]!r})"
        return "[" + ", ".join(render(x) for x in v) + "]"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k!r}: {render(x)}" for k, x in v.items()) + "}"
    raise TypeError(type(v))


def from_ast(node, err):
    """Литерал Python (узел ast) -> NBT. err(msg, node) -> исключение."""
    if isinstance(node, ast.Constant):
        v = node.value
        if isinstance(v, bool):
            return Tag(BYTE, int(v))
        if isinstance(v, (int, float, str)):
            return v
        raise err("NBT: неподдерживаемое значение", node)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub) and isinstance(node.operand, ast.Constant) \
            and isinstance(node.operand.value, (int, float)) and not isinstance(node.operand.value, bool):
        return -node.operand.value
    if isinstance(node, ast.Dict):
        out = {}
        for k, x in zip(node.keys, node.values):
            if not (isinstance(k, ast.Constant) and isinstance(k.value, str)):
                raise err("NBT: ключи - строки", k or x)
            out[k.value] = from_ast(x, err)
        return out
    if isinstance(node, ast.List):
        items = [from_ast(x, err) for x in node.elts]
        return TypedList(tag_type(items[0]) if items else END, items)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1 and not node.keywords:
        f, a = node.func.id, node.args[0]
        if f in ("byte", "short", "long", "float32", "double", "int"):
            x = ast.literal_eval(a) if not (isinstance(a, ast.Call)) else float(ast.literal_eval(a.args[0]))
            t = TYPE_IDS[f]
            if t == INT:
                return int(x)
            if t == DOUBLE:
                return float(x)
            return Tag(t, float(x) if t == FLOAT else int(x))
        if f in ("byte_array", "int_array", "long_array"):
            return ArrayTag(TYPE_IDS[f], [int(x) for x in ast.literal_eval(a)])
        if f == "empty_list":
            return TypedList(TYPE_IDS[ast.literal_eval(a)], [])
        if f == "float":  # float("inf")
            return float(ast.literal_eval(a))
    raise err("NBT: ожидался литерал (dict, list, str, число, True/False, byte(), short(), long(), float32(), ...)",
              node)


def _bits(x):
    """NaN != NaN: сравниваем такие числа по записи."""
    return ("nan", struct.pack(">d", x)) if isinstance(x, float) and x != x else x


def comparable(v):
    """NBT -> структура для сравнения (порядок ключей не важен, типы важны)."""
    if isinstance(v, Tag):
        return ("tag", v.type, _bits(v.value))
    if isinstance(v, ArrayTag):
        return ("arr", v.type, tuple(v))
    if isinstance(v, list):
        return ("list", tuple(comparable(x) for x in v))
    if isinstance(v, dict):
        return ("compound", tuple(sorted((k, comparable(x)) for k, x in v.items())))
    if isinstance(v, float):
        return ("double", _bits(v))
    if isinstance(v, int):
        return ("int", v)
    return v


# ---------- текст предмета: строка с &-кодами <-> текстовый компонент ----------
# &0-&f и &#RRGGBB - цвет со сбросом оформления (все пять стилей явно выключены), &l &o &n &m &k - стиль,
# &r - сброс без цвета. Один кусок - плоский компонент, несколько - {"text": "", "extra": [...]}.

COLOR_CODES = {"0": "black", "1": "dark_blue", "2": "dark_green", "3": "dark_aqua", "4": "dark_red",
               "5": "dark_purple", "6": "gold", "7": "gray", "8": "dark_gray", "9": "blue", "a": "green",
               "b": "aqua", "c": "red", "d": "light_purple", "e": "yellow", "f": "white"}
CODE_OF_COLOR = {v: k for k, v in COLOR_CODES.items()}
FLAG_CODES = {"l": "bold", "o": "italic", "n": "underlined", "m": "strikethrough", "k": "obfuscated"}
CODE_OF_FLAG = {v: k for k, v in FLAG_CODES.items()}
_HEX = set("0123456789abcdefABCDEF")


def _reset():
    return {f: Tag(BYTE, 0) for f in FLAG_CODES.values()}


def legacy_component(s: str):
    segs, style, buf = [], {}, []

    def flush():
        if buf:
            segs.append({**style, "text": "".join(buf)})
            buf.clear()

    i, n = 0, len(s)
    while i < n:
        if s[i] == "&" and i + 1 < n:
            ch = s[i + 1].lower()
            if ch in COLOR_CODES:
                flush()
                style = {**_reset(), "color": COLOR_CODES[ch]}
                i += 2
                continue
            if ch == "#" and i + 8 <= n and set(s[i + 2:i + 8]) <= _HEX:
                flush()
                style = {**_reset(), "color": "#" + s[i + 2:i + 8]}
                i += 8
                continue
            if ch in FLAG_CODES:
                flush()
                style = {**style, FLAG_CODES[ch]: Tag(BYTE, 1)}
                i += 2
                continue
            if ch == "r":
                flush()
                style = _reset()
                i += 2
                continue
        buf.append(s[i])
        i += 1
    flush()
    if not segs:
        return {**style, "text": ""}
    if len(segs) == 1:
        return segs[0]
    return {"text": "", "extra": TypedList(COMPOUND, segs)}


_STYLE = {"color", *FLAG_CODES.values()}


def _seg_codes(seg):
    if not isinstance(seg, dict) or not isinstance(seg.get("text"), str) or not set(seg) <= _STYLE | {"text"}:
        return None
    if "&" in seg["text"]:
        return None
    flags = {k: v for k, v in seg.items() if k in FLAG_CODES.values()}
    if any(not (isinstance(v, Tag) and v.type == BYTE and v.value in (0, 1)) for v in flags.values()):
        return None
    on = "".join("&" + CODE_OF_FLAG[k] for k in FLAG_CODES.values() if k in flags and flags[k].value)
    col = seg.get("color")
    if col is not None:
        if not isinstance(col, str):
            return None
        if col in CODE_OF_COLOR:
            code = "&" + CODE_OF_COLOR[col]
        elif len(col) == 7 and col[0] == "#" and set(col[1:]) <= _HEX:
            code = "&" + col
        else:
            return None
        return code + on + seg["text"]
    if len(flags) == 5:
        return "&r" + on + seg["text"]
    return on + seg["text"]


def component_legacy(c) -> str | None:
    """Компонент -> строка с &-кодами, если она переводится обратно в точно такой же компонент."""
    if not isinstance(c, dict):
        return None
    if set(c) == {"text", "extra"} and c["text"] == "" and isinstance(c["extra"], list):
        parts = [_seg_codes(x) for x in c["extra"]]
    else:
        parts = [_seg_codes(c)]
    if None in parts:
        return None
    s = "".join(parts)
    return s if comparable(legacy_component(s)) == comparable(c) else None


# ---------- предмет как вызов item(...) ----------
DATA_VERSION = 4903  # версия данных предметов сервера по умолчанию
ITEM_SUGAR = {  # аргумент item() -> компонент
    "name": "minecraft:custom_name", "lore": "minecraft:lore", "enchantments": "minecraft:enchantments",
    "custom_data": "minecraft:custom_data", "item_model": "minecraft:item_model",
    "max_stack_size": "minecraft:max_stack_size", "damage": "minecraft:damage", "max_damage": "minecraft:max_damage",
}
SUGAR_BY_COMPONENT = {v: k for k, v in ITEM_SUGAR.items()}


def short_id(k: str) -> str:
    neg = k.startswith("!")
    body = k[1:] if neg else k
    if body.startswith("minecraft:") and ":" not in body[len("minecraft:"):]:
        body = body[len("minecraft:"):]
    return ("!" if neg else "") + body


def full_id(k: str) -> str:
    neg = k.startswith("!")
    body = k[1:] if neg else k
    if ":" not in body:
        body = "minecraft:" + body
    return ("!" if neg else "") + body


@functools.lru_cache(maxsize=4096)
def render_item(b64: str) -> str | None:
    """item(...) для base64 предмета или None, если предмет нельзя записать читаемо."""
    try:
        t = decode_item(b64)
    except Exception:
        return None
    if t is None:
        return 'item("air")' if b64 == EMPTY_ITEM else None
    if not set(t) <= {"DataVersion", "id", "count", "components"} or not isinstance(t.get("id"), str) \
            or not isinstance(t.get("count"), int) or not isinstance(t.get("DataVersion"), int):
        return None
    comps = t.get("components", {})
    if not isinstance(comps, dict) or ("components" in t and not comps):
        return None
    if decode_item(encode_item(t)) != t:
        return None
    # компилятор допишет minecraft: к id и ключам: читаемо - только то, что так и было записано
    same = lambda k: full_id(short_id(k)) == k  # noqa: E731
    if not same(t["id"]) or short_id(t["id"]) == "air" or not all(same(k) for k in comps):
        return None  # air с тегом - не пустой предмет item("air")
    parts = [repr(short_id(t["id"]))]
    if t["count"] != 1:
        parts.append(f"count={t['count']}")
    rest = {}
    for k, v in comps.items():
        sugar = SUGAR_BY_COMPONENT.get(k)
        if k == "minecraft:custom_name":
            leg = component_legacy(v)
            if leg is not None:
                parts.append(f"name={leg!r}")
                continue
            if not isinstance(v, dict):
                rest[short_id(k)] = v
                continue
        if k == "minecraft:lore":
            if isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
                parts.append("lore=[" + ", ".join(
                    repr(leg) if (leg := component_legacy(x)) is not None else render(x) for x in v) + "]")
            else:
                rest[short_id(k)] = v
            continue
        if sugar:
            if k == "minecraft:enchantments":
                if not (isinstance(v, dict) and all(isinstance(x, int) and not isinstance(x, bool) and same(e)
                                                    for e, x in v.items())):
                    return None  # другой формат чар (levels/show_in_tooltip) - сырой b64
                parts.append(f"enchantments={{{', '.join(f'{short_id(e)!r}: {lv}' for e, lv in v.items())}}}")
            else:
                parts.append(f"{sugar}={render(v)}")
        else:
            rest[short_id(k)] = v
    if rest:
        parts.append(f"components={render(rest)}")
    if t["DataVersion"] != DATA_VERSION:
        parts.append(f"data_version={t['DataVersion']}")
    return f"item({', '.join(parts)})"
