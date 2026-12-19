"""Компиляция написанного вручную кода: каждая конструкция даёт ожидаемый JSON."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import json  # noqa: E402
import time  # noqa: E402
from contextlib import contextmanager  # noqa: E402

from jmcpy import itemfold  # noqa: E402
from jmcpy.compiler import CompileError, compile_project, compile_source  # noqa: E402
from jmcpy.decompiler import decompile, decompile_split  # noqa: E402
from jmcpy.normalize import diff, normalize  # noqa: E402


@contextmanager
def raises(exc):
    try:
        yield
    except exc:
        return
    raise AssertionError(f"ожидалось {exc.__name__}")


def ops(src):
    return compile_source("from jmcpy import *\n" + src)["handlers"][0]["operations"]


def ev(body):
    return "@event.player_join\ndef f():\n" + "".join("    " + ln + "\n" for ln in body.strip().splitlines())


def V(name, scope="line"):
    return {"type": "variable", "variable": name, "scope": scope}


def test_assign_line_and_scopes():
    o = ops("x: game\n" + ev("y = 'hi'\nx = 5\nsave['a b'] = y"))
    assert o[0] == {"action": "set_variable_value", "values": [
        {"name": "variable", "value": V("y")}, {"name": "value", "value": {"type": "text", "text": "hi", "parsing": "plain"}}]}
    assert o[1]["values"][0]["value"] == V("x", "game")
    assert o[2]["values"][0]["value"] == V("a b", "save")


def test_action_plural_and_select():
    o = ops(ev("player.send_message('a', 'b', merging='CONCATENATION', select='all_players')"))[0]
    assert o["action"] == "player_send_message"
    assert o["selection"] == {"type": "all_players"}
    vals = {x["name"]: x["value"] for x in o["values"]}
    assert vals["messages"]["values"][1] == {"type": "text", "text": "b", "parsing": "plain"}
    assert vals["merging"] == {"type": "enum", "enum": "CONCATENATION"}


def test_if_elif_else_and_nested_else_if():
    o = ops(ev("if x == 1:\n    pass\nelif not player.is_sneaking():\n    pass\nelse:\n    pass"))
    assert [x["action"] for x in o] == ["if_variable_equals", "else", "else"]
    assert o[1]["conditional"] == {"action": "if_player_is_sneaking", "is_inverted": True}
    assert "conditional" not in o[2]
    o = ops(ev("if x == 1:\n    pass\nelse:\n    if x == 2:\n        pass"))
    assert len(o) == 2 and o[1]["operations"][0]["action"] == "if_variable_equals"


def test_loops_and_returns():
    o = ops(ev("for i in repeat.multi_times(3):\n    break\nwhile x > 1:\n    continue\nwhile True:\n    return"))
    assert o[0]["action"] == "repeat_multi_times" and o[0]["values"][0] == {"name": "variable", "value": V("i")}
    assert o[0]["operations"][0]["action"] == "control_stop_repeat"
    assert o[1]["action"] == "repeat_while" and o[1]["conditional"]["action"] == "if_variable_greater"
    assert o[2]["action"] == "repeat_forever"


def test_returning_action_and_multi_assign():
    o = ops(ev("x = variable.add(1, 2)\na, b = 1, 2\ncx, _, cz = variable.get_all_coordinates(p)"))
    assert o[0]["values"][0] == {"name": "variable", "value": V("x")}
    assert o[1]["action"] == "set_variable_multiple"
    names = [v["name"] for v in o[2]["values"]]
    assert "x" in names and "z" in names and "y" not in names


def test_functions_params_calls():
    d = compile_source("from jmcpy import *\n"
                       "def f(out: var, n: number = 2):\n    out = n\n"
                       "@process\ndef p():\n    f(out=r, n=1)\n    call(p(), target_mode='NO_TARGET')\n")
    f, p = d["handlers"]
    params = {x["name"]: x["value"] for x in f["values"]}["parameters"]["values"]
    assert params[0]["value_type"] == "variable" and params[0]["is_required"] == "true"
    assert params[1]["default_value"] == '{"type":"number","number":2}' and params[1]["is_required"] == "false"
    assert p["type"] == "process"
    assert p["operations"][0]["action"] == "call_function"
    assert p["operations"][1]["action"] == "start_process"


def test_errors():
    with raises(CompileError):
        ops(ev("while a == 1:\n    player.set_slot(n=1 if a else 2)"))
    with raises(CompileError):
        ops(ev("for i in range(0, 10, s):\n    pass"))
    with raises(CompileError):
        ops(ev("player.is_sneaking()"))


def test_example_file_roundtrip():
    src = (ROOT / "examples" / "hello.py").read_text(encoding="utf-8")
    data = compile_source(src)
    back = compile_source(decompile(data))
    assert diff(normalize(data), normalize(back)) is None


def test_groups_enums_raw_forms():
    a = ops(ev("player.communication.send_message('x', merging=enums.merging.CONCATENATION)"))[0]
    b = ops(ev("player.send_message('x', merging='CONCATENATION')"))[0]
    assert a == b
    v1 = ops(ev("x = value.statistic.current_health()"))[0]
    v2 = ops(ev("x = value.current_health()"))[0]
    v3 = ops(ev("x = value('current_health')"))[0]
    assert v1 == v2 == v3
    r1 = ops(ev("action('player_send_message', messages=['x'])"))[0]
    assert r1 == ops(ev("player.send_message('x')"))[0]
    d1 = compile_source("from jmcpy import *\n@event.player.join\ndef f():\n    pass\n")
    d2 = compile_source("from jmcpy import *\n@event('player_join')\ndef f():\n    pass\n")
    assert d1 == d2 and d1["handlers"][0]["event"] == "player_join"
    with raises(CompileError):
        ops(ev("player.movement.send_message('x')"))
    with raises(CompileError):
        ops(ev("player.send_message('x', merging=enums.merging.NOPE)"))


def test_unknown_data_roundtrip():
    data = {"handlers": [{"type": "event", "event": "some_future_event", "position": 0, "operations": [
        {"action": "player_future_action", "values": [{"name": "a", "value": {"type": "game_value",
         "game_value": "future_value", "selection": '{"type":"current"}'}}]}]}]}
    src = decompile(data)
    assert '@event(' in src and 'action(' in src and "value('future_value'" in src
    assert diff(normalize(data), normalize(compile_source(src))) is None



def acts(o):
    """Действия по порядку, со вложенными."""
    out = []
    for x in o:
        out.append(x["action"])
        out.extend(acts(x.get("operations", [])))
    return out


def test_conditions_sugar():
    o = ops(ev("if a > 1 and b == 2:\n    player.send_message('x')"))
    assert acts(o) == ["if_variable_greater", "if_variable_equals", "player_send_message"]
    o = ops(ev("if a == 1 or b > 2:\n    player.send_message('x')\nelse:\n    player.send_message('y')"))
    assert acts(o)[:3] == ["set_variable_value", "if_variable_equals", "set_variable_value"]
    assert o[-1]["action"] == "else" and o[-2]["action"] == "if_variable_equals"
    o = ops(ev("if x:\n    pass"))
    assert o[0]["action"] == "if_variable_not_equals"
    o = ops(ev("if not x in [1, 2]:\n    pass"))
    assert o[0]["action"] == "if_variable_equals" and o[0]["is_inverted"] is True
    assert len(o[0]["values"][1]["value"]["values"]) == 2
    o = ops(ev("if 1 <= x <= 5:\n    pass"))
    assert o[0]["action"] == "if_variable_in_range"
    o = ops(ev("if 'a' in m.keys():\n    pass\nif v in l:\n    pass"))
    assert acts(o) == ["if_variable_map_has_key", "if_variable_list_contains_value"]
    o = ops("DEBUG: const = False\n" + ev("if DEBUG:\n    player.send_message('d')\nplayer.send_message(f'{DEBUG}')"))
    assert acts(o) == ["player_send_message"]
    o = ops(ev("while x > 0 and y > 0:\n    x -= 1"))
    assert o[0]["action"] == "repeat_forever"


def test_equal_pairs():
    """Равенства, соединённые and/or, - одно условие; вызовы и чтение списков по-прежнему лениво."""
    def cond(c):
        o = ops(ev(f"if {c}:\n    player.send_message('x')\nelse:\n    player.send_message('y')"))
        kind = [v["value"]["enum"] for v in o[0]["values"] if v["name"] == "compare_type"]
        return len(o), o[0]["action"], o[0].get("is_inverted", False), kind
    pair, same = "if_variable_multiple_equals", "if_variable_equals"
    assert cond("a == 1 or b == 2") == (2, pair, False, ["ANY"])
    assert cond("a == 1 and b == 2") == (2, pair, False, ["ALL"])
    assert cond("a != 1 or b != 2") == (2, pair, True, ["ALL"])
    assert cond("not (a == 1 or b == 2)") == (2, pair, True, ["ANY"])
    assert cond("a == 1 or a == 2") == (2, same, False, [])
    assert cond("a != 1 and a != 2") == (2, same, True, [])
    o = ops(ev("if a == 1 or a == 2:\n    pass"))
    assert [x["number"] for x in o[0]["values"][1]["value"]["values"]] == [1, 2]
    for c in ("a == 1 or l[0] == 2", "a == 1 or b != 2"):
        o = ops(ev(f"if {c}:\n    player.send_message('x')"))
        assert pair not in acts(o) and o[0]["action"] == "set_variable_value", c


def test_computed_location():
    """location и vector с переменными собирает действие, с постоянными - готовое значение."""
    o = ops(ev("x = 1\np = location(x, 64, x * 2, yaw=x)\nv = vector(x, 1, 0)\nplayer.teleport(location(x, 1, 2))"))
    assert acts(o) == ["set_variable_value", "set_variable_set_all_coordinates", "set_variable_vector",
                       "set_variable_set_all_coordinates", "player_teleport"]
    assert o[1]["values"][0]["value"] == V("p") and o[4]["values"][0]["value"] == o[3]["values"][0]["value"]
    assert {x["name"] for x in o[1]["values"]} == {"variable", "x", "y", "z", "yaw"}
    o = ops("R: const = 5\n" + ev("p = location(R, R * 2, -R + 1)"))
    assert o[0]["values"][1]["value"] == {"type": "location", "x": 5, "y": 10, "z": -4, "yaw": 0.0, "pitch": 0.0}
    src = "from jmcpy import *\n" + ev("x = 1\np = location(x, 64, x * 2, yaw=x)\nv = vector(x, 1, 0)")
    made = compile_source(src)
    out = decompile(made)
    assert "p = location(x, 64, x * 2, yaw=x)" in out and "v = vector(x, 1, 0)" in out, out
    assert normalize(compile_source(out)) == normalize(made)
    num = {"type": "number", "number": "%math(2+3)"}  # формула без переменных не сворачивается в число
    made["handlers"][0]["operations"] = [{"action": "set_variable_vector", "values": [
        {"name": "variable", "value": V("v")}, *({"name": k, "value": num} for k in "xyz")]}]
    assert normalize(compile_source(decompile(made))) == normalize(made)
    for bad in ("p = location('a', 1, 2)", "p = location(1, 2)", "s: text\np = vector(s, 1, 2)"):
        with raises(CompileError):
            ops(ev(bad))


def test_hints():
    """Ошибка называет подходящее действие."""
    for body, want in (("m = {}\nm.remove_map_key('x')", "variable.remove_map_entry"),
                       ("player.send_mesage('x')", "player.send_message"),
                       ("s = sound('a', volume=x)", "set_sound_volume_action"),
                       ("i = item('stone', count=x)", "set_item_amount")):
        try:
            ops(ev(body))
        except CompileError as e:
            assert want in str(e), e
        else:
            raise AssertionError(body)
    o = ops(ev("m = {}\nm.clear_map()"))
    assert o[1]["action"] == "set_variable_clear_map" and o[1]["values"] == [{"name": "map", "value": V("m")}]


def test_all_errors():
    """Сборка называет все ошибки сразу, каждую один раз."""
    src = "from jmcpy import *\n@event.player_join\ndef f():\n    x.foo()\n    if y.bar():\n        pass\n" \
          "    player.heal(1)\n\ndef g():\n    player.abc(1)\n"
    try:
        compile_source(src)
    except CompileError as e:
        assert [x.node.lineno for x in e.errors] == [4, 5, 10], e
        assert len(str(e).splitlines()) == 3, e
    else:
        raise AssertionError("собралось")


def test_action_result_in_expression():
    """Действие с результатом внутри выражения считается перед инструкцией."""
    o = ops(ev("if variable.locations_distance(a, b) < 2:\n    player.heal(1)"))
    assert acts(o) == ["set_variable_locations_distance", "if_variable_less", "player_heal"], acts(o)
    o = ops(ev("while variable.locations_distance(a, b) > 2:\n    code.wait(1)"))
    assert acts(o)[0] == "repeat_forever" and "set_variable_locations_distance" in acts(o[0]["operations"])


def test_with_target_own_variable():
    """with target.all_... не меняет переменную у каждого игрока: об этом предупреждение."""
    from jmcpy.compiler import Compiler
    for target, body, want in (("all_players", 'game["%player%_x"] = 0', 1), ("all_players", "x = 0", 0),
                               ("killer_player", 'game["%player%_x"] = 0', 0)):
        c = Compiler(ev(f"with target.{target}:\n    {body}\n    player.heal(1)"))
        c.run()
        assert len(c.warnings) == want, (target, body, c.warnings)


def test_find():
    from jmcpy.find import find
    assert find(["send_message"])[0].startswith("player.send_message(*messages: text")
    assert any(x.startswith("value.current_health()") for x in find(["здоровье"]))
    assert find(["player_join"])[0].startswith("@event.player_join")
    assert find(["сообщения", "чат"]) and not find(["нетакогослова"])


def test_values_sugar():
    o = ops(ev("x = l[0]\ny = m['k']\nl[1] = 5\nm['k'] = 2\nl[0] += 1"))
    assert acts(o)[:4] == ["set_variable_get_list_value", "set_variable_get_map_value",
                           "set_variable_set_list_value", "set_variable_set_map_value"]
    assert acts(o)[4:] == ["set_variable_get_list_value", "set_variable_increment", "set_variable_set_list_value"]
    o = ops(ev("a, b = l[0, 1]\nc, d = m['c', 'd']\ne, f = l"))
    assert acts(o) == ["set_variable_get_list_value_multiple", "set_variable_get_map_value",
                       "set_variable_destructure_list"]
    o = ops(ev("x *= 2\nx /= 3\nx %= 4"))
    assert acts(o) == ["set_variable_multiply", "set_variable_divide", "set_variable_remainder"]
    o = ops(ev("x = 'a' if y else 'b'"))
    assert acts(o) == ["if_variable_not_equals", "set_variable_value", "else", "set_variable_value",
                       "set_variable_value"]


def test_loops_sugar():
    o = ops(ev("for _ in range(3):\n    pass\nfor i in range(1, 10, 2):\n    pass\nfor i in range(n):\n    pass"))
    assert o[0]["action"] == "repeat_multi_times"
    assert o[1]["action"] == "repeat_on_range" and o[1]["values"][2]["value"] == {"type": "number", "number": 9}
    assert o[2]["values"][2]["value"]["number"] == "%math(n-1)"
    o = ops(ev("for v in l:\n    pass\nfor i, v in enumerate(l):\n    pass\nfor k, v in m.items():\n    pass"))
    assert acts(o) == ["repeat_for_each_in_list", "repeat_for_each_in_list", "repeat_for_each_map_entry"]


def test_return_values():
    d = compile_source("from jmcpy import *\n@function\ndef sq(n: number):\n    return n * n\n"
                       "@event.player_join\ndef j():\n    x = sq(3)\n    player.send_message(f'{sq(2) + sq(4)}')\n")
    f, j = d["handlers"]
    assert acts(f["operations"]) == ["set_variable_value", "control_return_function"]
    assert f["operations"][0]["values"][0]["value"] == V("__jmcpy_r_sq", "local")
    assert acts(j["operations"]) == ["call_function", "set_variable_value", "call_function", "set_variable_value",
                                     "call_function", "set_variable_value", "player_send_message"]
    assert j["operations"][2]["values"][1]["value"]["values"]


def test_targets():
    a = ops(ev("player.send_message('x', select=target.all_players)"))[0]
    assert a == ops(ev("player.send_message('x', select='all_players')"))[0]
    o = ops(ev("with target.killer_player:\n    player.send_message('x')\n    x = 1"))
    assert o[0]["selection"] == {"type": "killer_player"} and "selection" not in o[1]
    v = ops(ev("x = value.current_health(select=target.victim_player)"))[0]
    assert '"victim_player"' in v["values"][1]["value"]["selection"]
    with raises(CompileError):
        ops(ev("player.send_message('x', select=target.nope)"))



def test_source_in_world():
    src = "from jmcpy import *\n\nBONUS: const = 5  # постоянная\n\n\n@event.player_join\ndef f():\n    # привет\n" \
          "    player.send_message(f'+{BONUS}')\n"
    d = compile_source(src, "main.py", embed_source=True)
    assert all(len(h["custom_data"]) <= 256 for h in d["handlers"])
    assert decompile(d) == src
    d["handlers"][0]["operations"][0]["values"][0]["value"]["values"][0]["text"] = "+6"  # правка в мире
    out = decompile(d)
    assert "# привет" not in out and "__jmcpy_src" not in out and "+6" in out



def test_scope_after_blocks():
    """Строчная переменная, созданная в if, видна после блока, и при разрезе длинной строки тоже."""
    tail = "".join(f"    player.send_message('a{i}')\n" for i in range(40))
    inner = "".join(f"        player.send_message('b{i}')\n" for i in range(30))
    src = ("from jmcpy import *\n@event.player_join\ndef f():\n    if value.current_health() > 5:\n"
           "        found = 1\n" + inner + "    else:\n        found = 0\n" + tail +
           "    player.send_message(f'found={found}')\n")
    d = compile_source(src)
    assert len(d["handlers"]) == 2
    main, hidden = d["handlers"]
    call = [o for o in main["operations"] if o["action"] == "call_function"][0]
    assert '"found"' in json.dumps(call)  # found передаётся в скрытую функцию
    ps = {p["name"]: p for p in hidden["values"][1]["value"]["values"]}
    # пишется в скрытой функции и нужна после - ссылкой; иначе только читается там
    assert ps["found"]["value_type"] == "variable" or "%var_line(found)" in json.dumps(hidden, ensure_ascii=False)
    assert "%var_line(found)" in json.dumps(main, ensure_ascii=False) or "%var_line(found)" in json.dumps(hidden)
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None


def test_wrap_exits_and_refs():
    """Длинная строка с return/break и записью нужных дальше переменных всё равно делится (флаг и ссылки)."""
    body = "".join(f"        x += 1\n        player.send_message(f'{{x}} {i}')\n        if x > {i}:\n"
                   f"            {'break' if i % 2 else 'continue'}\n" for i in range(30))
    src = ("from jmcpy import *\n@event.player_join\ndef f():\n    x = 0\n    for _ in range(3):\n" + body +
           "    if x > 100:\n        return\n    player.send_message(x)\n")
    d = compile_source(src)
    from jmcpy.wrap import handler_width
    assert all(handler_width(h) <= 67 for h in d["handlers"]) and len(d["handlers"]) > 1
    hidden = [h for h in d["handlers"] if h.get("name", "").startswith("player_join.")]
    params = [p for h in hidden for p in h["values"][1]["value"]["values"]]
    assert any(p["name"] == "x" and p["value_type"] == "variable" for p in params)
    assert any(p["name"] == "__jmcpyexit" and p["value_type"] == "variable" for p in params)
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None


def test_classes():
    src = """from jmcpy import *
