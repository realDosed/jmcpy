# jmcpy - JustMC на Python

Компилятор и декомпилятор кода JustMC Creative+ (JSON из `/editor download`) в обычный Python.

- **Настоящий Python.** Файл разбирается `ast`, импортируется (`from jmcpy import *`), IDE и ИИ видят сигнатуры
  и описания по-русски всех действий, событий, игровых значений и вариантов перечислений - с группами по категориям,
  как в меню `/dev` (`jmcpy/api.py`).
- **1 в 1.** JSON → `.py` → JSON даёт тот же код по смыслу; `.py` → JSON → `.py` - тот же текст.
  Ничего не теряется: то, чего нет в данных или что не выражается красиво, пишется сырой формой.
- **Удобно:** f-строки и формулы, `and`/`or`, `return` значения, списки и словари, циклы
  `range`/`enumerate`/`.items()`, классы, цели `target.*`, разрезка длинных строк, исходник с комментариями в мире,
  оптимизатор.
- **Всё в snake_case.** Без зависимостей, Python 3.15+.

Установка: `git clone https://github.com/realDosed/jmcpy`, затем `pip install .` в папке проекта (или `pip install -e .` для правки). После неё есть команда `jmcpy`
(то же, что `python -m jmcpy`). Лицензия - MIT (`LICENSE`).

Вдохновлено компиляторами Xero, JMCC, JMKC и justmc-jvm.

```bash
python -m jmcpy decompile world.json -o world.py          # одним файлом (изменённый .py не затрёт без -f)
python -m jmcpy decompile world.json --split -o папка     # по файлам, как в студии
python -m jmcpy compile world.py|папка -o world.json [--pretty] [-O] [--no-source] [--compile-time]
python -m jmcpy optimize world.json                       # убрать лишние блоки в готовом JSON
python -m jmcpy roundtrip world.json [--split]            # проверить JSON -> py -> JSON
python -m jmcpy update [--check]                          # обновить данные действий/событий и api.py
```

Коды выхода: 0 - успех, 1 - ошибка сборки/чтения или расхождение в `roundtrip` (у `update --check` - есть
обновление), 2 - неверные аргументы или ошибка `update`.

Примеры - в [examples/](examples): `hello.py` (основы), `shop.py` (списки, словари, циклы, `return`),
`classes.py` (классы), `survival.py` (большой пример), `compile_time.py` (вычисления при сборке, нужен
`--compile-time`), `arena/` (проект из нескольких файлов).

## Пример

```python
from jmcpy import *

START_COINS = 10                  # постоянная: подставляется при сборке

coins: save                       # сохранённая переменная

@event.player_join                # или @event.player.join
def on_join():
    msg = "Привет, %player%!"     # строчная переменная, текст plain
    player.send_message(msg)
    if coins < START_COINS:
        coins += START_COINS
        player.give_items(item("diamond_sword", name="&bМеч героя", lore=["&7Первая строка"],
                               enchantments={"sharpness": 5}))
    elif coins >= 1000 and value.player_count() > 1:
        player.send_message("Богач!", merging=enums.merging.SPACES, select=target.all_players)
    else:
        player.send_message(text("&aС возвращением", "legacy"))
    bonus = coins * 2 + 1                                          # формула -> %math
    player.send_message(f"Монет: {coins}, удвоено: {double(bonus)}")
    give_kit(3)
    start(ticker(msg="Готовься"), local_variables_mode="COPY")

def give_kit(amount: number = 1):
    for _ in range(amount):
        player.give_items(item("apple", count=5))

def double(x: number):
    return x * 2

@process
def ticker(msg: text):
    while player.is_sneaking():
        player.send_action_bar(msg)
        code.wait(1)
```

## Документация

| Страница | Что там |
|:--|:--|
| [Язык](docs/guide.md) | Как писать код: события, функции, процессы, переменные, типы, формулы, списки, условия, циклы, классы, вычисления при сборке, сырая форма |
| [Действия](docs/actions/README.md) | Все действия и условия по разделам с описаниями, аргументами и примерами; цели |
| [События](docs/events.md) | Все события по категориям |
| [Игровые значения](docs/values.md) | `value.*` по категориям |
| [Перечисления](docs/enums.md) | Варианты аргументов `enums.*` |
| [Плейсхолдеры](docs/placeholders.md) | `%player%`, `%var(...)`, `%math(...)` и f-строки |

Нужное удобно искать и прямо в IDE: набери `player.` - появятся группы как в меню `/dev`
(`player.communication`, `player.inventory`, ...), наведи на имя - описание, аргументы и варианты по-русски.

## Обновление данных

Действия, события, значения и описания лежат снимком в `jmcpy/data/`, подсказки IDE - в `jmcpy/api.py`.
Сами при запуске они не обновляются (сборка не зависит от интернета и одинакова в любой день):

```
python -m jmcpy update --check     # есть ли новое (код выхода 1 - есть), ничего не меняет
python -m jmcpy update             # скачать, показать изменения, перегенерировать api.py и docs/
python -m jmcpy update --assets ../justmc-assets --loc ../justmc-localization   # из локальных копий
```

`update` пишет в папку пакета, поэтому работает в копии исходников (`git clone` + `pip install -e .`);
установленный через pip пакет обновляют через pip.

Источники - открытые репозитории [justmc-assets](https://github.com/realDosed/justmc-assets) (GitHub) и
[justmc-localization](https://gitlab.com/justmc/justmc-localization) (GitLab).

## Устройство

| Файл | Что делает |
|:--|:--|
| `jmcpy/decompiler.py` | JSON → исходник |
| `jmcpy/compiler.py` | исходник (`ast`) → JSON |
| `jmcpy/normalize.py` | сравнение по смыслу |
| `jmcpy/nbt.py` | NBT предметов: чтение/запись, `item(...)` |
| `jmcpy/meta.py` | данные действий/событий/значений, имена и группы в Python |
| `jmcpy/dsl.py` | значения, области переменных, декораторы |
| `jmcpy/api.py` | **генерируется** `jmcpy/gen_api.py`: действия, события, значения, перечисления с описаниями |
| `docs/` | учебник (`guide.md`, `placeholders.md`) и справочник - **генерируется** `jmcpy/gen_docs.py` (`python tools/gen_docs.py`) |
| `jmcpy/data/` | из justmc-assets и justmc-localization; обновить: `python -m jmcpy update` |
| `jmcpy/update.py` | скачивание и сравнение данных, перегенерация `api.py` |
| `jmcpy/comptime.py` | `@compile_time`: выполнение Python при сборке (выключено по умолчанию) |

Тесты: `python tests/test_roundtrip.py` (выгрузки миров из `json_examples/` - её нет в репозитории, тогда тест
пропускается; свои папки - `JMCPY_WORLDS=путь1;путь2`),
`python tests/test_syntax.py`, `python tests/test_examples.py`, `python tests/test_docs.py` (примеры из
docs/ собираются, справочник свежий, ссылки целые) или pytest.

Старые выгрузки читаются так же, как их читает сервер: текст без `parsing` - legacy, `is_inverted` строкой
`"true"`/`"false"`, `conditional` строкой, позиция `0.0`, предметы в SNBT.

## Лицензия

MIT, см. [LICENSE](LICENSE).
