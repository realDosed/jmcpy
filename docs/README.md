# Документация jmcpy

**Документация** · [Язык](guide.md) · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · [Перечисления](enums.md) · [Плейсхолдеры](placeholders.md)

| Страница | Что там |
|:--|:--|
| [Язык](guide.md) | Как писать код: события, функции, процессы, переменные, формулы, условия, циклы, классы, вычисления при сборке |
| [Действия](actions/README.md) | Все действия и условия по разделам: игрок, сущность, мир, переменные, выборка, повторения, контроллер, код; цели |
| [События](events.md) | Все события по категориям |
| [Игровые значения](values.md) | `value.*` по категориям |
| [Перечисления](enums.md) | Варианты аргументов `enums.*` |
| [Плейсхолдеры](placeholders.md) | `%player%`, `%var(...)`, `%math(...)` и как их пишут f-строками |

Установка, командная строка и устройство проекта - в [README](../README.md). Готовые примеры - в
[examples/](../examples).

Справочник (действия, события, значения, перечисления) генерируется из данных
[justmc-assets](https://github.com/realDosed/justmc-assets) и
[justmc-localization](https://gitlab.com/justmc/justmc-localization): `python tools/gen_docs.py`
(`python -m jmcpy update` обновляет его сам). Пример у каждого действия собирается компилятором.
Примеры в учебнике проверяет `tests/test_docs.py`.

## Быстрый старт

```python
from jmcpy import *

coins: save                                   # сохранённая переменная

@event.player_join
def on_join():
    player.send_message("Привет, %player%!")
    coins += 10
    if coins >= 100:
        player.give_items(item("diamond", count=3))
    player.send_message(f"Монет: {coins}")
```

```bash
python -m jmcpy compile main.py -o world.json
```

Готовый `world.json` загружается в мир так же, как код из других компиляторов JustMC. Код мира для
декомпиляции выгружается командой `/editor download`.