class Point:
    x = 0
    y = 0
    def __init__(self, x, y=0):
        self.x = x
        self.y = y
    def move(self, dx):
        self.x += dx
    def length(self):
        return sqrt(self.x ** 2 + self.y ** 2)
class Point3(Point):
    z = 0
@event.player_join
def j():
    p = Point(3, 4)
    p.move(1)
    q = Point3(1)
    q.z = 5
    player.send_message(f"{p.length()} {q.x}")
"""
    d = compile_source(src)
    names = [h.get("name") for h in d["handlers"]]
    assert names == ["Point.__init__", "Point.move", "Point.length", None]
    init = d["handlers"][0]
    ps = {x["name"]: x["value"] for x in init["values"]}["parameters"]["values"]
    assert ps[0]["name"] == "self" and ps[0]["value_type"] == "variable"
    j = d["handlers"][3]["operations"]
    assert j[0]["action"] == "set_variable_create_map_from_values"
    args = j[4]["values"][1]["value"]["values"]
    assert args['{"type":"text","text":"y","parsing":"plain"}'] == {}  # необязательный передаётся пустым
    assert args['{"type":"text","text":"self","parsing":"plain"}'] == V("q")
    # в методе поле берётся действием, а не плейсхолдером по ссылке
    ln = d["handlers"][2]["operations"]
    assert ln[0]["action"] == "set_variable_get_map_value" and "%entry" not in json.dumps(ln)
    with raises(CompileError):
        compile_source(src.replace("q = Point3(1)", "q = Point3()"))
    with raises(CompileError):
        compile_source(src.replace("p.move(1)", "p.jump(1)"))
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None



ALL_VALUES = [
    {"type": "text", "text": "a %player% b", "parsing": "plain"},
    {"type": "text", "text": "&aзелёный", "parsing": "legacy"},
    {"type": "text", "text": "<red>к</red>", "parsing": "minimessage"},
    {"type": "text", "text": '{"text":"j"}', "parsing": "json"},
    {"type": "localized_text", "data": '{"translations":{"ru_ru":"Привет","en_us":"Hi"}}'},
    {"type": "number", "number": 5}, {"type": "number", "number": -1.25}, {"type": "number", "number": "%math(a+1)"},
    {"type": "location", "x": 1.5, "y": 64.0, "z": -3.25, "yaw": 90.0, "pitch": -10.0},
    {"type": "vector", "x": 0.0, "y": 1.0, "z": 0.5},
    {"type": "block", "block": "minecraft:oak_stairs[facing=north]"},
    {"type": "sound", "sound": "minecraft:entity.player.levelup", "pitch": 1.5, "volume": 0.5,
     "variation": "2", "source": "PLAYERS"},
    {"type": "sound", "sound": "minecraft:block.note_block.pling", "pitch": 1.0, "volume": 1.0, "variation": "",
     "source": "MASTER"},
    {"type": "potion", "potion": "minecraft:speed", "amplifier": 1, "duration": 200},
    {"type": "particle", "particle_type": "DUST", "count": 3, "first_spread": 0.5, "second_spread": 0.25,
     "x_motion": 0.1, "y_motion": 0.2, "z_motion": 0.3, "color": -65536, "size": 2.0},
    {"type": "particle", "particle_type": "DUST_COLOR_TRANSITION", "count": 1, "first_spread": 0, "second_spread": 0,
     "color": -65536, "to_color": -16776961, "size": 1.0},
    {"type": "particle", "particle_type": "BLOCK", "count": 8, "first_spread": 1, "second_spread": 1,
     "material": "STONE", "x_offset": 1, "y_offset": 0, "z_offset": 0},
    {"type": "particle", "particle_type": "DRAGON_BREATH", "count": 1, "first_spread": 0, "second_spread": 0,
     "burst_impulse": 0.5},
    {"type": "cell", "cell": "slot_1"}, {"type": "cell", "cell": "c", "global": "true", "storage": "s",
                                          "storage_path": "p/q"},
    {"type": "enum", "enum": "ADD"}, {"type": "variable", "variable": "v x", "scope": "save"},
    {"type": "game_value", "game_value": "current_health", "selection": '{"type":"killer_player"}'},
    {"type": "array", "values": [{"type": "number", "number": 1}, {"type": "text", "text": "t", "parsing": "plain"}]},
    {"type": "array", "values": [], "custom_name": "Пустой"},
    {"type": "map", "values": {'{"type":"text","text":"k","parsing":"plain"}': {"type": "number", "number": 2}},
     "custom_name": "Словарь"},
    {"type": "item", "item": "H4sIAAAAAAAA/+NiYOBkYM5MYWDJTcxMZmBNSc1NBQDKqUNgEgAAAA=="},
]


def test_all_value_types():
    """Каждый тип значения сервера со всеми полями проходит JSON -> Python -> JSON без raw()."""
    for v in ALL_VALUES:
        data = {"handlers": [{"type": "event", "event": "player_join", "position": 0, "operations": [
            {"action": "set_variable_value", "values": [{"name": "variable", "value": V("x")},
                                                        {"name": "value", "value": v}]}]}]}
        src = decompile(data)
        assert "raw(" not in src, (v, src)
        back = compile_source(src)
        assert diff(normalize(data), normalize(back)) is None, (v, src, diff(normalize(data), normalize(back)))



def test_optimizer():
    from jmcpy.optimize import optimize
    src = ev("x = 1\nx = x\nx += 2\nx += 3\ny = 2 * 3 + 1\nif x > 1:\n    pass\n"
             "if x > 2:\n    player.send_message('a')\nelse:\n    pass\n"
             "while True:\n    code.wait(1)\n    break\n    player.send_message('мёртвый')\n"
             "return\nplayer.send_message('после return')")
    d = compile_source("from jmcpy import *\n" + src)
    o, st = optimize(d)
    got = acts(o["handlers"][0]["operations"])
    assert got == ["set_variable_value", "set_variable_increment", "set_variable_value", "if_variable_greater",
                   "player_send_message", "repeat_forever", "control_wait", "control_stop_repeat",
                   "control_return_function"], got
    ops_ = o["handlers"][0]["operations"]
    assert ops_[1]["values"][1]["value"] == {"type": "number", "number": 5}
    assert ops_[2]["values"][1]["value"] == {"type": "number", "number": 7}
    assert optimize(o)[0] == o



def calls_of(o, name):
    return [x for x in walk_ops(o) if x["action"] == "call_function"
            and x["values"][0]["value"]["text"] == name]


def walk_ops(o):
    for x in o:
        yield x
        yield from walk_ops(x.get("operations", []))


def test_review_fixes():
    F = "from jmcpy import *\ndef f(a: number):\n    return a\n"
    # elif: у каждого вызова своя временная переменная
    d = compile_source(F + "@event.player_join\ndef j():\n    x = 1\n    if x == 2:\n        pass\n"
                           "    elif f(1) > f(2):\n        pass\n")
    cond = [x for x in walk_ops(d["handlers"][1]["operations"]) if x["action"] == "if_variable_greater"][0]
    assert cond["values"][0]["value"] != cond["values"][1]["value"]
    # elif с полями объекта
    compile_source("from jmcpy import *\nclass P:\n    x = 0\n    y = 0\n@event.player_join\ndef j():\n"
                   "    p = P()\n    if p.x == 5:\n        pass\n    elif p.y == 3:\n        pass\n")
    # тернарный с вызовами: вызывается только одна ветка; цепочка - один вызов
    d = compile_source(F + "@event.player_join\ndef j():\n    x = f(1) if a > 0 else f(2)\n"
                           "    if 0 < f(3) < 10:\n        pass\n")
    o = d["handlers"][1]["operations"]
    assert o[0]["action"] == "if_variable_greater" and len(calls_of(o[:1], "f")) == 1
    assert len(calls_of(o, "f")) == 3
    # постоянные-выражения в f-строке
    o = ops("NEG: const = -5\nMUL: const = 2 * 3\n" + ev("player.send_message(f'{NEG} {MUL}')"))
    assert o[0]["values"][0]["value"]["values"][0]["text"] == "-5 6"
    with raises(CompileError):
        ops("MAX: const = 5\n" + ev("MAX = 6"))
    # имя Python у параметра с param(name=...)
    d = compile_source("from jmcpy import *\ndef g(a: number = param(1, name='Amount')):\n    pass\n"
                       "@event.player_join\ndef j():\n    g(a=3)\n    g(Amount=4)\n")
    for op in d["handlers"][1]["operations"]:
        assert list(op["values"][1]["value"]["values"]) == ['{"type":"text","text":"Amount","parsing":"plain"}']
    with raises(CompileError):
        compile_source("from jmcpy import *\ndef g(a: number = 1):\n    pass\n@event.player_join\n"
                       "def j():\n    g(b=3)\n")
    # %math с ?: и game['k'] - круг без изменений
    data = {"handlers": [{"type": "event", "event": "player_join", "position": 0, "operations": [
        {"action": "set_variable_value", "values": [{"name": "variable", "value": V("y")},
                                                    {"name": "value", "value": {"type": "number",
                                                                               "number": "%math(b>0?%var(k):1)"}}]}]}]}
    assert diff(normalize(data), normalize(compile_source(decompile(data)))) is None
    # исходник в мире при -O
    src = "from jmcpy import *\n# комментарий\n@event.player_join\ndef j():\n    x = 1\n    x += 1\n    x += 2\n"
    d, _ = compile_project([("main.py", src)], embed_source=True, optimize=True)
    assert decompile_split(d) == {"main.py": src}



def test_var_methods():
    src = ev("l = [1, 2]\nl.append_value(5)\nl.append_value(6, 7)\nn = l.get_list_length()\n"
             "game['names'].sort_any_list()")
    o = ops(src)
    assert [x["action"] for x in o] == ["set_variable_create_list", "set_variable_append_value",
                                        "set_variable_append_value", "set_variable_get_list_length",
                                        "set_variable_sort_any_list"]
    d = compile_source("from jmcpy import *\n" + src)
    assert "l.append_value(6, 7)" in decompile(d) and "names.sort_any_list()" in decompile(d)
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None



def test_var_types():
    head = ("from jmcpy import *\nhp: game[number]\nname: save[text]\nprices: game[map]\n"
            "def heal(n: number):\n    pass\n@event.player_join\ndef j():\n")

    def build(body):
        return compile_source(head + "".join("    " + x + "\n" for x in body.split("\n")))

    build("x: number = 5\nx = 6\nx += 1\ny: text = f'{x}'\nhp = x * 2\nname = 'a'\nheal(hp)\nl: list = [1]")
    for bad in ["x: number = 5\nx = 'a'", "s: text = 'a'\ns += 1", "hp = 'a'", "heal(name)", "y = name + 1",
                "x: number = 1\nx: text = 'a'", "game['hp'] = 'a'", "player.teleport(name)", "x: int = f'a'"]:
        with raises(CompileError):
            build(bad)
    with raises(CompileError):
        compile_source("from jmcpy import *\ndef g() -> number:\n    return 'a'\n")
    # ключ типа text / основа типа map - словарь, а не номер в списке
    o = build("k: text = 'a'\nv = prices[k]\nw = prices[hp]")["handlers"][1]["operations"]
    assert [x["action"] for x in o][-2:] == ["set_variable_get_map_value", "set_variable_get_map_value"]



def test_compile_time():
    import os
    src = ("import math\nfrom jmcpy import *\n@compile_time\ndef ring(n):\n"
           "    return [location(i, 64, round(math.sqrt(i), 2)) for i in range(n)]\n"
           "PTS: const = ring(3)\nP: const = {k: v * 2 for k, v in {'a': 1}.items()}\n@event.player_join\ndef j():\n"
           "    player.teleport(PTS[1])\n    x = ring(2)\n    y = P['a']\n"
           "    player.send_message(f'{len(ring(4))}')\n")
    with raises(CompileError):  # по умолчанию выключено
        compile_source(src)
    o = compile_source(src, compile_time=True)["handlers"][0]["operations"]
    assert o[0]["values"][0]["value"] == {"type": "location", "x": 1, "y": 64, "z": 1, "yaw": 0, "pitch": 0} \
        or o[0]["values"][0]["value"]["x"] == 1
    assert len(o[1]["values"][1]["value"]["values"]) == 2
    assert o[2]["values"][1]["value"]["number"] == 2
    assert o[3]["values"][0]["value"]["values"][0]["text"] == "4"
    os.environ["JMCPY_COMPILE_TIME"] = "0"
    try:
        with raises(CompileError):
            compile_source(src, compile_time=True)
    finally:
        del os.environ["JMCPY_COMPILE_TIME"]
    with raises(CompileError):  # аргумент - переменная кода
        compile_source("from jmcpy import *\n@compile_time\ndef f(a):\n    return a\n@event.player_join\n"
                       "def j():\n    y = 1\n    x = f(y)\n", compile_time=True)
    with raises(CompileError):  # значение, которое не записать в мир
        compile_source("from jmcpy import *\n@compile_time\ndef f():\n    return object()\nX: const = f()\n",
                       compile_time=True)


def test_compile_time_review():
    H = "from jmcpy import *\n"

    def ct(src):
        return compile_source(H + src, compile_time=True)["handlers"][-1]["operations"]

    comps = "components={'custom_data': {'t': True, 'b': byte(5), 'f': float32(1.5), 'a': int_array([1, 2])}}"
    o = ct(f"@compile_time\ndef f():\n    return item('stone', {comps})\n@event.player_join\ndef j():\n"
           f"    x = f()\n    y = item('stone', {comps})\n")
    assert o[0]["values"][1]["value"] == o[1]["values"][1]["value"]  # NBT-типы те же
    o = ops("L: const = [1, 2, 3]\nD: const = {'a': 5}\n" + ev("player.send_message(f'{L[0]} {len(L)} {D[\"a\"]}')"))
    assert o[0]["values"][0]["value"]["values"][0]["text"] == "1 3 5"
    o = ct("@compile_time\ndef f():\n    a = array([1], name='L')\n    a.append(2)\n    return a\n"
           "@event.player_join\ndef j():\n    x = f()\n")
    assert len(o[0]["values"][1]["value"]["values"]) == 2
    for bad in ["@compile_time\ndef f():\n    return sqrt(16)\nX: const = f()\n",       # формула сервера, не Python
                "N: const = 4\n@compile_time\ndef f(n):\n    return n\ndef g(N: number):\n    x = f(N)\n"]:
        with raises(CompileError):
            compile_source(H + bad, compile_time=True)
    # флаг не ломает файлы без @compile_time
    compile_source(H + "hp: game\nX: const = hp\nclass P:\n    a = 0\nY: const = P()\n@event.player_join\ndef j():\n"
                   "    y = X\n", compile_time=True)


def test_legacy_exports():
    """Старые выгрузки: текст без parsing (= legacy), is_inverted строкой, conditional строкой, позиция 0.0."""
    msg = {"action": "player_send_message", "values": [{"name": "messages", "value": {
        "type": "array", "values": [{"type": "text", "text": "&aПривет"}]}}]}
    cond = {"action": "if_variable_equals", "is_inverted": "true", "values": [
        {"name": "value", "value": V("x")}, {"name": "compare", "value": {"type": "array", "values": [
            {"type": "number", "number": 1}]}}], "operations": [msg]}
    sel = {"action": "select_player_by_conditional", "conditional": {"action": "if_player_is_sneaking",
                                                                      "is_inverted": "false"}, "values": []}
    d = {"handlers": [{"type": "event", "event": "player_join", "position": 0.0, "operations": [cond, sel]}]}
    src = decompile(d)
    assert "raw(" not in src and "action(" not in src, src
    assert "if not x == 1:" in src
    assert diff(normalize(d), normalize(compile_source(src))) is None
    # is_inverted: "false" - не инверсия (как читает сервер)
    d2 = {"handlers": [{"type": "event", "event": "player_join", "position": 0,
                        "operations": [dict(cond, is_inverted="false")]}]}
    assert "if x == 1:" in decompile(d2)


def test_update_properties():
    from jmcpy.update import read_properties
    t = ("creative_plus.action.a.name=\\u00A7a\u041f\\: x\ncreative_plus.action.b.name = x \\\n    y\n"
         "# c\nother.x=1\n")
    assert read_properties(t) == {"action.a.name": "\u00a7a\u041f: x", "action.b.name": "x y"}
    t2 = ("\ufeffcreative_plus.action.k\ncreative_plus.action.c = \\ lead \ncreative_plus.action.e=\\uD83D\\uDE00\n"
          "creative_plus.action.d=x\u2028y\n")
    assert read_properties(t2) == {"action.k": "", "action.c": " lead ", "action.e": "\U0001F600",
                                   "action.d": "x\u2028y"}



def test_review_fixes_2():
    from jmcpy.compiler import compile_project
    from jmcpy.decompiler import decompile_split
    F = "from jmcpy import *\ndef f():\n    return 5\n@event.player_join\ndef j():\n    ok = 0\n"
    # цепочка с вызовом внутри and: вызов один и только под if ok == 1
    o = compile_source(F + "    if ok == 1 and 0 < f() < 10:\n        pass\n")["handlers"][1]["operations"]
    assert not any(x["action"] == "call_function" for x in o)  # не до if ok == 1
    assert len(calls_of(o, "f")) == 1
    # (a or b) and (c or d) ...: размер растёт линейно
    sizes = []
    for n in (3, 6):
        cond = " and ".join(f"(a{i} == 1 or b{i} == 1)" for i in range(n))
        o = compile_source(F + f"    if {cond}:\n        pass\n")["handlers"][1]["operations"]
        sizes.append(len(list(walk_ops(o))))
    assert sizes[1] < sizes[0] * 3
    # строчная/параметр x - не игровая x того же имени
    compile_source("from jmcpy import *\nx: game[number]\n@event.player_join\ndef j():\n    x: line\n    x = 'a'\n")
    compile_source("from jmcpy import *\nhp: game[number]\ndef f(hp: text):\n    hp = 'abc'\n")
    # параметр text не делает l[i] словарём (декомпилированный код собирается как был)
    d = compile_source("from jmcpy import *\ndef f(idx: text):\n    x = variable.get_list_value([1, 2], idx)\n")
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None
    # постоянные: текст-выражение и ссылка на себя
    o = ops("S: const = 'a' + 'b'\n" + ev("x = S"))
    assert o[0]["values"][1]["value"]["text"] == "ab"
    with raises(CompileError):
        ops("A: const = B\nB: const = A\n" + ev("x = A"))
    # метод класса у переменной без типа
    with raises(CompileError):
        compile_source("from jmcpy import *\nclass C:\n    n = 0\n    def log(self):\n        pass\n"
                       "@event.player_join\ndef j():\n    for c in game['q']:\n        c.log()\n")

    def world(*ops_):
        return {"handlers": [{"type": "event", "event": "player_join", "position": 0, "operations": list(ops_)}]}

    def setx(v):
        return {"action": "set_variable_value", "values": [{"name": "variable", "value": V("x")},
                                                           {"name": "value", "value": v}]}

    # %math из одних чисел, 1_000, NaN/Infinity - круг без изменений
    for d in (world(setx({"type": "text", "text": "a %math(2*3)", "parsing": "plain"})),
              world(setx({"type": "number", "number": "1_000"})),
              world(setx({"type": "number", "number": float("nan")})),
              world(setx({"type": "number", "number": float("-inf")}))):
        assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None
    # файлы с одинаковым именем в разном регистре не теряются
    fn = [{"type": "function", "name": n, "position": 0, "values": [], "operations": []}
          for n in ("foo.a", "Foo.b", "Foo_2.c")]
    assert len({k.lower() for k in decompile_split({"handlers": fn})}) == 3
    # путь из мира вне папки - исходник не берётся
    d, _ = compile_project([("../escaped.py", "from jmcpy import *\n@event.player_join\ndef j():\n    x = 1\n")],
                           embed_source=True)
    assert all(".." not in k for k in decompile_split(d))


def test_review9_fixes():
    from jmcpy.optimize import optimize
    F = "from jmcpy import *\ndef f():\n    return 1\n@event.player_join\ndef j():\n"
    # l[f()] += f(): индекс, чтение элемента, потом правая часть (как в Python)
    o = compile_source(F + "    l = [1]\n    l[f()] += f()\n")["handlers"][-1]["operations"]
    acts = [x["action"] for x in o]
    assert acts.index("set_variable_get_list_value") < acts.index("call_function", acts.index("set_variable_get_list_value")), acts
    # оптимизатор не склеивает прибавления к имени с плейсхолдером (каждое обращение - своя переменная)
    inc = {"action": "set_variable_increment", "values": [
        {"name": "variable", "value": V("x%random(1,9)%", "game")},
        {"name": "number", "value": {"type": "number", "number": 1}}]}
    d = {"handlers": [{"type": "event", "event": "player_join", "position": 0, "operations": [inc, inc]}]}
    assert len(optimize(d)[0]["handlers"][0]["operations"]) == 2
    # number(...) - не конструктор: понятная ошибка, а не сбой
    with raises(CompileError):
        compile_source(F + "    x = number(5)\n")


def test_scope_attrs_and_return_types():
    # local.x - то же, что local["x"]; декомпилятор пишет точку для занятых имён
    a = compile_source("from jmcpy import *\n@event.player_join\ndef j():\n    local.item = 1\n    game.v += 2\n")
    b = compile_source("from jmcpy import *\n@event.player_join\ndef j():\n    local['item'] = 1\n    game['v'] += 2\n")
    assert a == b
    src = decompile(a)
    assert "local.item = 1" in src, src
    # тип результата функции выводится, если все return одного типа
    d = compile_source("from jmcpy import *\ndef f(x: number):\n    return x * 2\n"
                       "def g(x: number):\n    if x:\n        return 1\n    return 'a'\n"
                       "@event.player_join\ndef j():\n    player.send_message(f'{f(1)} {g(1)}')\n")
    out = decompile(d)
    assert "def f(x: number) -> number:" in out and "def g(x: number):" in out, out
    assert diff(normalize(compile_source(out)), normalize(d)) is None


def test_aliases():
    # объявление с другим именем: kills: game["%player%_kills"]
    a = compile_source("""from jmcpy import *
