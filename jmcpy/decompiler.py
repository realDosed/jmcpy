"""JSON кода JustMC -> исходник jmcpy (Python)."""
from __future__ import annotations

import ast
import bisect
import json
import math
import posixpath
import re
import unicodedata
from collections import Counter, defaultdict
from contextlib import contextmanager

from . import nbt
from .literals import CREATE_LIST, CREATE_MAP, MAP_FROM, builds_list, builds_map, dynamic, mentions, room, \
    spreads
from . import placeholders as P
from .tree import walk
from .meta import RESERVED, RESERVED_GLOBAL, SCOPES, Action, Arg, meta, method_name, py_ident

from .consts import DEVICES, EMPTY_DESC, JAVA_NUM, RESULT, SKIP_DIRS
from .consts import EMPTY_ITEM as EMPTY_ICON
IND = "    "
PARAM_ANN = {
    "text": "text", "number": "number", "location": "location", "vector": "vector", "item": "item",
    "block": "block", "sound": "sound", "particle": "particle", "potion": "potion", "array": "array",
    "map": "map", "any": "any", "variable": "var",
}
SOUND_DEFAULTS = {"volume": 1.0, "pitch": 1.0, "variation": "", "source": "MASTER"}
KNOWN_KEYS = {
    "number": {"type", "number"},
    "text": {"type", "text", "parsing"},
    "variable": {"type", "variable", "scope"},
    "enum": {"type", "enum", "variable", "scope"},
    "game_value": {"type", "game_value", "selection"},
    "location": {"type", "x", "y", "z", "yaw", "pitch"},
    "vector": {"type", "x", "y", "z"},
    "item": {"type", "item"},
    "block": {"type", "block"},
    "sound": {"type", "sound", "pitch", "volume", "variation", "source"},
    "potion": {"type", "potion", "amplifier", "duration"},
    "particle": {"type", "particle_type", "count", "first_spread", "second_spread", "x_motion", "y_motion",
                 "z_motion", "material", "color", "size", "to_color", "burst_impulse", "x_offset", "y_offset",
                 "z_offset"},
    "cell": {"type", "cell", "global", "storage", "storage_path"},
    "localized_text": {"type", "data"},
    "array": {"type", "values", "custom_name"},
    "map": {"type", "values", "custom_name"},
}
COMPARE_OPS = {
    "if_variable_equals": "==", "if_variable_not_equals": "!=", "if_variable_greater": ">",
    "if_variable_greater_or_equals": ">=", "if_variable_less": "<", "if_variable_less_or_equals": "<=",
}
LOOP_SUGAR = {"control_stop_repeat": "break", "control_skip_iteration": "continue"}


class Unrepresentable(Exception):
    pass


def fmt_num(x) -> str:
    if isinstance(x, bool):
        raise Unrepresentable("bool")
    if isinstance(x, int):
        return str(x)
    f = float(x)
    if math.isnan(f) or math.isinf(f):
        raise Unrepresentable("nan")
    if f.is_integer() and abs(f) < 1e15:
        return str(int(f))
    return repr(f)


def as_num(x):
    """Число из JSON (число или числовая строка) или None, если это строка с плейсхолдерами."""
    if isinstance(x, bool):
        return None
    if isinstance(x, (int, float)):
        return None if isinstance(x, float) and (math.isnan(x) or math.isinf(x)) else x
    if isinstance(x, str):
        if not JAVA_NUM.fullmatch(x.strip()):
            return None  # 1_000, inf и т.п. - Python прочтёт, Java нет
        try:
            f = float(x)
        except ValueError:
            return None
        if math.isnan(f) or math.isinf(f):
            return None
        return f
    return None


def py_lit(o) -> str:
    """JSON-объект как литерал Python."""
    if o is None:
        return "None"
    if isinstance(o, bool):
        return "True" if o else "False"
    if isinstance(o, (int, float)):
        return repr(o)
    if isinstance(o, str):
        return repr(o)
    if isinstance(o, list):
        return "[" + ", ".join(py_lit(x) for x in o) + "]"
    if isinstance(o, dict):
        return "{" + ", ".join(f"{py_lit(k)}: {py_lit(v)}" for k, v in o.items()) + "}"
    raise TypeError(type(o))


def ident_chars(s: str) -> str:
    """Буквы, цифры и _ для имени Python (²,① и подобное в именах нельзя), остальное - _."""
    return "".join(c if ("a" + c).isidentifier() else "_" for c in unicodedata.normalize("NFKC", s)).strip("_")


def strip_trailing_empty(vals: list) -> list:
    vals = list(vals)
    while vals and is_empty(vals[-1]):
        vals.pop()
    return vals


PARSINGS = ("plain", "legacy", "minimessage", "json")


def text_parsing(v) -> str:
    """Разбор текста. Без parsing (старые выгрузки) или с неизвестным сервер читает текст как legacy."""
    p = v.get("parsing")
    return p if p in PARSINGS else "legacy"


def is_empty(v) -> bool:
    return v == {} or v is None


