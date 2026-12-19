"""Действия над предметом, которые известны при сборке: готовый предмет вместо блоков на сервере.

Работает внутри @inline: `sword.set_item_amount(3)` над известным предметом меняет количество в данных
предмета (обычный формат компонентов Minecraft). Если результат нельзя посчитать точно (плейсхолдеры,
MiniMessage, неизвестная чара), возвращается None и действие остаётся на сервере.
"""
from __future__ import annotations

import ast
import re

from . import nbt
from .tree import num_text, walk

ENCHANTMENTS = set("""aqua_affinity bane_of_arthropods binding_curse blast_protection breach channeling density
depth_strider efficiency feather_falling fire_aspect fire_protection flame fortune frost_walker impaling infinity
knockback looting loyalty luck_of_the_sea lunge lure mending multishot piercing power projectile_protection
protection punch quick_charge respiration riptide sharpness silk_touch smite soul_speed sweeping_edge swift_sneak
thorns unbreaking vanishing_curse wind_burst""".split())
MAX_LORE = 20
TAGS, TAG_PREFIX = "PublicBukkitValues", "justcreativeplus:"
C = "minecraft:"


class _No(Exception):
    """Не посчитать при сборке."""


# ---------- SNBT ----------

_NUM = re.compile(r"([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)([bBsSlLfFdD]?)$")
_WORD = re.compile(r"[A-Za-z0-9._+\-]+")


class _Snbt:
    def __init__(self, s):
        self.s, self.pos = s, 0

    def peek(self):
        while self.pos < len(self.s) and self.s[self.pos].isspace():
            self.pos += 1
        return self.s[self.pos:self.pos + 1]

    def eat(self, ch):
        if self.peek() != ch:
            raise ValueError(f"ожидалось {ch}")
        self.pos += 1

    def string(self):
        q, out = self.s[self.pos], []
        self.pos += 1
        while self.s[self.pos:self.pos + 1] != q:
            if self.s[self.pos:self.pos + 1] == "\\":
                self.pos += 1
                if self.s[self.pos:self.pos + 1] not in ("\\", "'", '"'):
                    raise ValueError("экранирование")
            if self.pos >= len(self.s):
                raise ValueError("нет закрывающей кавычки")
            out.append(self.s[self.pos])
            self.pos += 1
        self.pos += 1
        return "".join(out)

    def word(self):
        self.peek()
        m = _WORD.match(self.s, self.pos)
        if not m:
            raise ValueError("ожидалось значение")
        self.pos = m.end()
        return m.group()

    def value(self):
        ch = self.peek()
        if ch in ("'", '"') and ch:
            return self.string()
        if ch == "{":
            self.pos += 1
            out = {}
            while self.peek() != "}":
                k = self.string() if self.peek() in ("'", '"') and self.peek() else self.word()
                self.eat(":")
                out[k] = self.value()
                if self.peek() != "}":
                    self.eat(",")
            self.pos += 1
            return out
        if ch == "[":
            return self.array()
        return self.scalar(self.word())

    def array(self):
        self.pos += 1
        self.peek()
        m = re.compile(r"([BIL])\s*;").match(self.s, self.pos)
        if m:
            self.pos = m.end()
        xs = []
        while self.peek() != "]":
            xs.append(self.value())
            if self.peek() != "]":
                self.eat(",")
        self.pos += 1
        if m:
            t = {"B": nbt.BYTE_ARRAY, "I": nbt.INT_ARRAY, "L": nbt.LONG_ARRAY}[m.group(1)]
            xs = [x.value if isinstance(x, nbt.Tag) else x for x in xs]
            if not all(isinstance(x, int) for x in xs):
                raise ValueError("массив чисел")
            return nbt.ArrayTag(t, xs)
        if len({nbt.tag_type(x) for x in xs}) > 1:
            raise ValueError("разные типы в списке")
        return nbt.TypedList(nbt.tag_type(xs[0]) if xs else nbt.END, xs)

    @staticmethod
    def scalar(w):
        if w in ("true", "false"):
            return nbt.Tag(nbt.BYTE, int(w == "true"))
        m = _NUM.match(w)
        if not m:
            return w
        n, t = m.group(1), m.group(2).lower()
        if not t:
            return float(n) if re.search(r"[.eE]", n) else int(n)
        if t == "d":
            return float(n)
        if t == "f":
            return nbt.Tag(nbt.FLOAT, float(n))
        return nbt.Tag({"b": nbt.BYTE, "s": nbt.SHORT, "l": nbt.LONG}[t], int(n))