kills: game["%player%_kills"]
teamId: local
score: game[f"team{teamId}$score"]
@event.player_join
def j():
    tmp: local["временное имя"] = 1
    kills += 1
    if kills > 3:
        player.send_message(f"{kills} {score} {tmp}")
    score = [1]
def f(kills: number):
    player.send_message(f"{kills}")
def g():
    kills: local
    kills = 2
""")
    b = compile_source("""from jmcpy import *
teamId: local
@event.player_join
def j():
    local["временное имя"] = 1
    game["%player%_kills"] += 1
    if game["%player%_kills"] > 3:
        player.send_message(f"{game['%player%_kills']} {game[f'team{teamId}$score']} {local['временное имя']}")
    game[f"team{teamId}$score"] = [1]
def f(kills: number):
    player.send_message(f"{kills}")
def g():
    local["kills"] = 2
""")
    assert diff(normalize(a), normalize(b)) is None
    try:
        compile_source("from jmcpy import *\ndef f(x: number):\n    x: game['y']\n    x = 1\n")
        raise AssertionError("параметр и псевдоним с одним именем должны давать ошибку")
    except CompileError:
        pass
    for bad in ('from jmcpy import *\nk: game["a b"]\ndef k():\n    pass\n',
                'from jmcpy import *\nk: game["a b"]\nk = 5\n'):
        try:
            compile_source(bad)
            raise AssertionError("короткое имя совпало с функцией или постоянной без ошибки")
        except CompileError:
            pass
    # декомпилятор заводит объявления для повторяющихся имён
    out = decompile(b)
    assert "kills_2: game[f'%player%_kills']" in out and "score: game[f'team{local.teamId}$score']" in out, out
    assert "kills_2 += 1" in out, out  # имя kills уже занято
    assert diff(normalize(compile_source(out)), normalize(b)) is None


def test_global():
    a = compile_source("from jmcpy import *\nx: game\nk: save[f'a b']\ndef f(n: number):\n"
                       "    global x, k\n    x = n\n    k += 1\n")
    b = compile_source("from jmcpy import *\nx: game\ndef f(n: number):\n    x = n\n    save['a b'] += 1\n")
    assert a == b
    try:
        compile_source("from jmcpy import *\ndef f():\n    global y\n    y = 1\n")
        raise AssertionError("global без объявления должен давать ошибку")
    except CompileError:
        pass
    out = decompile(b)
    assert "    global x\n" in out, out


def test_split_levels():
    src = """from jmcpy import *