class Decompiler:
    def __init__(self, data: dict, return_types=True, split="handler", flat=False):
        if split not in SPLIT_LEVELS:
            raise ValueError(f"уровень разделения: {', '.join(SPLIT_LEVELS)}")
        self.as_is = False  # печатается содержимое готового списка
        self.split = split  # handler: каждая строка кода - свой файл; group: по префиксу имени
        self.return_types = return_types  # -> number у функций, где тип результата ясен из мира
        self.map_names: set = set()  # переменные обработчика, которые сборка сочтёт словарями
        self.flat = flat  # без категорий: player.send_message, а не player.communication.send_message
        self.event_path = {} if flat else {eid: f"{cat}.{py}" for cat, g in meta().event_groups.items() for py, eid in g.items()}
        # по категориям, как в меню: player.communication.send_message, value.statistic.current_health
        self.value_path = {} if flat else {vid: f"{g}.{py}" for g, vs in meta().value_groups.items() for py, vid in vs.items()}
        self.inferred = False
        self.m = meta()
        self.data = data
        self.handlers = data.get("handlers", [])
        if isinstance(self.handlers, list):  # старые выгрузки: позиция 0.0, is_inverted строкой ...
            from .normalize import legacy_op
            hs = []
            for h in self.handlers:
                if isinstance(h, dict):
                    h = dict(h)
                    if isinstance(h.get("position"), float) and h["position"].is_integer():
                        h["position"] = int(h["position"])
                    if isinstance(h.get("operations"), list):
                        h["operations"] = [legacy_op(x) for x in h["operations"]]
                hs.append(h)
            # порядок по позиции везде (имена def, параметры), а не по порядку в JSON: иначе второй круг другой
            hs.sort(key=lambda h: (h.get("position") if isinstance(h, dict) and isinstance(h.get("position"), int)
                                   else 0))
            self.handlers = hs
        self.parsing = "plain"
        self.decl: dict[str, str] = {}  # имя -> область видимости, объявленная в начале файла
        self.func_names: dict[str, str] = {}  # имя функции JustMC -> имя def
        self.proc_names: dict[str, str] = {}
        self.def_names: set[str] = set()
        self.own_defs: set[str] = set()
        self.var_names: set[str] = set()  # все имена переменных мира
        self.loop_depth = 0
        self.cur_fn = None                 # имя JustMC текущей функции
        self.returning: set[str] = set()   # функции с `return значение`
        self.fn_params: dict[str, tuple] = {}  # функция -> (параметры, обязательные)
        self.proc_params: dict[str, tuple] = {}  # процесс -> (параметры, обязательные)
        self.plists: dict[tuple, list] = {}       # (вид, имя) -> параметры, как в JSON
        self.plain_params: dict[tuple, bool] = {}  # (вид, имя) -> параметры записаны в def, а не как raw(...)
        self._refs: set[str] = set()       # def, на которые ссылается текущий файл
        self._used_decl: set[str] = set()  # объявленные имена, которые встретились в текущем файле
        self.pr = P.PyRender(self._ph_var, self._ph_value, lambda n: py_ident(n) and n not in RESERVED)

    # ---------- подготовка ----------

    def _walk_values(self, v, fn):
        if not isinstance(v, dict):
            return
        fn(v)
        t = v.get("type")
        if t == "array" and isinstance(v.get("values"), list):
            for x in v["values"]:
                self._walk_values(x, fn)
        elif t == "map" and isinstance(v.get("values"), dict):
            for k, x in v["values"].items():
                try:
                    self._walk_values(json.loads(k), fn)
                except ValueError:
                    pass
                self._walk_values(x, fn)
        elif t == "enum" and "variable" in v:
            fn({"type": "variable", "variable": v["variable"], "scope": v.get("scope")})

    def _walk_ops(self, ops, fn, skip_names=False):
        """skip_names: не заходить в имена функций/процессов (их тип разбора не влияет на смысл)."""
        for op in ops or []:
            for x in op.get("values", []) or []:
                if skip_names and x.get("name") in ("function_name", "process_name") \
                        and op.get("action") in ("call_function", "start_process"):
                    continue
                self._walk_values(x.get("value"), fn)
            self._walk_ops(op.get("operations"), fn, skip_names)

    @staticmethod
    def _ret_set(op, fname):
        """op - запись результата функции fname: set_variable_value(local __jmcpy_r_<fname>, значение)."""
        if not (isinstance(op, dict) and op.get("action") == "set_variable_value" and set(op) == {"action", "values"}):
            return None
        vals = {x.get("name"): x.get("value") for x in op.get("values") or []
                if isinstance(x, dict) and not is_empty(x.get("value"))}
        if set(vals) != {"variable", "value"}:
            return None
        if vals["variable"] != {"type": "variable", "variable": RESULT + fname, "scope": "local"}:
            return None
        return vals["value"]

    @staticmethod
    def _is_plain(op, aid):
        return isinstance(op, dict) and op.get("action") == aid and set(op) <= {"action", "values"} \
            and not op.get("values")

    RET_TYPES = {"number", "text", "location", "vector", "item", "block", "sound", "particle", "potion",
                 "array", "map"}

    def return_type(self, h) -> str | None:
        """Тип результата функции: все записи в её переменную-результат - значения одного известного типа."""
        if h.get("name") not in self.returning:
            return None
        res = {"type": "variable", "variable": RESULT + str(h.get("name")), "scope": "local"}
        types = set()

        def walk(ops):
            for op in ops or []:
                if not isinstance(op, dict):
                    return False
                vals = {x.get("name"): x.get("value") for x in op.get("values") or [] if isinstance(x, dict)}
                if res in vals.values():
                    if op.get("action") != "set_variable_value" or vals.get("variable") != res:
                        return False  # результат пишет другое действие или читается - тип неясен
                    v = vals.get("value")
                    t = v.get("type") if isinstance(v, dict) else None
                    if t not in self.RET_TYPES:
                        return False
                    types.add(t)
                if not walk(op.get("operations")):
                    return False
            return True

        if not walk(h.get("operations")) or len(types) != 1:
            return None
        return types.pop()

    def _find_returning(self):
        def walk(ops, fname):
            ops = ops or []
            for i, op in enumerate(ops):
                if not isinstance(op, dict):
                    continue
                if i + 1 < len(ops) and self._ret_set(op, fname) is not None \
                        and self._is_plain(ops[i + 1], "control_return_function"):
                    return True
                if walk(op.get("operations"), fname):
                    return True
            return False

        for h in self.handlers:
            if isinstance(h, dict) and h.get("type") == "function" and isinstance(h.get("name"), str):
                if walk(h.get("operations"), h["name"]):
                    self.returning.add(h["name"])

    def _find_params(self):
        """Параметры функций и процессов: (все имена, обязательные) - для коротких вызовов."""
        for h in self.handlers:
            if not (isinstance(h, dict) and h.get("type") in ("function", "process")
                    and isinstance(h.get("name"), str)):
                continue
            table = self.fn_params if h["type"] == "function" else self.proc_params
            ps = None
            for v in h.get("values") or []:
                if isinstance(v, dict) and v.get("name") == "parameters":
                    ps = v.get("value", {}).get("values") if isinstance(v.get("value"), dict) else None
            names, req = [], set()
            for p in ps or []:
                if not (isinstance(p, dict) and isinstance(p.get("name"), str)):
                    names = None
                    break
                names.append(p["name"])
                if p.get("is_required") != "false" or p.get("type_key") == "enum":
                    req.add(p["name"])
            if names is not None and h["name"] not in table:
                table[h["name"]] = (names, req)
                self.plists[h["type"], h["name"]] = ps or []

    def prepare(self):
        self._find_returning()
        self._find_params()
        parsings = Counter()
        scopes = defaultdict(set)

        def visit(v):
            t = v.get("type")
            if t == "text":
                parsings[text_parsing(v)] += 1
            elif t == "variable":
                scopes[v.get("variable")].add(v.get("scope"))

        for h in self.handlers:
            self._walk_ops(h.get("operations"), visit, skip_names=True)
            for x in h.get("values", []) or []:
                if x.get("name") == "parameters":
                    for p in (x.get("value") or {}).get("values", []) or []:
                        if isinstance(p, dict) and isinstance(p.get("name"), str):
                            scopes[p["name"]].add("line")
                elif x.get("name") == "description":
                    self._walk_values(x.get("value"), visit)
        self.var_names = {n for n in scopes if isinstance(n, str)}
        if parsings:
            top, n = parsings.most_common(1)[0]
            if top in ("legacy", "minimessage", "json") and n > parsings.get("plain", 0):
                self.parsing = top
        for name, sc in scopes.items():
            if isinstance(name, str) and py_ident(name) and name not in RESERVED_GLOBAL and len(sc) == 1:
                s = next(iter(sc))
                if s in SCOPES and s != "line":
                    self.decl[name] = s
        # имена def
        used = set(RESERVED_GLOBAL) | set(self.decl)
        for kind, table in (("function", self.func_names), ("process", self.proc_names)):
            for h in self.handlers:
                if h.get("type") != kind or not isinstance(h.get("name"), str):
                    continue
                name = h["name"]
                if name in table:
                    continue
                base = name if py_ident(name) else self._sanitize(name)
                d = base
                i = 2
                while d in used:
                    d = f"{base}_{i}"
                    i += 1
                used.add(d)
                table[name] = d
        self.def_names = used
        self.own_defs = {*self.func_names.values(), *self.proc_names.values()}

    @staticmethod
    def _sanitize(name: str) -> str:
        s = ident_chars(name) or "f"
        if not s[0].isidentifier():
            s = "f_" + s
        if not py_ident(s):
            s = s + "_"
        return s

    # ---------- значения ----------

    def var(self, name, scope) -> str:
        if not isinstance(name, str) or scope not in SCOPES:
            raise Unrepresentable("variable")
        if scope == "line":
            if py_ident(name) and name not in RESERVED and name not in self.decl and name not in P.MATH_CONSTS:
                return name
        elif self.decl.get(name) == scope:
            self._used_decl.add(name)
            return name
        if py_ident(name):
            return f"{scope}.{name}"  # local.item: имя занято или без объявления
        return f"{scope}[{self.pr.str_lit(name)}]"

    def _ph_var(self, scope, name_code, name_text) -> str:
        if name_code is None:
            return self.var(name_text, scope)
        return f"{scope}[{name_code}]"

    def _ph_value(self, gid, sel) -> str:
        sa = "" if sel is None else f"select={self.sel_text(sel)}"
        if gid in self.m.values:
            return f"value.{self.value_path.get(gid, method_name(gid))}({sa})"
        return f"value({gid!r}{', ' + sa if sa else ''})"

    def text(self, v, enum_slot=False) -> str:
        s, p = v.get("text", ""), text_parsing(v)
        if not isinstance(s, str):
            raise Unrepresentable("text")
        lit = self.pr.str_lit(s)
        if not enum_slot and p == self.parsing:
            return lit
        return f"text({lit}, {p!r})" if p != "plain" else f"text({lit})"

    def num_text(self, s: str) -> str:
        """Число-строка: формула -> выражение, %length -> len(...), иначе num('...')."""
        segs = P.parse_text(s)
        if len(segs) == 1:
            x = segs[0]
            code = None
            t = x.tree() if isinstance(x, P.Math) else None
            if t is not None and t[0] not in ("id", "ph", "num") and not (t[0] == "un" and t[2][0] == "num"):
                code = self.pr.expr(x.tree(), 0)
                if code is not None and P.py_prec(x.tree()) <= 30:
                    code = f"({code})"
            elif isinstance(x, P.Ph) and x.kind == "length":
                code = self.pr.ph(x)
            if code is not None:
                return code
        return f"num({self.pr.str_lit(s)})"

    def value(self, v, arg: Arg | None = None, elem=False) -> str:
        """Значение. arg - описание слота (тип, перечисление); elem - элемент множественного слота."""
        try:
            return self._value(v, arg, elem)
        except Unrepresentable:
            return f"raw({py_lit(v)})"

    @contextmanager
    def inside(self):
        """Внутри готового списка или словаря вложенные печатаются без list(...) и map(...)."""
        was, self.as_is = self.as_is, True
        try:
            yield
        finally:
            self.as_is = was

    def map_body(self, pairs) -> str:
        items, seen = [], set()
        for k, x in pairs:
            kt = self.value(k)
            if kt in seen:  # 2.5 и "2.5" дают один литерал: в словаре Python один ключ потеряется
                raise Unrepresentable("map key clash")
            seen.add(kt)
            items.append(f"{kt}: {'_' if is_empty(x) else self.value(x)}")
        return "{" + ", ".join(items) + "}"

    def created(self, aid, values) -> str | None:
        """Действие создания списка или словаря как [..] или {..}; None - так не записать."""
        def cells(k):
            v = values.get(k)
            if is_empty(v):
                return []
            if isinstance(v, dict) and v.get("type") == "array" and set(v) == {"type", "values"} \
                    and isinstance(v["values"], list):
                return strip_trailing_empty(v["values"])
            return None

        ks, vs = cells("keys"), cells("values")
        if not self._is_var(values.get("variable")) or ks is None or vs is None \
                or not set(values) <= {"variable", "values", "keys"} \
                or mentions(ks + vs, str(values["variable"]["variable"])):
            return None
        if aid == CREATE_LIST:
            if ks or len(vs) > room(CREATE_LIST, "values") or not builds_list(vs):
                return None
            return "[" + ", ".join(self.elems(vs, None)) + "]"
        if aid == CREATE_MAP:
            return None if ks or vs else "{}"
        if not ks or len(vs) > len(ks) or len(ks) > room(MAP_FROM, "keys") or any(map(is_empty, ks)) \
                or not builds_map(ks, vs):
            return None
        try:
            return self.map_body(list(zip(ks, vs + [{}] * (len(ks) - len(vs)))))
        except Unrepresentable:
            return None

    def set_text(self, v, arg) -> str:
        """Правая часть x = значение: готовый список - list(..), если [..] означало бы действие создания."""
        if isinstance(v, dict) and set(v) == {"type", "values"}:
            c = v["values"]
            if v["type"] == "array" and isinstance(c, list) and builds_list(strip_trailing_empty(c)) \
                    or v["type"] == "map" and isinstance(c, dict) and builds_map(list(c), list(c.values())):
                s = self.value(v, arg)
                return s if s.startswith(("list(", "map(", "raw(")) else \
                    f"{'map' if v['type'] == 'map' else 'list'}({s})"
        return self.value(v, arg)

    def elems(self, vals, arg) -> list[str]:
        """Элементы списка: пропущенный - `_`. В списке предметов `_` - пустой предмет (air), а пропуск - None."""
        items = arg is not None and arg.type == "item"
        out = []
        for x in vals:
            if items and len(vals) > 1 and x == {"type": "item", "item": nbt.EMPTY_ITEM}:
                out.append("_")
            elif not items and is_empty(x):
                out.append("_")
            else:
                out.append(self.value(x, arg, True))
        return out

    def _value(self, v, arg, elem):
        if is_empty(v):
            return "None"
        if not isinstance(v, dict) or "type" not in v:
            raise Unrepresentable("no type")
        t = v["type"]
        if t in KNOWN_KEYS and not set(v) <= KNOWN_KEYS[t]:
            raise Unrepresentable("keys")
        enum_slot = arg is not None and arg.type == "enum"
        if t == "number":
            n = as_num(v.get("number"))
            if n is None:
                x = v.get("number")
                if isinstance(x, float) and (math.isnan(x) or math.isinf(x)):  # как Java пишет их строкой
                    return f"num({'NaN' if math.isnan(x) else ('Infinity' if x > 0 else '-Infinity')!r})"
                if not isinstance(x, str):
                    raise Unrepresentable("number")
                return self.num_text(v["number"])
            return fmt_num(n)
        if t == "text":
            return self.text(v, enum_slot)
        if t == "variable":
            return self.var(v.get("variable"), v.get("scope"))
        if t == "enum":
            e = v.get("enum")
            if not isinstance(e, str):
                raise Unrepresentable("enum")
            if "variable" in v or "scope" in v:
                return f"enum({e!r}, {self.var(v.get('variable'), v.get('scope'))})"
            if enum_slot:
                return repr(e)  # редактор сам предлагает варианты аргумента (Literal в api.py)
            return f"enum({e!r})"
        if t == "game_value":
            gv = v.get("game_value")
            sel = v.get("selection")
            if not isinstance(gv, str):
                raise Unrepresentable("game value")
            if gv not in self.m.values:
                # нет в данных: сырой вид value("id", select=...) с выборкой как есть
                if sel is None or sel == "null":
                    if "selection" not in v:
                        raise Unrepresentable("game value selection")
                    return f"value({gv!r}, select=None)"
                try:
                    so = json.loads(sel)
                except (TypeError, ValueError):
                    raise Unrepresentable("game value selection")
                if not (isinstance(so, dict) and set(so) == {"type"} and isinstance(so["type"], str)) \
                        or json.dumps(so, separators=(",", ":")) != sel:
                    raise Unrepresentable("game value selection")
                return f"value({gv!r}, select={self.sel_text(so['type'])})"
            if self.m.values[gv].get("selector") is None:
                sa = ""  # у значения нет выборки: сервер её не читает
            elif sel == '{"type":"default"}':
                sa = ""
            elif sel == "null" or sel is None:
                if "selection" not in v:
                    raise Unrepresentable("game value selection")
                sa = "select=None"
            else:
                try:
                    so = json.loads(sel)
                except (TypeError, ValueError):
                    raise Unrepresentable("game value selection")
                if not (isinstance(so, dict) and set(so) == {"type"} and isinstance(so["type"], str)):
                    raise Unrepresentable("game value selection")
                if json.dumps(so, separators=(",", ":")) != sel:
                    raise Unrepresentable("game value selection format")
                sa = f"select={self.sel_text(so['type'])}"
            return f"value.{self.value_path.get(gv, method_name(gv))}({sa})"
        if t == "location":
            xs = [v.get(k) for k in ("x", "y", "z")]
            if any(as_num(x) is None for x in xs):
                raise Unrepresentable("location")
            parts = [fmt_num(as_num(x)) for x in xs]
            yaw, pitch = as_num(v.get("yaw", 0)), as_num(v.get("pitch", 0))
            if yaw is None or pitch is None:
                raise Unrepresentable("location")
            if yaw or pitch:
                parts.append(fmt_num(yaw))
            if pitch:
                parts.append(fmt_num(pitch))
            return f"location({', '.join(parts)})"
        if t == "vector":
            xs = [as_num(v.get(k)) for k in ("x", "y", "z")]
            if any(x is None for x in xs):
                raise Unrepresentable("vector")
            return f"vector({', '.join(fmt_num(x) for x in xs)})"
        if t == "item":
            if not isinstance(v.get("item"), str):
                raise Unrepresentable("item")
            r = nbt.render_item(v["item"])
            if r is not None:
                return r
            kind = "snbt" if isinstance(v["item"], str) and v["item"].lstrip().startswith("{") else "b64"
            return f"item({kind}={v['item']!r})"
        if t == "block":
            if not isinstance(v.get("block"), str):
                raise Unrepresentable("block")
            return f"block({v['block']!r})"
        if t == "sound":
            if not isinstance(v.get("sound"), str):
                raise Unrepresentable("sound")
            parts = [repr(v["sound"])]
            for k, d in SOUND_DEFAULTS.items():
                if k in v and v[k] != d:
                    x = v[k]
                    if k in ("volume", "pitch"):
                        if as_num(x) is None or isinstance(x, str):
                            raise Unrepresentable("sound")
                        if float(x) == d:
                            continue
                        parts.append(f"{k}={fmt_num(x)}")
                    else:
                        if not isinstance(x, str):
                            raise Unrepresentable("sound")
                        parts.append(f"{k}={x!r}")
            return f"sound({', '.join(parts)})"
        if t == "potion":
            if not isinstance(v.get("potion"), str):
                raise Unrepresentable("potion")
            parts = [repr(v["potion"])]
            for k, usual in (("amplifier", 0), ("duration", -1)):
                x = v.get(k, 0)
                if isinstance(x, str) or as_num(x) is None:
                    raise Unrepresentable("potion")
                if float(x) != usual:
                    parts.append(f"{k}={fmt_num(x)}")
            return f"potion({', '.join(parts)})"
        if t == "particle":
            if not isinstance(v.get("particle_type"), str):
                raise Unrepresentable("particle")
            parts = [repr(v["particle_type"])]
            for k in ("count", "first_spread", "second_spread", "x_motion", "y_motion", "z_motion", "material",
                      "color", "size", "to_color", "burst_impulse", "x_offset", "y_offset", "z_offset"):
                if k in v:
                    x = v[k]
                    if k == "material":
                        if not isinstance(x, str):
                            raise Unrepresentable("particle")
                        parts.append(f"{k}={x!r}")
                    else:
                        if isinstance(x, str) or as_num(x) is None:
                            raise Unrepresentable("particle")
                        parts.append(f"{k}={fmt_num(x)}")
            return f"particle({', '.join(parts)})"
        if t == "array":
            vals = v.get("values")
            if not isinstance(vals, list):
                raise Unrepresentable("array")
            vals = strip_trailing_empty(vals)
            eltarg = arg if (arg is not None and arg.plural and not elem) else None
            if eltarg is None or "custom_name" in v:
                with self.inside():
                    body = "[" + ", ".join(self.elems(vals, eltarg)) + "]"
            else:
                body = "[" + ", ".join(self.elems(vals, eltarg)) + "]"
            if "custom_name" in v:
                if not isinstance(v["custom_name"], str):
                    raise Unrepresentable("array name")
                return f"list({body}, name={v['custom_name']!r})"
            return f"list({body})" if eltarg is None and not self.as_is and dynamic(v) else body
        if t == "map":
            vals = v.get("values")
            if not isinstance(vals, dict):
                raise Unrepresentable("map")
            try:
                pairs = [(json.loads(k), x) for k, x in vals.items()]
            except ValueError:
                raise Unrepresentable("map key")
            with self.inside():
                body = self.map_body(pairs)
            if "custom_name" in v:
                if not isinstance(v["custom_name"], str):
                    raise Unrepresentable("map name")
                return f"map({body}, name={v['custom_name']!r})"
            return f"map({body})" if not self.as_is and dynamic(v) else body
        if t == "cell":
            if not isinstance(v.get("cell"), str):
                raise Unrepresentable("cell")
            parts = [repr(v["cell"])]
            if "global" in v:
                if v["global"] != "true":
                    raise Unrepresentable("cell")
                parts.append("global_=True")
            for k in ("storage", "storage_path"):
                if k in v:
                    if not isinstance(v[k], str):
                        raise Unrepresentable("cell")
                    parts.append(f"{k}={v[k]!r}")
            return f"cell({', '.join(parts)})"
        if t == "localized_text":
            d = v.get("data")
            if not isinstance(d, str):
                raise Unrepresentable("localized_text")
            try:
                o = json.loads(d)
            except ValueError:
                o = None
            if isinstance(o, dict) and json.dumps(o, ensure_ascii=False, separators=(",", ":")) == d:
                return f"localized_text({py_lit(o)})"
            return f"localized_text({d!r})"
        raise Unrepresentable(t)

    # ---------- аргументы ----------

    @staticmethod
    def op_values(op) -> dict:
        vals = op.get("values", [])
        if not isinstance(vals, list):
            raise Unrepresentable("values")
        out = {}
        for x in vals:
            if not isinstance(x, dict) or set(x) != {"name", "value"} or not isinstance(x["name"], str):
                raise Unrepresentable("value entry")
            if x["name"] in out:
                raise Unrepresentable("duplicate arg")
            out[x["name"]] = x["value"]
        # пустой слот - то же, что его нет (сервер его не различает); имя и args вызова - как есть
        return {k: v for k, v in out.items()
                if not is_empty(v) or k in ("function_name", "process_name", "args")}

    def sel_text(self, t) -> str:
        """Цель: target.x, если такая есть, иначе строкой."""
        return f"target.{t}" if isinstance(t, str) and t in self.m.targets else repr(t)

    @staticmethod
    def selection(op):
        s = op.get("selection")
        if s is None:
            return None
        if not (isinstance(s, dict) and set(s) == {"type"} and isinstance(s["type"], str)):
            raise Unrepresentable("selection")
        return s["type"]

    def kwarg(self, name, text) -> str:
        if py_ident(name) and name not in ("select", "_inverted", "_conditional", "_conditional_inverted"):
            return f"{name}={text}"
        return f"**{{{name!r}: {text}}}"

    def args(self, act: Action | None, values: dict, select=None, skip=(), positional=True) -> list[str]:
        """Аргументы вызова: первый аргумент действия позиционно, остальные по имени."""
        parts = []
        known = [a for a in act.args if a.id not in act.returns] if act else []
        first = True
        names = set()
        for a in known:
            names.add(a.id)
            if a.id in skip:
                continue
            v = values.get(a.id)
            if a.id not in values or is_empty(v):
                first = False
                continue
            if first and positional and a.plural:
                # множественный первый аргумент: элементы массива позиционно, Player.send_message("a", "b")
                if isinstance(v, dict) and v.get("type") == "array" and set(v) == {"type", "values"} \
                        and isinstance(v["values"], list) and strip_trailing_empty(v["values"]):
                    xs = self.elems(strip_trailing_empty(v["values"]), a)
                    if len(xs) == 1 and xs[0].startswith("[") and spreads(a):
                        xs = [f"[{xs[0]}]"]  # единственный список читался бы как значения аргумента
                    parts.extend(xs)
                    first = False
                    continue
                first = False
            txt = self.value(v, a)
            if first and positional:
                parts.append(txt)
            elif not py_ident(a.id) and a.id.isidentifier():  # ключевое слово Python: from -> from_
                parts.append(f"{a.id}_={txt}")
            else:
                parts.append(self.kwarg(a.id, txt))
            first = False
        for k, v in values.items():
            if k in names or k in skip or is_empty(v):
                continue
            if act and k in act.returns:
                continue
            # аргумента нет в данных justmc-assets: сырая форма, компилятор не предупреждает
            parts.append(f"**{{{k!r}: {self.value(v)}}}")
        if select is not None:
            parts.append(f"select={self.sel_text(select)}")
        return parts

    def call_text(self, act: Action, values, select=None, skip=()):
        return f"{self.act_path(act)}({', '.join(self.args(act, values, select, skip))})"

    def act_path(self, act: Action) -> str:
        """player.communication.send_message - действие с группой, как в меню."""
        return f"{act.cls}.{act.group}.{act.method}" if getattr(act, "group", None) and not self.flat else f"{act.cls}.{act.method}"

    # ---------- условия ----------

    def cond(self, cid, values, select, inverted) -> str:
        act = self.m.actions.get(cid)
        if act is None or not act.is_condition or act.id in ("else",):
            raise Unrepresentable("condition")
        e = None
        if cid in COMPARE_OPS and select is None and set(values) <= {"value", "compare"}:
            a, b = values.get("value"), values.get("compare")
            if not is_empty(a) and not is_empty(b):
                if cid in ("if_variable_equals", "if_variable_not_equals"):
                    if isinstance(b, dict) and b.get("type") == "array" and "custom_name" not in b \
                            and isinstance(b.get("values"), list):
                        bv = strip_trailing_empty(b["values"])
                        if len(bv) == 1 and not is_empty(bv[0]) and \
                                not (isinstance(bv[0], dict) and bv[0].get("type") == "array"):
                            e = f"{self.value(a, act.arg('value'))} {COMPARE_OPS[cid]} " \
                                f"{self.value(bv[0], act.arg('compare'), True)}"
                elif not (isinstance(b, dict) and b.get("type") == "array"):
                    e = f"{self.value(a, act.arg('value'))} {COMPARE_OPS[cid]} {self.value(b, act.arg('compare'))}"
        if e is None:
            e = self.call_text(act, values, select)
        return f"not {e}" if inverted else e

    # ---------- операции ----------

    def generic(self, op) -> str:
        """action("id", ...) - запасная форма, переносит операцию как есть."""
        aid = op.get("action")
        if not isinstance(aid, str):
            raise ValueError(f"операция без action: {op}")
        act = self.m.actions.get(aid)
        cond = op.get("conditional")
        cact = None
        parts = [repr(aid)]
        sel = op.get("selection")
        if sel is not None:
            if isinstance(sel, dict) and set(sel) == {"type"} and isinstance(sel["type"], str):
                parts.append(f"select={self.sel_text(sel['type'])}")
            else:
                parts.append(f"_selection={py_lit(sel)}")
        if "is_inverted" in op:
            parts.append(f"_inverted={py_lit(op['is_inverted'])}")
        if cond is not None:
            if isinstance(cond, dict) and set(cond) == {"action", "is_inverted"} \
                    and isinstance(cond["action"], str) and isinstance(cond["is_inverted"], bool):
                parts.append(f"_conditional={cond['action']!r}")
                if cond["is_inverted"]:
                    parts.append("_conditional_inverted=True")
                cact = self.m.actions.get(cond["action"])
            else:
                parts.append(f"_conditional={py_lit(cond)}")
        vals = op.get("values", [])
        try:
            values = self.op_values(op)
        except Unrepresentable:
            parts.append(f"_values={py_lit(vals)}")
            values = {}
        for k, v in values.items():
            a = (act.arg(k) if act else None) or (cact.arg(k) if cact else None)
            parts.append(self.kwarg(k, self.value(v, a)) if v != {} else self.kwarg(k, "None"))
        return f"action({', '.join(parts)})"

    def target(self, v, top=True) -> str:
        """Переменная-результат: имя, `_` (пусто) или [a, b] (массив переменных)."""
        if is_empty(v):
            return "_"
        if isinstance(v, dict) and v.get("type") == "variable" and set(v) == {"type", "variable", "scope"}:
            return self.var(v["variable"], v["scope"])
        if top and isinstance(v, dict) and v.get("type") == "array" and set(v) == {"type", "values"} \
                and isinstance(v["values"], list):
            vals = strip_trailing_empty(v["values"])
            return "[" + ", ".join(self.target(x, False) for x in vals) + "]"
        raise Unrepresentable("target")

    def body(self, ops, depth) -> list[str]:
        out = []
        ops = ops or []
        i = 0
        while i < len(ops):
            lines, used = self.stmt(ops, i, depth)
            out.extend(lines)
            i += used
        if not out:
            out.append(IND * depth + "pass")
        return out

    def block(self, header, op, depth, loop=False) -> list[str]:
        if loop:
            self.loop_depth += 1
        try:
            return [IND * depth + header + ":"] + self.body(op.get("operations"), depth + 1)
        finally:
            if loop:
                self.loop_depth -= 1

    def stmt(self, ops, i, depth) -> tuple[list[str], int]:
        op = ops[i]
        if not isinstance(op, dict):
            raise ValueError(f"операция не объект: {op!r}")
        try:
            return self._stmt(ops, i, depth)
        except Unrepresentable:
            return self.generic_stmt(op, depth), 1

    def generic_stmt(self, op, depth):
        g = self.generic(op)
        act = self.m.actions.get(op.get("action"))
        if "operations" in op and (op.get("operations") or (act and act.is_container) or act is None):
            loop = bool(act and act.is_repeat)
            return self.block(f"with {g}", op, depth, loop)
        return [IND * depth + g]

    def _check_keys(self, op, allowed):
        if not set(op) <= allowed:
            raise Unrepresentable("op keys")

    def _stmt(self, ops, i, depth):
        op = ops[i]
        aid = op.get("action")
        act = self.m.actions.get(aid)
        if act is None:
            raise Unrepresentable("unknown action")
        pad = IND * depth
        base = {"action", "values", "selection"}
        if op.get("is_inverted") is False:
            op = {k: v for k, v in op.items() if k != "is_inverted"}

        if aid == "else":
            raise Unrepresentable("orphan else")

        values = self.op_values(op)
        select = self.selection(op)

        # return значение: запись результата + выход из функции
        if self.cur_fn in self.returning and i + 1 < len(ops) \
                and self._is_plain(ops[i + 1], "control_return_function"):
            rv = self._ret_set(op, self.cur_fn)
            if rv is not None:
                return [f"{pad}return {self.set_text(rv, self.m.actions['set_variable_value'].arg('value'))}"], 2
        # x = f(...): вызов функции со значением + чтение её результата
        if aid == "call_function" and select is None and i + 1 < len(ops):
            fn = values.get("function_name")
            if self.is_name_text(fn) and fn["text"] in self.returning and fn["text"] in self.func_names:
                nxt = ops[i + 1]
                if isinstance(nxt, dict) and nxt.get("action") == "set_variable_value" \
                        and set(nxt) == {"action", "values"}:
                    nv = self.op_values(nxt)
                    res = {"type": "variable", "variable": RESULT + fn["text"], "scope": "local"}
                    if set(nv) == {"variable", "value"} and nv["value"] == res:
                        t = self.target(nv["variable"])
                        call = self.call_function(values, select)
                        if t != "_" and not call.startswith("call("):  # x = call(...) не значение
                            return [f"{pad}{t} = {call}"], 2
        if select is None:
            sugar = self.sugar(aid, act, values, op)
            if sugar is not None:
                if isinstance(sugar, tuple):  # заголовок цикла
                    return self.block(sugar[0], op, depth, loop=True), 1
                return [pad + sugar], 1

        if act.is_condition and act.is_container:
            self._check_keys(op, base | {"operations", "is_inverted"})
            inv = op.get("is_inverted", False)
            if not isinstance(inv, bool):
                raise Unrepresentable("inverted")
            out = self.block(f"if {self.cond(aid, values, select, inv)}", op, depth)
            used = 1
            while i + used < len(ops):
                nxt = ops[i + used]
                if not isinstance(nxt, dict) or nxt.get("action") != "else":
                    break
                try:
                    lines, plain = self.else_part(nxt, depth)
                except Unrepresentable:
                    break
                out.extend(lines)
                used += 1
                if plain:
                    break
            return out, used

        if act.with_conditional:
            cond = op.get("conditional")
            if not (isinstance(cond, dict) and set(cond) == {"action", "is_inverted"}
                    and isinstance(cond["is_inverted"], bool)):
                raise Unrepresentable("conditional")
            if act.is_container:
                self._check_keys(op, base | {"operations", "conditional"})
                if aid != "repeat_while":
                    raise Unrepresentable("container with conditional")
                c = self.cond(cond["action"], values, select, cond["is_inverted"])
                return self.block(f"while {c}", op, depth, loop=True), 1
            self._check_keys(op, base | {"conditional"})
            c = self.cond(cond["action"], values, None, cond["is_inverted"])
            sel = f", select={self.sel_text(select)}" if select is not None else ""
            return [f"{pad}{self.act_path(act)}({c}{sel})"], 1

        if act.is_container:
            self._check_keys(op, base | {"operations"})
            if aid == "repeat_forever" and not values and select is None:
                return self.block("while True", op, depth, loop=True), 1
            rets = [self.target(values.get(r)) for r in act.returns]
            call = self.call_text(act, values, select, skip=act.returns)
            if act.is_repeat:
                tg = ", ".join(rets) if rets else "_"
                return self.block(f"for {tg} in {call}", op, depth, loop=True), 1
            if rets:
                if len(rets) == 1 and rets[0] == "_":
                    return self.block(f"with {call}", op, depth), 1
                return self.block(f"with {call} as {', '.join(rets) if len(rets) == 1 else '(' + ', '.join(rets) + ')'}",
                                  op, depth), 1
            return self.block(f"with {call}", op, depth), 1

        # простые действия
        self._check_keys(op, base)
        if aid == "call_function":
            return [pad + self.call_function(values, select)], 1
        if aid == "start_process":
            return [pad + self.start_process(values, select)], 1
        if act.is_condition:
            raise Unrepresentable("condition outside if")
        if not values and select is None:
            if aid == "control_return_function":
                return [pad + "return"], 1
            if aid in LOOP_SUGAR and self.loop_depth:
                return [pad + LOOP_SUGAR[aid]], 1
        if select is None:
            if aid == "set_variable_value" and set(values) == {"variable", "value"} and not is_empty(values["value"]):
                t = self.target(values["variable"])
                if t != "_":
                    return [f"{pad}{t} = {self.set_text(values['value'], act.arg('value'))}"], 1
            if aid in (CREATE_LIST, CREATE_MAP, MAP_FROM):
                s = self.created(aid, values)
                if s is not None:
                    return [f"{pad}{self.target(values['variable'])} = {s}"], 1
            if aid in ("set_variable_increment", "set_variable_decrement") and set(values) == {"variable", "number"} \
                    and self._numeric(values["number"]) and self._is_var(values["variable"]):
                t = self.target(values["variable"])
                if t != "_":
                    sign = "+=" if aid == "set_variable_increment" else "-="
                    return [f"{pad}{t} {sign} {self.value(values['number'], act.arg('number'))}"], 1
        if select is None and aid == "set_variable_multiple" and set(values) == {"variables", "values"}:
            vs, xs = values["variables"], values["values"]
            if all(isinstance(x, dict) and x.get("type") == "array" and set(x) == {"type", "values"}
                   and isinstance(x["values"], list) for x in (vs, xs)):
                vl, xl = strip_trailing_empty(vs["values"]), strip_trailing_empty(xs["values"])
                if len(vl) == len(xl) >= 2 and not any(is_empty(x) for x in vl + xl):
                    ts = [self.target(x, False) for x in vl]
                    rhs = [self.value(x, act.arg("values"), True) for x in xl]
                    return [f"{pad}{', '.join(ts)} = {', '.join(rhs)}"], 1
        if not act.returns and select is None and act.cls == "variable" and act.args \
                and act.args[0].type == "variable" and not act.args[0].plural \
                and act.method not in ("items", "keys", "values"):
            t = self.meth_base(values.get(act.args[0].id))
            if t is not None:  # variable.append_value(l, 5) -> l.append_value(5)
                rest = self.meth_args(act, values, (act.args[0].id,))
                return [f"{pad}{t}.{act.method}({', '.join(rest)})"], 1
        made = self.computed_ctor(act, values) if select is None else None
        if made is not None:
            return [f"{pad}{self.target(values['variable'])} = {made}"], 1
        if act.returns and select is None and act.cls == "variable" and len(act.returns) == 1 \
                and act.method not in ("items", "keys", "values"):
            ins = [a for a in act.args if a.id not in act.returns]
            rv = values.get(act.returns[0])
            base = self.meth_base(values.get(ins[0].id)) if ins and not ins[0].plural else None
            if base is not None and isinstance(rv, dict) and rv.get("type") == "variable" \
                    and set(rv) == {"type", "variable", "scope"}:
                rest = self.meth_args(act, values, (act.returns[0], ins[0].id))
                if values.get(ins[0].id) == rv:  # x = variable.действие(x, ...) -> x.действие(...)
                    return [f"{pad}{base}.{act.method}({', '.join(rest)})"], 1
                t = self.target(rv)  # y = variable.действие(x, ...) -> y = x.действие(...)
                return [f"{pad}{t} = {base}.{act.method}({', '.join(rest)})"], 1
        if act.returns:
            rets = [self.target(values.get(r)) for r in act.returns]
            call = self.call_text(act, values, select, skip=act.returns)
            if all(r == "_" for r in rets):
                return [pad + call], 1
            while len(rets) > 2 and rets[-1] == "_":  # хвостовые результаты не пишем
                rets.pop()
            if len(rets) == 2 and rets[-1] == "_" and not (
                    act.returns[1] == "variable" and values[act.returns[0]] in (values.get("map"), values.get("list"))):
                rets.pop()  # m = m.remove_map_entry("k") - это сам словарь, удалённое значение - m, _ = ...
            return [f"{pad}{', '.join(rets)} = {call}"], 1
        return [pad + self.call_text(act, values, select)], 1

    METH_NOT = {"player", "entity", "world", "variable", "select", "repeat", "controller", "code", "value",
                "target", "enums", "event", "placeholder", "action", "call", "line", "local", "game", "save"}

    def computed_ctor(self, act, values) -> str | None:
        """set_all_coordinates и vector с переменными -> location(x, 64, z) и vector(x, 1, 0)."""
        name = {"set_variable_set_all_coordinates": "location", "set_variable_vector": "vector"}.get(act.id)
        if name is None or not {"variable", "x", "y", "z"} <= set(values) or not isinstance(values["variable"], dict):
            return None
        out, moving = [], False
        for k in ("x", "y", "z", "yaw", "pitch"):
            if k not in values:
                continue
            v = values[k]
            if not isinstance(v, dict) or v.get("type") not in ("number", "variable", "game_value"):
                return None
            s = self.value(v, act.arg(k))
            try:
                tree = ast.parse(s, mode="eval")
            except SyntaxError:
                return None
            if v["type"] != "number" or any(isinstance(x, ast.Name) and x.id not in P.MATH_FUNCS for x in ast.walk(tree)):
                moving = True  # одни готовые числа собрались бы в значение, а не в действие
            out.append(s if k in "xyz" else f"{k}={s}")
        return f"{name}({', '.join(out)})" if moving and values["variable"].get("type") == "variable" else None

    def meth_args(self, act, values, skip) -> list[str]:
        """Аргументы x.действие(...). Если второго списка нет, первый - по имени: иначе его значения
        разошлись бы по двум спискам (`m.set_map_value("ключ", значение)`)."""
        ins = [a for a in act.args if a.id not in act.returns and a.id not in skip]
        lone = len(ins) > 1 and ins[0].plural and any(a.plural and is_empty(values.get(a.id)) for a in ins[1:])
        return self.args(act, values, None, skip=skip, positional=not lone)

    def meth_base(self, v):
        """Переменная как основа x.действие(...) или None (имя занято функцией и т.п.)."""
        if not (isinstance(v, dict) and v.get("type") == "variable" and set(v) == {"type", "variable", "scope"}):
            return None
        t = self.target(v)
        if t == "_" or t in self.METH_NOT or t in self.own_defs:
            return None
        return t

    @staticmethod
    def _int(v):
        if isinstance(v, dict) and set(v) == {"type", "number"} and v["type"] == "number":
            x = as_num(v["number"])  # и число строкой: "10"
            if isinstance(x, int) and not isinstance(x, bool):
                return x
            if isinstance(x, float) and x.is_integer() and abs(x) < 2 ** 53:
                return int(x)
        return None

    @staticmethod
    def _is_var(v):
        return isinstance(v, dict) and v.get("type") == "variable" and set(v) == {"type", "variable", "scope"}

    @staticmethod
    def _arr(v, n=None):
        if isinstance(v, dict) and v.get("type") == "array" and set(v) == {"type", "values"} \
                and isinstance(v["values"], list):
            xs = strip_trailing_empty(v["values"])
            if (n is None or len(xs) == n) and not any(is_empty(x) for x in xs):
                return xs
        return None

    def sugar(self, aid, act, values, op):
        """Python-сахар для отдельных действий: строка, (заголовок цикла,) или None."""
        def V(k):
            return self.value(values[k], act.arg(k))
        keys = {k for k, v in values.items() if not is_empty(v)}
        has_ops = "operations" in op
        if not has_ops and set(op) - {"action", "values", "selection"}:
            return None
        if has_ops and set(op) - {"action", "values", "selection", "operations"}:
            return None
        if aid == "repeat_multi_times" and keys == {"amount"}:
            return (f"for _ in range({V('amount')})",)
        if aid == "repeat_on_range" and keys >= {"variable", "start", "end"} and keys <= {"variable", "start", "end",
                                                                                         "interval"}:
            e = self._int(values["end"])
            step = self._int(values["interval"]) if "interval" in keys else None
            if e is None or ("interval" in keys and not step):
                return None
            t = self.target(values["variable"])
            stop = e - 1 if step is not None and step < 0 else e + 1
            if step is None and self._int(values["start"]) == 0:
                return (f"for {t} in range({stop})",)
            args = [V("start"), str(stop)] + ([str(step)] if step is not None else [])
            return (f"for {t} in range({', '.join(args)})",)
        if aid == "repeat_for_each_in_list" and "list" in keys and "value_variable" in keys and \
                keys <= {"index_variable", "value_variable", "list"}:
            v = self.target(values["value_variable"])
            if "index_variable" in keys:
                return (f"for {self.target(values['index_variable'])}, {v} in enumerate({V('list')})",)
            return (f"for {v} in {self.iter_value(V('list'))}",)
        if aid == "repeat_for_each_map_entry" and "map" in keys and keys <= {"key_variable", "value_variable", "map"} \
                and keys != {"map"}:
            m = self.map_base(self.iter_value(V("map")))
            if keys == {"key_variable", "value_variable", "map"}:
                return (f"for {self.target(values['key_variable'])}, {self.target(values['value_variable'])} "
                        f"in {m}.items()",)
            if "key_variable" in keys:
                return (f"for {self.target(values['key_variable'])} in {m}.keys()",)
            return (f"for {self.target(values['value_variable'])} in {m}.values()",)
        if has_ops:
            return None
        if aid in ("set_variable_get_list_value", "set_variable_set_list_value", "set_variable_get_list_value_multiple") \
                and isinstance(values.get("list"), dict) and values["list"].get("variable") in self.map_names:
            return None  # x[k] у словаря собралось бы в действие со словарём
        if aid == "set_variable_get_list_value" and keys == {"variable", "list", "number"} \
                and values["number"].get("type") != "text" and values["list"].get("type") != "map":
            t = self.target(values["variable"])
            if t != "_":
                return f"{t} = {self.item_base(V('list'))}[{V('number')}]"
        if aid == "set_variable_set_list_value" and keys == {"variable", "list", "number", "value"} \
                and self._is_var(values["variable"]) and values["list"] == values["variable"] \
                and values["number"].get("type") != "text":
            return f"{self.target(values['variable'])}[{V('number')}] = {V('value')}"
        py = self.py_method(aid, act, values, keys)
        if py is not None:
            return py
        if aid == "set_variable_set_map_value" and keys == {"variable", "map", "key", "value"} \
                and self._is_var(values["variable"]) and values["map"] == values["variable"]:
            k, x = self._arr(values["key"], 1), self._arr(values["value"], 1)
            if k and x and k[0].get("type") == "text":
                return f"{self.target(values['variable'])}[{self.value(k[0], act.arg('key'), True)}] = " \
                       f"{self.value(x[0], act.arg('value'), True)}"
        if aid == "set_variable_get_map_value" and keys == {"variable", "map", "key"}:
            vs, ks = self._arr(values["variable"]), self._arr(values["key"])
            if vs and ks and len(vs) == len(ks) and all(x.get("type") == "text" for x in ks) \
                    and all(self._is_var(x) for x in vs):
                kt = ", ".join(self.value(x, act.arg("key"), True) for x in ks)
                return f"{', '.join(self.target(x, False) for x in vs)} = {self.item_base(V('map'))}[{kt}]"
        if aid == "set_variable_get_list_value_multiple" and keys == {"variable", "list", "number"}:
            vs, ns = self._arr(values["variable"]), self._arr(values["number"])
            if vs and ns and len(vs) == len(ns) >= 2 and all(self._is_var(x) for x in vs) \
                    and all(x.get("type") != "text" for x in ns):
                nt = ", ".join(self.value(x, act.arg("number"), True) for x in ns)
                return f"{', '.join(self.target(x, False) for x in vs)} = {self.item_base(V('list'))}[{nt}]"
        if aid == "set_variable_destructure_list" and keys == {"variables", "list"}:
            vs = self._arr(values["variables"])
            if vs and len(vs) >= 2 and all(self._is_var(x) for x in vs):
                rhs = V("list")
                if not rhs.startswith(("(", "[")) and "," not in rhs.split("(")[0]:
                    return f"{', '.join(self.target(x, False) for x in vs)} = {rhs}"
        if aid in ("set_variable_multiply", "set_variable_divide") and keys == {"variable", "value"} \
                and self._is_var(values["variable"]):
            xs = self._arr(values["value"], 2)
            if xs and xs[0] == values["variable"] and self._numeric(xs[1]):
                sign = "*=" if aid == "set_variable_multiply" else "/="
                return f"{self.target(values['variable'])} {sign} {self.value(xs[1], act.arg('value'), True)}"
        if aid == "set_variable_remainder" and keys == {"variable", "dividend", "divisor"} \
                and self._is_var(values["variable"]) and values["dividend"] == values["variable"] \
                and self._numeric(values["divisor"]):
            return f"{self.target(values['variable'])} %= {V('divisor')}"
        return None

    def py_method(self, aid, act, values, keys) -> str | None:
        """Действия, у которых есть привычный метод Python: l.append(x), m.get(k, 0), l.remove(x), m.keys()."""
        def arg(name, v=None):
            return self.value(values[name] if v is None else v, act.arg(name), True)
        if aid == "set_variable_append_value" and keys == {"variable", "values"}:
            x, base = self._arr(values["values"], 1), self.meth_base(values["variable"])
            return f"{base}.append({arg('values', x[0])})" if x and base else None
        if aid == "set_variable_get_map_value" and keys == {"variable", "map", "key", "default_value"}:
            v, k, base = self._arr(values["variable"], 1), self._arr(values["key"], 1), self.meth_base(values["map"])
            if v and k and base and self._is_var(v[0]):
                return f"{self.target(v[0])} = {base}.get({arg('key', k[0])}, {arg('default_value')})"
        if aid == "set_variable_remove_list_value" and keys == {"variable", "list", "value"} \
                and values["variable"] == values["list"]:
            base = self.meth_base(values["list"])
            return f"{base}.remove({arg('value')})" if base else None
        if aid in ("set_variable_get_map_keys", "set_variable_get_map_values") and keys == {"variable", "map"} \
                and self._is_var(values["variable"]):
            base = self.meth_base(values["map"])
            return f"{self.target(values['variable'])} = {base}.{aid.rsplit('_', 1)[1]}()" if base else None
        return None

    @staticmethod
    def _numeric(v) -> bool:
        """Правая часть x += v: текст или список сборка в ней не примет."""
        return isinstance(v, dict) and v.get("type") in ("number", "variable", "game_value")

    @staticmethod
    def item_base(code: str) -> str:
        """Значение перед [..]: имя или game['x'] как есть, иначе в скобках."""
        if py_ident(code) or re.fullmatch(r"(line|local|game|save)(\[[^\[\]]*\]|\.\w+)", code):
            return code
        return f"({code})"

    def iter_value(self, code: str) -> str:
        """Значение после `in`: вызовы repeat/range/enumerate спутались бы с другими циклами."""
        head0 = code[:1]
        if not head0 or head0.isdigit() or head0 in "'\"-+.(" or code.startswith(("f'", 'f"')):
            raise Unrepresentable("iter value")  # 3.items(), 'abc'.items() и т.п.
        head = code.split("(")[0]
        if head in ("range", "enumerate") or head.split(".")[0] in ("repeat",) or code.endswith(
                (".items()", ".keys()", ".values()")):
            raise Unrepresentable("iter value")
        return self.item_base(code) if code.endswith(")") and not head.startswith("value") else code

    def map_base(self, code: str) -> str:
        """Основа m.items()/.keys()/.values(): только атом (x * 2.keys() - не Python) и не имя модуля
        действий (player.keys() - это действие player)."""
        try:
            node = ast.parse(code, mode="eval").body
        except SyntaxError:
            raise Unrepresentable("map base")
        if not isinstance(node, (ast.Name, ast.Subscript, ast.Call, ast.Attribute)):
            raise Unrepresentable("map base")
        if isinstance(node, ast.Name) and (node.id in self.METH_NOT or node.id in self.own_defs):
            raise Unrepresentable("map base")
        return code

    def else_part(self, op, depth):
        """Блок else после if: elif (с условием) или else. Возвращает (строки, это_простой_else)."""
        if op.get("is_inverted") is False:
            op = {k: v for k, v in op.items() if k != "is_inverted"}
        self._check_keys(op, {"action", "values", "selection", "operations", "conditional"})
        values = self.op_values(op)
        select = self.selection(op)
        cond = op.get("conditional")
        pad = IND * depth
        if cond is None:
            if values or select is not None:
                raise Unrepresentable("else with values")
            ops = op.get("operations") or []
            # else, внутри которого ровно одно if (и его else) - пишем "else:" + вложенный if,
            # чтобы не спутать с elif
            return [pad + "else:"] + self.body(ops, depth + 1), True
        if not (isinstance(cond, dict) and set(cond) == {"action", "is_inverted"}
                and isinstance(cond["is_inverted"], bool)):
            raise Unrepresentable("else conditional")
        c = self.cond(cond["action"], values, select, cond["is_inverted"])
        return [f"{pad}elif {c}:"] + self.body(op.get("operations"), depth + 1), False

    @staticmethod
    def arg_names(args) -> list:
        """Имена аргументов вызова; None - ключ не текст."""
        out = []
        for k in args["values"]:
            try:
                kv = json.loads(k)
            except ValueError:
                kv = None
            t = kv.get("text") if isinstance(kv, dict) and kv.get("type") == "text" else None
            out.append(t if isinstance(t, str) else None)
        return out

    def fn_args(self, args, params=None) -> list[str]:
        """Аргументы вызова. params - параметры известной функции: пустые необязательные не пишем
        (компилятор добавит их сам), если переданы ровно все параметры."""
        if is_empty(args):
            return []
        if not (isinstance(args, dict) and args.get("type") == "map" and set(args) == {"type", "values"}
                and isinstance(args["values"], dict)):
            raise Unrepresentable("args")
        items = list(args["values"].items())
        if params is not None:
            names = self.arg_names(args)
            if sorted(n for n in names if n is not None) == sorted(params[0]) and None not in names:
                # пропустить можно только ключ в том виде, в каком его добавит компилятор
                drop = [n for (k, x), n in zip(items, names)
                        if x == {} and n not in params[1]
                        and json.loads(k) == {"type": "text", "text": n, "parsing": "plain"}]
                kept = [n for n in names if n not in drop]
                # компилятор допишет пропущенные в конец в порядке параметров: порядок должен сойтись
                if kept + [n for n in params[0] if n in drop] == names:
                    items = [(k, x) for (k, x), n in zip(items, names) if n not in drop]
        parts = []
        for k, x in items:
            try:
                kv = json.loads(k)
            except ValueError:
                raise Unrepresentable("arg key")
            if isinstance(kv, dict) and kv.get("type") == "text" and kv.get("parsing") == "plain" \
                    and set(kv) == {"type", "text", "parsing"} and py_ident(kv["text"]) \
                    and kv["text"] not in ("select", "target_mode", "local_variables_mode"):
                parts.append(f"{kv['text']}={self.value(x)}")
            else:
                parts.append(f"**{{{self.value(kv)}: {self.value(x)}}}")
        return parts

    @staticmethod
    def is_name_text(v) -> bool:
        # Имя функции/процесса сервер берёт как rawText: тип разбора на него не влияет.
        return isinstance(v, dict) and v.get("type") == "text" and set(v) <= {"type", "text", "parsing"} \
            and isinstance(v.get("text"), str)

    def name_value(self, v) -> str:
        return self.pr.str_lit(v["text"]) if self.is_name_text(v) else self.value(v)

    def fn_ref(self, name_v, table) -> str | None:
        if self.is_name_text(name_v):
            n = name_v["text"]
            if n in table:
                self._refs.add(table[n])
                return table[n]
            if py_ident(n) and n not in self.def_names and n not in RESERVED_GLOBAL:
                return n
        return None

    @staticmethod
    def full_args(args, names) -> bool:
        """Переданы ровно все параметры (как ключи-тексты)."""
        if not (isinstance(args, dict) and isinstance(args.get("values"), dict)):
            return not names
        got = Decompiler.arg_names(args)
        return None not in got and sorted(got) == sorted(names)

    def by_params(self, kind, name_v, ref):
        """Короткий вызов f(a=1) - только если параметры f записаны в def, а не как raw(...)."""
        if ref is None or not self.is_name_text(name_v):
            return ref
        key = (kind, name_v["text"])
        if key not in self.plain_params:
            saved = set(self._refs), set(self._used_decl)
            try:
                self.params(self.plists.get(key, []))
                self.plain_params[key] = True
            except Unrepresentable:
                self.plain_params[key] = False
            self._refs, self._used_decl = saved
        return ref if self.plain_params[key] else None

    def call_function(self, values, select):
        if select is not None or not set(values) <= {"function_name", "args"}:
            raise Unrepresentable("call_function")
        if "function_name" not in values:
            raise Unrepresentable("call_function without name")
        fn = values.get("function_name")
        if not self.is_name_text(fn) and not self._is_var(fn):
            raise Unrepresentable("function name")
        ps = self.fn_params.get(fn["text"]) if self.is_name_text(fn) else None
        args = self.fn_args(values.get("args"), ps)
        ref = self.by_params("function", fn, self.fn_ref(fn, self.func_names))
        if ref is not None and ps is not None and not self.full_args(values.get("args"), ps[0]):
            if "args" not in values:
                raise Unrepresentable("call_function without args")
            ref = None  # f(...) дополнил бы пропущенные параметры - а их не передавали
        if ref is not None:
            return f"{ref}({', '.join(args)})"
        return f"call({', '.join([self.name_value(values['function_name'])] + args)})"

    def start_process(self, values, select):
        if not set(values) <= {"process_name", "args", "target_mode", "local_variables_mode"}:
            raise Unrepresentable("start_process")
        if "process_name" not in values:
            raise Unrepresentable("start_process without name")
        act = self.m.actions["start_process"]
        pn = values.get("process_name")
        ps = self.proc_params.get(pn["text"]) if self.is_name_text(pn) else None
        args = self.fn_args(values.get("args"), ps)
        # p(...) - только процесс из этого мира: вызов неизвестного имени сборка считает функцией
        ref = self.fn_ref(pn, self.proc_names) if self.is_name_text(pn) and pn["text"] in self.proc_names else None
        ref = self.by_params("process", pn, ref)
        if ref is not None and ps is not None and not self.full_args(values.get("args"), ps[0]):
            if "args" not in values:
                raise Unrepresentable("start_process without args")
            ref = None  # p(...) дополнил бы пропущенные параметры - а их не передавали
        if ref is not None:
            inner = f"{ref}({', '.join(args)})"
        else:
            inner = f"process({', '.join([self.name_value(values['process_name'])] + args)})"
        parts = [inner]
        for k in ("target_mode", "local_variables_mode"):
            if k in values and not is_empty(values[k]):
                parts.append(f"{k}={self.value(values[k], act.arg(k))}")
        if select is not None:
            parts.append(f"select={self.sel_text(select)}")
        if len(parts) == 1 and ref is not None:
            return inner  # p(...) - запуск с настройками по умолчанию
        return f"call({', '.join(parts)})"

    # ---------- обработчики ----------

    def params(self, plist) -> list[str]:
        """Параметры функции как параметры def."""
        out = []
        raw = {p.get("name") for p in plist if isinstance(p, dict)}
        taken = set()
        for i, p in enumerate(plist):
            if not isinstance(p, dict) or p.get("type") != "parameter":
                raise Unrepresentable("param")
            name = p.get("name")
            if not isinstance(name, str):
                raise Unrepresentable("param name")
            kw = []
            if not py_ident(name) or name in RESERVED:
                kw.append(f"name={name!r}")
                # имя Python не должно совпасть с другой переменной (её имя в теле стало бы параметром),
                # глобальной, def или другим параметром
                base = self._sanitize(name)
                if base == "f" and not any(c.isalnum() for c in name):
                    base = "arg"
                name, j = base, 2
                while name in RESERVED or not py_ident(name) or name in taken or name in raw \
                        or name in self.var_names or name in self.decl or name in self.def_names:
                    name = f"{base}_{j}"
                    j += 1
            taken.add(name)
            tk = p.get("type_key")
            if not {"plural": {"value_type", "is_required", "ignore_empty_values"}, "enum": {"elements"}}.get(
                    tk, {"value_type", "is_required"}) <= set(p):
                raise Unrepresentable("param keys")  # def дописал бы недостающее
            desc = p.get("description", EMPTY_DESC)
            if desc != EMPTY_DESC:
                if not isinstance(desc, str):
                    raise Unrepresentable("param desc")
                kw.append(f"description={desc!r}")
            if tk == "enum":
                allowed = {"type", "type_key", "description", "name", "slot", "elements", "default_element"}
                if not set(p) <= allowed:
                    raise Unrepresentable("param keys")
                ann = "enum"
                self._slot_kw(kw, p, "slot", i)
                try:
                    els = [json.loads(e) for e in json.loads(p.get("elements", "[]"))]
                except (TypeError, ValueError):
                    raise Unrepresentable("enum elements")
                ep = []
                for e in els:
                    if not isinstance(e, dict) or not set(e) <= {"name", "display_name", "icon"} \
                            or not isinstance(e.get("name"), str):
                        raise Unrepresentable("enum element")
                    s = [repr(e["name"])]
                    if "icon" in e:
                        s.append(f"icon={e['icon']!r}")
                    if "display_name" in e and e["display_name"] != {"translations": {}}:
                        s.append(f"display_name={py_lit(e['display_name'])}")
                    ep.append(f"enum_element({', '.join(s)})")
                kw.append(f"elements=[{', '.join(ep)}]")
                de = p.get("default_element", "")
                if de != "":
                    if not isinstance(de, str):
                        raise Unrepresentable("default_element")
                    kw.append(f"default_element={de!r}")
                out.append(f"{name}: {ann} = param({', '.join(kw)})")
                continue
            if tk not in ("singular", "plural"):
                raise Unrepresentable("type_key")
            allowed = {"type", "type_key", "description", "name", "value_type", "is_required", "default_value"}
            allowed |= {"slot", "description_slot"} if tk == "singular" else {"slots", "description_slots",
                                                                             "ignore_empty_values"}
            if not set(p) <= allowed:
                raise Unrepresentable("param keys")
            vt = p.get("value_type", "any")
            if vt not in PARAM_ANN:
                raise Unrepresentable("value_type")
            ann = PARAM_ANN[vt]
            if tk == "plural":
                ann = f"plural[{ann}]"
                for key, dflt in (("slots", [i]), ("description_slots", [i + 9])):
                    if key not in p:
                        kw.append(f"{key}=None")
                        continue
                    try:
                        sl = json.loads(p[key])
                    except (TypeError, ValueError):
                        raise Unrepresentable("slots")
                    if not (isinstance(sl, list) and all(isinstance(x, int) for x in sl)):
                        raise Unrepresentable("slots")
                    if sl != dflt:
                        kw.append(f"{key}={sl!r}")
                ie = p.get("ignore_empty_values", "true")
                if ie not in ("true", "false"):
                    raise Unrepresentable("ignore_empty_values")
                if ie == "false":
                    kw.append("ignore_empty_values=False")
            else:
                self._slot_kw(kw, p, "slot", i)
                self._slot_kw(kw, p, "description_slot", i + 9)
            req = p.get("is_required", "true")
            if req not in ("true", "false"):
                raise Unrepresentable("is_required")
            dv_raw = p.get("default_value", "{}")
            try:
                dv = json.loads(dv_raw) if isinstance(dv_raw, str) else None
            except ValueError:
                dv = None
            if dv is None:
                raise Unrepresentable("default_value")
            vt_arg = Arg("p", vt, tk == "plural", None)
            dtext = self.value(dv, vt_arg)
            if req == "true":
                if dv == {}:
                    out.append(f"{name}: {ann}" + (f" = param(required=True, {', '.join(kw)})" if kw else ""))
                else:
                    out.append(f"{name}: {ann} = param({', '.join([dtext, 'required=True'] + kw)})")
            else:
                if kw:
                    out.append(f"{name}: {ann} = param({', '.join([dtext] + kw)})")
                else:
                    out.append(f"{name}: {ann} = {dtext}")
        # Python требует: параметры без значения по умолчанию раньше параметров со значением.
        seen_default = False
        for s in out:
            if "=" in s:
                seen_default = True
            elif seen_default:
                return [s if "=" in s else s + " = param(required=True)" for s in out]
        return out

    @staticmethod
    def _slot_kw(kw, p, key, dflt):
        if key not in p:
            kw.append(f"{key}=None")
            return
        x = p[key]
        if isinstance(x, bool) or not isinstance(x, (int, float)) or int(x) != x:
            raise Unrepresentable("slot")
        if int(x) != dflt:
            kw.append(f"{key}={int(x)}")

    def handler(self, h, expected_pos, file_cd=None) -> list[str]:
        t = h.get("type")
        self.map_names = _map_names(h)
        pos = h.get("position")
        dec = []
        if pos != expected_pos:
            dec.append(f"position={py_lit(pos)}")
        if file_cd is None:
            if "custom_data" in h:
                dec.append(f"custom_data={py_lit(h['custom_data'])}")
        elif "custom_data" not in h:
            dec.append("custom_data=None")
        elif h["custom_data"] != file_cd:
            dec.append(f"custom_data={py_lit(h['custom_data'])}")
        if "custom_data" in h and not isinstance(h["custom_data"], str):
            raise ValueError(f"custom_data обработчика - не строка: {h['custom_data']!r}")
        extra_keys = set(h) - {"type", "position", "operations", "values", "name", "event", "custom_data"}
        if extra_keys:
            raise ValueError(f"неизвестные поля обработчика: {sorted(extra_keys)}")
        if t == "event":
            ev = h.get("event")
            if h.get("values"):
                raise ValueError("у события есть values")
            name = f"on_{ev}" if isinstance(ev, str) and py_ident(f"on_{ev}") else "on_event"
            d = name
            k = 2
            while d in self.def_names:
                d = f"{name}_{k}"
                k += 1
            self.def_names.add(d)
            if isinstance(ev, str) and ev in self.m.events and py_ident(ev):
                path = self.event_path.get(ev, ev)  # по категориям: @event.player.join
                head = [f"@event.{path}" + (f"({', '.join(dec)})" if dec else ""), f"def {d}():"]
            else:
                head = [f"@event({', '.join([py_lit(ev)] + dec)})", f"def {d}():"]
        elif t in ("function", "process"):
            jname = h.get("name")
            table = self.func_names if t == "function" else self.proc_names
            d = table.get(jname)
            first_def = d is not None and d not in self._emitted
            if d is None or not first_def:
                d = self._sanitize(str(jname)) + "_dup"
                k = 2
                while d in self.def_names:
                    d = f"{d}{k}"
                    k += 1
                self.def_names.add(d)
            self._emitted.add(d)
            values = {}
            for x in h.get("values", []) or []:
                values[x["name"]] = x["value"]
            params = []
            extra = {}
            hidden = values.pop("is_hidden", None)
            if hidden is not None:
                if hidden == {"type": "enum", "enum": "TRUE"}:
                    dec.append("hidden=True")
                elif hidden != {"type": "enum", "enum": "FALSE"}:
                    extra["is_hidden"] = hidden

            desc = values.pop("description", None)
            if desc is not None and not (isinstance(desc, dict) and set(desc) == {"type", "values"}
                                         and desc.get("type") == "array" and isinstance(desc["values"], list)
                                         and not strip_trailing_empty(desc["values"])):
                if isinstance(desc, dict) and desc.get("type") == "array" and set(desc) == {"type", "values"}:
                    dec.append(f"description={self.value(desc, Arg('d', 'text', True, None))}")
                else:
                    extra["description"] = desc
            icon = values.pop("icon", None)
            if icon is not None and icon != {"type": "item", "item": EMPTY_ICON}:
                dec.append(f"icon={self.value(icon)}")
            plist = values.pop("parameters", None)
            if plist is not None:
                try:
                    if not (isinstance(plist, dict) and plist.get("type") == "array" and set(plist) == {"type", "values"}):
                        raise Unrepresentable("params")
                    params = self.params(plist["values"])
                except Unrepresentable:
                    extra["parameters"] = plist
                    params = []
            extra.update(values)
            if extra:
                items = ", ".join(f"{py_lit(k)}: {'None' if v is None else self.value(v)}" for k, v in extra.items())
                dec.append(f"extra={{{items}}}")
            if d != jname:
                dec.insert(0, py_lit(jname))
            if dec:
                head = [f"@{t}({', '.join(dec)})"]
            elif t == "process":
                head = ["@process"]
            else:
                head = []
            rt = self.return_type(h) if t == "function" and self.return_types else None
            if rt:
                self.inferred = True
            head.append(f"def {d}({', '.join(params)})" + (f" -> {rt}" if rt else "") + ":")
        else:
            raise ValueError(f"неизвестный тип обработчика: {t}")
        self.loop_depth = 0
        self.cur_fn = h.get("name") if t == "function" else None
        return head + self.body(h.get("operations"), 1)

    def check(self):
        if not isinstance(self.handlers, list):
            raise ValueError("нет handlers")
        extra = set(self.data) - {"handlers"}
        if extra:
            raise ValueError(f"неизвестные поля верхнего уровня: {sorted(extra)}")

    # ---------- разбиение по файлам ----------

    STUDIO_RE = re.compile(r"studio:(.+)\.xero")

    # имена устройств Windows: такой файл не создать
    def _file_part(self, s: str, folder=False) -> str:
        s = ident_chars(s) or "file"
        if not s[0].isidentifier():
            s = "f" + s
        if s.lower() in DEVICES or folder and s in SKIP_DIRS:
            s += "_"
        return s + "_" if not py_ident(s) else s

    def file_of(self, h) -> str:
        """Путь файла (без .py) для строки кода."""
        cd = h.get("custom_data")
        m = self.STUDIO_RE.fullmatch(cd) if isinstance(cd, str) else None
        if m:
            parts = [x for x in m.group(1).split("/") if x not in ("", ".", "..")]
            if parts:
                return "/".join([*(self._file_part(x, True) for x in parts[:-1]), self._file_part(parts[-1])])
        t = h.get("type")
        name = h.get("name")
        if self.split == "handler":
            folder = {"function": "functions", "process": "processes"}.get(t, "events")
            own = name if t in ("function", "process") else h.get("event")
            return f"{folder}/{self._file_part(own)}" if isinstance(own, str) and own else folder
        if t in ("function", "process") and isinstance(name, str):
            pre = re.split(r"[$.:/]", name, maxsplit=1)
            if len(pre) == 2 and pre[0]:
                return self._file_part(pre[0])
            return "functions" if t == "function" else "processes"
        return "events"

    def run_split(self) -> dict[str, str]:
        """Код мира -> {путь файла: исходник}. Файлы собираются компилятором в порядке путей."""
        self.check()
        self.prepare()
        self._emitted = set()
        files: dict[str, list] = defaultdict(list)
        hidden_host = re.compile(r"(.+)\.\d+")
        by_name = {}
        for h in self.handlers:
            if h.get("type") in ("function", "process") and isinstance(h.get("name"), str):
                by_name.setdefault(h["name"], h)
        for h in self.handlers:  # player_join.1 - хвост события player_join
            if h.get("type") == "event" and isinstance(h.get("event"), str):
                by_name.setdefault(h["event"], h)
        for h in self.handlers:
            f = self.file_of(h)
            n = h.get("name")
            if "custom_data" not in h and isinstance(n, str):  # хвост длинной строки - к хозяину
                m = hidden_host.fullmatch(n)
                host = by_name.get(m.group(1)) if m else None
                if host is not None and host is not h:
                    f = self.file_of(host)
            files[f].append(h)
        # Foo и foo - один файл на Windows/macOS: второму суффикс
        taken = {f.lower() for f in files}
        seen: set[str] = set()
        for f in sorted(files):
            k = f.lower()
            if k in seen:
                n = 2
                while f"{k}_{n}" in taken or f"{k}_{n}" in seen:
                    n += 1
                files[f"{f}_{n}"] = files.pop(f)
                k = f"{k}_{n}"
                taken.add(k)
            seen.add(k)
        order = sorted(files, key=lambda f: f + ".py")
        defs_file: dict[str, str] = {}
        rendered = {}
        expected = 0
        for f in order:
            hs = sorted(files[f], key=lambda h: (h.get("position") if isinstance(h.get("position"), int) else 0))
            cds = Counter(h["custom_data"] for h in hs if isinstance(h.get("custom_data"), str))
            file_cd = None
            if cds:
                top, n = cds.most_common(1)[0]
                if n * 2 >= len(hs):
                    file_cd = top
            self._refs, self._used_decl = set(), set()
            body = []
            before = set(self._emitted)
            for h in hs:  # между строками кода - одна пустая строка
                if body:
                    body.append("")
                body.extend(self.handler(h, expected, file_cd))
                if isinstance(h.get("position"), int):
                    expected = h["position"] + 1
            for d in self._emitted - before:
                defs_file[d] = f
            rendered[f] = (body, file_cd, set(self._refs), set(self._used_decl))
        out = {}
        for f in order:
            body, file_cd, refs, used = rendered[f]
            head = ["from jmcpy import *"]
            imports = defaultdict(list)
            for d in sorted(refs):
                g = defs_file.get(d)
                if g is not None and g != f:
                    imports[g].append(d)
            for g in sorted(imports):
                head.append(f"from {self._rel_module(f, g)} import {', '.join(imports[g])}")
            head.append("")
            if self.parsing != "plain" or file_cd is not None:
                if self.parsing != "plain":
                    head.append(f"config(text={self.parsing!r})")
                if file_cd is not None:
                    head.append(f"config(custom_data={file_cd!r})")
                head.append("")
            decl = [n for n in self.decl if n in used]
            if decl:
                for name in sorted(decl, key=lambda n: (SCOPES.index(self.decl[n]), n.lower(), n)):
                    head.append(f"{name}: {self.decl[name]}")
                head.append("")
            out[f + ".py"] = "\n".join(head + body).rstrip() + "\n"
        return out

    @staticmethod
    def _rel_module(src: str, dst: str) -> str:
        """Относительный импорт модуля dst из файла src (пути без .py, через /)."""
        sd = posixpath.dirname(src)
        rel = posixpath.relpath(dst, sd or ".")
        ups = 0
        parts = rel.split("/")
        while parts and parts[0] == "..":
            ups += 1
            parts.pop(0)
        return "." * (ups + 1) + ".".join(parts)

    def run(self) -> str:
        self.check()
        self.prepare()
        self._emitted = set()
        out = ["from jmcpy import *", ""]
        if self.parsing != "plain":
            out.append(f"config(text={self.parsing!r})")
            out.append("")
        if self.decl:
            for name in sorted(self.decl, key=lambda n: (SCOPES.index(self.decl[n]), n.lower(), n)):
                out.append(f"{name}: {self.decl[name]}")
            out.append("")
        hs = sorted(self.handlers, key=lambda h: (h.get("position") if isinstance(h.get("position"), int) else 0))
        expected = 0
        for h in hs:
            if out[-1] != "":
                out.append("")
            out.extend(self.handler(h, expected))
            if isinstance(h.get("position"), int):
                expected = h["position"] + 1
        return "\n".join(out).rstrip() + "\n"


