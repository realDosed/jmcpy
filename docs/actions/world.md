# Мир

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · [Игрок](player.md) · [Сущность](entity.md) · **Мир** · [Переменные](variable.md) · [Выборка](select.md) · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

## Содержание

- [Действия](#действия) - 145
  - [Веб-действия](#веб-действия) - 1
  - [Действия с блоками](#действия-с-блоками) - 56
  - [Действия с рецептами](#действия-с-рецептами) - 8
  - [Действия с событиями](#действия-с-событиями) - 27
  - [Действия со скорбордами](#действия-со-скорбордами) - 11
  - [Диалоговые окна](#диалоговые-окна) - 12
  - [Настройки мира](#настройки-мира) - 6
  - [Создание сущностей](#создание-сущностей) - 22
  - [Прочее](#прочее) - 2
- [Условия](#условия) - 23

## Действия

### Веб-действия

Действия, которые взаимодействуют с интернет-ресурсами.

#### `world.send_web_request`

**Отправить веб-запрос** - Отправляет веб-запрос с выбранным методом и телом на выбранный URL.

```python
world.web.send_web_request("Привет")
```

Другие формы записи: `world.send_web_request` (краткая) · `action("game_send_web_request", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `url` | текст | URL |
| `content_body` | текст | Тело запроса |
| `headers` | словарь | Заголовки запроса |
| `request_type` | [вариант](../enums.md#enumsrequest_type) | Тип запроса:<br>`GET` GET<br>`HEAD` HEAD<br>`POST` POST<br>`PUT` PUT<br>`PATCH` PATCH<br>`DELETE` DELETE<br>по умолчанию `GET` |
| `content_type` | [вариант](../enums.md#enumscontent_type) | Медиа-тип запроса:<br>`TEXT_PLAIN` Обычный текст (text/plain)<br>`APPLICATION_JSON` JSON (application/json)<br>по умолчанию `TEXT_PLAIN` |

### Действия с блоками

Действия, которые взаимодействуют с миром и блоками.

#### `world.set_block_powered`

**Активировать блок** - Активирует блок на выбранном местоположении.

- Работает с: Активируемыми блоками

```python
world.block.set_block_powered(location(0, 64, 0))
```

Другие формы записи: `world.set_block_powered` (краткая) · `action("game_set_block_powered", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `powered` | [вариант](../enums.md#enumspowered) | Активация:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `world.random_tick_block`

**Вызвать случайный тик блока** - Вызывает случайный тик на выбранном местоположении.

```python
world.block.random_tick_block(location(0, 64, 0))
```

Другие формы записи: `world.random_tick_block` (краткая) · `action("game_random_tick_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `times` | число | Количество тиков |

#### `world.replace_blocks_in_region`

**Заменить блоки в регионе** - Заменяет одни блоки на другие в выбранном регионе.

```python
world.block.replace_blocks_in_region(block("minecraft:stone"), block("minecraft:stone"))
```

Другие формы записи: `world.replace_blocks_in_region` (краткая) · `action("game_replace_blocks_in_region", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `old_block` | блок, до 10 | Блоки для замены |
| `pos_1` | местоположение | Угол региона |
| `pos_2` | местоположение | Противоположный угол региона |
| `new_block` | блок | Новый блок |

#### `world.replace_container_items`

**Заменить предметы в контейнере** - Заменяет стаки указанных предметов в контейнере в указанном местоположении на заменяющий предмет.

- Работает с: Любыми контейнерами

```python
world.block.replace_container_items(item("stone"), item("stone"))
```

Другие формы записи: `world.replace_container_items` (краткая) · `action("game_replace_container_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 10 | Заменяемые предметы |
| `location` | местоположение | Местоположение контейнера |
| `replace` | предмет | Заменяющий предмет |
| `count` | число | Количество предметов для замены |

#### `world.fill_container`

**Заполнить контейнер** - Заполняет контейнер на выбранном местоположении указанными предметами.

- Работает с: Любыми контейнерами

```python
world.block.fill_container(location(0, 64, 0))
```

Другие формы записи: `world.fill_container` (краткая) · `action("game_fill_container", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `items` | предмет, до 14 | Предметы для добавления |

#### `world.clone_region`

**Клонировать блоки региона** - Клонирует регион на выбранное местоположение.

```python
world.block.clone_region(location(0, 64, 0))
```

Другие формы записи: `world.clone_region` (краткая) · `action("game_clone_region", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pos_1` | местоположение | Угол региона |
| `pos_2` | местоположение | Противоположный угол региона |
| `target_pos` | местоположение | Местоположение копирования |
| `paste_pos` | местоположение | Местоположение для вставки |
| `ignore_air` | [вариант](../enums.md#enumsignore_air) | Игнорировать воздух:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `copy_entity` | [вариант](../enums.md#enumscopy_entity) | Клонировать сущностей:<br>`TRUE` Клонировать<br>`FALSE` Не клонировать<br>по умолчанию `TRUE` |

#### `world.update_block`

**Обновить смежные блоки** - Обновляет соседние блоки вокруг указанного местоположения, если блок в нём не является воздухом. Сам блок в местоположении не обновляется, но может обновиться от соседних.

```python
world.block.update_block(location(0, 64, 0))
```

Другие формы записи: `world.update_block` (краткая) · `action("game_update_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |

#### `world.clear_container`

**Очистить контейнер** - Удаляет все предметы из контейнера в указанном местоположении.

- Работает с: Любыми контейнерами

```python
world.block.clear_container(location(0, 64, 0))
```

Другие формы записи: `world.clear_container` (краткая) · `action("game_clear_container", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |

#### `world.clear_container_items`

**Очистить предметы в контейнере** - Удаляет указанные предметы из контейнера.

- Работает с: Любыми контейнерами

```python
world.block.clear_container_items(location(0, 64, 0))
```

Другие формы записи: `world.clear_container_items` (краткая) · `action("game_clear_container_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `items` | предмет, до 35 | Предметы |

#### `world.clear_region`

**Очистить регион** - Удаляет все блоки в регионе.

```python
world.block.clear_region(location(0, 64, 0))
```

Другие формы записи: `world.clear_region` (краткая) · `action("game_clear_region", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pos_1` | местоположение | Угол региона |
| `pos_2` | местоположение | Противоположный угол региона |

#### `world.get_tile_block_custom_tags`

**Получить кастомные теги блока-сущности** - Получает кастомные теги блока-сущности и присваивает результат к переменной.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
x = world.block.get_tile_block_custom_tags(location(0, 64, 0))
```

Другие формы записи: `world.get_tile_block_custom_tags` (краткая) · `action("game_get_tile_block_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока-сущности |

#### `world.chunk_get_custom_tags`

**Получить кастомные теги чанка** - Получает кастомные теги чанка и присваивает результат к переменной.

```python
x = world.block.chunk_get_custom_tags(location(0, 64, 0))
```

Другие формы записи: `world.chunk_get_custom_tags` (краткая) · `action("game_chunk_get_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение чанка |

#### `world.chunk_get_custom_tag`

**Получить кастомный тег чанка** - Получает кастомный тег чанка и присваивает результат к переменной.

```python
x = world.block.chunk_get_custom_tag(location(0, 64, 0))
```

Другие формы записи: `world.chunk_get_custom_tag` (краткая) · `action("game_chunk_get_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение чанка |
| `tag_name` | текст | Название тега |
| `default_value` | любое | Значение по умолчанию |

#### `world.bloom_skulk_catalyst`

**Продлить скалк-заражение к местоположению** - Продлевает скалк-заражение к местоположению.

- Работает с: Скалк-катализаторами

```python
world.block.bloom_skulk_catalyst(location(0, 64, 0))
```

Другие формы записи: `world.bloom_skulk_catalyst` (краткая) · `action("game_bloom_skulk_catalyst", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение скалк-катализатора |
| `bloom_location` | местоположение | Конечное местоположение |
| `charge` | число | Сила заражения |

#### `world.break_block`

**Сломать блок** - Разрушает блоки на указанных местоположениях, как если бы это сделал игрок в режиме выживания нужным инструментом.

```python
world.block.break_block(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `world.break_block` (краткая) · `action("game_break_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `locations` | местоположение, до 16 | Местоположения блоков |
| `tool` | предмет | Инструмент |
| `drop_exp` | [вариант](../enums.md#enumsdrop_exp) | Выпадение опыта:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `world.generate_tree`

**Создать дерево** - Создаёт дерево на выбранном местоположении.

```python
world.block.generate_tree(location(0, 64, 0))
```

Другие формы записи: `world.generate_tree` (краткая) · `action("game_generate_tree", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение дерева |
| `tree_type` | [вариант](../enums.md#enumstree_type) | Тип дерева:<br>`TREE` Обычное дерево<br>`BIG_TREE` Большое дерево<br>`REDWOOD` Обычная ель<br>`TALL_REDWOOD` Высокая ель<br>`BIRCH` Обычная берёза<br>`JUNGLE` Дерево джунглей<br>`SMALL_JUNGLE` Маленькое дерево джунглей<br>`COCOA_TREE` Дерево джунглей с какао-бобами<br>`JUNGLE_BUSH` Куст джунглей<br>`RED_MUSHROOM` Красный гриб<br>`BROWN_MUSHROOM` Коричневый гриб<br>`SWAMP` Болотное дерево<br>`ACACIA` Акация<br>`DARK_OAK` Тёмный дуб<br>`MEGA_REDWOOD` Огромная секвойя<br>`MEGA_PINE` Огромная сосна<br>`TALL_BIRCH` Высокая берёза<br>`CHORUS_PLANT` Дерево хоруса<br>`CRIMSON_FUNGUS` Багровый гриб<br>`WARPED_FUNGUS` Искажённый гриб<br>`AZALEA` Азалия<br>`MANGROVE` Мангровое дерево<br>`TALL_MANGROVE` Высокое мангровое дерево<br>`CHERRY` Вишня<br>`PALE_OAK` Бледный дуб<br>`PALE_OAK_CREAKING` Бледный дуб со скрипцевиной<br>по умолчанию `TREE` |

#### `world.remove_tile_block_custom_tags`

**Удалить кастомные теги блока-сущности** - Удаляет все кастомные теги блока-сущности.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
world.block.remove_tile_block_custom_tags(location(0, 64, 0))
```

Другие формы записи: `world.remove_tile_block_custom_tags` (краткая) · `action("game_remove_tile_block_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока-сущности |

#### `world.chunk_remove_custom_tags`

**Удалить кастомные теги чанка** - Удаляет все кастомные теги чанка.

```python
world.block.chunk_remove_custom_tags(location(0, 64, 0))
```

Другие формы записи: `world.chunk_remove_custom_tags` (краткая) · `action("game_chunk_remove_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение чанка |

#### `world.remove_tile_block_custom_tag`

**Удалить кастомный тег блока-сущности** - Удаляет указанные кастомные теги блока-сущности в указанном местоположении.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
world.block.remove_tile_block_custom_tag(location(0, 64, 0))
```

Другие формы записи: `world.remove_tile_block_custom_tag` (краткая) · `action("game_remove_tile_block_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока-сущности |
| `tag_name` | текст, до 21 | Имя кастомного тега |

#### `world.chunk_remove_custom_tag`

**Удалить кастомный тег чанка** - Удаляет указанные кастомные теги чанка.

```python
world.block.chunk_remove_custom_tag(location(0, 64, 0))
```

Другие формы записи: `world.chunk_remove_custom_tag` (краткая) · `action("game_chunk_remove_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение чанка |
| `tag_names` | текст, до 21 | Названия тегов |

#### `world.remove_container_items`

**Удалить предметы из контейнера** - Удаляет из контейнера на выбранном местоположении указанные предметы.

- Работает с: Любыми контейнерами

```python
world.block.remove_container_items(location(0, 64, 0))
```

Другие формы записи: `world.remove_container_items` (краткая) · `action("game_remove_container_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `items` | предмет, до 35 | Предметы |

#### `world.bone_meal_block`

**Удобрить блок** - Удобряет блок на выбранном местоположении.

```python
world.block.bone_meal_block(location(0, 64, 0))
```

Другие формы записи: `world.bone_meal_block` (краткая) · `action("game_bone_meal_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `count` | число | Количество попыток удобрить |

#### `world.set_block_nbt`

**Установить NBT-теги блока-сущности** - Устанавливает указанный NBT-тег блоку-сущности на местоположении.

- Установить можно только NBT-теги, поддерживаемые целевым блоком-сущностью.
- Работает с: Блоками-сущностями

```python
world.block.set_block_nbt(location(0, 64, 0))
```

Другие формы записи: `world.set_block_nbt` (краткая) · `action("game_set_block_nbt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока-сущности |
| `tag_names` | текст, до 15 | Названия NBT-тегов |
| `tag_values` | текст, до 15 | Значения NBT-тегов |

#### `world.set_block`

**Установить блок** - Устанавливает выбранный тип блока на выбранных местоположениях.

```python
world.block.set_block(block("minecraft:stone"))
```

Другие формы записи: `world.set_block` (краткая) · `action("game_set_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок |
| `locations` | местоположение, до 14 | Местоположения для установки блока |
| `update_blocks` | [вариант](../enums.md#enumsupdate_blocks) | Обновлять блоки вокруг:<br>`TRUE` Обновлять<br>`FALSE` Не обновлять<br>по умолчанию `FALSE` |

#### `world.set_region`

**Установить блоки в регионе** - Устанавливает выбранный тип блока на весь выбранный регион.

```python
world.block.set_region(block("minecraft:stone"))
```

Другие формы записи: `world.set_region` (краткая) · `action("game_set_region", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок |
| `pos_1` | местоположение | Угол региона |
| `pos_2` | местоположение | Противоположный угол региона |

#### `world.set_dried_ghast_hydration`

**Установить влажность высушенному гасту** - Устанавливает влажность высушенному гасту в указанном местоположении.

- Работает с: Высушенными гастами

```python
world.block.set_dried_ghast_hydration(location(0, 64, 0))
```

Другие формы записи: `world.set_dried_ghast_hydration` (краткая) · `action("game_set_dried_ghast_hydration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |
| `hydration` | число | Влажность |

#### `world.set_age`

**Установить возраст блока** - Устанавливает возраст блока на выбранном местоположении.

- Работает с: Любыми блоками, которые могут иметь возраст

```python
world.block.set_age(location(0, 64, 0))
```

Другие формы записи: `world.set_age` (краткая) · `action("game_set_age", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `tick` | число | Возраст |

#### `world.set_sign_waxed`

**Установить вощённость таблички** - Устанавливает вощённость таблички на выбранном местоположении.

- Работает с: Табличками

```python
world.block.set_sign_waxed(location(0, 64, 0))
```

Другие формы записи: `world.set_sign_waxed` (краткая) · `action("game_set_sign_waxed", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение таблички |
| `waxed` | [вариант](../enums.md#enumswaxed) | Вощённость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `world.set_furnace_cook_time`

**Установить время готовки печи** - Устанавливает время готовки печи в указанном местоположении.

- Работает с: Плавильнями, Печами, Коптильнями

```python
world.block.set_furnace_cook_time(location(0, 64, 0))
```

Другие формы записи: `world.set_furnace_cook_time` (краткая) · `action("game_set_furnace_cook_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение печи |
| `time` | число | Время готовки |

#### `world.set_vault_next_state_update_time`

**Установить время до следующего состояния сокровищницы** - Устанавливает время перехода в следующее состояние сокровищнице, находящейся на указанном местоположении.

- По умолчанию устанавливается максимально возможное значение.
- Необходимо установить точное время, когда сокровищница перейдёт в следующее состояние.
- Работает с: Сокровищницами

```python
world.block.set_vault_next_state_update_time(location(0, 64, 0))
```

Другие формы записи: `world.set_vault_next_state_update_time` (краткая) · `action("game_set_vault_next_state_update_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение сокровищницы |
| `time` | число | Время |

#### `world.set_player_head`

**Установить голову игрока** - Устанавливает голову игрока с указанным скином в указанном местоположении.

- Работает с: Головами игроков

```python
world.block.set_player_head(location(0, 64, 0))
```

Другие формы записи: `world.set_player_head` (краткая) · `action("game_set_player_head", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение головы |
| `name_or_uuid` | текст | Значение |
| `receive_type` | [вариант](../enums.md#enumsreceive_type) | Тип значения:<br>`NAME_OR_UUID` Имя или UUID игрока<br>`VALUE` Параметр "value" скина<br>по умолчанию `NAME_OR_UUID` |

#### `world.set_container_name`

**Установить имя контейнеру** - Устанавливает имя контейнеру в указанном местоположении.

- Работает с: Любыми контейнерами

```python
world.block.set_container_name(location(0, 64, 0))
```

Другие формы записи: `world.set_container_name` (краткая) · `action("game_set_container_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `name` | текст | Имя контейнера |

#### `world.set_tile_block_custom_tag`

**Установить кастомный тег блоку-сущности** - Устанавливает указанные кастомные теги блоку-сущности в указанном местоположении.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
world.block.set_tile_block_custom_tag(location(0, 64, 0))
```

Другие формы записи: `world.set_tile_block_custom_tag` (краткая) · `action("game_set_tile_block_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока-сущности |
| `tag_name` | текст, до 15 | Имя кастомного тега |
| `tag_value` | текст, до 15 | Значение кастомного тега |

#### `world.chunk_set_custom_tag`

**Установить кастомный тег чанка** - Устанавливает указанные кастомные теги чанка.

```python
world.block.chunk_set_custom_tag(location(0, 64, 0))
```

Другие формы записи: `world.chunk_set_custom_tag` (краткая) · `action("game_chunk_set_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение чанка |
| `tag_names` | текст, до 15 | Названия тегов |
| `tag_values` | текст, до 15 | Значения тегов |

#### `world.wobble_decorated_pot`

**Установить качание вазы** - Устанавливает указанный тип качания вазы на указанном местоположении.

- Работает с: Вазами

```python
world.block.wobble_decorated_pot(location(0, 64, 0))
```

Другие формы записи: `world.wobble_decorated_pot` (краткая) · `action("game_wobble_decorated_pot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение вазы |
| `style` | [вариант](../enums.md#enumsstyle) | Тип качания:<br>`POSITIVE` Позитивное<br>`NEGATIVE` Негативное<br>по умолчанию `POSITIVE` |

#### `world.set_container_lock`

**Установить ключ контейнера** - Устанавливает ключ контейнеру в указанном местоположении.

- В качестве ключа контейнера служит любой предмет с определённым именем.

```python
world.block.set_container_lock(location(0, 64, 0))
```

Другие формы записи: `world.set_container_lock` (краткая) · `action("game_set_container_lock", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `container_key` | текст | Имя ключа контейнера |

#### `world.set_lectern_book`

**Установить книгу на кафедру** - Устанавливает книгу на кафедру в указанном местоположении.

- Работает с: Кафедрами

```python
world.block.set_lectern_book(location(0, 64, 0))
```

Другие формы записи: `world.set_lectern_book` (краткая) · `action("game_set_lectern_book", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение кафедры |
| `item` | предмет | Книга для установки |
| `page` | число | Страница |

#### `world.set_creaking_heart_natural`

**Установить натуральность скрипцевины** - Устанавливает натуральность скрипцевины в указанном местоположении.

- Натуральность скрипцевины определяет, выпадет ли опыт при её разрушении.
- Работает с: Скрипцевинами

```python
world.block.set_creaking_heart_natural(location(0, 64, 0))
```

Другие формы записи: `world.set_creaking_heart_natural` (краткая) · `action("game_set_creaking_heart_natural", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |
| `natural` | [вариант](../enums.md#enumsnatural) | Натуральность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.set_vault_displayed_item`

**Установить отображаемый предмет сокровищнице** - Устанавливает отображаемый предмет сокровищнице в указанном местоположении.

- При следующей смене отображаемого предмета сокровищница перезапишет установленный предмет.
- Работает с: Сокровищницами

```python
world.block.set_vault_displayed_item(location(0, 64, 0))
```

Другие формы записи: `world.set_vault_displayed_item` (краткая) · `action("game_set_vault_displayed_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение сокровищницы |
| `item` | предмет | Отображаемый предмет |

#### `world.set_block_single_data`

**Установить параметр блоку** - Устанавливает указанный параметр блоку на местоположении на заданное значение.

```python
world.block.set_block_single_data(location(0, 64, 0))
```

Другие формы записи: `world.set_block_single_data` (краткая) · `action("game_set_block_single_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `data` | текст | Изменяемый параметр |
| `value` | текст | Новое значение |

#### `world.set_copper_golem_statue_pose`

**Установить позу статуи медного голема** - Устанавливает указанную позу статуе медного голема в указанном местоположении.

- Работает с: Статуями медного голема

```python
world.block.set_copper_golem_statue_pose(location(0, 64, 0))
```

Другие формы записи: `world.set_copper_golem_statue_pose` (краткая) · `action("game_set_copper_golem_statue_pose", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение статуи |
| `pose` | [вариант](../enums.md#enumspose) | Поза:<br>`STANDING` Стояние<br>`SITTING` Сидение<br>`RUNNING` Бег<br>`STAR` Поза "Звёздочка"<br>по умолчанию `STANDING` |

#### `world.set_campfire_item`

**Установить предмет в костёр** - Устанавливает предмет в костёр в указанном местоположении.

- Работает с: Кострами

```python
world.block.set_campfire_item(location(0, 64, 0))
```

Другие формы записи: `world.set_campfire_item` (краткая) · `action("game_set_campfire_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение костра |
| `item` | предмет | Предмет |
| `cooking_time` | число | Время готовки |
| `slot` | [вариант](../enums.md#enumsslot) | Слот:<br>`FIRST` Первый<br>`SECOND` Второй<br>`THIRD` Третий<br>`FOURTH` Четвёртый<br>по умолчанию `FIRST` |

#### `world.set_brushable_block_item`

**Установить предмет в подозрительный блок** - Устанавливает предмет в подозрительный блок (песок или гравий) в указанном местоположении.

- Работает с: Подозрительным гравием, Подозрительным песком

```python
world.block.set_brushable_block_item(location(0, 64, 0))
```

Другие формы записи: `world.set_brushable_block_item` (краткая) · `action("game_set_brushable_block_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `item` | предмет | Предмет |

#### `world.set_item_in_container_slot`

**Установить предмет в слот контейнера** - Устанавливает предмет в указанный слот контейнера в указанном местоположении.

- Работает с: Любыми контейнерами

```python
world.block.set_item_in_container_slot(location(0, 64, 0))
```

Другие формы записи: `world.set_item_in_container_slot` (краткая) · `action("game_set_item_in_container_slot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `item` | предмет | Предмет |
| `slot` | число | Номер слота |

#### `world.set_container`

**Установить предметы в контейнере** - Устанавливает указанные предметы в контейнеры в указанных местоположениях.

- Работает с: Любыми контейнерами

```python
world.block.set_container(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `world.set_container` (краткая) · `action("game_set_container", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение, до 9 | Местоположения контейнеров |
| `items` | предмет, до 27 | Предметы для установки |

#### `world.set_block_analogue_power`

**Установить силу редстоун-сигнала** - Устанавливает на выбранном местоположении определённую силу сигнала.

- Работает с: Активируемыми блоками

```python
world.block.set_block_analogue_power(location(0, 64, 0))
```

Другие формы записи: `world.set_block_analogue_power` (краткая) · `action("game_set_block_analogue_power", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `power_level` | число | Новая сила сигнала |

#### `world.set_sculk_shrieker_can_summon`

**Установить скалк-крикуну возможность призыва** - Устанавливает указанному скалк-крикуну возможность призыва Хранителя.

- Работает с: Скалк-крикунами

```python
world.block.set_sculk_shrieker_can_summon(location(0, 64, 0))
```

Другие формы записи: `world.set_sculk_shrieker_can_summon` (краткая) · `action("game_set_sculk_shrieker_can_summon", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение скалк-крикуна |
| `can_summon` | [вариант](../enums.md#enumscan_summon) | Возможность призыва:<br>`TRUE` Может призывать<br>`FALSE` Не может призывать<br>по умолчанию `TRUE` |

#### `world.set_sculk_shrieker_warning_level`

**Установить скалк-крикуну уровень опасности** - Устанавливает указанному скалк-крикуну уровень опасности.

- Работает с: Скалк-крикунами

```python
world.block.set_sculk_shrieker_warning_level(location(0, 64, 0))
```

Другие формы записи: `world.set_sculk_shrieker_warning_level` (краткая) · `action("game_set_sculk_shrieker_warning_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение скалк-крикуна |
| `warning_level` | число | Уровень опасности |

#### `world.set_potent_sulfur_state`

**Установить состояние активной серы** - Устанавливает состояние активной серы.

- Работает с: Активной серой

```python
world.block.set_potent_sulfur_state(location(0, 64, 0))
```

Другие формы записи: `world.set_potent_sulfur_state` (краткая) · `action("game_set_potent_sulfur_state", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение активной серы |
| `state` | [вариант](../enums.md#enumsstate) | Новое состояние активной серы:<br>`DRY` Сухое<br>`WET` Мокрое<br>`DORMANT` Бездействующее<br>`ERUPTING` Извергающееся<br>`CONTINUOUS` Непрерывное<br>по умолчанию `DRY` |

#### `world.set_sculk_shrieker_shrieking`

**Установить состояние скалк-крикуну** - Устанавливает указанному скалк-крикуну состояние.

- Работает с: Скалк-крикунами

```python
world.block.set_sculk_shrieker_shrieking(location(0, 64, 0))
```

Другие формы записи: `world.set_sculk_shrieker_shrieking` (краткая) · `action("game_set_sculk_shrieker_shrieking", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение скалк-крикуна |
| `shrieking` | [вариант](../enums.md#enumsshrieking) | Состояние:<br>`TRUE` Кричащий<br>`FALSE` Не кричит<br>по умолчанию `TRUE` |

#### `world.set_creaking_heart_state`

**Установить состояние скрипцевины** - Устанавливает состояние скрипцевины в указанном местоположении.

- Работает с: Скрипцевинами

```python
world.block.set_creaking_heart_state(location(0, 64, 0))
```

Другие формы записи: `world.set_creaking_heart_state` (краткая) · `action("game_set_creaking_heart_state", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |
| `heart_state` | [вариант](../enums.md#enumsheart_state) | Состояние:<br>`UPROOTED` Неактивная<br>`DORMANT` Спящая<br>`AWAKE` Активная<br>по умолчанию `UPROOTED` |

#### `world.block_growth`

**Установить стадию роста блока** - Устанавливает стадию роста для блока на выбранном местоположении.

```python
world.block.block_growth(location(0, 64, 0))
```

Другие формы записи: `world.block_growth` (краткая) · `action("game_block_growth", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `growth_stage` | число | Стадия роста |
| `growth_type` | [вариант](../enums.md#enumsgrowth_type) | Тип роста:<br>`STAGE_NUMBER` Номер стадии роста<br>`PERCENTAGE` Процент роста<br>по умолчанию `STAGE_NUMBER` |

#### `world.set_spawner_entity`

**Установить сущность в спавнере** - Устанавливает спавнеру на выбранном местоположении сущность внутри.

- Работает с: Спавнерами

```python
world.block.set_spawner_entity(location(0, 64, 0))
```

Другие формы записи: `world.set_spawner_entity` (краткая) · `action("game_set_spawner_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение спавнера |
| `entity` | предмет | Яйцо призыва сущности |

#### `world.set_sign_text`

**Установить текст таблички** - Устанавливает текст таблички на выбранном местоположении.

- Работает с: Табличками

```python
world.block.set_sign_text(location(0, 64, 0))
```

Другие формы записи: `world.set_sign_text` (краткая) · `action("game_set_sign_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение таблички |
| `text` | текст | Текст для установки |
| `line` | число | Строка |
| `side` | [вариант](../enums.md#enumsside) | Сторона таблички:<br>`FRONT` Передняя<br>`BACK` Задняя<br>`ALL` Все<br>по умолчанию `FRONT` |

#### `world.set_decorate_pot_sherd`

**Установить украшение вазы** - Устанавливает указанный черепок выбранной стороне вазы на указанном местоположении.

- Работает с: Вазами

```python
world.block.set_decorate_pot_sherd(location(0, 64, 0))
```

Другие формы записи: `world.set_decorate_pot_sherd` (краткая) · `action("game_set_decorate_pot_sherd", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение вазы |
| `item` | предмет | Черепок для установки |
| `side` | [вариант](../enums.md#enumsside) | Сторона вазы:<br>`BACK` Задняя сторона<br>`LEFT` Левая сторона<br>`RIGHT` Правая сторона<br>`FRONT` Передняя сторона<br>по умолчанию `BACK` |

#### `world.set_sign_text_color`

**Установить цвет текста таблички** - Устанавливает цвет и свечение текста таблички в указанном местоположении.

- Работает с: Табличками

```python
world.block.set_sign_text_color(location(0, 64, 0))
```

Другие формы записи: `world.set_sign_text_color` (краткая) · `action("game_set_sign_text_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение таблички |
| `side` | [вариант](../enums.md#enumsside) | Сторона таблички:<br>`FRONT` Передняя<br>`BACK` Задняя<br>`ALL` Все<br>по умолчанию `FRONT` |
| `sign_text_color` | [вариант](../enums.md#enumssign_text_color) | Цвет текста:<br>`WHITE` Белый<br>`ORANGE` Оранжевый<br>`MAGENTA` Пурпурный<br>`LIGHT_BLUE` Голубой<br>`YELLOW` Жёлтый<br>`LIME` Лаймовый<br>`PINK` Розовый<br>`GRAY` Серый<br>`LIGHT_GRAY` Светло-серый<br>`CYAN` Бирюзовый<br>`PURPLE` Фиолетовый<br>`BLUE` Синий<br>`BROWN` Коричневый<br>`GREEN` Зелёный<br>`RED` Красный<br>`BLACK` Чёрный<br>по умолчанию `WHITE` |
| `glowing` | [вариант](../enums.md#enumsglowing) | Свечение текста:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

### Действия с рецептами

Действия, которые добавляют или редактируют рецепты.

#### `world.add_custom_smithing_trim_recipe`

**Добавить кузнечный рецепт отделки** - Добавляет собственный рецепт отделки брони для кузнечного стола.

```python
world.recipe.add_custom_smithing_trim_recipe("Привет")
```

Другие формы записи: `world.add_custom_smithing_trim_recipe` (краткая) · `action("game_add_custom_smithing_trim_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `template` | предмет | Кузнечный шаблон |
| `base` | предмет | Предмет брони |
| `addition` | предмет | Материал отделки |
| `trim` | предмет | Тип узора отделки |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `template_match` | [вариант](../enums.md#enumstemplate_match) | Режим сравнения кузнечного шаблона:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `base_match` | [вариант](../enums.md#enumsbase_match) | Режим сравнения основы:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `addition_match` | [вариант](../enums.md#enumsaddition_match) | Режим сравнения материала отделки:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `copy_data_components` | [вариант](../enums.md#enumscopy_data_components) | Копировать NBT-компоненты на броню:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.add_custom_smithing_transform_recipe`

**Добавить кузнечный рецепт улучшения** - Добавляет в мир кастомный рецепт улучшения снаряжения в кузнечном столе.

```python
world.recipe.add_custom_smithing_transform_recipe("Привет")
```

Другие формы записи: `world.add_custom_smithing_transform_recipe` (краткая) · `action("game_add_custom_smithing_transform_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `template` | предмет | Кузнечный шаблон |
| `base` | предмет | Основа (улучшаемый предмет) |
| `addition` | предмет | Материал улучшения |
| `result` | предмет | Результат улучшения |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `template_match` | [вариант](../enums.md#enumstemplate_match) | Режим сравнения шаблона:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `base_match` | [вариант](../enums.md#enumsbase_match) | Режим сравнения основы:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match` | [вариант](../enums.md#enumsrecipe_match) | Режим сравнения материала улучшения:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `copy_data_components` | [вариант](../enums.md#enumscopy_data_components) | Копировать компоненты основы в результат:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.add_custom_cooking_recipe`

**Добавить рецепт выплавки** - Добавляет собственный рецепт для печи, плавильной печи, коптильни или костра в игру.

```python
world.recipe.add_custom_cooking_recipe("Привет")
```

Другие формы записи: `world.add_custom_cooking_recipe` (краткая) · `action("game_add_custom_cooking_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `input` | предмет | Ингредиент для переплавки |
| `result` | предмет | Результат выплавки |
| `experience` | число | Количество опыта за выплавку |
| `cooking_time` | число | Время приготовления в тиках |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `input_match` | [вариант](../enums.md#enumsinput_match) | Режим сравнения ингредиента:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_type` | [вариант](../enums.md#enumsrecipe_type) | Тип печи:<br>`FURNACE` Печь<br>`BLASTING` Плавильная печь<br>`SMOKING` Коптильня<br>`CAMPFIRE` Костёр<br>по умолчанию `FURNACE` |
| `category` | [вариант](../enums.md#enumscategory) | Категория рецепта:<br>`FOOD` Еда<br>`BLOCKS` Блоки<br>`MISC` Разное<br>по умолчанию `MISC` |

#### `world.add_custom_stonecutting_recipe`

**Добавить рецепт камнереза** - Добавляет собственный рецепт распила для камнереза.

```python
world.recipe.add_custom_stonecutting_recipe("Привет")
```

Другие формы записи: `world.add_custom_stonecutting_recipe` (краткая) · `action("game_add_custom_stonecutting_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `input` | предмет | Исходный блок |
| `result` | предмет | Результат распила |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `input_match` | [вариант](../enums.md#enumsinput_match) | Режим сравнения исходного предмета:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |

#### `world.add_custom_crafting_recipe`

**Добавить рецепт крафта** - Добавляет собственный рецепт крафта в мир.

```python
world.recipe.add_custom_crafting_recipe("Привет")
```

Другие формы записи: `world.add_custom_crafting_recipe` (краткая) · `action("game_add_custom_crafting_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `items` | предмет, до 9 | Ингредиенты |
| `result` | предмет | Результат |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `recipe_match_slot_1` | [вариант](../enums.md#enumsrecipe_match_slot_1) | Режим сравнения (слот 1):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_2` | [вариант](../enums.md#enumsrecipe_match_slot_2) | Режим сравнения (слот 2):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_3` | [вариант](../enums.md#enumsrecipe_match_slot_3) | Режим сравнения (слот 3):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_4` | [вариант](../enums.md#enumsrecipe_match_slot_4) | Режим сравнения (слот 4):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_5` | [вариант](../enums.md#enumsrecipe_match_slot_5) | Режим сравнения (слот 5):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_6` | [вариант](../enums.md#enumsrecipe_match_slot_6) | Режим сравнения (слот 6):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_7` | [вариант](../enums.md#enumsrecipe_match_slot_7) | Режим сравнения (слот 7):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_8` | [вариант](../enums.md#enumsrecipe_match_slot_8) | Режим сравнения (слот 8):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_match_slot_9` | [вариант](../enums.md#enumsrecipe_match_slot_9) | Режим сравнения (слот 9):<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `recipe_type` | [вариант](../enums.md#enumsrecipe_type) | Тип рецепта:<br>`SHAPED` С формой<br>`SHAPELESS` Без формы<br>по умолчанию `SHAPED` |
| `category` | [вариант](../enums.md#enumscategory) | Категория рецепта:<br>`BUILDING` Строительство<br>`REDSTONE` Редстоун<br>`EQUIPMENT` Снаряжение<br>`MISC` Разное<br>по умолчанию `MISC` |

#### `world.add_custom_transmute_recipe`

**Добавить рецепт трансмутации** - Добавляет собственный рецепт трансмутации предмета в мир.

```python
world.recipe.add_custom_transmute_recipe("Привет")
```

Другие формы записи: `world.add_custom_transmute_recipe` (краткая) · `action("game_add_custom_transmute_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст | ID рецепта |
| `input` | предмет | Исходный предмет |
| `material` | предмет | Материал |
| `result` | предмет | Результат трансмутации |
| `replace_vanilla` | [вариант](../enums.md#enumsreplace_vanilla) | Заменить ванильный рецепт:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `input_match` | [вариант](../enums.md#enumsinput_match) | Режим сравнения исходного предмета:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `material_match` | [вариант](../enums.md#enumsmaterial_match) | Режим сравнения материала:<br>`EXACT` Полное соответствие<br>`IGNORE_NAME_DURABILITY` Игнорировать имя и прочность<br>`IGNORE_NAME_DURABILITY_ENCHANTMENTS` Игнорировать имя, прочность и зачарования<br>`CUSTOM_TAGS_CONTAINS` По содержанию кастомных тегов<br>`MINECRAFT_TAG` По содержанию Minecraft-тегов<br>`ITEM_TYPE` Тип предмета<br>по умолчанию `EXACT` |
| `category` | [вариант](../enums.md#enumscategory) | Категория рецепта:<br>`BUILDING` Строительство<br>`REDSTONE` Редстоун<br>`EQUIPMENT` Снаряжение<br>`MISC` Разное<br>по умолчанию `MISC` |

#### `world.clear_custom_recipes`

**Очистить кастомные рецепты** - Удаляет все кастомные рецепты мира.

```python
world.recipe.clear_custom_recipes()
```

Другие формы записи: `world.clear_custom_recipes` (краткая) · `action("game_clear_custom_recipes", ...)`.

#### `world.remove_custom_recipe`

**Удалить кастомный рецепт** - Удаляет кастомный рецепт из мира.

```python
world.recipe.remove_custom_recipe("Привет", "Привет")
```

Другие формы записи: `world.remove_custom_recipe` (краткая) · `action("game_remove_custom_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 27 | ID рецептов |
| `remove_vanilla` | [вариант](../enums.md#enumsremove_vanilla) | Тип рецепта:<br>`TRUE` Ванильный<br>`FALSE` Кастомный<br>по умолчанию `FALSE` |

### Действия с событиями

Действия, которые изменяют поведение события.

#### `world.uncancel_event`

**Возврат события** - Снимает отмену с события, которое запустило этот код.

```python
world.event.uncancel_event()
```

Другие формы записи: `world.uncancel_event` (краткая) · `action("game_uncancel_event", ...)`.

#### `world.cancel_event`

**Отменить событие** - Отменяет событие, которое запустило этот код.

```python
world.event.cancel_event()
```

Другие формы записи: `world.cancel_event` (краткая) · `action("game_cancel_event", ...)`.

#### `world.clear_exploded_blocks`

**Очистить взорванные блоки** - Возвращает взорванные блоки в исходное положение.

- Работает с: Событием "Блок взрывается", Событием "Сущность взрывается"

```python
world.event.clear_exploded_blocks(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `world.clear_exploded_blocks` (краткая) · `action("game_clear_exploded_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение, до 27 | Местоположения блоков |

#### `world.set_event_move_allowed`

**Разрешить передвижение** - Разрешает передвижение, если оно не удалось.

- Работает с: Событием "Игроку не удалось передвинуться"

```python
world.event.set_event_move_allowed(enums.allowed.TRUE)
```

Другие формы записи: `world.set_event_move_allowed` (краткая) · `action("game_set_event_move_allowed", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `allowed` | [вариант](../enums.md#enumsallowed) | Разрешить передвижение:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.hide_event_message`

**Убрать сообщение события** - Убирает сообщение события, которое запустило этот код.

- Работает с: Событием "Игрок умирает", Событием "Игрок зашёл в мир", Событием "Игрок вышел из мира"

```python
world.event.hide_event_message(enums.hide.TRUE)
```

Другие формы записи: `world.hide_event_message` (краткая) · `action("game_hide_event_message", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hide` | [вариант](../enums.md#enumshide) | Убрать сообщение:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.set_event_knockback_vector`

**Установить вектор отталкивания события** - Устанавливает вектор отталкивания, связанный с этим событием.

- Работает с: Событием "Сущность отталкивается", Событием "Игрок отталкивается"

```python
world.event.set_event_knockback_vector(vector(0, 1, 0))
```

Другие формы записи: `world.set_event_knockback_vector` (краткая) · `action("game_set_event_knockback_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `knockback` | вектор | Вектор отталкивания |

#### `world.set_event_velocity`

**Установить вектор скорости события** - Устанавливает вектор скорости, связанный с этим событием.

- Работает с: Событием "Игрок изменил вектор скорости"

```python
world.event.set_event_velocity(vector(0, 1, 0))
```

Другие формы записи: `world.set_event_velocity` (краткая) · `action("game_set_event_velocity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `velocity` | вектор | Вектор скорости |

#### `world.set_event_combust_duration`

**Установить время горения события** - Устанавливает время горения, связанное с этим событием.

- Работает с: Событием "Сущность загорелась", Событием "Игрок загорелся"

```python
world.event.set_event_combust_duration(1)
```

Другие формы записи: `world.set_event_combust_duration` (краткая) · `action("game_set_event_combust_duration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `duration` | число | Время горения |

#### `world.set_event_should_drop_leash`

**Установить выпадение поводка** - Устанавливает выпадение поводка, связанного с событием.

- Работает с: Событиями отвязывания

```python
world.event.set_event_should_drop_leash(enums.should_drop_leash.TRUE)
```

Другие формы записи: `world.set_event_should_drop_leash` (краткая) · `action("game_set_event_should_drop_leash", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `should_drop_leash` | [вариант](../enums.md#enumsshould_drop_leash) | Выпадение поводка:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.set_event_item_cooldown`

**Установить задержку предмета события** - Устанавливает задержку предмета, связанную с этим событием.

- Работает с: Событием "Игрок использует предмет с задержкой", Событием "Игрок получает задержку для группы предметов"

```python
world.event.set_event_item_cooldown(1)
```

Другие формы записи: `world.set_event_item_cooldown` (краткая) · `action("game_set_event_item_cooldown", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cooldown` | число | Задержка в тиках |

#### `world.set_event_sound`

**Установить звук события** - Устанавливает звук, связанный с этим событием, заменяя исходный.

```python
world.event.set_event_sound(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `world.set_event_sound` (краткая) · `action("game_set_event_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sound` | звук | Проигрываемый звук |

#### `world.set_event_exhaustion`

**Установить истощение события** - Устанавливает значение истощения, связанное с этим событием.

- Работает с: Событием "Игрок истощается"

```python
world.event.set_event_exhaustion(1)
```

Другие формы записи: `world.set_event_exhaustion` (краткая) · `action("game_set_event_exhaustion", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `exhaustion` | число | Количество истощения |

#### `world.set_event_target_slot`

**Установить конечный слот события** - Устанавливает конечный слот, связанный с этим событием.

- Работает с: Событием "Игрок находит предмет в инвентаре"

```python
world.event.set_event_target_slot(1)
```

Другие формы записи: `world.set_event_target_slot` (краткая) · `action("game_set_event_target_slot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `target` | число | Слот для установки |

#### `world.set_event_heal`

**Установить лечение события** - Устанавливает значение лечения, связанное с этим событием.

- Работает с: Событием "Сущность исцеляется", Событием "Игрок восстанавливает здоровье"

```python
world.event.set_event_heal(1)
```

Другие формы записи: `world.set_event_heal` (краткая) · `action("game_set_event_heal", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `heal` | число | Количество лечения |

#### `world.set_event_source_slot`

**Установить начальный слот события** - Устанавливает начальный слот, связанный с этим событием.

- Работает с: Событием "Игрок находит предмет в инвентаре"

```python
world.event.set_event_source_slot(1)
```

Другие формы записи: `world.set_event_source_slot` (краткая) · `action("game_set_event_source_slot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `source_slot` | число | Слот для установки |

#### `world.set_event_experience`

**Установить опыт события** - Устанавливает значение опыта, связанное с этим событием.

- Работает с: Событиями убийства, Событием "Игрок рыбачит", Событием "Игрок поднял сферу опыта"

```python
world.event.set_event_experience(1)
```

Другие формы записи: `world.set_event_experience` (краткая) · `action("game_set_event_experience", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `experience` | число | Количество опыта |

#### `world.set_event_enchantment_offers`

**Установить предлагаемые зачарования события** - Устанавливает предлагаемые зачарования события.

- Работает с: Событием "Игрок выбирает зачарование"

```python
world.event.set_event_enchantment_offers("Привет", "Привет")
```

Другие формы записи: `world.set_event_enchantment_offers` (краткая) · `action("game_set_event_enchantment_offers", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `enchantments` | текст, до 3 | Предлагаемые зачарования |
| `levels` | число, до 3 | Уровни зачарований |
| `costs` | число, до 3 | Стоимость зачарований |

#### `world.set_event_item`

**Установить предмет события** - Устанавливает предмет, связанный с этим событием.

- Работает с: Событием "Блок выбрасывает предмет", Событием "Раздатчик надевает броню", Событием "Сущность выбрасывает предмет", Событием "Сущность подбирает предмет", Событием "Игрок кликает в инвентаре", Событием "Игрок кликает в своём инвентаре", Событием "Игрок употребляет предмет", Событием "Игрок крафтит предмет", Событием "Игрок выбрасывает предмет", Событием "Игрок изменяет книгу", Событием "Игрок поднял снаряд", Событием "Игрок получает результат", Событием "Ведьма кидает зелье"

```python
world.event.set_event_item(item("stone"))
```

Другие формы записи: `world.set_event_item` (краткая) · `action("game_set_event_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Новый предмет события |

#### `world.set_event_items`

**Установить предметы события** - Устанавливает предметы, связанные с этим событием.

- Работает с: Событием "Блок ломает блок", Событием "Блок выбрасывает лут", Событием "Печь закончила плавку", Событием "Пиглин торгуется", Событием "Игрок собирает урожай", Событием "Игрок находит предмет в инвентаре", Событием "Игрок выложил крафт", Событием "Игрок вырезает блок"

```python
world.event.set_event_items(item("stone"), item("stone"))
```

Другие формы записи: `world.set_event_items` (краткая) · `action("game_set_event_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 36 | Предметы для установки |

#### `world.set_event_gamemode`

**Установить режим игры события** - Устанавливает режим игры, связанный с событием.

- Работает с: Событием "Игрок запросил меню смены режима игры"

```python
world.event.set_event_gamemode(enums.gamemode.SURVIVAL)
```

Другие формы записи: `world.set_event_gamemode` (краткая) · `action("game_set_event_gamemode", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gamemode` | [вариант](../enums.md#enumsgamemode) | Режим игры:<br>`SURVIVAL` Выживание<br>`CREATIVE` Творческий<br>`ADVENTURE` Приключение<br>`SPECTATOR` Наблюдатель<br>по умолчанию `SURVIVAL` |

#### `world.set_event_projectile`

**Установить снаряд события** - Заменяет снаряд, связанный с этим событием.

```python
world.event.set_event_projectile(item("stone"))
```

Другие формы записи: `world.set_event_projectile` (краткая) · `action("game_set_event_projectile", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `projectile` | предмет | Снаряд |
| `name` | текст | Отображаемое имя снаряда |

#### `world.set_event_should_play_effect`

**Установить создание частиц события** - Устанавливает, будут ли созданы частицы, связанные с событием.

- Работает с: Событием "Блок не смог выбросить предмет"

```python
world.event.set_event_should_play_effect(enums.should_play_effect.TRUE)
```

Другие формы записи: `world.set_event_should_play_effect` (краткая) · `action("game_set_event_should_play_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `should_play_effect` | [вариант](../enums.md#enumsshould_play_effect) | Создание частиц:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.set_event_death_screen_message`

**Установить сообщение экрана смерти** - Устанавливает сообщение при смерти, отображаемое на экране смерти, связанное с этим событием.

- Устанавливаемое сообщение ограничено 256 символами.
- Если передано пустое значение, устанавливается сообщение по умолчанию.
- Работает с: Событием "Игрок умирает"

```python
world.event.set_event_death_screen_message("Привет")
```

Другие формы записи: `world.set_event_death_screen_message` (краткая) · `action("game_set_event_death_screen_message", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `message` | текст | Сообщение |

#### `world.set_event_anvil_damage_state`

**Установить состояние поломки наковальни** - Устанавливает состояние поломки наковальни.

- Работает с: Событием "Игрок повреждает наковальню"

```python
world.event.set_event_anvil_damage_state(enums.damage_state.FULL)
```

Другие формы записи: `world.set_event_anvil_damage_state` (краткая) · `action("game_set_event_anvil_damage_state", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage_state` | [вариант](../enums.md#enumsdamage_state) | Состояние поломки:<br>`FULL` Целая (full)<br>`CHIPPED` Сколотая (chipped)<br>`DAMAGED` Повреждённая (damaged)<br>`BROKEN` Сломанная (broken)<br>по умолчанию `FULL` |

#### `world.set_event_anvil_repair_cost`

**Установить стоимость действия наковальни** - Устанавливает стоимость действия в наковальне.

- Работает с: Событием "Игрок получает результат"

```python
world.event.set_event_anvil_repair_cost(1)
```

Другие формы записи: `world.set_event_anvil_repair_cost` (краткая) · `action("game_set_event_anvil_repair_cost", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `repair_cost` | число | Стоимость |
| `repair_cost_type` | [вариант](../enums.md#enumsrepair_cost_type) | Тип стоимости:<br>`REPAIR_COST` Конечная стоимость<br>`REPAIR_ITEM_COUNT_COST` Расход предметов для починки<br>`MAXIMUM_REPAIR_COST` Максимальная стоимость<br>по умолчанию `REPAIR_COST` |
| `bypass_cost` | [вариант](../enums.md#enumsbypass_cost) | Игнорирование стоимости:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `world.set_event_uery_info`

**Установить теги в полученную информацию** - Устанавливает дополнительные теги в полученную отладочную информацию, которые скопируются в буфер обмена, если событие не отменено.

- Изменения касаются только дополнительной информации.
- Работает с: Событием "Игрок получает информацию о блоке", Событием "Игрок получает информацию о сущности"

```python
world.event.set_event_uery_info("Привет")
```

Другие формы записи: `world.set_event_uery_info` (краткая) · `action("game_set_event_uery_info", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `information` | текст | Дополнительные теги |

#### `world.set_event_damage`

**Установить урон события** - Устанавливает урон, связанный с этим событием.

- Работает с: Событиями урона, Событием "Игрок повреждает предмет"

```python
world.event.set_event_damage(1)
```

Другие формы записи: `world.set_event_damage` (краткая) · `action("game_set_event_damage", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage` | число | Количество урона |

### Действия со скорбордами

Действия, которые создают или изменяют скорборды.

#### `world.set_scoreboard_title`

**Изменить заголовок скорборда** - Изменяет заголовок указанного скорборда.

```python
world.scoreboard.set_scoreboard_title("Привет")
```

Другие формы записи: `world.set_scoreboard_title` (краткая) · `action("game_set_scoreboard_title", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `title` | текст | Новый заголовок |

#### `world.clear_scoreboard_scores`

**Очистить значения скорборда** - Очищает все значения указанного скорборда.

```python
world.scoreboard.clear_scoreboard_scores("Привет")
```

Другие формы записи: `world.clear_scoreboard_scores` (краткая) · `action("game_clear_scoreboard_scores", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |

#### `world.create_scoreboard`

**Создать скорборд** - Создаёт скорборд с определённым ID. Чтобы отобразить скорборд игроку, используйте действие "Показать скорборд".

```python
world.scoreboard.create_scoreboard("Привет")
```

Другие формы записи: `world.create_scoreboard` (краткая) · `action("game_create_scoreboard", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `display_name` | текст | Заголовок |

#### `world.remove_scoreboard_score_by_score`

**Удалить значение скорборда по счёту** - Удаляет значение указанного скорборда по счёту.

```python
world.scoreboard.remove_scoreboard_score_by_score("Привет")
```

Другие формы записи: `world.remove_scoreboard_score_by_score` (краткая) · `action("game_remove_scoreboard_score_by_score", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `score` | число | Счёт линий для удаления |

#### `world.remove_scoreboard_score_by_name`

**Удалить значение скорборда по тексту** - Удаляет значение указанной строки в скорборде.

```python
world.scoreboard.remove_scoreboard_score_by_name("Привет")
```

Другие формы записи: `world.remove_scoreboard_score_by_name` (краткая) · `action("game_remove_scoreboard_score_by_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `text` | текст | ID линии |

#### `world.remove_scoreboard`

**Удалить скорборд** - Удаляет указанный скорборд.

```python
world.scoreboard.remove_scoreboard("Привет")
```

Другие формы записи: `world.remove_scoreboard` (краткая) · `action("game_remove_scoreboard", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |

#### `world.set_scoreboard_score`

**Установить значение скорборда** - Устанавливает значение указанной строке в скорборде.

```python
world.scoreboard.set_scoreboard_score("Привет")
```

Другие формы записи: `world.set_scoreboard_score` (краткая) · `action("game_set_scoreboard_score", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `text` | текст | ID линии |
| `score` | число | Счёт |

#### `world.set_scoreboard_line`

**Установить линию в скорборде** - Устанавливает линию в скорборде.

```python
world.scoreboard.set_scoreboard_line("Привет")
```

Другие формы записи: `world.set_scoreboard_line` (краткая) · `action("game_set_scoreboard_line", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `line` | текст | ID линии |
| `display` | текст | Отображаемый текст |
| `score` | число | Значение |
| `format_content` | текст | Формат текста |
| `format` | [вариант](../enums.md#enumsformat) | Тип формата:<br>`BLANK` Пустое<br>`FIXED` Текстовое<br>`STYLED` Стиль<br>`RESET` Обычное<br>по умолчанию `BLANK` |

#### `world.set_scoreboard_line_display`

**Установить отображаемый текст линии скорборда** - Устанавливает указанной линии скорборда отображаемый текст.

```python
world.scoreboard.set_scoreboard_line_display("Привет")
```

Другие формы записи: `world.set_scoreboard_line_display` (краткая) · `action("game_set_scoreboard_line_display", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `line` | текст | ID линии |
| `display` | текст | Отображаемый текст |

#### `world.set_scoreboard_line_format`

**Установить формат числа линии скорборда** - Устанавливает формат отображения числа (счёта) указанной линии скорборда.

```python
world.scoreboard.set_scoreboard_line_format("Привет")
```

Другие формы записи: `world.set_scoreboard_line_format` (краткая) · `action("game_set_scoreboard_line_format", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `line` | текст | ID линии |
| `format_content` | текст | Формат текста |
| `format` | [вариант](../enums.md#enumsformat) | Тип формата:<br>`BLANK` Пустое<br>`FIXED` Текстовое<br>`STYLED` Стиль<br>`RESET` Обычное<br>по умолчанию `BLANK` |

#### `world.set_scoreboard_number_format`

**Установить форматирование значений скорборда** - Устанавливает форматирование значений для скорборда.

```python
world.scoreboard.set_scoreboard_number_format("Привет")
```

Другие формы записи: `world.set_scoreboard_number_format` (краткая) · `action("game_set_scoreboard_number_format", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |
| `format_content` | текст | Формат текста |
| `format` | [вариант](../enums.md#enumsformat) | Тип формата:<br>`BLANK` Пустое<br>`FIXED` Текстовое<br>`STYLED` Стиль<br>`RESET` Обычное<br>по умолчанию `BLANK` |

### Диалоговые окна

Действия для создания и настройки собственных диалоговых окон.

#### `world.add_single_option_dialog_input`

**Добавить выбор варианта** - Добавляет в диалоговое окно кнопку, которая переключает варианты из списка.

```python
world.dialog.add_single_option_dialog_input("Привет")
```

Другие формы записи: `world.add_single_option_dialog_input` (краткая) · `action("game_add_single_option_dialog_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `input_id` | текст | ID поля |
| `label` | текст | Подпись |
| `element_width` | число | Ширина поля |
| `default_option` | текст | ID варианта по умолчанию |
| `option_ids` | текст, до 12 | ID вариантов |
| `option_labels` | текст, до 12 | Подписи вариантов |
| `show_label` | [вариант](../enums.md#enumsshow_label) | Показывать подпись:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.add_dialog_button`

**Добавить кнопку в диалоговое окно** - Добавляет кнопку в диалоговое окно. В окне с кнопкой выхода первая добавленная кнопка становится кнопкой выхода. В окне подтверждения заменяет кнопки "Да" и "Нет", в уведомлении - единственную кнопку.

```python
world.dialog.add_dialog_button("Привет")
```

Другие формы записи: `world.add_dialog_button` (краткая) · `action("game_add_dialog_button", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `label` | текст | Надпись |
| `tooltip` | текст | Подсказка при наведении |
| `value` | текст | Значение |
| `button_width` | число | Ширина кнопки |
| `button_type` | [вариант](../enums.md#enumsbutton_type) | Действие кнопки:<br>`ID` Кастомный клик с ID из значения<br>`SUGGEST_TEXT` Вставить значение в чат<br>`OPEN_URL` Открыть ссылку из значения<br>`COPY_TO_CLIPBOARD` Скопировать значение<br>`OPEN_DIALOG` Открыть диалоговое окно с ID из значения<br>по умолчанию `ID` |

#### `world.add_boolean_option_dialog_input`

**Добавить переключатель** - Добавляет в диалоговое окно галочку, которую игрок может включить или выключить.

```python
world.dialog.add_boolean_option_dialog_input("Привет")
```

Другие формы записи: `world.add_boolean_option_dialog_input` (краткая) · `action("game_add_boolean_option_dialog_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `input_id` | текст | ID поля |
| `label` | текст | Подпись |
| `initial_value` | [вариант](../enums.md#enumsinitial_value) | Начальное значение:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |

#### `world.add_text_box_dialog_input`

**Добавить поле ввода текста** - Добавляет в диалоговое окно поле, в которое игрок может ввести текст.

```python
world.dialog.add_text_box_dialog_input("Привет")
```

Другие формы записи: `world.add_text_box_dialog_input` (краткая) · `action("game_add_text_box_dialog_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `input_id` | текст | ID поля |
| `label` | текст | Подпись |
| `initial_content` | текст | Начальный текст |
| `element_width` | число | Ширина поля |
| `max_chars` | число | Максимум символов |
| `max_lines` | число | Максимум строк (0 - одна строка) |
| `element_height` | число | Высота поля (0 - по умолчанию) |
| `show_label` | [вариант](../enums.md#enumsshow_label) | Показывать подпись:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.add_number_range_dialog_input`

**Добавить ползунок числа** - Добавляет в диалоговое окно ползунок для выбора числа из диапазона.

```python
world.dialog.add_number_range_dialog_input("Привет")
```

Другие формы записи: `world.add_number_range_dialog_input` (краткая) · `action("game_add_number_range_dialog_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `input_id` | текст | ID поля |
| `label` | текст | Подпись |
| `min_value` | число | Минимальное значение |
| `max_value` | число | Максимальное значение |
| `initial_value` | число | Начальное значение |
| `step` | число | Шаг |
| `element_width` | число | Ширина ползунка |
| `display_format` | текст | Формат подписи (%s - значение, %1$s - подпись) |

#### `world.add_item_dialog_body`

**Добавить предмет** - Добавляет предмет с подписью в тело диалогового окна.

```python
world.dialog.add_item_dialog_body("Привет")
```

Другие формы записи: `world.add_item_dialog_body` (краткая) · `action("game_add_item_dialog_body", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `item` | предмет | Предмет |
| `item_width` | число | Ширина предмета |
| `item_height` | число | Высота предмета |
| `label` | текст | Подпись |
| `label_width` | число | Ширина подписи |
| `show_decorations` | [вариант](../enums.md#enumsshow_decorations) | Показывать количество и прочность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `show_tooltip` | [вариант](../enums.md#enumsshow_tooltip) | Показывать описание при наведении:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.add_text_dialog_body`

**Добавить текст** - Добавляет блок текста в тело диалогового окна.

```python
world.dialog.add_text_dialog_body("Привет")
```

Другие формы записи: `world.add_text_dialog_body` (краткая) · `action("game_add_text_dialog_body", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `text` | текст | Текст |
| `element_width` | число | Ширина текста |

#### `world.create_dialog`

**Создать диалоговое окно** - Создаёт диалоговое окно с указанным ID. Если окно с таким ID уже есть, оно создаётся заново.

```python
world.dialog.create_dialog("Привет")
```

Другие формы записи: `world.create_dialog` (краткая) · `action("game_create_dialog", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `title` | текст | Заголовок |
| `close_with_escape` | [вариант](../enums.md#enumsclose_with_escape) | Закрывать по Esc:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `after_action` | [вариант](../enums.md#enumsafter_action) | После нажатия кнопки:<br>`CLOSE` Закрыть окно<br>`NONE` Ничего не делать<br>`WAIT_FOR_RESPONSE` Ждать ответа<br>по умолчанию `CLOSE` |
| `type` | [вариант](../enums.md#enumstype) | Тип окна:<br>`MULTI_ACTION` Несколько кнопок<br>`MULTI_ACTION_WITH_EXIT` Несколько кнопок и кнопка выхода<br>`CONFIRMATION` Подтверждение (да/нет)<br>`NOTICE` Уведомление (одна кнопка)<br>по умолчанию `MULTI_ACTION` |

#### `world.remove_dialog_input_by_id`

**Удалить поле диалогового окна** - Удаляет из диалогового окна поле ввода с указанным ID.

```python
world.dialog.remove_dialog_input_by_id("Привет")
```

Другие формы записи: `world.remove_dialog_input_by_id` (краткая) · `action("game_remove_dialog_input_by_id", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `input_id` | текст | ID поля |

#### `world.set_dialog_title`

**Установить заголовок** - Изменяет заголовок диалогового окна.

```python
world.dialog.set_dialog_title("Привет")
```

Другие формы записи: `world.set_dialog_title` (краткая) · `action("game_set_dialog_title", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `title` | текст | Заголовок |

#### `world.set_dialog_button_columns`

**Установить количество столбцов кнопок** - Устанавливает, в скольких столбцах расположены кнопки. Работает только с окнами с несколькими кнопками.

```python
world.dialog.set_dialog_button_columns("Привет")
```

Другие формы записи: `world.set_dialog_button_columns` (краткая) · `action("game_set_dialog_button_columns", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `columns` | число | Количество столбцов |

#### `world.set_dialog_type`

**Установить тип диалогового окна** - Изменяет тип диалогового окна. Уже добавленные кнопки по возможности сохраняются.

```python
world.dialog.set_dialog_type("Привет")
```

Другие формы записи: `world.set_dialog_type` (краткая) · `action("game_set_dialog_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |
| `type` | [вариант](../enums.md#enumstype) | Тип окна:<br>`MULTI_ACTION` Несколько кнопок<br>`MULTI_ACTION_WITH_EXIT` Несколько кнопок и кнопка выхода<br>`CONFIRMATION` Подтверждение (да/нет)<br>`NOTICE` Уведомление (одна кнопка)<br>по умолчанию `MULTI_ACTION` |

### Настройки мира

Действия, которые воздействуют на мир.

#### `world.set_world_time`

**Установить время мира** - Устанавливает время мира в тиках.

```python
world.settings.set_world_time(1)
```

Другие формы записи: `world.set_world_time` (краткая) · `action("game_set_world_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `time` | число | Время в тиках |

#### `world.set_block_drops_enabled`

**Установить выпадение блоков** - Устанавливает правило в мире на выпадение блоков при их разрушении.

```python
world.settings.set_block_drops_enabled(enums.enable.TRUE)
```

Другие формы записи: `world.set_block_drops_enabled` (краткая) · `action("game_set_block_drops_enabled", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `enable` | [вариант](../enums.md#enumsenable) | Выпадение блоков:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `world.set_world_simulation_distance`

**Установить дистанцию симуляции мира** - Устанавливает дистанцию симуляции чанков для мира.

```python
world.settings.set_world_simulation_distance(1)
```

Другие формы записи: `world.set_world_simulation_distance` (краткая) · `action("game_set_world_simulation_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `distance` | число | Дистанция симуляции в чанках (2-32) |

#### `world.set_world_gamerule`

**Установить игровое правило мира** - Устанавливает определённое игровое правило (gamerule) мира.

- Оставьте аргумент "Значение" пустым, чтобы сбросить правило к значению по умолчанию.

```python
world.settings.set_world_gamerule(enums.gamerule.DISABLE_RAIDS)
```

Другие формы записи: `world.set_world_gamerule` (краткая) · `action("game_set_world_gamerule", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gamerule` | [вариант](../enums.md#enumsgamerule) | Игровое правило:<br>`DISABLE_RAIDS` Рейды (raids)<br>`DO_DAYLIGHT_CYCLE` Смена дня и ночи (advance_time)<br>`DO_ENTITY_DROPS` Выпадение предметов из сущностей (entity_drops)<br>`DO_FIRE_TICK` Радиус распространения огня вокруг игроков (fire_spread_radius_around_player)<br>`DO_IMMEDIATE_RESPAWN` Мгновенное возрождение (immediate_respawn)<br>`DO_INSOMNIA` Появление фантомов (spawn_phantoms)<br>`DO_MOB_LOOT` Выпадение добычи с мобов (mob_drops)<br>`DO_MOB_SPAWNING` Появление мобов (spawn_mobs)<br>`DO_PATROL_SPAWNING` Патрули Разбойников (spawn_patrols)<br>`DO_TILE_DROPS` Выпадение блоков (block_drops)<br>`DO_TRADER_SPAWNING` Странствующие торговцы (spawn_wandering_traders)<br>`DO_WEATHER_CYCLE` Изменения погоды (advance_weather)<br>`DROWNING_DAMAGE` Урон от утопления (drowning_damage)<br>`FALL_DAMAGE` Урон от падения (fall_damage)<br>`FIRE_DAMAGE` Урон от огня (fire_damage)<br>`FORGIVE_DEAD_PLAYERS` Прощение умерших игроков (forgive_dead_players)<br>`KEEP_INVENTORY` Сохранение инвентаря при смерти (keep_inventory)<br>`MOB_GRIEFING` Разрушительные действия мобов (mob_griefing)<br>`PROJECTILES_CAN_BREAK_BLOCKS` Снаряды могут разрушать блоки (projectiles_can_break_blocks)<br>`SHOW_DEATH_MESSAGES` Сообщения о смерти (show_death_messages)<br>`NATURAL_REGENERATION` Регенерация здоровья (natural_health_regeneration)<br>`UNIVERSAL_ANGER` Слепая ярость (universal_anger)<br>`PLAYERS_SLEEPING_PERCENTAGE` Процент спящих игроков (players_sleeping_percentage)<br>`REDUCED_DEBUG_INFO` Сокращённый экран отладки (reduced_debug_info)<br>`FREEZE_DAMAGE` Урон от замерзания (freeze_damage)<br>`RANDOM_TICK_SPEED` Частота случайных тиков (random_tick_speed)<br>`MAX_ENTITY_CRAMMING` Предел сущностей в одном блоке (max_entity_cramming)<br>`SPAWN_RADIUS` Радиус возрождения (respawn_radius)<br>`LAVA_SOURCE_CONVERSION` Возобновление источников лавы (lava_source_conversion)<br>`WATER_SOURCE_CONVERSION` Возобновление источников воды (water_source_conversion)<br>`TNT_EXPLOSION_DROP_DECAY` Потеря части добычи при взрыве динамита (tnt_explosion_drop_decay)<br>`BLOCK_EXPLOSION_DROP_DECAY` Потеря части добычи при взрыве от взаимодействия с блоком (block_explosion_drop_decay)<br>`MOB_EXPLOSION_DROP_DECAY` Потеря части добычи при взрыве от моба (mob_explosion_drop_decay)<br>`DO_LIMITED_CRAFTING` Создание только по рецепту (limited_crafting)<br>`PLAYERS_NETHER_PORTAL_DEFAULT_DELAY` Время прохождения портала Незера вне творческого режима (players_nether_portal_default_delay)<br>`PLAYERS_NETHER_PORTAL_CREATIVE_DELAY` Время прохождения портала Незера в творческом режиме (players_nether_portal_creative_delay)<br>`SNOW_ACCUMULATION_HEIGHT` Высота снежного покрова (max_snow_accumulation_height)<br>`DO_WARDEN_SPAWNING` Появление Хранителей (spawn_wardens)<br>`ENDER_PEARLS_VANISH_ON_DEATH` Исчезновение брошенных эндер-жемчугов при смерти (ender_pearls_vanish_on_death)<br>`DO_VINES_SPREAD` Распространение лозы (spread_vines)<br>`TNT_EXPLODER` Активация и взрыв динамита (tnt_explodes)<br>`LOCATOR_BAR` Видимость локатора (locator_bar)<br>`SPAWN_MONSTERS` Появление монстров (spawn_monsters)<br>`PVP` PvP (pvp)<br>`SPAWNER_BLOCKS_WORK` Работа спавнеров (spawner_blocks_work)<br>по умолчанию `DISABLE_RAIDS` |
| `value` | текст | Значение |

#### `world.set_world_weather`

**Установить погоду мира** - Устанавливает погоду мира на определённое время.

- Если не указать длительность, погода не будет меняться.

```python
world.settings.set_world_weather(enums.weather_type.CLEAR)
```

Другие формы записи: `world.set_world_weather` (краткая) · `action("game_set_world_weather", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `weather_type` | [вариант](../enums.md#enumsweather_type) | Тип погоды:<br>`CLEAR` Ясная<br>`RAINING` Дождливая<br>`THUNDER` Гроза<br>по умолчанию `CLEAR` |
| `weather_duration` | число | Длительность |

#### `world.set_world_difficulty`

**Установить сложность мира** - Устанавливает определённую сложность в мире.

```python
world.settings.set_world_difficulty(enums.difficulty.PEACEFUL)
```

Другие формы записи: `world.set_world_difficulty` (краткая) · `action("game_set_world_difficulty", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `difficulty` | [вариант](../enums.md#enumsdifficulty) | Сложность:<br>`PEACEFUL` Мирная<br>`EASY` Лёгкая<br>`NORMAL` Нормальная<br>`HARD` Сложная<br>по умолчанию `PEACEFUL` |

### Создание сущностей

Действия, которые создают сущности в мире.

#### `world.launch_projectile`

**Запустить снаряд** - Запускает снаряд в указанном местоположении.

```python
world.entity.launch_projectile(item("stone"))
```

Другие формы записи: `world.launch_projectile` (краткая) · `action("game_launch_projectile", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `projectile` | предмет | Снаряд для запуска |
| `location` | местоположение | Место запуска |
| `speed` | число | Скорость снаряда |
| `inaccuracy` | число | Отклонение снаряда (0, чтобы снаряд летел ровно) |
| `custom_name` | текст | Имя снаряда |
| `trail` | частица | След, который будет оставаться за снарядом |

#### `world.create_explosion`

**Создать взрыв** - Создаёт взрыв в указанном местоположении.

```python
world.entity.create_explosion(location(0, 64, 0))
```

Другие формы записи: `world.create_explosion` (краткая) · `action("game_create_explosion", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `power` | число | Сила взрыва (от 0 до 10) |
| `name_or_uuid` | текст | Имя или UUID источника взрыва |
| `fire` | [вариант](../enums.md#enumsfire) | Появление огня:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `break_blocks` | [вариант](../enums.md#enumsbreak_blocks) | Разрушение блоков:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `world.spawn_block_display`

**Создать визуализатор блока** - Создаёт визуализатор блока в указанном местоположении.

```python
world.entity.spawn_block_display(location(0, 64, 0))
```

Другие формы записи: `world.spawn_block_display` (краткая) · `action("game_spawn_block_display", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `block` | блок | Отображаемый блок |

#### `world.spawn_item_display`

**Создать визуализатор предмета** - Создаёт визуализатор предмета в указанном местоположении.

```python
world.entity.spawn_item_display(location(0, 64, 0))
```

Другие формы записи: `world.spawn_item_display` (краткая) · `action("game_spawn_item_display", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `displayed_item` | предмет | Отображаемый предмет |

#### `world.spawn_text_display`

**Создать визуализатор текста** - Создаёт визуализатор текста в указанном местоположении.

```python
world.entity.spawn_text_display(location(0, 64, 0))
```

Другие формы записи: `world.spawn_text_display` (краткая) · `action("game_spawn_text_display", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `merging_mode` | [вариант](../enums.md#enumsmerging_mode) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |
| `displayed_text` | текст, до 28 | Отображаемый текст |

#### `world.spawn_painting`

**Создать картину** - Создаёт картину в указанном местоположении.

```python
world.entity.spawn_painting(location(0, 64, 0))
```

Другие формы записи: `world.spawn_painting` (краткая) · `action("game_spawn_painting", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_location` | местоположение | Местоположение |
| `art` | текст | Название картины |
| `block_face` | [вариант](../enums.md#enumsblock_face) | Сторона блока:<br>`NORTH` Север<br>`EAST` Восток<br>`SOUTH` Юг<br>`WEST` Запад<br>по умолчанию `NORTH` |

#### `world.spawn_end_crystal`

**Создать кристалл Энда** - Создаёт кристалл Энда в указанном местоположении.

```python
world.entity.spawn_end_crystal(location(0, 64, 0))
```

Другие формы записи: `world.spawn_end_crystal` (краткая) · `action("game_spawn_end_crystal", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `show_bottom` | [вариант](../enums.md#enumsshow_bottom) | Создание фундамента:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.spawn_mob`

**Создать моба** - Создаёт моба в указанном местоположении с выбранными параметрами.

```python
world.entity.spawn_mob(item("stone"))
```

Другие формы записи: `world.spawn_mob` (краткая) · `action("game_spawn_mob", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `mob` | предмет | Тип моба |
| `location` | местоположение | Место создания |
| `health` | число | Количество здоровья |
| `custom_name` | текст | Имя |
| `potion_effects` | зелье, до 15 | Эффекты |
| `main_hand` | предмет | Предмет в основной руке |
| `helmet` | предмет | Головной убор |
| `chestplate` | предмет | Нагрудник |
| `leggings` | предмет | Поножи |
| `boots` | предмет | Ботинки |
| `off_hand` | предмет | Предмет во второй руке |
| `natural_equipment` | [вариант](../enums.md#enumsnatural_equipment) | Стандартное снаряжение:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `world.spawn_lightning_bolt`

**Создать молнию** - Создаёт молнию в указанном местоположении.

```python
world.entity.spawn_lightning_bolt(location(0, 64, 0))
```

Другие формы записи: `world.spawn_lightning_bolt` (краткая) · `action("game_spawn_lightning_bolt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |

#### `world.spawn_effect_cloud`

**Создать облако туманного зелья** - Создаёт облако туманного зелья, которое накладывает эффекты на сущности внутри него.

```python
world.entity.spawn_effect_cloud(location(0, 64, 0))
```

Другие формы записи: `world.spawn_effect_cloud` (краткая) · `action("game_spawn_effect_cloud", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `effects` | зелье, до 6 | Эффекты зелья |
| `radius` | число | Радиус облака |
| `duration` | число | Длительность |
| `particle` | частица | Частицы облака |
| `custom_name` | текст | Имя |

#### `world.spawn_eye_of_ender`

**Создать око Края** - Создаёт в указанном местоположении око Энда, которое будет двигаться в сторону цели.

```python
world.entity.spawn_eye_of_ender(location(0, 64, 0))
```

Другие формы записи: `world.spawn_eye_of_ender` (краткая) · `action("game_spawn_eye_of_ender", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `destination` | местоположение | Цель |
| `lifespan` | число | Длительность жизни |
| `custom_name` | текст | Имя |
| `end_of_lifespan` | [вариант](../enums.md#enumsend_of_lifespan) | По окончании:<br>`DROP` Выпасть предметом<br>`SHATTER` Расколоться<br>`RANDOM` Случайно<br>по умолчанию `DROP` |

#### `world.spawn_falling_block`

**Создать падающий блок** - Создаёт падающий блок в указанном местоположении.

```python
world.entity.spawn_falling_block(block("minecraft:stone"))
```

Другие формы записи: `world.spawn_falling_block` (краткая) · `action("game_spawn_falling_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для создания |
| `location` | местоположение | Место создания |
| `name` | текст | Имя |
| `should_expire` | [вариант](../enums.md#enumsshould_expire) | Должен исчезать:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.spawn_primed_tnt`

**Создать подожжённый динамит** - Создаёт подожжённый динамит в указанном местоположении.

```python
world.entity.spawn_primed_tnt(location(0, 64, 0))
```

Другие формы записи: `world.spawn_primed_tnt` (краткая) · `action("game_spawn_primed_tnt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `tnt_power` | число | Мощность динамита (от 0 до 10) |
| `fuse_duration` | число | Время задержки взрыва |
| `custom_name` | текст | Имя |
| `block` | блок | Блок для маскировки |

#### `world.spawn_item`

**Создать предмет** - Создаёт предмет в указанном местоположении с выбранными параметрами.

```python
world.entity.spawn_item(item("stone"))
```

Другие формы записи: `world.spawn_item` (краткая) · `action("game_spawn_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для создания |
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `apply_motion` | [вариант](../enums.md#enumsapply_motion) | Задать движение предмета при создании:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `can_mob_pickup` | [вариант](../enums.md#enumscan_mob_pickup) | Смогут ли подбирать предмет мобы:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `can_player_pickup` | [вариант](../enums.md#enumscan_player_pickup) | Смогут ли подбирать предмет игроки:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.spawn_item_frame`

**Создать рамку** - Создаёт рамку в указанном местоположении.

```python
world.entity.spawn_item_frame(location(0, 64, 0))
```

Другие формы записи: `world.spawn_item_frame` (краткая) · `action("game_spawn_item_frame", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_location` | местоположение | Местоположение |
| `item` | предмет | Предмет в рамке |
| `rotation` | [вариант](../enums.md#enumsrotation) | Поворот предмета:<br>`NONE` Нет<br>`CLOCKWISE_45` 45 градусов<br>`CLOCKWISE` 90 градусов<br>`CLOCKWISE_135` 135 градусов<br>`FLIPPED` 180 градусов<br>`FLIPPED_45` 225 градусов<br>`COUNTER_CLOCKWISE` 270 градусов<br>`COUNTER_CLOCKWISE_45` 315 градусов<br>по умолчанию `NONE` |
| `block_face` | [вариант](../enums.md#enumsblock_face) | Сторона блока:<br>`NORTH` Север<br>`EAST` Восток<br>`SOUTH` Юг<br>`WEST` Запад<br>`UP` Верх<br>`DOWN` Низ<br>по умолчанию `NORTH` |
| `glowing` | [вариант](../enums.md#enumsglowing) | Свечение:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `visible` | [вариант](../enums.md#enumsvisible) | Видимость:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `fixed` | [вариант](../enums.md#enumsfixed) | Защита содержимого:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `world.spawn_shulker_bullet`

**Создать снаряд шалкера** - Создаёт снаряд шалкера в указанном местоположении.

```python
world.entity.spawn_shulker_bullet(location(0, 64, 0))
```

Другие формы записи: `world.spawn_shulker_bullet` (краткая) · `action("game_spawn_shulker_bullet", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |

#### `world.spawn_armor_stand`

**Создать стойку для брони** - Создаёт стойку для брони в указанном местоположении.

```python
world.entity.spawn_armor_stand(item("stone"))
```

Другие формы записи: `world.spawn_armor_stand` (краткая) · `action("game_spawn_armor_stand", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `helmet` | предмет | Головной убор |
| `chestplate` | предмет | Нагрудник |
| `leggings` | предмет | Поножи |
| `boots` | предмет | Ботинки |
| `right_hand` | предмет | Предмет в правой руке |
| `left_hand` | предмет | Предмет в левой руке |
| `gravity` | [вариант](../enums.md#enumsgravity) | Установить гравитацию:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `marker` | [вариант](../enums.md#enumsmarker) | Режим маркера:<br>`TRUE` Включён<br>`FALSE` Выключен<br>по умолчанию `FALSE` |
| `small` | [вариант](../enums.md#enumssmall) | Сделать маленьким:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `show_arms` | [вариант](../enums.md#enumsshow_arms) | Отображение рук:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |
| `base_plate` | [вариант](../enums.md#enumsbase_plate) | Отображение плиты:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `invisible` | [вариант](../enums.md#enumsinvisible) | Невидимость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя стойки |

#### `world.spawn_interaction_entity`

**Создать сущность взаимодействия** - Создаёт сущность взаимодействия в указанном местоположении.

- Определяйте взаимодействие с помощью событий атаки и клика по сущности.

```python
world.entity.spawn_interaction_entity(location(0, 64, 0))
```

Другие формы записи: `world.spawn_interaction_entity` (краткая) · `action("game_spawn_interaction_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |
| `width` | число | Горизонтальный размер |
| `height` | число | Вертикальный размер |
| `responsive` | [вариант](../enums.md#enumsresponsive) | Отзывчивость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `world.spawn_experience_orb`

**Создать сферу опыта** - Создаёт сферу опыта в указанном местоположении с выбранными параметрами.

```python
world.entity.spawn_experience_orb(location(0, 64, 0))
```

Другие формы записи: `world.spawn_experience_orb` (краткая) · `action("game_spawn_experience_orb", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `experience_amount` | число | Количество очков опыта |
| `custom_name` | текст | Имя |

#### `world.spawn_vehicle`

**Создать транспорт** - Создаёт транспорт в указанном местоположении с выбранными параметрами.

```python
world.entity.spawn_vehicle(item("stone"))
```

Другие формы записи: `world.spawn_vehicle` (краткая) · `action("game_spawn_vehicle", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `vehicle` | предмет | Тип транспорта |
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |

#### `world.launch_firework`

**Создать фейерверк** - Запускает фейерверк в указанном местоположении.

```python
world.entity.launch_firework(item("stone"))
```

Другие формы записи: `world.launch_firework` (краткая) · `action("game_launch_firework", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `firework` | предмет | Фейерверк для создания |
| `location` | местоположение | Место создания |
| `movement` | [вариант](../enums.md#enumsmovement) | Движение:<br>`UPWARDS` Вверх<br>`DIRECTIONAL` Направленное<br>по умолчанию `UPWARDS` |
| `instant` | [вариант](../enums.md#enumsinstant) | Мгновенный взрыв:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `world.spawn_evoker_fangs`

**Создать челюсти заклинателя** - Создаёт клыки вызывателя в указанном местоположении.

```python
world.entity.spawn_evoker_fangs(location(0, 64, 0))
```

Другие формы записи: `world.spawn_evoker_fangs` (краткая) · `action("game_spawn_evoker_fangs", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место создания |
| `custom_name` | текст | Имя |

### Прочее

#### `world.set_hardcore`

**game_set_hardcore**

```python
world.other.set_hardcore(enums.hardcore.TRUE)
```

Другие формы записи: `world.set_hardcore` (краткая) · `action("game_set_hardcore", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hardcore` | [вариант](../enums.md#enumshardcore) | `TRUE`<br>`FALSE`<br>по умолчанию `TRUE` |

#### `world.set_block_data`

**Установить параметры блока** - Устанавливает параметры блока в указанном местоположении.

```python
world.other.set_block_data(location(0, 64, 0))
```

Другие формы записи: `world.set_block_data` (краткая) · `action("game_set_block_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `block_data` | текст | Новые параметры блока |

## Условия

#### `world.event_attack_is_critical`

**Атака была критической** - Проверяет, была ли атака в событии критической.

```python
if world.conditions.event_attack_is_critical():
    player.send_message("Да")
```

Другие формы записи: `world.event_attack_is_critical` (краткая) · `action("if_game_event_attack_is_critical", ...)`.

#### `world.block_powered`

**Блок запитан редстоуном** - Проверяет, запитан ли блок в определённом местоположении редстоуном.

```python
if world.conditions.block_powered(location(0, 64, 0), location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.block_powered` (краткая) · `action("if_game_block_powered", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `locations` | местоположение, до 18 | Местоположения блоков |
| `power_mode` | [вариант](../enums.md#enumspower_mode) | Вид запитывания редстоуном:<br>`DIRECT` Прямое запитывание<br>`INDIRECT` Непрямое запитывание<br>по умолчанию `DIRECT` |

#### `world.block_equals`

**Блок равен** - Проверяет, является ли блок в определённом местоположении определённым типом блока.

```python
if world.conditions.block_equals(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.block_equals` (краткая) · `action("if_game_block_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `blocks` | блок, до 26 | Типы блоков для проверки |

#### `world.event_block_equals`

**Блок события равен** - Проверяет, равен ли блок текущего события определённому блоку.

```python
if world.conditions.event_block_equals(block("minecraft:stone"), block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `world.event_block_equals` (краткая) · `action("if_game_event_block_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `blocks` | блок, до 20 | Типы блоков для проверки |
| `locations` | местоположение, до 20 | Местоположения блоков для проверки |

#### `world.tile_block_has_custom_tag`

**Блок-сущность имеет кастомный тег** - Проверяет, имеет ли блок-сущность указанный кастомный тег.

```python
if world.conditions.tile_block_has_custom_tag(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.tile_block_has_custom_tag` (краткая) · `action("if_game_tile_block_has_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока-сущности |
| `tag` | текст | Название тега |
| `tag_value` | текст, до 21 | Значения тега |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип сравнения:<br>`EQUALS` Точное соответствие<br>`CONTAINS` Содержит<br>`STARTS_WITH` Начинается на<br>`ENDS_WITH` Заканчивается на<br>по умолчанию `EQUALS` |

#### `world.has_player`

**Игрок в игре** - Проверяет, находится ли определённый игрок в игре.

```python
if world.conditions.has_player("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `world.has_player` (краткая) · `action("if_game_has_player", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names_or_uuids` | текст, до 18 | Ник игрока или UUID |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любой игрок<br>`ALL` Все игроки<br>по умолчанию `ANY` |

#### `world.instrument_equals`

**Инструмент равен** - Проверяет, равен ли инструмент нотного блока в событии выбранному.

```python
if world.conditions.instrument_equals(enums.instrument.PIANO):
    player.send_message("Да")
```

Другие формы записи: `world.instrument_equals` (краткая) · `action("if_game_instrument_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `instrument` | [вариант](../enums.md#enumsinstrument) | Инструмент:<br>`PIANO` Пианино<br>`BASS_DRUM` Бас-барабан<br>`SNARE_DRUM` Малый барабан<br>`STICKS` Клаве<br>`BASS_GUITAR` Бас-гитара<br>`FLUTE` Флейта<br>`BELL` Колокол<br>`GUITAR` Гитара<br>`CHIME` Чаймс<br>`XYLOPHONE` Ксилофон<br>`IRON_XYLOPHONE` Железный ксилофон<br>`COW_BELL` Ковбелл<br>`DIDGERIDOO` Диджериду<br>`BIT` Бит<br>`BANJO` Банджо<br>`PLING` Плинг<br>`TRUMPET` Труба<br>`TRUMPET_EXPOSED` Потускневшая труба<br>`TRUMPET_OXIDIZED` Окислившаяся труба<br>`TRUMPET_WEATHERED` Состаренная труба<br>`ZOMBIE` Зомби<br>`SKELETON` Скелет<br>`CREEPER` Крипер<br>`DRAGON` Эндер-дракон<br>`WITHER_SKELETON` Визер-скелет<br>`PIGLIN` Пиглин<br>`CUSTOM_HEAD` Кастомная голова<br>по умолчанию `PIANO` |

#### `world.heal_cause_equals`

**Источник исцеления равен** - Проверяет, равен ли источник исцеления в событии выбранному.

```python
if world.conditions.heal_cause_equals(enums.heal_cause.REGEN):
    player.send_message("Да")
```

Другие формы записи: `world.heal_cause_equals` (краткая) · `action("if_game_heal_cause_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `heal_cause` | [вариант](../enums.md#enumsheal_cause) | Источник исцеления:<br>`REGEN` Исцеление в мирном режиме<br>`SATIATED` Исцеление при утолённом голоде<br>`EATING` От употребления пищи<br>`ENDER_CRYSTAL` От кристалла Энда<br>`MAGIC` От зелья или заклинания<br>`MAGIC_REGEN` Со временем от зелья или заклинания<br>`WITHER_SPAWN` При появлении иссушителя<br>`WITHER` От эффекта иссушения<br>`CUSTOM` Кастомный<br>по умолчанию `REGEN` |

#### `world.ignite_cause_equals`

**Источник огня равен** - Проверяет, равен ли источник огня в событии выбранному.

```python
if world.conditions.ignite_cause_equals(enums.cause.LAVA):
    player.send_message("Да")
```

Другие формы записи: `world.ignite_cause_equals` (краткая) · `action("if_game_ignite_cause_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cause` | [вариант](../enums.md#enumscause) | Источник огня:<br>`LAVA` Лава<br>`FLINT_AND_STEEL` Зажигалка<br>`SPREAD` Распространение огня<br>`LIGHTNING` Молния<br>`FIREBALL` Огненный шар<br>`ENDER_CRYSTAL` Кристалл Энда<br>`EXPLOSION` Взрыв<br>`ARROW` Стрела<br>по умолчанию `LAVA` |

#### `world.damage_cause_equals`

**Источник урона события равен** - Проверяет, равна ли причина урона в событии выбранной.

```python
if world.conditions.damage_cause_equals(enums.cause.KILL):
    player.send_message("Да")
```

Другие формы записи: `world.damage_cause_equals` (краткая) · `action("if_game_damage_cause_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cause` | [вариант](../enums.md#enumscause) | Источник урона:<br>`KILL` Команда<br>`WORLD_BORDER` Граница мира<br>`CONTACT` Контакт<br>`ENTITY_ATTACK` Атака сущности<br>`ENTITY_SWEEP_ATTACK` Обширная атака сущности<br>`PROJECTILE` Снаряд<br>`SUFFOCATION` Удушение<br>`FALL` Падение<br>`FIRE` Прямой огонь<br>`FIRE_TICK` Горение<br>`MELTING` Таяние<br>`LAVA` Лава<br>`DROWNING` Утопление<br>`BLOCK_EXPLOSION` Взрыв блока<br>`ENTITY_EXPLOSION` Взрыв сущности<br>`VOID` Бездна<br>`LIGHTNING` Молния<br>`SUICIDE` Суицид (грех)<br>`STARVATION` Голод<br>`POISON` Отравление<br>`MAGIC` Магия<br>`WITHER` Иссушение<br>`FALLING_BLOCK` Падающий блок<br>`THORNS` Шипы<br>`DRAGON_BREATH` Дыхание дракона<br>`FLY_INTO_WALL` Кинетическая энергия<br>`HOT_FLOOR` Магма<br>`CAMPFIRE` Костёр<br>`CRAMMING` Толпёжка<br>`DRYOUT` Высыхание<br>`FREEZE` Замерзание<br>`SONIC_BOOM` Взрывная волна<br>`CUSTOM` Кастомный<br>по умолчанию `KILL` |

#### `world.event_has_input`

**Клавиша передвижения равна** - Проверяет, является ли клавиша передвижения из события выбранной клавишей.

- Работает с: Событием "Игрок меняет нажатые клавиши передвижения"

```python
if world.conditions.event_has_input(enums.input_type.FORWARD):
    player.send_message("Да")
```

Другие формы записи: `world.event_has_input` (краткая) · `action("if_game_event_has_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `input_type` | [вариант](../enums.md#enumsinput_type) | Клавиша передвижения:<br>`FORWARD` Вперёд<br>`BACKWARDS` Назад<br>`LEFT` Влево<br>`RIGHT` Вправо<br>`JUMP` Прыжок<br>`SNEAK` Приседание<br>`SPRINT` Бег<br>по умолчанию `FORWARD` |

#### `world.container_has_room_for_item`

**Контейнер имеет место для предметов** - Проверяет, имеет ли контейнер в определённом местоположении место для предметов в его инвентаре.

```python
if world.conditions.container_has_room_for_item(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.container_has_room_for_item` (краткая) · `action("if_game_container_has_room_for_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `items` | предмет, до 16 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Вид сравнения:<br>`ANY` Любые предметы<br>`ALL` Все предметы<br>по умолчанию `ANY` |

#### `world.container_has`

**Контейнер имеет предмет** - Проверяет, имеет ли контейнер в определённом местоположении определённые предметы в его инвентаре.

```python
if world.conditions.container_has(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.container_has` (краткая) · `action("if_game_container_has", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение контейнера |
| `items` | предмет, до 16 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Вид сравнения:<br>`ANY` Любые предметы<br>`ALL` Все предметы<br>по умолчанию `ANY` |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `world.location_in_block`

**Местоположение внутри блока** - Проверяет, находится ли указанное местоположение внутри блока (с учётом его формы).

```python
if world.conditions.location_in_block(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.location_in_block` (краткая) · `action("if_game_location_in_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение для проверки |

#### `world.dialog_input_is_true`

**Переключатель диалога включён** - Проверяет, включил ли игрок переключатель с указанным ID. Работает в событии "Игрок вызывает кастомный клик".

```python
if world.conditions.dialog_input_is_true("Привет"):
    player.send_message("Да")
```

Другие формы записи: `world.dialog_input_is_true` (краткая) · `action("if_game_dialog_input_is_true", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `input_id` | текст | ID поля |

#### `world.event_item_equals`

**Предмет события равен** - Проверяет, равен ли предмет текущего события определённому предмету.

```python
if world.conditions.event_item_equals(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `world.event_item_equals` (краткая) · `action("if_game_event_item_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `world.has_custom_recipe`

**Рецепт существует** - Проверяет, существует ли кастомный рецепт в мире.

```python
if world.conditions.has_custom_recipe("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `world.has_custom_recipe` (краткая) · `action("if_game_has_custom_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 27 | ID рецептов |
| `is_vanilla_recipe` | [вариант](../enums.md#enumsis_vanilla_recipe) | Учитывать ванильные рецепты:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Режим проверки:<br>`ANY` Любой рецепт<br>`ALL` Все рецепты<br>по умолчанию `ANY` |

#### `world.event_is_age_locked`

**Рост остановлен** - Проверяет, остановлен ли рост сущности в событии.

- Работает с: Остановкой роста золотым одуванчиком

```python
if world.conditions.event_is_age_locked():
    player.send_message("Да")
```

Другие формы записи: `world.event_is_age_locked` (краткая) · `action("if_game_event_is_age_locked", ...)`.

#### `world.event_is_canceled`

**Событие отменено** - Проверяет, отменено ли событие.

```python
if world.conditions.event_is_canceled():
    player.send_message("Да")
```

Другие формы записи: `world.event_is_canceled` (краткая) · `action("if_game_event_is_canceled", ...)`.

#### `world.has_entity`

**Сущность в мире** - Проверяет, существует ли определённая сущность в мире.

```python
if world.conditions.has_entity("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `world.has_entity` (краткая) · `action("if_game_has_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names_or_uuids` | текст, до 18 | Имя сущности или UUID |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любая сущность<br>`ALL` Все сущности<br>по умолчанию `ANY` |

#### `world.sign_contains`

**Табличка содержит текст** - Проверяет, содержит ли табличка в указанном местоположении определённый текст.

```python
if world.conditions.sign_contains(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.sign_contains` (краткая) · `action("if_game_sign_contains", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение таблички |
| `texts` | текст, до 16 | Текст для проверки |
| `check_side` | [вариант](../enums.md#enumscheck_side) | Сторона таблички:<br>`ANY` Любая<br>`FRONT` Передняя<br>`BACK` Задняя<br>по умолчанию `ANY` |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Вид сравнения:<br>`CONTAINS` Сравнение по содержанию<br>`EQUALS` Полное сравнение<br>по умолчанию `CONTAINS` |
| `lines` | [вариант](../enums.md#enumslines) | Строки для сравнения:<br>`FIRST` 1 строка<br>`SECOND` 2 строка<br>`THIRD` 3 строка<br>`FOURTH` 4 строка<br>`ALL` Все строки<br>по умолчанию `FIRST` |

#### `world.chunk_is_loaded`

**Чанк загружен** - Проверяет, загружен ли чанк в указанном местоположении.

```python
if world.conditions.chunk_is_loaded(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.chunk_is_loaded` (краткая) · `action("if_game_chunk_is_loaded", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение чанка |

#### `world.chunk_has_custom_tag`

**Чанк имеет кастомный тег** - Проверяет, имеет ли чанк указанный кастомный тег.

```python
if world.conditions.chunk_has_custom_tag(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `world.chunk_has_custom_tag` (краткая) · `action("if_game_chunk_has_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение чанка |
| `tag` | текст | Название тега |
| `tag_value` | текст, до 21 | Значения тега |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип сравнения:<br>`EQUALS` Точное соответствие<br>`CONTAINS` Содержит<br>`STARTS_WITH` Начинается на<br>`ENDS_WITH` Заканчивается на<br>по умолчанию `EQUALS` |