@event.player_join
def j():
    shop_buy(1)
@function("shop$buy")
def shop_buy(n: number):
    player.send_message(f"{n}")
@function("shop$sell")
def shop_sell():
    shop_buy(2)
@process
def tick():
    code.wait(1)
"""
    d = compile_source(src)
    each = decompile_split(d)
    assert sorted(each) == ["events/player_join.py", "functions/shop_buy.py", "functions/shop_sell.py",
                            "processes/tick.py"], sorted(each)
    assert "from .shop_buy import shop_buy" in each["functions/shop_sell.py"]
    group = decompile_split(d, split="group")
    assert sorted(group) == ["events.py", "processes.py", "shop.py"], sorted(group)
    for files in (each, group):
        back, _ = compile_project(list(files.items()))
        assert diff(normalize(back), normalize(d)) is None


def test_const_enum_inline():
    H = "from jmcpy import *\n"
    J = "@event.player_join\ndef j():\n"

    def body(*files):
        d, w = compile_project([(f"{n}.py", H + s) for n, s in files])
        return [h for h in d["handlers"] if h["type"] == "event"][0]["operations"], w

    def same(a, b):
        assert a == b, (a, b)

    # постоянные видны в другом файле через импорт
    with raises(CompileError):
        ops("MAX: const[text] = 5\n" + ev("x = MAX"))
    assert body(("a", "MAX: const = 5\nTWO: const = MAX * 2\n"),
                ("b", "from .a import MAX, TWO as T\nL: const = [MAX, T]\n" + J + "    x = MAX\n    y = L[1]\n"))[0] \
        == ops(ev("x = 5\ny = 10"))

    # перечисление простых значений
    team = "class Team(Enum):\n    RED = 'red'\n    BLUE = 'blue'\n"
    same(ops(team + ev("t = Team.RED\nif t == Team['BLUE']:\n    x = Team.RED.name\nfor a in Team:\n    y = a")),
         ops(ev("t = 'red'\nif t == 'blue':\n    x = 'RED'\nfor a in ['red', 'blue']:\n    y = a")))
    same(ops("class N(Enum):\n    A = auto()\n    B = auto()\n" + ev("x = N.B\ny = len(N)")), ops(ev("x = 2\ny = 2")))
    assert ops(team + ev("k = 'RED'\nx = Team[k]"))[1]["action"] == "set_variable_get_map_value"
    for bad in ("x = Team.GREEN", "Team.RED = 1", "x = Team('red')"):
        with raises(CompileError):
            ops(team + ev(bad))

    # перечисление объектов класса, в том числе из другого файла
    gun = ("class Gun:\n    ammo = 10\n    def __init__(self, title, damage):\n        self.title = title\n"
           "        self.damage = damage\n    def shoot(self, n):\n        return self.damage * n\n"
           "    def reload(self):\n        self.ammo = 5\n"
           "class Guns(Enum):\n    PISTOL = Gun('A', 5)\n    RIFLE = Gun('B', damage=7)\n")
    o, w = body(("a", gun), ("b", J + "    x = Guns.RIFLE.damage\n    g = Guns.PISTOL\n    g.ammo -= 1\n"
                                      "    y = Guns.PISTOL.shoot(2)\n    Guns.PISTOL.reload()\n"))
    assert o[:2] == ops(ev("x = 7\ng = {'ammo': 10, 'title': 'A', 'damage': 5}")), o[:2]
    assert len(w) == 1 and "reload" in w[0]
    with raises(CompileError):
        body(("a", gun + J + "    Guns.PISTOL.ammo = 1\n"))

    # @inline: выражение, действия, ранний return, имена не пересекаются, из другого файла
    same(ops("@inline\ndef fn(x):\n    return x * 2\n" + ev("a = 1\nb = fn(a) + 1\nif fn(a) > 3:\n    c = fn(2)")),
         ops(ev("a = 1\nb = a * 2 + 1\nif a * 2 > 3:\n    c = 4")))
    same(ops("@inline\ndef fn(n):\n    t = n + 1\n    player.send_message(f'{t}')\n" + ev("t = 7\nfn(t)")),
         ops(ev("t = 7\nfn_t = t + 1\nplayer.send_message(f'{fn_t}')")))
    same(ops("@inline\ndef fn(x):\n    if x > 0:\n        return 1\n    return 2\n" + ev("a = 1\nb = fn(a)\nc = fn(-1)")),
         ops(ev("a = 1\nif a > 0:\n    fn_result = 1\nelse:\n    fn_result = 2\nb = fn_result\nc = 2")))
    o, _ = body(("a", "hp: game\nLIM: const = 9\n@inline\ndef low():\n    return hp < LIM\n"),
                ("b", J + "    hp = 1\n    LIM = 2\n    if low():\n        x = 1\n"))
    assert o == ops(ev("hp = 1\nLIM = 2\nif game['hp'] < 9:\n    x = 1"))
    d = compile_source(H + "@inline\ndef fn():\n    code.wait(1)\n" + J + "    fn()\n")
    assert len(d["handlers"]) == 1
    for bad in ("@inline\ndef fn():\n    fn()\n", "@inline\ndef fn():\n    for i in range(3):\n        return i\n"):
        with raises(CompileError):
            ops(bad + ev("x = 1\nfn()"))

    # метод @inline меняет сам объект
    same(ops("class P:\n    hp = 5\n    @inline\n    def hurt(self, n):\n        self.hp -= n\n" + ev("p = P()\np.hurt(2)")),
         ops(ev("p = {'hp': 5}\np['hp'] -= 2")))


def test_inline_item():
    sword = ("@inline\ndef sword(n, lvl=1):\n    s = item('diamond_sword')\n    s.set_item_name(text(f'&bМеч {lvl}', 'legacy'))\n"
             "    s.set_item_amount(n)\n    s.add_item_enchantment('sharpness', lvl + 1)\n"
             "    s.set_item_component('food', '{nutrition:3,saturation:1.5f}')\n    return s\n")
    ready = ("item('diamond_sword', count=2, name='&bМеч 4', enchantments={'sharpness': 5}, "
             "components={'food': {'nutrition': 3, 'saturation': float32(1.5)}})")
    assert ops(sword + ev("player.give_items(sword(2, 4))")) == ops(ev(f"player.give_items({ready})"))
    assert ops(sword + "S: const = sword(2, lvl=4)\n" + ev("x = S")) == ops(ev(f"x = {ready}"))
    o = ops(sword + ev("n = value.current_health()\nplayer.give_items(sword(n))"))  # количество известно только серверу
    assert [x["action"] for x in o][1:] == [
        "set_variable_value", "set_variable_set_item_amount", "set_variable_add_item_enchantment",
        "set_variable_set_item_component", "player_give_items"], o
    for bad in ("{a:", "{a:1,b}", "[1,'a']", "{a:1} x"):
        with raises(ValueError):
            itemfold.parse_snbt(bad)
    assert itemfold.parse_snbt("{a:[I;1,2],'b c':\"x\",d:{e:[1b,2b]},f:true,g:-1.5,h:[]}")["g"] == -1.5


def test_list_dict_literals():
    """[] и {} - списки и словари: пустые, вложенные, с переменными, в аргументах и циклах."""
    o = ops(ev("a = []\nb = {}\nx = 1\nc = [x, 'два', [3, 4], {'k': x}]\nd = {'a': [1, 2], 'b': {'c': 1}, 3: 'x'}"))
    assert [z["action"].removeprefix("set_variable_") for z in o] == [
        "create_list", "create_map", "value", "create_map_from_values", "create_list", "value"]
    assert ops(ev("x = [f'{x}']"))[-1]["action"] == "set_variable_value"  # через временную
    v = [{y["name"]: y["value"] for y in z["values"]} for z in o]
    assert [t["type"] for t in v[4]["values"]["values"]] == ["variable", "text", "array", "variable"]
    assert [t["type"] for t in v[5]["value"]["values"].values()] == ["array", "map", "text"]
    assert ops(ev("l = []\nl.append_value(5)\nl = l\nfor i in []:\n    x = i"))
    src = "from jmcpy import *\n@event.player_join\ndef j():\n    a = [[], {}]\n    b = {'x': [], 'y': {}}\n    a[0] = {}\n"
    d = compile_source(src)
    assert diff(normalize(d), normalize(compile_source(decompile(d)))) is None


def test_list_create():
    """[..] и {..} вычисляют содержимое (действия создания), list(..) и map(..) - готовое значение."""
    def acts(code):
        return [o["action"].removeprefix("set_variable_") for o in ops(ev(code))]

    assert ops(ev("x = []")) == ops(ev("x = variable.create_list()"))
    assert ops(ev("x = {}")) == ops(ev("x = variable.create_map()"))
    assert acts("x = [a, 2]") == ["create_list"] and acts("x = {'k': a}") == ["create_map_from_values"]
    assert acts("x = list([a, 2])") == acts("x = map({'k': a})") == ["value"]
    assert ops(ev("x = array([a], name='n')")) == ops(ev("x = list([a], name='n')"))
    assert acts("x = [x, 1]") == ["create_list", "value"]  # сначала во временную: x ещё нужна
    assert acts("x = [" + ", ".join(f"v{i}" for i in range(30)) + "]") == ["create_list", "append_value"]
    assert acts("l.append_value([a, 1])") == ["create_list", "append_value"]  # вложенный тоже вычисляется
    for code in ("x = []", "x = {}", "x = list([])", "x = map({})", "x = [a, 2]", "x = list([a, [a]])",
                 "x = {'k': a, b: 1}", "x = map({'k': [a]})", "x = [1, 2]", "x = list([1, 2])", "x = [[1], [2]]"):
        d = compile_source(ev(code) if "import" in ev(code) else "from jmcpy import *\n" + ev(code))
        assert code in decompile(d), (code, decompile(d))
    # разные записи пустого списка из игры
    w = compile_source("from jmcpy import *\n" + ev("x = variable.list.create_list(values=[])"))
    assert "x = []" in decompile(w) and diff(normalize(w), normalize(compile_source(decompile(w)))) is None


def test_python_globals():
    """kills = 0 вверху файла - игровая переменная; в функции её меняют через global."""
    H = "from jmcpy import *\n"
    J = "@event.player_join\ndef j():\n"
    G = "kills = 0\nlimit: number = 5\na, b = 1, [2]\nstats = {}\n"
    d = compile_source(H + G + J + "    global kills\n    kills += limit\n    k = kills\n    x = stats[k]\n")
    same = compile_source(H + "kills: game\nlimit: game\na: game\nb: game\nstats: game[map]\n" + J
                          + "    kills += limit\n    k = kills\n    x = stats[k]\n"
                          "@event.world_start\ndef s():\n    kills = 0\n    limit = 5\n    a = 1\n    b = [2]\n    stats = {}\n")
    assert diff(normalize(d), normalize(same)) is None
    # свой world_start: начальные значения - перед его кодом, в том числе из других файлов
    d, _ = compile_project([("a.py", H + "n = 1\n@event.world_start\ndef s():\n    x = n\n"),
                            ("b.py", H + "m: game = 2\nq: game['имя q'] = 3\n")])
    assert len(d["handlers"]) == 1 and d["handlers"][0]["operations"] == ops(
        ev("game.n = 1\ngame.m = 2\ngame['имя q'] = 3\nx = game.n"))
    # без global присваивание создаёт строчную переменную; параметр и `x: game` в функции - без предупреждения
    d, w = compile_project([("a.py", H + G + J + "    kills = 5\ndef f(kills):\n    kills += 1\n"
                                     "def g():\n    kills: game\n    kills = 1\n")])
    scopes = [h["operations"][0]["values"][0]["value"]["scope"] for h in d["handlers"][:3]]
    assert scopes == ["line", "line", "game"] and len(w) == 1 and "global kills" in w[0], (scopes, w)
    # объекты
    c = "class B:\n    hp = 5\n    def hit(self):\n        self.hp -= 1\nboss = B()\n"
    compile_source(H + c + J + "    boss.hit()\n    x = boss.hp\n")
    d = compile_source(H + G + J + "    kills += 1\n")  # без global: другого смысла у этой записи нет
    assert '"scope": "game"' in json.dumps([h for h in d["handlers"] if h.get("event") == "player_join"])
    for bad in ("k: save = 0\n", "k: game['%player%_x'] = 0\n", "k = 0\nk = 1\n",
                "text = 0\n", "f = 0\ndef f():\n    pass\n", "a, b = 1\n"):
        with raises(CompileError):
            compile_source(H + bad)


def test_local_in_functions():
    """Декомпиляция: local объявляются внутри функций, game и save - вверху файла."""
    src = """from jmcpy import *