def _map_names(h) -> set:
    """Имена переменных, которые сборка сочтёт словарём: параметр-словарь и x = {...}."""
    out = set()
    for v in h.get("values") or []:
        if isinstance(v, dict) and v.get("name") == "parameters" and isinstance(v.get("value"), dict):
            for p in v["value"].get("values") or []:
                if isinstance(p, dict) and p.get("type_key") == "map":
                    out.add(p.get("name"))
    todo = list(h.get("operations") or [])
    while todo:
        o = todo.pop()
        if not isinstance(o, dict):
            continue
        todo.extend(o.get("operations") or [])
        vals = {v.get("name"): v.get("value") for v in o.get("values") or [] if isinstance(v, dict)}
        made = o.get("action") in ("set_variable_create_map", "set_variable_create_map_from_values") or \
            isinstance(vals.get("value"), dict) and vals["value"].get("type") == "map"
        if made and isinstance(vals.get("variable"), dict):
            out.add(vals["variable"].get("variable"))
    return out


def decompile(data: dict, trust_source=False, flat=False) -> str:
    """Код мира одним файлом. Если в мире лежит свой исходник (один файл) и он совпадает со строками - он.
    trust_source: проверять и исходник с @compile_time (это выполнит Python из мира).
    flat: действия, события и значения без категорий - короче примерно на 2%, удобно для ИИ."""
    if not isinstance(data, dict):
        raise ValueError("код мира: ожидался JSON-объект с handlers")
    from .embed import source_of
    files, data = source_of(data, trust_source)
    if files and len(files) == 1:
        return next(iter(files.values()))
    return _best(data, lambda d: {"main.py": d.run()}, flat=flat)["main.py"]


