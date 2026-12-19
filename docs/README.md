# Документация jmcpy

**Документация** · [Язык](guide.md) · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · [Перечисления](enums.md) · [Плейсхолдеры](placeholders.md)

| Раздел | Содержание |
|:--|:--|
| [Язык](guide.md) | Руководство по языку: события, функции, процессы, переменные, типы, формулы, условия, циклы, классы, вычисления при сборке |
| [Для ИИ](ai.md) | Краткая страница языка для ИИ-моделей: синтаксис, правила и частые действия |
| [Действия](actions/README.md) | Справочник действий и условий по разделам: игрок, сущность, мир, переменные, выборка, циклы, контроллер, код; перечень целей |
| [События](events.md) | Справочник событий по категориям |
| [Игровые значения](values.md) | Справочник игровых значений `value.*` по категориям |
| [Перечисления](enums.md) | Варианты аргументов `enums.*` |
| [Плейсхолдеры](placeholders.md) | Плейсхолдеры в тексте и формулы `%math` |

Установка, командная строка и структура проекта описаны в [README](../README.md), примеры программ находятся
в папке [examples](../examples).

Справочник формируется автоматически из данных
[justmc-assets](https://github.com/realDosed/justmc-assets) и
[justmc-localization](https://gitlab.com/justmc/justmc-localization) командой `python tools/gen_docs.py`;
`jmcpy update` обновляет его вместе с данными. Пример к каждому действию проверяется компилятором при
генерации, примеры руководства проверяет тест `tests/test_docs.py`.

## Быстрый старт

```python
from jmcpy import *

coins: save                                   # сохраняемая переменная

@event.player_join
def on_join():
    player.send_message("Привет, %player%!")
    coins += 10
    if coins >= 100:
        player.give_items(item("diamond", count=3))
    player.send_message(f"Монет: {coins}")
```

```bash
jmcpy compile main.py -o world.json
```

Полученный `world.json` загружается в мир так же, как код других компиляторов JustMC. Код мира для
декомпиляции выгружается командой `/editor download`.