total: save
points: game[f'team{local.n}$points']
score: game[f'%player%_score']
hp: game[f'a{k}_hp']

@event.player.join
def on_player_join():
    global points, total, score
    n: local
    tmp: local[f'имя tmp']

    n = 1
    tmp = 1
    tmp += 1
    local.team = n
    points = 5
    points += n
    total += 1
    score = 1
    local.speed = 2
    score = local.speed * 2 + 1
    score = local.speed * 3

def f(k: any):
    global hp, score
    hp = 1
    hp += 1
    score = 2
"""
    d = compile_source(src)
    out = decompile(d)
    assert out.strip() == src.strip(), out
    assert diff(normalize(compile_source(out)), normalize(d)) is None


def test_enum_strings():
    """Вариант аргумента - строка; о неизвестном варианте - предупреждение с похожими."""
    H = "from jmcpy import *\n"
    call_ = "    player.communication.send_message('x', merging={})\n"
    src = H + "\n@event.player.join\ndef on_player_join():\n" + call_.format("'SPACES'")
    d, w = compile_project([("a.py", src)])
    assert not w and decompile(d).strip() == src.strip(), decompile(d)
    assert d == compile_source(src.replace("'SPACES'", "enums.merging.SPACES"))
    d, w = compile_project([("a.py", src.replace("SPACES", "SPASES"))])
    assert len(w) == 1 and "'SPACES'" in w[0], w
    assert d["handlers"][0]["operations"][0]["values"][-1]["value"]["enum"] == "SPASES"


def test_skip():
    """_ - пустой предмет в аргументе-предмете, пропущенный элемент в остальных списках."""
    src = """from jmcpy import *