SPLIT_LEVELS = ("handler", "group")


def decompile_split(data: dict, trust_source=False, split="handler", flat=False) -> dict[str, str]:
    """Код мира по файлам: {"путь/файл.py": исходник}. Исходник из мира, если он совпадает со строками.
    split: "handler" - каждая строка кода в своём файле (events/player_join.py, functions/имя.py),
    "group" - файл на префикс имени функции (action$a, action$b -> action.py) и общий events.py."""
    if not isinstance(data, dict):
        raise ValueError("код мира: ожидался JSON-объект с handlers")
    from .embed import source_of
    files, data = source_of(data, trust_source)
    if files:
        return files
    if split not in SPLIT_LEVELS:
        raise ValueError(f"уровень разделения: {', '.join(SPLIT_LEVELS)}")
    return _best(data, lambda d: d.run_split(), split, flat)


def _best(data, run, split="handler", flat=False) -> dict[str, str]:
    """Перевод с удобствами (тип результата функций, короткие имена переменных), если он собирается в тот же
    мир; иначе - без них. Удобства проверяются сборкой: оба зависят от разбора всего файла."""
    d = Decompiler(data, split=split, flat=flat)
    plain = run(d)
    nice = {k: polish(v) for k, v in plain.items()}
    if nice == plain and not d.inferred:
        return plain
    if _same(nice, data):
        return nice
    if nice != plain and (not d.inferred or _same(plain, data)):
        return plain
    return run(Decompiler(data, return_types=False, split=split, flat=flat))