def parse_snbt(s: str):
    """{a:1b,b:[I;1,2],c:"текст"} -> NBT. ValueError, если запись не разобрать."""
    p = _Snbt(s)
    out = p.value()
    if p.peek():
        raise ValueError("лишнее в конце")
    return out


# ---------- аргументы ----------

class _Args:
    def __init__(self, comp, act, vals):
        self.comp, self.vals = comp, vals
        self.spec = {a.id: a for a in act.args}

    def text(self, node) -> tuple[str, str]:
        """(строка, разбор); с плейсхолдером - не посчитать."""
        parsing = self.comp.parsing
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "text":
            v = self.comp.ctor(node, None)
            s, parsing = v["text"], v["parsing"]
        else:
            s = self.comp.const_value(node)
            if isinstance(s, (int, float)) and not isinstance(s, bool):
                s = num_text(s)
        if not isinstance(s, str) or "%" in s:
            raise _No
        return s, parsing

    def raw(self, key) -> str:
        if key not in self.vals:
            raise _No
        s, parsing = self.text(self.vals[key])
        if parsing not in ("plain", "legacy") or parsing == "legacy" and "&" in s:
            raise _No
        return s

    def num(self, key, lo, hi, node=None) -> int:
        node = node if node is not None else self.vals.get(key)
        v = None if node is None else self.comp.const_value(node)
        if isinstance(v, bool) or not isinstance(v, (int, float)) or v != int(v) or not lo <= v <= hi:
            raise _No
        return int(v)

    def enum(self, key) -> str:
        spec = self.spec[key]
        node = self.vals.get(key)
        if node is None:
            v = spec.default
        elif isinstance(node, ast.Constant) and isinstance(node.value, bool):
            v = "TRUE" if node.value else "FALSE"
        else:
            v = self.comp.enum_const(node) or self.comp.const_value(node)
        if v not in (spec.enum or ()):
            raise _No
        return v

    def component(self, node):
        s, parsing = self.text(node)
        if "§" in s:
            raise _No
        if parsing == "plain":
            c = {"text": s}
        elif parsing == "legacy":
            c = nbt.legacy_component(s)
        else:
            raise _No
        c.setdefault("italic", nbt.Tag(nbt.BYTE, 0))  # без курсива, который игра ставит своим названиям
        return c


def _lines(node) -> list:
    out = []
    for x in node.elts if isinstance(node, ast.List) else [] if node is None else [node]:
        out += x.elts if isinstance(x, ast.List) else [x]
    return out


# ---------- действия ----------

def _amount(a, tag, comps):
    tag["count"] = a.num("amount", 1, 99)


def _name(a, tag, comps):
    if "text" not in a.vals:
        raise _No
    comps[C + "custom_name"] = a.component(a.vals["text"])


def _lore(a, tag, comps):
    xs = _lines(a.vals.get("lore"))
    if not 0 < len(xs) <= MAX_LORE:
        raise _No
    comps[C + "lore"] = nbt.TypedList(nbt.COMPOUND, [a.component(x) for x in xs])


def _enchant_id(s):
    s = s.lower()
    if s not in ENCHANTMENTS:
        raise _No
    return C + s


def _put_enchants(comps, new, kind, clear=False):
    for k, on in (("enchantments", ("NORMAL", "BOTH")), ("stored_enchantments", ("STORED", "BOTH"))):
        if kind in on:
            old = {} if clear else comps.get(C + k, {})
            if not isinstance(old, dict) or "levels" in old:
                raise _No
            comps[C + k] = {**old, **new}


