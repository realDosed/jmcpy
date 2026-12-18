# Выборка

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · [Игрок](player.md) · [Сущность](entity.md) · [Мир](world.md) · [Переменные](variable.md) · **Выборка** · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

## Содержание

- [Действия](#действия) - 34
  - [Добавление в выборку](#добавление-в-выборку) - 14
  - [Создание выборки](#создание-выборки) - 16
  - [Фильтрация выборки](#фильтрация-выборки) - 4

## Действия

### Добавление в выборку

#### `select.add_all_entities`

**Добавить все сущности** - Добавляет в выборку всех сущностей из мира.

```python
select.add_all_entities()
```

Другие формы записи: `select.add.add_all_entities` · `action("select_add_all_entities", ...)`.

#### `select.add_all_players`

**Добавить всех игроков** - Добавляет в выборку всех игроков в мире.

```python
select.add_all_players()
```

Другие формы записи: `select.add.add_all_players` · `action("select_add_all_players", ...)`.

#### `select.add_all_mobs`

**Добавить всех мобов** - Добавляет в выборку всех мобов в мире.

```python
select.add_all_mobs()
```

Другие формы записи: `select.add.add_all_mobs` · `action("select_add_all_mobs", ...)`.

#### `select.add_player_by_name`

**Добавить игрока по имени/UUID** - Добавляет в выборку игроков с указанными именами или UUID.

```python
select.add_player_by_name("Привет", "Привет")
```

Другие формы записи: `select.add.add_player_by_name` · `action("select_add_player_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID игрока |

#### `select.add_player_by_conditional`

**Добавить игрока по условию** - Добавляет в выборку игроков, для которых выполняется указанное условие.

```python
select.add_player_by_conditional(player.is_sneaking())
```

Другие формы записи: `select.add.add_player_by_conditional` · `action("select_add_player_by_conditional", ...)`.

#### `select.add_mob_by_name`

**Добавить моба по имени/UUID** - Добавляет в выборку мобов с указанными именами или UUID.

```python
select.add_mob_by_name("Привет", "Привет")
```

Другие формы записи: `select.add.add_mob_by_name` · `action("select_add_mob_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID моба |

#### `select.add_last_mob`

**Добавить последнего появившегося моба** - Добавляет в выборку последнего появившегося в мире моба.

```python
select.add_last_mob()
```

Другие формы записи: `select.add.add_last_mob` · `action("select_add_last_mob", ...)`.

#### `select.add_last_entity`

**Добавить последнюю появившуюся сущность** - Добавляет в выборку последнюю появившуюся в мире сущность.

```python
select.add_last_entity()
```

Другие формы записи: `select.add.add_last_entity` · `action("select_add_last_entity", ...)`.

#### `select.add_random_player`

**Добавить случайного игрока** - Добавляет в выборку случайного игрока в мире.

```python
select.add_random_player()
```

Другие формы записи: `select.add.add_random_player` · `action("select_add_random_player", ...)`.

#### `select.add_random_mob`

**Добавить случайного моба** - Добавляет в выборку случайного моба в мире.

```python
select.add_random_mob()
```

Другие формы записи: `select.add.add_random_mob` · `action("select_add_random_mob", ...)`.

#### `select.add_random_entity`

**Добавить случайную сущность** - Добавляет в выборку случайную сущность в мире.

```python
select.add_random_entity()
```

Другие формы записи: `select.add.add_random_entity` · `action("select_add_random_entity", ...)`.

#### `select.add_entity_by_name`

**Добавить сущность по имени/UUID** - Добавляет в выборку сущности с указанными именами или UUID.

```python
select.add_entity_by_name("Привет", "Привет")
```

Другие формы записи: `select.add.add_entity_by_name` · `action("select_add_entity_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID сущности |

#### `select.add_entity_by_conditional`

**Добавить сущность по условию** - Добавляет в выборку сущности, для которых выполняется указанное условие.

```python
select.add_entity_by_conditional(entity.is_mob())
```

Другие формы записи: `select.add.add_entity_by_conditional` · `action("select_add_entity_by_conditional", ...)`.

#### `select.add_event_target`

**Добавить цель события** - Добавляет в выборку цель, которая запустила событие.

```python
select.add_event_target(enums.selection_type.DEFAULT)
```

Другие формы записи: `select.add.add_event_target` · `action("select_add_event_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `selection_type` | [вариант](../enums.md#enumsselection_type) | Тип цели выборки:<br>`DEFAULT` По умолчанию<br>`KILLER` Убийца<br>`DAMAGER` Атакующий<br>`VICTIM` Жертва<br>`SHOOTER` Стрелок<br>`PROJECTILE` Снаряд стрелка<br>по умолчанию `DEFAULT` |

### Создание выборки

#### `select.all_entities`

**Выбрать все сущности** - Выбирает всех сущностей в мире.

```python
select.all_entities()
```

Другие формы записи: `select.creation.all_entities` · `action("select_all_entities", ...)`.

#### `select.all_players`

**Выбрать всех игроков** - Выбирает всех игроков в мире.

```python
select.all_players()
```

Другие формы записи: `select.creation.all_players` · `action("select_all_players", ...)`.

#### `select.all_mobs`

**Выбрать всех мобов** - Выбирает всех мобов в мире.

```python
select.all_mobs()
```

Другие формы записи: `select.creation.all_mobs` · `action("select_all_mobs", ...)`.

#### `select.player_by_name`

**Выбрать игрока по имени** - Выбирает одного или нескольких игроков по имени или UUID.

```python
select.player_by_name("Привет", "Привет")
```

Другие формы записи: `select.creation.player_by_name` · `action("select_player_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID цели |

#### `select.player_by_conditional`

**Выбрать игрока по условию** - Выбирает игроков, для которых выполняется указанное условие.

```python
select.player_by_conditional(player.is_sneaking())
```

Другие формы записи: `select.creation.player_by_conditional` · `action("select_player_by_conditional", ...)`.

#### `select.mob_by_name`

**Выбрать моба по имени** - Выбирает одного или нескольких мобов по имени или UUID.

```python
select.mob_by_name("Привет", "Привет")
```

Другие формы записи: `select.creation.mob_by_name` · `action("select_mob_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID цели |

#### `select.last_mob`

**Выбрать последнего появившегося моба** - Выбирает последнего появившегося в мире моба.

```python
select.last_mob()
```

Другие формы записи: `select.creation.last_mob` · `action("select_last_mob", ...)`.

#### `select.last_entity`

**Выбрать последнюю появившуюся сущность** - Выбирает последнюю появившуюся в мире сущность.

```python
select.last_entity()
```

Другие формы записи: `select.creation.last_entity` · `action("select_last_entity", ...)`.

#### `select.random_player`

**Выбрать случайного игрока** - Выбирает случайного игрока в мире.

```python
select.random_player()
```

Другие формы записи: `select.creation.random_player` · `action("select_random_player", ...)`.

#### `select.random_mob`

**Выбрать случайного моба** - Выбирает случайного моба в мире.

```python
select.random_mob()
```

Другие формы записи: `select.creation.random_mob` · `action("select_random_mob", ...)`.

#### `select.random_entity`

**Выбрать случайную сущность** - Выбирает случайную сущность в мире.

```python
select.random_entity()
```

Другие формы записи: `select.creation.random_entity` · `action("select_random_entity", ...)`.

#### `select.entity_by_name`

**Выбрать сущность по имени** - Выбирает одну или несколько сущностей по имени или UUID.

```python
select.entity_by_name("Привет", "Привет")
```

Другие формы записи: `select.creation.entity_by_name` · `action("select_entity_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 18 | Имя или UUID цели |

#### `select.entity_by_conditional`

**Выбрать сущность по условию** - Выбирает сущности, для которых выполняется указанное условие.

```python
select.entity_by_conditional(entity.is_mob())
```

Другие формы записи: `select.creation.entity_by_conditional` · `action("select_entity_by_conditional", ...)`.

#### `select.event_target`

**Выбрать цель события** - Выбирает цель, которая запустила событие.

```python
select.event_target(enums.selection_type.DEFAULT)
```

Другие формы записи: `select.creation.event_target` · `action("select_event_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `selection_type` | [вариант](../enums.md#enumsselection_type) | Тип цели выборки:<br>`DEFAULT` По умолчанию<br>`KILLER` Убийца<br>`DAMAGER` Атакующий<br>`VICTIM` Жертва<br>`SHOOTER` Стрелок<br>`PROJECTILE` Снаряд стрелка<br>по умолчанию `DEFAULT` |

#### `select.invert`

**Инвертировать выборку** - Создаёт новую выборку, в которую входят все существа, кроме выбранных.

```python
select.invert()
```

Другие формы записи: `select.creation.invert` · `action("select_invert", ...)`.

#### `select.reset`

**Сбросить выборку** - Сбрасывает всю выборку.

```python
select.reset()
```

Другие формы записи: `select.creation.reset` · `action("select_reset", ...)`.

### Фильтрация выборки

#### `select.filter_by_distance`

**Отфильтровать выборку по расстоянию** - Оставляет в выборке те цели, которые находятся на расстоянии до местоположения.

```python
select.filter_by_distance(location(0, 64, 0))
```

Другие формы записи: `select.filter.filter_by_distance` · `action("select_filter_by_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение центра |
| `selection_size` | число | Количество целей |
| `ignore_y_axis` | [вариант](../enums.md#enumsignore_y_axis) | Игнорировать ось Y:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `compare_mode` | [вариант](../enums.md#enumscompare_mode) | Тип сравнения:<br>`NEAREST` Ближайшие цели<br>`FARTHEST` Дальние цели<br>по умолчанию `NEAREST` |

#### `select.filter_by_conditional`

**Отфильтровать выборку по условию** - Оставляет в выборке только те цели, для которых выполняется выбранное условие.

```python
select.filter_by_conditional(entity.is_mob())
```

Другие формы записи: `select.filter.filter_by_conditional` · `action("select_filter_by_conditional", ...)`.

#### `select.filter_randomly`

**Отфильтровать выборку случайно** - Оставляет в выборке указанное количество случайных целей.

```python
select.filter_randomly(1)
```

Другие формы записи: `select.filter.filter_randomly` · `action("select_filter_randomly", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `size` | число | Количество целей |

#### `select.filter_by_raycast`

**Фильтр рейкастом** - Оставляет в выборке только те цели, в которые попал запущенный луч. Ширина луча работает только на сущности (увеличивает или уменьшает хитбоксы существ).

```python
x = select.filter_by_raycast(location(0, 64, 0))
```

Другие формы записи: `select.filter.filter_by_raycast` · `action("select_filter_by_raycast", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Точка конца луча |
| `origin` | местоположение | Начало луча |
| `max_distance` | число | Длина луча |
| `ray_size` | число | Ширина луча |
| `selection_size` | число | Максимальное количество целей |
| `consider_blocks` | [вариант](../enums.md#enumsconsider_blocks) | Учитывать блоки:<br>`TRUE` Учитывать<br>`FALSE` Не учитывать<br>по умолчанию `TRUE` |
| `ignore_passable_blocks` | [вариант](../enums.md#enumsignore_passable_blocks) | Игнорировать проходимые блоки:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `fluid_collision_mode` | [вариант](../enums.md#enumsfluid_collision_mode) | Игнорировать жидкость:<br>`NEVER` Полностью игнорировать<br>`SOURCE_ONLY` Учитывать только источник жидкости<br>`ALWAYS` Не игнорировать<br>по умолчанию `NEVER` |