@event.player.join
def on_player_join():
    player.inventory_menus.expand_inventory_menu(item('stone'), _, _, None, item('dirt'))
    player.item_management.set_equipment(item("air"), slot='HEAD')
    x = [_, 1, item("air"), _, 2]
"""
    d = compile_source(src)
    got = d["handlers"][0]["operations"]
    cells = got[0]["values"][0]["value"]["values"]
    air = ops(ev("x = item('air')"))[0]["values"][1]["value"]
    assert cells[1] == cells[2] == air and cells[3] == {}, cells
    assert got[2]["values"][1]["value"]["values"][0] == {}
    assert decompile(d).strip() == src.strip(), decompile(d)
    assert ops(ev("player.set_equipment(_, slot='HEAD')")) == ops(ev("player.set_equipment(item('air'), slot='HEAD')"))


def fails(src, part):
    try:
        compile_project(src if isinstance(src, list) else [("a.py", "from jmcpy import *\n" + src)])
    except CompileError as e:
        assert part in str(e), e
        return
    raise AssertionError(f"собралось: {src}")


def project(*files):
    return compile_project([(n, "from jmcpy import *\n" + s) for n, s in files])[0]["handlers"]


def names(xs):
    return [o["action"] for o in xs]


def said(xs):
    """Тексты всех сообщений по порядку."""
    out = []
    for o in xs:
        if o["action"] == "player_send_message":
            out += [v.get("text", v) for v in o["values"][0]["value"]["values"]]
        out += said(o.get("operations", []))
    return out


def test_order_and_flags():
    """Порядок вызовов, известные при сборке условия, значение класса из самой переменной."""
    up = "def up() -> number:\n    return 1\ndef go(n: number) -> number:\n    return n\n"
    src = up + ev("if up() < go(5) < 3:\n    player.send_message('a')")
    calls = [o["values"][0]["value"]["text"] for o in project(("a.py", src))[-1]["operations"]
             if o["action"] == "call_function"]
    assert calls[:2] == ["up", "go"], calls
    src = "DEBUG: const = False\nON: const = True\n"
    got = ops(src + ev("x = 1 if DEBUG else 2\ny = ON and k\nplayer.send_message(f'{ON}')"))
    assert got[0]["values"][1]["value"]["number"] == 2 and said(got) == ["1"], got
    src = "class P:\n    x: number = 0\n    y: number = 0\n" + ev("p = P(1, 2)\np = P(p.y, p.x)")
    got = ops(src)
    assert got[-1]["values"][1]["value"]["variable"].startswith("__jmcpy"), got[-1]
    fails("class P:\n    x: number = 0\n" + ev("p = P(1, x=2)"), "дважды")
    fails("class A(B):\n    x: number = 0\nclass B(A):\n    y: number = 0\n" + ev("pass"), "сам себя")


def test_plural_list():
    """send_message([a, b]) - два значения; append_value([1, 2]) - один список."""
    assert ops(ev("player.send_message(['a', 'b'])")) == ops(ev("player.send_message('a', 'b')"))
    d = compile_source("from jmcpy import *\n" + ev("x = []\nx.append_value([1, 2])"))
    v = d["handlers"][0]["operations"][1]["values"][-1]["value"]["values"]
    assert len(v) == 1 and v[0]["type"] == "array", v
    assert compile_source(decompile(d)) == d


def test_bad_values():
    for body, part in (("x = 1e999", "слишком большое"), ("h(1, a=2)", "дважды"),
                       ("x = raw({'a': b'1'})", "JSON")):
        fails("def h(a: number):\n    pass\n" + ev(body), part)
    fails("def h(a=param(g(), type='number')):\n    pass\ndef g() -> number:\n    return 1\n", "")
    fails("x: game\nx: save\n" + ev("pass"), "уже объявлена")
    deep = "+".join(["1"] * 5000)
    fails(f"X: const = {deep}\n" + ev("y = X"), "")


def test_math_names():
    """PI и E - числа, пока в обработчике нет своей переменной."""
    got = ops(ev("x = E\nplayer.send_message(f'{PI}')"))
    assert got[0]["values"][1]["value"]["number"] == "%math(E)" and said(got) == ["%math(PI)"], got
    got = ops(ev("E = 5\nx = E + 1"))
    assert got[1]["values"][1]["value"]["number"] == "%math(%var_line(E)+1)", got
    d = compile_source("from jmcpy import *\n" + ev("line.E = 1\nline.PI = 2\nx = line.E"))
    assert compile_source(decompile(d)) == d


def test_inline_text():
    """Текст с плейсхолдером при сборке не сравнивается и не измеряется; имена в нём - имена тела."""
    got = ops("N: const = '%player%'\n" + ev("if N == 'Steve':\n    player.send_message('a')"))
    assert got[0]["action"].startswith("if_"), got
    fails("N: const = '%player%'\n" + ev("x = len(N)"), "len")
    src = "@inline\ndef g(a):\n    player.send_message('<%var_line(a)>')\n"
    assert said(ops(src + ev("g(q)"))) == ["<%var_line(q)>"]
    assert said(ops(src + ev("g(5)"))) == ["<5>"]
    fails("@inline\ndef g(a):\n    player.send_message('%math(a+1)')\n" + ev("g(q)"), "f-строку")
    assert said(ops("L: const = 10 / 2\nS: const = 0.00001\n" + ev("player.send_message(f'{L}', f'{S}')"))) \
        == ["5", "0.00001"]


def test_inline_args():
    """Порядок вызова, своя копия значения рядом с var, имя результата, тип результата."""
    def of(body, src=""):
        return ops(src + ev(body))
    up = "def p() -> number:\n    return 1\ndef q() -> number:\n    return 2\n" \
         "@inline\ndef h(a, b):\n    player.send_message(f'{a}{b}')\n"
    got = [o["values"][0]["value"]["text"] for o in project(("a.py", up + ev("h(b=p(), a=q())")))[-1]["operations"]
           if o["action"] == "call_function"]
    assert got == ["p", "q"], got
    got = of("h(x, x)", "@inline\ndef h(a, out: var):\n    out += 1\n    out += a\n")
    assert names(got)[0] == "set_variable_value" and got[2]["values"][1]["value"]["variable"] != "x", got
    fails("@inline\ndef h(m: number) -> text:\n    return 5\n" + ev("x = h(1)"), "нужен text")
    chain = "@inline\ndef f0(a):\n    r = a + 1\n    r += 1\n    return r\n" + "".join(
        f"@inline\ndef f{i}(a):\n    r = f{i - 1}(a) + 1\n    return r\n" for i in range(1, 16))
    t = time.perf_counter()
    of("x = f15(y)", chain)
    assert time.perf_counter() - t < 2


def test_imports():
    """Постоянная берётся из своего файла, в том числе через третий; опечатка - ошибка."""
    main = "from .config import MAX\n" + ev("x = MAX")
    hs = project(("arena/config.py", "MAX: const = 1\n"), ("arena/main.py", main),
                 ("lobby/config.py", "MAX: const = 2\n"), ("lobby/main.py", main))
    assert [h["operations"][0]["values"][1]["value"]["number"] for h in hs] == [1, 2]
    hs = project(("a.py", "MAX: const = 3\n"), ("b.py", "from .a import MAX\n"),
                 ("c.py", "from .b import MAX as M\n" + ev("x = M")))
    assert hs[0]["operations"][0]["values"][1]["value"]["number"] == 3
    fails([("config.py", "from jmcpy import *\nMAX: const = 1\n"), ("m.py", "from .config import MAXX\n")], "MAXX")


def test_text_modes():
    """Текст читается по config(text=...) того файла, где он написан."""
    show = "@inline\ndef show(t):\n    player.send_message(t)\n"
    v = project(("a.py", "config(text='legacy')\n" + ev("show('&aHi')")), ("b.py", show))[0]["operations"]
    assert v[0]["values"][0]["value"]["values"][0] == {"type": "text", "text": "&aHi", "parsing": "legacy"}, v
    v = project(("a.py", "config(text='legacy')\nT: const = '&aHi'\n"),
                ("b.py", "from .a import T\n" + ev("player.send_message(T)")))[0]["operations"]
    assert v[0]["values"][0]["value"]["values"][0]["parsing"] == "legacy", v


def test_item_errors():
    """Неподходящие данные предмета остаются действием, а не ломают сборку."""
    src = "@inline\ndef it():\n    r = item('bread')\n    r.set_item_component('food', '{}')\n    return r\n"
    for data in ("{nutrition:300b}", "{nutrition:3000000000}"):
        ops(src.replace("{}", data) + ev("x = it()"))


def test_wrap_names():
    """Переменная с составным именем и блоки controller при разбиении длинной строки."""
    from jmcpy.wrap import WIDEST, width
    many = "".join(f"player.send_message('{i}')\n" for i in range(80))
    hs = project(("a.py", ev("line['x1'] = 5\ni = 1\n" + many + "player.send_message(f\"{line[f'x{i}']}\")")))
    moved = [h for h in hs if h["type"] == "function" and "x1" in json.dumps(h["operations"])]
    assert all("x1" in json.dumps(h["values"]) for h in moved), moved
    hs = project(("a.py", ev("with controller.measure_time('t'):\n" + "".join(
        "    " + x + "\n" for x in many.splitlines()))))
    assert all(width(h["operations"]) <= WIDEST for h in hs)


def test_foreign_source():
    """Испорченный исходник в чужом мире не мешает переводу; опасные пути отклоняются."""
    from jmcpy.embed import safe_path
    assert safe_path("events/player_join.py")
    for p in ("a?.py", "a|b.py", "dir./a.py", "aux .py", ".git/a.py", "../a.py"):
        assert not safe_path(p), p


def world(*handlers):
    return {"handlers": [dict(h, position=i) for i, h in enumerate(handlers)]}


def func(nm, body=(), params=None):
    vals = [] if params is None else [{"name": "parameters", "value": {"type": "array", "values": params}}]
    return {"type": "function", "name": nm, "values": vals, "operations": list(body)}


def op(action, **values):
    return {"action": action, "values": [{"name": k, "value": v} for k, v in values.items()]}


def txt(s):
    return {"type": "text", "text": s, "parsing": "plain"}


def test_odd_worlds():
    """Редкое в чужих мирах: перевод собирается в тот же мир."""
    def par(nm, **kw):
        return dict({"type": "parameter", "type_key": "singular", "name": nm, "value_type": "any",
                     "is_required": "true", "default_value": "{}", "slot": 0, "description_slot": 9}, **kw)
    x, num = V("x"), {"type": "number", "number": 1}
    result = op("set_variable_value", variable=V("__jmcpy_r_f", "local"), value={"type": "array", "values": [num]})
    args = {"type": "map", "values": {json.dumps(txt("a")): num}}
    length = {"type": "number", "number": "%length(x)"}
    event = {"type": "event", "event": "player_join"}
    cases = [
        world(func("f", params=[par("\uff58"), par("x\u00b2", slot=1, description_slot=10)])),
        world(func("x\u00b2"), dict(event, operations=[op("call_function", function_name=txt("x\u00b2"))])),
        world(func("f", [result, op("control_return_function")])),
        world(func("f", params=[par("a", value_type="?")]),
              dict(event, operations=[op("call_function", function_name=txt("f"), args=args)])),
        world(dict(event, operations=[op("call_function", function_name=length)])),
        world(dict(event, operations=[op("set_variable_multiply", variable=x, value={"type": "array", "values": [
            x, txt("5")]})])),
        world(func("f", [op("set_variable_value", variable=x, value=V("a b", "local")),
                         op("set_variable_value", variable=V("a b", "local"), value=num)],
                   [par("a", is_required="false", default_value=json.dumps(V("a b", "local")))])),
        world(dict(event, operations=[op("player_set_ender_chest_contents", items={"type": "array", "values": [
            {"type": "array", "values": [{}, x]}]})])),
    ]
    for w in cases:
        for split in (None, "handler", "group"):
            files = list(decompile_split(w, split=split).items()) if split else [("main.py", decompile(w))]
            back, _ = compile_project(files)
            d = diff(normalize(w), normalize(back))
            assert d is None, (d, files)


def test_files():
    """Командная строка: проект из файлов, защита выгрузки мира, целый файл при ошибке записи."""
    import contextlib
    import io
    import tempfile
    from jmcpy.__main__ import main, write
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        def run(*a):
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                return main([str(x) for x in a]), err.getvalue()
        w = world(dict(func("f"), custom_data="studio:build/x.xero"), func("g"))
        src = tmp / "w.json"
        src.write_text(json.dumps(w), encoding="utf-8")
        assert run("decompile", src, "--split")[0] == 0
        assert run("compile", tmp / "w", "-o", tmp / "o.json")[0] == 0
        assert len(json.loads((tmp / "o.json").read_text(encoding="utf-8"))["handlers"]) == 2
        code, err = run("compile", tmp / "w")
        assert code == 1 and "-f" in err and json.loads(src.read_text(encoding="utf-8")) == w, err
        assert run("compile", tmp / "w", "-f")[0] == 0 == run("compile", tmp / "w")[0]  # свой файл - без -f
        src.write_text(json.dumps(world(func("f"))), encoding="utf-8")
        code, err = run("decompile", src, "--split", "-f")
        assert code == 0 and "functions/g.py" in err, err
        with raises(ValueError):
            write(tmp / "o.json", "\ud83d")
        assert (tmp / "o.json").stat().st_size and not (tmp / "o.json.tmp").exists()


def test_editor_settings():
    """settings.json: пустой, из одних комментариев, с комментарием после скобки."""
    import tempfile
    from jmcpy.editor import SETTINGS, read_settings, write_config
    for old in ("", "// заметка\n", '{"a": 1} // конец }\n', '{\n  "a": 1, // раз\n}', '\ufeff{"a": "//,]"}', "{}"):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / ".vscode" / "settings.json"
            p.parent.mkdir()
            p.write_text(old, encoding="utf-8")
            assert write_config(Path(tmp)) == [p]
            got = read_settings(p)
            assert got is not None and set(SETTINGS) <= set(got), (old, p.read_text(encoding="utf-8"))
            assert write_config(Path(tmp)) == [], old
            if '"a"' in old:
                assert "a" in got, old


def test_optimize_bad_formula():
    """Пустые и испорченные формулы оптимизатор не трогает."""
    from jmcpy.optimize import optimize
    for s in ("%math()", "%math(1+)", "%math(", "%math(a b)", "%math(()"):
        o = [{"action": "set_variable_value", "values": [{"name": "variable", "value": V("x")},
                                                         {"name": "value", "value": {"type": "number", "number": s}}]}]
        data = {"handlers": [{"type": "event", "event": "player_join", "position": 0, "operations": o}]}
        assert optimize(data)[0] == data, s


def body(src):
    o, _ = compile_project([("a.py", "from jmcpy import *\nm: game\nl: game\ns: game\n@event.player_join\ndef j():\n"
                                     + "\n".join("    " + x for x in src.splitlines()))])
    return o["handlers"][0]["operations"]


def test_python_methods():
    """Методы Python у списков, словарей и текста - те же действия variable.*."""
    for a, b in (('x = m.get("a", 1)', '[x] = variable.get_map_value(m, key=["a"], default_value=1)'),
                 ("x = m.keys()", "x = variable.get_map_keys(m)"),
                 ("l.append(5)", "l.append_value(5)"),
                 ("l.remove(5)", "l.remove_list_value(5)"),
                 ('m = {}\ndel m["a"]', 'm = {}\nm.remove_map_entry("a")'),
                 ('if isinstance(x, map):\n    player.heal(1)', 'if variable.is_type(x, variable_type="MAP"):\n    player.heal(1)'),
                 ('if s.startswith("a"):\n    player.heal(1)',
                  'if variable.text_starts_with(s, ["a"]):\n    player.heal(1)')):
        assert body(a) == body(b), (a, body(a), body(b))


def test_removed_value():
    """m.remove_map_entry("k") меняет m; удалённое значение - только если его просят."""
    def slots(src):
        return {v["name"]: v["value"].get("variable") for v in body(src)[0]["values"]}
    for src in ('m.remove_map_entry("k")', 'm = variable.remove_map_entry(m, "k")', '_, m = variable.remove_map_entry(m, "k")'):
        got = slots(src)
        assert got["variable"] == "m" and "removed_value" not in got, (src, got)
    assert slots('x = variable.remove_map_entry(m, "k")')["removed_value"] == "x"
    data, _ = compile_project([("a.py", "from jmcpy import *\nm: game\n@event.player_join\ndef j():\n"
                                        '    m, _ = variable.remove_map_entry(m, "k")\n')])
    assert data["handlers"][0]["operations"][0]["values"][0]["name"] == "removed_value"
    assert normalize(compile_source(decompile(data))) == normalize(data)


def test_map_hints():
    """Вид переменной известен - `in` и [ключ] работают со словарём, даже если ключ в переменной."""
    assert "if_variable_map_has_key" in acts(body('q = {}\nk = "a"\nif k in q:\n    player.heal(1)'))
    assert "set_variable_set_map_value" in acts(body('q = {}\nk = "a"\nq[k] = 1'))
    assert "set_variable_set_list_value" in acts(body('q = []\nk = 1\nq[k] = 1'))


def test_import_variables():
    """Импорт из файла проекта приносит объявления переменных: область, тип и другое имя."""
    main = ("main.py", 'from jmcpy import *\nMAX: const = 5\ncoins: save["%player%_coins"]\nleft: game[number]\n'
                       'score = {}\n')
    use = "@event.player_join\ndef j():\n    coins += MAX\n    left = 3\n    score[\"a\"] = left\n"
    for imp in ("from main import *", "from .main import coins, left, score, MAX"):
        o, _ = compile_project([main, ("g.py", f"from jmcpy import *\n{imp}\n{use}")])
        got = [h for h in o["handlers"] if h.get("event") == "player_join"][0]["operations"]
        v = [x["values"][0]["value"] for x in got]
        assert [(x["variable"], x["scope"]) for x in v] == [("%player%_coins", "save"), ("left", "game"),
                                                            ("score", "game")], v
    # через другой файл
    o, _ = compile_project([main, ("b.py", "from jmcpy import *\nfrom main import *\n"),
                            ("g.py", f"from jmcpy import *\nfrom b import *\n{use}")])
    assert "save" in json.dumps(o)
    fails([main, ("g.py", "from jmcpy import *\nfrom main import left as right\n")], "только под её именем")
    fails([main, ("g.py", "from jmcpy import *\nfrom main import left\nleft: save\n")], "уже занято")


def test_flat():
    """decompile --flat: действия без групп, мир тот же."""
    src = "from jmcpy import *\n@event.player_join\ndef j():\n    player.send_message(\"a\")\n    entity.remove()\n"
    data = compile_source(src)
    flat = decompile(data, flat=True)
    assert len(flat) < len(decompile(data)) and "communication" not in flat, flat
    assert normalize(compile_source(flat)) == normalize(data)


def test_python_forms():
    """True/False, обход словаря, len от вызова, call без скобок, зелье без времени, повтор предмета."""
    assert normalize(compile_source(ev("x = True"))) == normalize(compile_source(ev("x = 1")))
    assert "repeat_for_each_in_list" in acts(body('m = {}\nfor k in m:\n    player.heal(1)'))
    assert body('x = len(variable.split_text("a b", " "))')
    head = "from jmcpy import *\n@process\ndef p():\n    code.wait(1)\n"
    src = head + '@event.world_start\ndef s():\n    call(p%s, target_mode="NO_TARGET")\n'
    assert normalize(compile_source(src % "")) == normalize(compile_source(src % "()"))
    assert body('player.give_potion_effect(potion("speed"))') == \
        body('player.give_potion_effect(potion("speed", duration=-1))')
    with raises(CompileError):
        body('lore = []\ncard = item("stone")\nlore.set_item_lore(item=card)')


def test_update_names():
    """Данные с посторонним текстом вместо имён не принимаются."""
    from jmcpy.update import UpdateError, check_names
    check_names("events", [{"id": "player_join", "category": "player"}])
    for bad in ({"id": "foo-bar"}, {"id": "a", "category": 'x"\nimport os'}):
        with raises(UpdateError):
            check_names("events", [bad])


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("OK", name)