def _enchant(a, tag, comps):
    new = {_enchant_id(a.raw("enchantment")): a.num("level", 1, 255)}
    _put_enchants(comps, new, a.enum("enchantment_type") if "enchantment_type" in a.spec else "STORED")


def _enchants(a, tag, comps):
    d = a.vals.get("enchantments")
    if not isinstance(d, ast.Dict):
        raise _No
    new = {_enchant_id(a.text(k)[0]): a.num("", 1, 255, v) for k, v in zip(d.keys, d.values)}
    _put_enchants(comps, new, a.enum("enchantment_type"), True)


def _component(a, tag, comps):
    try:
        comps[nbt.full_id(a.raw("component"))] = parse_snbt(a.raw("value"))
    except ValueError:
        raise _No from None


def _flag(key):
    def f(a, tag, comps):
        if a.enum(key) == "TRUE":
            comps[C + key] = {}
        elif C + key in comps:
            del comps[C + key]
        else:  # свойство самого предмета: выключает только сервер
            raise _No
    return f


def _glint(a, tag, comps):
    v = a.enum("glowing")
    if v == "NOT_SET":
        raise _No
    comps[C + "enchantment_glint_override"] = nbt.Tag(nbt.BYTE, int(v == "TRUE"))


def _rarity(a, tag, comps):
    v = a.enum("rarity")
    if v == "NONE":
        raise _No
    comps[C + "rarity"] = v.lower()


def _stack(a, tag, comps):
    comps[C + "max_stack_size"] = a.num("size", 1, 99)


def _tags(a, tag, comps):
    ks, vs = _lines(a.vals.get("tag_name")), _lines(a.vals.get("tag_value"))
    data = comps.get(C + "custom_data", {})
    if not ks or len(ks) != len(vs) or not isinstance(data, dict):
        raise _No
    new = dict(data.get(TAGS, {}))
    for k, v in zip(ks, vs):
        k = a.text(k)[0]
        if not re.fullmatch(r"[a-z0-9._/-]+", k):
            raise _No
        new[TAG_PREFIX + k] = a.text(v)[0]
    comps[C + "custom_data"] = {**data, TAGS: new}


_P = "set_variable_"
ITEM = {
    _P + "set_item_amount": _amount, _P + "set_item_name": _name, _P + "set_item_lore": _lore,
    _P + "add_item_enchantment": _enchant, _P + "add_item_stored_enchantment": _enchant,
    _P + "set_item_enchantments": _enchants, _P + "set_item_component": _component,
    _P + "set_item_unbreakable": _flag("unbreakable"), _P + "set_item_glider": _flag("glider"),
    _P + "set_item_glint_override": _glint, _P + "set_item_rarity": _rarity,
    _P + "set_item_max_stack_size": _stack, _P + "set_item_custom_tag": _tags,
}


def apply(comp, act, vals, at):
    """Новое значение (узел) после действия act с известными аргументами vals или None."""
    f = ITEM.get(act.id)
    it = vals.get("item")
    if f is None or not (isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "item"):
        return None
    try:
        tag = nbt.decode_item(comp.ctor(it, None)["item"])
        if not isinstance(tag, dict) or "id" not in tag or "DataVersion" not in tag:
            return None
        comps = dict(tag.get("components", {}))
        f(_Args(comp, act, vals), tag, comps)
        tag.pop("components", None)
        if comps:
            tag["components"] = comps
        b64 = nbt.encode_item(tag)
    except (_No, ValueError, TypeError):  # в том числе item(snbt=...) и чужие данные
        return None
    out = ast.Call(func=ast.Name(id="item", ctx=ast.Load()), args=[], keywords=[
        ast.keyword(arg="b64", value=ast.Constant(b64))])
    for x in walk(out):
        ast.copy_location(x, at)
        if hasattr(x, "end_lineno"):
            x.end_lineno = x.end_col_offset = None
    return out


def append(src, vals, at):
    """Список с добавленными значениями; вложенные списки сервер раскладывает сам - их не трогаем."""
    if any(isinstance(x, ast.List) for x in vals):
        return None
    return ast.copy_location(ast.List(elts=src.elts + vals, ctx=ast.Load()), at)