_ALIAS_MIN = 2  # имя в скобках, которое встречается в файле столько раз, получает объявление


def _alias_base(expr) -> str | None:
    """Короткое имя по имени переменной: последняя часть ("team{n}$score" -> score)."""
    if isinstance(expr, ast.JoinedStr):
        text = " ".join(v.value for v in expr.values if isinstance(v, ast.Constant))
    else:
        text = expr.value
    parts = [x.strip("_") for x in re.split(r"\W+", re.sub(r"%\w+%|%\w+\([^)]*\)", " ", text))]
    parts = [x for x in parts if x]
    if not parts:  # имя только из плейсхолдеров и вставок - короткому имени не из чего взяться
        return None
    base = parts[-1] if not parts[-1].isdigit() else "_".join(parts)
    return "v_" + base if base[0].isdigit() else base


def polish(src: str) -> str:
    """Удобства перевода за один разбор файла:
    - game[f"team{n}$score"] или game["%player%_kills"], встреченное в файле не меньше _ALIAS_MIN раз, ->
      объявление вверху файла `score: game[f"team{n}$score"]` и короткое имя в коде;
    - `x: local` и короткие имена local- и line-переменных объявляются внутри функций, где они нужны;
      вверху файла остаются game и save. Если функция только записывает переменную (её читают функции, которые
      она вызывает), объявления нет: `local.x = 1` - иначе редактор сообщает, что имя не используется;
    - `global x, y` в начале функции, которая меняет переменные из объявлений вверху файла: для сборки это
      ничего не меняет, а редактор без неё считает такое имя переменной функции (подсказка "Unbound")."""
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return src
    funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef)]
    first = next((n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))), None)
    if first is None:
        return src
    declared = {st.target.id for st in tree.body if isinstance(st, ast.AnnAssign) and st.value is None
                and isinstance(st.target, ast.Name)}
    # local-переменные: объявление переезжает в функции, если имя не нужно вне их тел
    local_at = {st.target.id: st for st in tree.body if isinstance(st, ast.AnnAssign) and st.value is None
                and isinstance(st.target, ast.Name) and isinstance(st.annotation, ast.Name)
                and st.annotation.id == "local"}
    if local_at:
        outer = [n for n in tree.body if not isinstance(n, ast.FunctionDef) and n not in local_at.values()]
        for fn in funcs:
            outer += [fn.args, *fn.decorator_list]
        for x in (x for n in outer for x in walk(n)):
            if isinstance(x, ast.Name):
                local_at.pop(x.id, None)
    raw = src.encode("utf-8")  # позиции ast - в байтах строки
    offs = [0]
    for ln in raw.splitlines(keepends=True):
        offs.append(offs[-1] + len(ln))

    def pos(line, col):
        return offs[line - 1] + col

    want_alias = len(re.findall(r"\b(?:line|local|game|save)\[", src)) >= _ALIAS_MIN
    uses: dict[tuple, list] = defaultdict(list)  # (область, текст имени) -> [(начало, конец, expr)]
    inside: dict[int, list] = defaultdict(list)  # функция -> [(начало, конец, имя, читается ли)] local-переменных
    aug = {id(x.target) for x in walk(tree) if isinstance(x, ast.AugAssign)}  # x += 1 читает x
    stores: dict[int, list] = defaultdict(list)  # функция -> [(позиция, имя или (область, текст имени))]
    params: dict[int, set] = {}
    taken = set(RESERVED) | set(SCOPES)
    owner = {}
    for fn in funcs:
        a = fn.args
        params[id(fn)] = {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs + [a.vararg, a.kwarg] if x}
        owner[id(fn)] = fn
    heads = {id(x) for fn in funcs for n in (fn.args, *fn.decorator_list) for x in walk(n)}  # не в теле функции
    for top in tree.body:
        fid = id(top) if id(top) in owner else None
        for x in walk(top):
            if isinstance(x, ast.Name):
                taken.add(x.id)
                if fid is not None and x.id in local_at and x.id not in params[fid]:
                    inside[fid].append((pos(x.lineno, x.col_offset), pos(x.end_lineno, x.end_col_offset), x.id,
                                        isinstance(x.ctx, ast.Load) or id(x) in aug))
                elif fid is not None and isinstance(x.ctx, ast.Store) and x.id in declared \
                        and x.id not in params[fid]:
                    stores[fid].append(((x.lineno, x.col_offset), x.id))
            elif isinstance(x, (ast.FunctionDef, ast.ClassDef)):
                taken.add(x.name)
            elif isinstance(x, ast.arg):
                taken.add(x.arg)
            elif isinstance(x, ast.Attribute):
                taken.add(x.attr)
            elif isinstance(x, ast.keyword) and x.arg:
                taken.add(x.arg)
            elif isinstance(x, ast.alias):
                taken.add(x.asname or x.name)
            elif want_alias and id(x) not in heads and isinstance(x, ast.Subscript) and isinstance(x.value, ast.Name) \
                    and x.value.id in SCOPES:
                e = x.slice
                if isinstance(e, ast.JoinedStr) or isinstance(e, ast.Constant) and isinstance(e.value, str):
                    text = raw[pos(e.lineno, e.col_offset):pos(e.end_lineno, e.end_col_offset)].decode("utf-8")
                    key = (x.value.id, text)
                    uses[key].append((pos(x.lineno, x.col_offset), pos(x.end_lineno, x.end_col_offset), e, fid,
                                      isinstance(x.ctx, ast.Load) or id(x) in aug))
                    if fid is not None and isinstance(x.ctx, ast.Store):
                        stores[fid].append(((x.lineno, x.col_offset), key))
    uses = {k: v for k, v in uses.items() if len(v) >= _ALIAS_MIN}
    names: dict[tuple, str] = {}
    decls, spans = [], []
    own_decls: dict[int, list] = defaultdict(list)  # функция -> короткие имена, объявленные в ней
    own_keys = set()
    if uses:
        import builtins
        from . import dsl
        taken |= set(dir(builtins)) | set(dir(dsl))
    for (scope, text), spots in sorted(uses.items(), key=lambda kv: min(sp[0] for sp in kv[1])):
        expr = min(spots, key=lambda sp: sp[0])[2]
        base = _alias_base(expr)
        if base is None:
            continue
        own = scope in ("line", "local")
        if own:  # объявление - в каждой функции, где имя встречается не раз
            count, read = defaultdict(int), set()
            for sp in spots:
                count[sp[3]] += 1
                if sp[4]:
                    read.add(sp[3])
            spots = [sp for sp in spots if sp[3] in read and sp[3] is not None and count[sp[3]] >= _ALIAS_MIN]
            if not spots:
                continue
        # Pylance читает обычную строку в аннотации как имя типа и разбирает её как код - поэтому f-строка.
        # Строка внутри вставки f-строки (local['class']) разбиралась бы так же - такое имя остаётся в скобках
        if isinstance(expr, ast.JoinedStr):
            if any(isinstance(x, ast.Constant) and isinstance(x.value, str)
                   for v in expr.values if isinstance(v, ast.FormattedValue) for x in walk(v)):
                continue
            decl_text = text
        elif text[:1] in "'\"":
            decl_text = "f" + text.replace("{", "{{").replace("}", "}}")
        else:
            continue
        alias, n = base, 1
        while (not py_ident(alias) or alias in taken) and n < 100:
            n += 1
            alias = f"{base}_{n}"
        if not py_ident(alias) or alias in taken:
            continue
        taken.add(alias)
        names[(scope, text)] = alias
        if own:
            own_keys.add((scope, text))
            for fid in dict.fromkeys(sp[3] for sp in spots):
                own_decls[fid].append(f"{alias}: {scope}[{decl_text}]")
        else:  # вверху файла local-переменной нет: {x} -> {local.x}
            if isinstance(expr, ast.JoinedStr):
                buf, at0 = text.encode("utf-8"), pos(expr.lineno, expr.col_offset)
                for p in sorted((pos(x.lineno, x.col_offset) - at0 for x in walk(expr)
                                 if isinstance(x, ast.Name) and x.id in local_at), reverse=True):
                    buf = buf[:p] + b"local." + buf[p:]
                decl_text = buf.decode("utf-8")
            decls.append(f"{alias}: {scope}[{decl_text}]")
        spans += [(sp[0], sp[1], alias) for sp in spots]
    edits = []  # (начало, конец, новый текст) в байтах
    end = -1
    for st, en, alias in sorted(spans, key=lambda x: (x[0], -x[1])):  # вложенное в заменённое - не трогать
        if st >= end:
            edits.append((st, en, alias))
            end = en
    cut = sorted((st, en) for st, en, _ in edits)
    starts = [st for st, _ in cut]

    def replaced(at):
        i = bisect.bisect_right(starts, at) - 1
        return i >= 0 and at < cut[i][1]

    for fn in funcs:
        got = [nm if isinstance(nm, str) else names.get(nm) for _, nm in sorted(
            stores.get(id(fn), []), key=lambda x: x[0]) if nm not in own_keys]
        got = list(dict.fromkeys(g for g in got if g))
        lines = ["global " + ", ".join(got)] if got else []
        spots = [x for x in inside[id(fn)] if not replaced(x[0])]
        read = {nm for _, _, nm, r in spots if r}
        for ln in own_decls[id(fn)]:  # tmp: local[f'имя {n}'] - объявление читает n
            read |= {nm for _, _, nm, _ in inside[id(fn)] if re.search(rf"\b{re.escape(nm)}\b", ln)}
        edits += [(st, en, f"local.{nm}") for st, en, nm, _ in spots if nm not in read]
        lines += [f"{nm}: local" for nm in sorted(read, key=lambda n: (n.lower(), n))]
        lines += own_decls[id(fn)]
        if lines:
            b = fn.body[0]
            at = offs[b.lineno - 1]
            head = "".join(" " * b.col_offset + ln + "\n" for ln in lines)
            edits.append((at, at, head + ("\n" if read or own_decls[id(fn)] else "")))
    for st in local_at.values():
        edits.append((offs[st.lineno - 1], offs[st.end_lineno], ""))
    if decls:
        line = (first.decorator_list[0].lineno if first.decorator_list else first.lineno) - 1
        at = offs[line]
        head_end = len(raw[:at].rstrip(b"\n"))
        edits.append((head_end, at, "\n" + "\n".join(decls) + "\n\n"))
    if not edits:
        return src
    out, at = [], 0
    for st, en, txt in sorted(reversed(edits), key=lambda x: (x[0], x[1])):
        out += (raw[at:st], txt.encode("utf-8"))
        at = en
    text = b"".join([*out, raw[at:]]).decode("utf-8")
    if local_at:  # после переезда объявлений - без лишних пустых строк вверху
        line = re.search(r"^(?:@|def |class )", text, re.M)
        if line:
            text = re.sub(r"\n{3,}", "\n\n", text[:line.start()]) + text[line.start():]
    return text


def _same(files: dict[str, str], data: dict) -> bool:
    """Код с выведенными типами результата собирается в тот же мир (тип влияет на проверки и на l[f()])."""
    from .compiler import CompileError, compile_project
    from .normalize import diff, normalize
    try:
        back, _ = compile_project(list(files.items()))
    except (CompileError, SyntaxError, ValueError):
        return False
    return diff(normalize(back), normalize(data)) is None
