# Игрок

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · **Игрок** · [Сущность](entity.md) · [Мир](world.md) · [Переменные](variable.md) · [Выборка](select.md) · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

**Цели** (`select=`): `target.current` · `target.default_player` · `target.killer_player` · `target.damager_player` · `target.shooter_player` · `target.victim_player` · `target.random_player` · `target.all_players`

## Содержание

- [Действия](#действия) - 181
  - [Внешний вид](#внешний-вид) - 19
  - [Инвентарные меню](#инвентарные-меню) - 11
  - [Коммуникация](#коммуникация) - 25
  - [Мир](#мир) - 26
  - [Настройки](#настройки) - 14
  - [Параметры](#параметры) - 29
  - [Передвижение](#передвижение) - 16
  - [Разное](#разное) - 10
  - [Управление инвентарём](#управление-инвентарём) - 20
  - [Частицы](#частицы) - 9
  - [Прочее](#прочее) - 2
- [Условия](#условия) - 43
  - [Бинарные условия](#бинарные-условия) - 15
  - [Предметные условия](#предметные-условия) - 11
  - [Условия местоположения](#условия-местоположения) - 7
  - [Прочие условия](#прочие-условия) - 10

## Действия

### Внешний вид

Действия, которые изменяют внешний вид игрока.

#### `player.disguise_as_block`

**Замаскировать игрока под блок** - Маскирует игрока под указанный блок.

```python
player.appearance.disguise_as_block(block("minecraft:stone"))
```

Другие формы записи: `player.disguise_as_block` (краткая) · `action("player_disguise_as_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для маскировки |
| `visible_to_self` | [вариант](../enums.md#enumsvisible_to_self) | Видимость для игрока:<br>`TRUE` Видно<br>`FALSE` Не видно<br>по умолчанию `TRUE` |

#### `player.disguise_as_item`

**Замаскировать игрока под предмет** - Маскирует игрока под указанный предмет.

```python
player.appearance.disguise_as_item(item("stone"))
```

Другие формы записи: `player.disguise_as_item` (краткая) · `action("player_disguise_as_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для маскировки |
| `visible_to_self` | [вариант](../enums.md#enumsvisible_to_self) | Видимость для игрока:<br>`TRUE` Видно<br>`FALSE` Не видно<br>по умолчанию `TRUE` |

#### `player.disguise_as_entity`

**Замаскировать игрока под сущность** - Маскирует игрока под указанную сущность.

```python
player.appearance.disguise_as_entity(item("stone"))
```

Другие формы записи: `player.disguise_as_entity` (краткая) · `action("player_disguise_as_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_type` | предмет | Сущность для маскировки |
| `visible_to_self` | [вариант](../enums.md#enumsvisible_to_self) | Видимость для игрока:<br>`TRUE` Видно<br>`FALSE` Не видно<br>по умолчанию `TRUE` |

#### `player.mimic_disguise_from_entity`

**Замаскировать игрока под сущность из мира** - Маскирует игрока под указанную сущность из мира.

```python
player.appearance.mimic_disguise_from_entity("Привет")
```

Другие формы записи: `player.mimic_disguise_from_entity` (краткая) · `action("player_mimic_disguise_from_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности для маскировки |
| `include_disguise` | [вариант](../enums.md#enumsinclude_disguise) | Учитывать маскировку сущности:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `disguise` | [вариант](../enums.md#enumsdisguise) | Видимость:<br>`ALL` Все<br>`EVERYONE_BUT_NOT_SELF` Все, кроме игрока<br>`ONLY_SELF` Только игрок<br>по умолчанию `EVERYONE_BUT_NOT_SELF` |
| `remove_original_entity` | [вариант](../enums.md#enumsremove_original_entity) | Удалить настоящую сущность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `player.self_disguise_as_block`

**Замаскировать себя под блок** - Маскирует игрока под блок, но эту маскировку видит только сам игрок.

```python
player.appearance.self_disguise_as_block(block("minecraft:stone"))
```

Другие формы записи: `player.self_disguise_as_block` (краткая) · `action("player_self_disguise_as_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для маскировки |

#### `player.self_disguise_as_item`

**Замаскировать себя под предмет** - Маскирует игрока под предмет, но эту маскировку видит только сам игрок.

```python
player.appearance.self_disguise_as_item(item("stone"))
```

Другие формы записи: `player.self_disguise_as_item` (краткая) · `action("player_self_disguise_as_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для маскировки |

#### `player.self_disguise_as_entity`

**Замаскировать себя под сущность** - Маскирует игрока под сущность, но эту маскировку видит только сам игрок.

```python
player.appearance.self_disguise_as_entity(item("stone"))
```

Другие формы записи: `player.self_disguise_as_entity` (краткая) · `action("player_self_disguise_as_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_type` | предмет | Сущность для маскировки |

#### `player.swing_hand`

**Проиграть анимацию взмаха руки** - Проигрывает для игрока анимацию взмаха руки.

```python
player.appearance.swing_hand(enums.hand_type.MAIN)
```

Другие формы записи: `player.swing_hand` (краткая) · `action("player_swing_hand", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hand_type` | [вариант](../enums.md#enumshand_type) | Тип руки:<br>`MAIN` Главная<br>`OFF` Второстепенная<br>по умолчанию `MAIN` |

#### `player.play_animation_action`

**Проиграть анимацию игроку** - Проигрывает для игрока определённую анимацию.

```python
player.appearance.play_animation_action(enums.animation.DAMAGE)
```

Другие формы записи: `player.play_animation_action` (краткая) · `action("player_play_animation_action", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `animation` | [вариант](../enums.md#enumsanimation) | Тип анимации:<br>`DAMAGE` Получение урона<br>`WAKE_UP` Подъём с кровати<br>`TOTEM` Тотем<br>`JUMPSCARE` Древний страж<br>по умолчанию `DAMAGE` |

#### `player.play_hurt_animation`

**Проиграть анимацию получения урона** - Проигрывает для игрока анимацию получения урона с определённым наклоном.

```python
player.appearance.play_hurt_animation(1)
```

Другие формы записи: `player.play_hurt_animation` (краткая) · `action("player_play_hurt_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `yaw` | число | Угол получения урона (от 0 до 360 градусов) |

#### `player.remove_pose`

**Сбросить позу игроку** - Сбрасывает позу игроку.

```python
player.appearance.remove_pose()
```

Другие формы записи: `player.remove_pose` (краткая) · `action("player_remove_pose", ...)`.

#### `player.remove_disguise`

**Убрать маскировку** - Убирает маскировку игроку.

```python
player.appearance.remove_disguise()
```

Другие формы записи: `player.remove_disguise` (краткая) · `action("player_remove_disguise", ...)`.

#### `player.remove_self_disguise`

**Убрать свою маскировку** - Убирает маскировку игрока, которую видно только ему.

```python
player.appearance.remove_self_disguise()
```

Другие формы записи: `player.remove_self_disguise` (краткая) · `action("player_remove_self_disguise", ...)`.

#### `player.remove_skin`

**Убрать скин** - Возвращает обычный скин цели события.

```python
player.appearance.remove_skin()
```

Другие формы записи: `player.remove_skin` (краткая) · `action("player_remove_skin", ...)`.

#### `player.set_visual_fire`

**Установить визуальный огонь** - Устанавливает игроку эффект горения.

```python
player.appearance.set_visual_fire(enums.visual_fire.NOT_SET)
```

Другие формы записи: `player.set_visual_fire` (краткая) · `action("player_set_visual_fire", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `visual_fire` | [вариант](../enums.md#enumsvisual_fire) | Визуальный огонь:<br>`NOT_SET` По умолчанию<br>`FALSE` Выключить<br>`TRUE` Включить<br>по умолчанию `TRUE` |

#### `player.set_bee_stingers_in_body`

**Установить жала пчёл на игроке** - Отображает определённое количество жал пчёл на игроке.

```python
player.appearance.set_bee_stingers_in_body(1)
```

Другие формы записи: `player.set_bee_stingers_in_body` (краткая) · `action("player_set_bee_stingers_in_body", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `amount` | число | Количество отображаемых жал пчёл |

#### `player.set_pose`

**Установить позу игроку** - Устанавливает игроку определённую позу.

```python
player.appearance.set_pose(enums.pose.STANDING)
```

Другие формы записи: `player.set_pose` (краткая) · `action("player_set_pose", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pose` | [вариант](../enums.md#enumspose) | Отображаемая поза:<br>`STANDING` Обычное состояние<br>`FALL_FLYING` Полёт на элитрах<br>`SLEEPING` Лежание<br>`SWIMMING` Плавание<br>`SPIN_ATTACK` Использование "Тягуна"<br>`CROUCHING` Приседание<br>`LONG_JUMPING` Длинный прыжок<br>`DYING` Смерть<br>`CROAKING` Кваканье (для Лягушек)<br>`USING_TONGUE` Использование языка (для лягушек)<br>`SITTING` Сидение<br>`ROARING` Рёв (для Хранителя)<br>`SNIFFING` Нюханье (для Хранителя)<br>`EMERGING` Появление из земли (для Хранителя)<br>`DIGGING` Зарывание в землю (для Хранителя)<br>`SLIDING` Скольжение (для вихря)<br>`SHOOTING` Выстрел (для вихря)<br>`INHALING` Вдыхание (для вихря)<br>по умолчанию `STANDING` |
| `locked` | [вариант](../enums.md#enumslocked) | Блокировка позы:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `player.set_skin`

**Установить скин** - Устанавливает скин указанного игрока для цели события.

```python
player.appearance.set_skin("Привет")
```

Другие формы записи: `player.set_skin` (краткая) · `action("player_set_skin", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя, UUID или ссылка на изображение |
| `server_type` | [вариант](../enums.md#enumsserver_type) | Тип сервера скинов:<br>`MOJANG` Скин Mojang<br>`SERVER` Скин JustMC<br>`SERVER_DEFAULT` Скин JustMC (по умолчанию)<br>по умолчанию `MOJANG` |

#### `player.set_arrows_in_body`

**Установить стрелы на игроке** - Отображает определённое количество стрел на игроке.

```python
player.appearance.set_arrows_in_body(1)
```

Другие формы записи: `player.set_arrows_in_body` (краткая) · `action("player_set_arrows_in_body", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `amount` | число | Количество отображаемых стрел |

### Инвентарные меню

Отображение и изменение предметов в инвентарном меню.

#### `player.add_inventory_menu_row`

**Добавить строку меню** - Добавляет строку с указанными предметами в инвентаре типа "Сундук".

```python
player.inventory_menus.add_inventory_menu_row(item("stone"), item("stone"))
```

Другие формы записи: `player.add_inventory_menu_row` (краткая) · `action("player_add_inventory_menu_row", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 9 | Предметы |
| `position` | [вариант](../enums.md#enumsposition) | Позиция строки:<br>`TOP` Добавить строку сверху<br>`BUTTON` Добавить строку снизу<br>по умолчанию `TOP` |

#### `player.close_inventory`

**Закрыть меню** - Закрывает открытое инвентарное меню игрока.

```python
player.inventory_menus.close_inventory()
```

Другие формы записи: `player.close_inventory` (краткая) · `action("player_close_inventory", ...)`.

#### `player.open_container_inventory`

**Открыть меню блока** - Открывает игроку инвентарь блока-контейнера в указанном местоположении.

```python
player.inventory_menus.open_container_inventory(location(0, 64, 0))
```

Другие формы записи: `player.open_container_inventory` (краткая) · `action("player_open_container_inventory", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока для открытия |

#### `player.open_working_menu`

**Открыть функциональное меню** - Открывает для игрока меню, имеющее функционал.

```python
player.inventory_menus.open_working_menu("Привет")
```

Другие формы записи: `player.open_working_menu` (краткая) · `action("player_open_working_menu", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `title` | текст | Название инвентаря |
| `menu_type` | [вариант](../enums.md#enumsmenu_type) | Тип функционала:<br>`CRAFTING` Верстак<br>`ANVIL` Наковальня<br>`SMITHING` Кузнечный стол<br>`CARTOGRAPHY_TABLE` Стол картографа<br>`LOOM` Ткацкий станок<br>`GRINDSTONE` Точило<br>`STONECUTTER` Камнерез<br>`ENCHANTMENT` Чародейский стол<br>по умолчанию `CRAFTING` |

#### `player.open_ender_chest`

**Открыть эндер-сундук** - Открывает игроку его эндер-сундук.

```python
player.inventory_menus.open_ender_chest()
```

Другие формы записи: `player.open_ender_chest` (краткая) · `action("player_open_ender_chest", ...)`.

#### `player.show_inventory_menu`

**Показать меню** - Показывает игроку инвентарное меню с указанными предметами и названием.

```python
player.inventory_menus.show_inventory_menu(item("stone"), item("stone"))
```

Другие формы записи: `player.show_inventory_menu` (краткая) · `action("player_show_inventory_menu", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 27 | Предметы инвентаря |
| `name` | текст | Название инвентаря |
| `custom_id` | текст | Кастомный ID |
| `inventory_type` | [вариант](../enums.md#enumsinventory_type) | Тип инвентаря:<br>`CHEST` Сундук<br>`DISPENSER` Раздатчик<br>`DROPPER` Выбрасыватель<br>`FURNACE` Печь<br>`WORKBENCH` Верстак<br>`ENCHANTING` Чародейский стол<br>`BREWING` Зельеварка<br>`ANVIL` Наковальня<br>`SMITHING` Стол кузнеца<br>`BEACON` Маяк<br>`HOPPER` Воронка<br>`BLAST_FURNACE` Плавильная печь<br>`SMOKER` Коптильня<br>`CARTOGRAPHY` Стол картографа<br>`GRINDSTONE` Точило<br>`STONECUTTER` Камнерез<br>`CRAFTER` Сборщик<br>по умолчанию `CHEST` |

#### `player.expand_inventory_menu`

**Расширить меню** - Расширяет открытое инвентарное меню игрока на указанное количество строк и заполняет их указанными предметами.

```python
player.inventory_menus.expand_inventory_menu(item("stone"), item("stone"))
```

Другие формы записи: `player.expand_inventory_menu` (краткая) · `action("player_expand_inventory_menu", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 27 | Предметы для заполнения |
| `size` | число | Количество строк для расширения |

#### `player.remove_inventory_menu_row`

**Убрать строки меню** - Убирает одну или несколько строк в инвентаре типа "Сундук".

```python
player.inventory_menus.remove_inventory_menu_row(1)
```

Другие формы записи: `player.remove_inventory_menu_row` (краткая) · `action("player_remove_inventory_menu_row", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `size` | число | Количество строк (1-5) |
| `position` | [вариант](../enums.md#enumsposition) | Позиция строки:<br>`TOP` Убрать строки сверху<br>`BUTTON` Убрать строки снизу<br>по умолчанию `TOP` |

#### `player.set_inventory_menu_custom_id`

**Установить кастомный ID открытого инвентаря** - Устанавливает кастомный ID для открытого меню игрока.

```python
player.inventory_menus.set_inventory_menu_custom_id("Привет")
```

Другие формы записи: `player.set_inventory_menu_custom_id` (краткая) · `action("player_set_inventory_menu_custom_id", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `custom_id` | текст | Кастомный ID |

#### `player.set_inventory_menu_name`

**Установить название меню** - Устанавливает новое название открытого инвентарного меню игрока.

```python
player.inventory_menus.set_inventory_menu_name("Привет")
```

Другие формы записи: `player.set_inventory_menu_name` (краткая) · `action("player_set_inventory_menu_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `text` | текст | Новое название |

#### `player.set_inventory_menu_item`

**Установить предмет в слот** - Устанавливает предмет в указанный слот открытого инвентарного меню игрока.

```python
player.inventory_menus.set_inventory_menu_item(item("stone"))
```

Другие формы записи: `player.set_inventory_menu_item` (краткая) · `action("player_set_inventory_menu_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для установки |
| `slot` | число | Слот для установки |

### Коммуникация

Отображение текста, отправка сообщений и проигрывание эффектов.

#### `player.select_advancement_tab`

**Выбрать вкладку достижений** - Открывает у игрока указанную вкладку пользовательских достижений. Если ID не указан, выбор вкладки сбрасывается.

```python
player.communication.select_advancement_tab("Привет")
```

Другие формы записи: `player.select_advancement_tab` (краткая) · `action("player_select_advancement_tab", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID вкладки (корневого достижения) |

#### `player.send_dialogue`

**Диалог** - Отправляет игроку несколько сообщений в чат с задержкой после каждого сообщения.

```python
player.communication.send_dialogue("Привет", "Привет")
```

Другие формы записи: `player.send_dialogue` (краткая) · `action("player_send_dialogue", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `messages` | текст, до 17 | Текст для отправки |
| `delay` | число | Задержка между сообщениями в тиках |

#### `player.add_advancement`

**Добавить достижение** - Добавляет игроку пользовательское достижение в меню достижений. Достижение без родителя создаёт новую вкладку, фон указывается только для неё.

```python
player.communication.add_advancement("Привет")
```

Другие формы записи: `player.add_advancement` (краткая) · `action("player_add_advancement", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID достижения |
| `parent` | текст | ID родительского достижения |
| `name` | текст | Название достижения |
| `description` | текст | Описание достижения |
| `icon` | предмет | Иконка достижения |
| `background` | текст | Фон вкладки (ID текстуры) |
| `x` | число | Позиция по X |
| `y` | число | Позиция по Y |
| `frame` | [вариант](../enums.md#enumsframe) | Тип достижения:<br>`TASK` Обычное достижение<br>`CHALLENGE` Испытание<br>`GOAL` Цель<br>по умолчанию `TASK` |
| `granted` | [вариант](../enums.md#enumsgranted) | Получено сразу:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `hidden` | [вариант](../enums.md#enumshidden) | Скрыто до получения:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `player.close_dialog_menu`

**Закрыть диалоговое окно** - Закрывает текущее диалоговое окно игроку.

```python
player.communication.close_dialog_menu()
```

Другие формы записи: `player.close_dialog_menu` (краткая) · `action("player_close_dialog_menu", ...)`.

#### `player.set_chat_completions`

**Обновление подсказок в чате** - Обновляет игроку подсказки, показываемые при вводе текста в чате.

```python
player.communication.set_chat_completions("Привет", "Привет")
```

Другие формы записи: `player.set_chat_completions` (краткая) · `action("player_set_chat_completions", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `completions` | текст, до 18 | Подсказки |
| `setting_mode` | [вариант](../enums.md#enumssetting_mode) | Тип обновления:<br>`ADD` Добавить<br>`SET` Установить<br>`REMOVE` Удалить<br>по умолчанию `ADD` |

#### `player.stop_sound`

**Остановить звук** - Останавливает все или определённые звуки для игрока.

```python
player.communication.stop_sound(sound("minecraft:entity.experience_orb.pickup"), sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `player.stop_sound` (краткая) · `action("player_stop_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sounds` | звук, до 18 | Эффекты для остановки |

#### `player.stop_sounds_by_source`

**Остановить звуки по источнику** - Останавливает все звуки по определённому источнику.

```python
player.communication.stop_sounds_by_source(enums.source.MASTER)
```

Другие формы записи: `player.stop_sounds_by_source` (краткая) · `action("player_stop_sounds_by_source", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `source` | [вариант](../enums.md#enumssource) | Источник звука:<br>`MASTER` Общий (master)<br>`MUSIC` Музыка (music)<br>`RECORD` Музыкальные блоки (record)<br>`WEATHER` Погода (weather)<br>`BLOCK` Блоки (block)<br>`HOSTILE` Враждебные существа (hostile)<br>`NEUTRAL` Дружелюбные существа (neutral)<br>`PLAYER` Игроки (player)<br>`AMBIENT` Окружение (ambient)<br>`VOICE` Голос/Речь (voice)<br>`UI` Интерфейс (ui)<br>по умолчанию `MASTER` |

#### `player.open_book`

**Открыть книгу** - Открывает книгу определённому игроку.

```python
player.communication.open_book(item("stone"))
```

Другие формы записи: `player.open_book` (краткая) · `action("player_open_book", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `book` | предмет | Книга для открытия |

#### `player.send_advancement`

**Отправить достижение игроку** - Высвечивает игроку пользовательское всплывающее достижение.

```python
player.communication.send_advancement(enums.frame.TASK)
```

Другие формы записи: `player.send_advancement` (краткая) · `action("player_send_advancement", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `frame` | [вариант](../enums.md#enumsframe) | Тип достижения:<br>`TASK` Обычное достижение<br>`CHALLENGE` Испытание<br>`GOAL` Цель<br>по умолчанию `TASK` |
| `name` | текст | Название достижения |
| `icon` | предмет | Иконка достижения |

#### `player.send_message`

**Отправить сообщение** - Отправляет сообщение в чат указанным игрокам.

```python
player.communication.send_message("Привет", "Привет")
```

Другие формы записи: `player.send_message` (краткая) · `action("player_send_message", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `messages` | текст, до 18 | Текст для отправки |
| `merging` | [вариант](../enums.md#enumsmerging) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |

#### `player.send_title`

**Отправить титул** - Высвечивает выбранному игроку две надписи на экран - титул и подтитул.

```python
player.communication.send_title("Привет")
```

Другие формы записи: `player.send_title` (краткая) · `action("player_send_title", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `title` | текст | Текст титула |
| `subtitle` | текст | Текст подтитула |
| `fade_in` | число | Время появления в тиках |
| `stay` | число | Задержка в тиках |
| `fade_out` | число | Время удаления в тиках |

#### `player.send_action_bar`

**Отправить экшн-бар** - Высвечивает выбранному игроку экшн-бар.

```python
player.communication.send_action_bar("Привет", "Привет")
```

Другие формы записи: `player.send_action_bar` (краткая) · `action("player_send_action_bar", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `messages` | текст, до 18 | Сообщения в экшн-баре |
| `merging` | [вариант](../enums.md#enumsmerging) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>по умолчанию `SPACES` |

#### `player.clear_chat`

**Очистить чат** - Удаляет все сообщения из окна чата выбранных игроков.

```python
player.communication.clear_chat()
```

Другие формы записи: `player.clear_chat` (краткая) · `action("player_clear_chat", ...)`.

#### `player.show_dialog_menu_from_nbt`

**Показать диалоговое окно из NBT** - Показывает игроку диалоговое окно из NBT-тегов.

```python
player.communication.show_dialog_menu_from_nbt("Привет")
```

Другие формы записи: `player.show_dialog_menu_from_nbt` (краткая) · `action("player_show_dialog_menu_from_nbt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_nbt` | текст | NBT-теги диалогового окна |

#### `player.show_dialog_menu`

**Показать созданное диалоговое окно** - Показывает игроку диалоговое окно, созданное действиями из категории "Диалоговые окна".

```python
player.communication.show_dialog_menu("Привет")
```

Другие формы записи: `player.show_dialog_menu` (краткая) · `action("player_show_dialog_menu", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dialog_id` | текст | ID диалогового окна |

#### `player.show_demo_screen`

**Показать экран демо-режима** - Показывает игроку экран демо-режима.

```python
player.communication.show_demo_screen()
```

Другие формы записи: `player.show_demo_screen` (краткая) · `action("player_show_demo_screen", ...)`.

#### `player.show_win_screen`

**Показать экран титров** - Показывает игроку экран титров.

- Действие "Закрыть меню" закрывает титры.

```python
player.communication.show_win_screen()
```

Другие формы записи: `player.show_win_screen` (краткая) · `action("player_show_win_screen", ...)`.

#### `player.play_sound`

**Проиграть звук** - Проигрывает звук игроку.

```python
player.communication.play_sound(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `player.play_sound` (краткая) · `action("player_play_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sound` | звук | Звук для проигрывания |
| `location` | местоположение | Местоположение звука |

#### `player.play_sound_from_entity`

**Проиграть звук от сущности** - Проигрывает игроку звуки от указанной сущности.

- Стереозвуки не будут проигрываться.

```python
player.communication.play_sound_from_entity(sound("minecraft:entity.experience_orb.pickup"), sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `player.play_sound_from_entity` (краткая) · `action("player_play_sound_from_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sounds` | звук, до 21 | Звуки для проигрывания |
| `name_or_uuid` | текст | Имя или UUID сущности |

#### `player.play_sound_sequence`

**Проиграть последовательность звуков** - Проигрывает игроку последовательность звуков с задержкой между каждым звуком.

```python
player.communication.play_sound_sequence(sound("minecraft:entity.experience_orb.pickup"), sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `player.play_sound_sequence` (краткая) · `action("player_play_sound_sequence", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sounds` | звук, до 43 | Звуки для проигрывания |
| `delay` | число | Задержка в тиках |
| `location` | местоположение | Местоположение звука |

#### `player.remove_boss_bar`

**Удалить босс-бар** - Удаляет имеющийся босс-бар у определённого игрока.

```python
player.communication.remove_boss_bar("Привет")
```

Другие формы записи: `player.remove_boss_bar` (краткая) · `action("player_remove_boss_bar", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID босс-бара |

#### `player.remove_advancements`

**Удалить достижения** - Удаляет у игрока пользовательские достижения с указанными ID.

```python
player.communication.remove_advancements("Привет", "Привет")
```

Другие формы записи: `player.remove_advancements` (краткая) · `action("player_remove_advancements", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст, до 27 | ID достижений |

#### `player.set_boss_bar`

**Установить босс-бар** - Устанавливает у определённого игрока пользовательский босс-бар.

```python
player.communication.set_boss_bar("Привет")
```

Другие формы записи: `player.set_boss_bar` (краткая) · `action("player_set_boss_bar", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID босс-бара |
| `title` | текст | Текст |
| `progress` | число | Заполненность (0-100) |
| `color` | [вариант](../enums.md#enumscolor) | Цвет:<br>`PINK` Розовый<br>`BLUE` Синий<br>`RED` Красный<br>`GREEN` Зелёный<br>`YELLOW` Жёлтый<br>`PURPLE` Фиолетовый<br>`WHITE` Белый<br>по умолчанию `PINK` |
| `style` | [вариант](../enums.md#enumsstyle) | Стиль:<br>`PROGRESS` Сплошной<br>`NOTCHED_6` 6 сегментов<br>`NOTCHED_10` 10 сегментов<br>`NOTCHED_12` 12 сегментов<br>`NOTCHED_20` 20 сегментов<br>по умолчанию `PROGRESS` |
| `sky_effect` | [вариант](../enums.md#enumssky_effect) | Эффект неба:<br>`NONE` Отсутствует<br>`FOG` Туман<br>`DARK_SKY` Тёмное небо<br>`FOG_AND_DARK_SKY` Туман и тёмное небо<br>по умолчанию `NONE` |

#### `player.set_advancement_granted`

**Установить получение достижения** - Отмечает пользовательское достижение игрока как полученное или не полученное.

```python
player.communication.set_advancement_granted("Привет")
```

Другие формы записи: `player.set_advancement_granted` (краткая) · `action("player_set_advancement_granted", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID достижения |
| `granted` | [вариант](../enums.md#enumsgranted) | Получено:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.set_player_list_info`

**Установить текст в списке игроков** - Устанавливает игроку текст над или под списком игроков.

```python
player.communication.set_player_list_info("Привет", "Привет")
```

Другие формы записи: `player.set_player_list_info` (краткая) · `action("player_set_player_list_info", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `text` | текст, до 16 | Текст в списке игроков |
| `position` | [вариант](../enums.md#enumsposition) | Позиция:<br>`HEADER` Сверху<br>`FOOTER` Снизу<br>по умолчанию `HEADER` |
| `merging` | [вариант](../enums.md#enumsmerging) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |

### Мир

Отображение визуальных эффектов в мире, связанных с игроком.

#### `player.launch_projectile`

**Запустить снаряд** - Запустить снаряд из указанного местоположения от имени игрока.

```python
player.world.launch_projectile(item("stone"))
```

Другие формы записи: `player.launch_projectile` (краткая) · `action("player_launch_projectile", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `projectile` | предмет | Снаряд для запуска |
| `location` | местоположение | Место запуска |
| `name` | текст | Имя снаряда |
| `speed` | число | Скорость снаряда |
| `inaccuracy` | число | Разброс снаряда (0, чтобы снаряд летел ровно) |
| `trail` | частица | След, который будет оставаться за снарядом |

#### `player.set_block_opened_state`

**Открыть/закрыть блок** - Показывает игроку открытие или закрытие блока, не меняя состояние блока для других игроков.

- Работает с: Бочками, Сундуками, Эндер-сундуками, Шалкеровыми ящиками, Сундуками-ловушками

```python
player.world.set_block_opened_state(location(0, 64, 0))
```

Другие формы записи: `player.set_block_opened_state` (краткая) · `action("player_set_block_opened_state", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение блока |
| `is_opened` | [вариант](../enums.md#enumsis_opened) | Состояние:<br>`TRUE` Открытый<br>`FALSE` Закрытый<br>по умолчанию `TRUE` |

#### `player.shift_world_border`

**Передвинуть границу мира** - Передвинуть границу мира для игрока, не меняя её для других игроков.

```python
player.world.shift_world_border(1)
```

Другие формы записи: `player.shift_world_border` (краткая) · `action("player_shift_world_border", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `old_size` | число | Старый размер границы мира |
| `size` | число | Новый размер границы мира |
| `time` | число | Время изменения размера в секундах |

#### `player.send_break_animation`

**Показать анимацию ломания блока** - Показывает анимацию ломания блока (трещины) для игрока, не влияя на других игроков.

```python
player.world.send_break_animation(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `player.send_break_animation` (краткая) · `action("player_send_break_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `locations` | местоположение, до 14 | Местоположения блоков |
| `stage` | число | Уровень разрушения блока (от 0 до 10) |

#### `player.display_end_gateway_beam`

**Показать анимацию луча Врат Энда** - Показывает игроку анимацию луча Врат Энда в указанном местоположении.

```python
player.world.display_end_gateway_beam(location(0, 64, 0))
```

Другие формы записи: `player.display_end_gateway_beam` (краткая) · `action("player_display_end_gateway_beam", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение луча |
| `color` | [вариант](../enums.md#enumscolor) | Цвет луча:<br>`LIGHT_PURPLE` Светло-фиолетовый<br>`DARK_PURPLE` Тёмно-фиолетовый<br>по умолчанию `LIGHT_PURPLE` |

#### `player.display_pick_up_animation`

**Показать анимацию подбора предмета** - Показывает игроку анимацию подбора предмета.

- Действие работает с любой сущностью, в том числе игроком.

```python
player.world.display_pick_up_animation("Привет")
```

Другие формы записи: `player.display_pick_up_animation` (краткая) · `action("player_display_pick_up_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `collected_name_or_uuid` | текст | Имя или UUID поднимаемой сущности |
| `collector_name_or_uuid` | текст | Имя или UUID сущности, которая поднимает |
| `amount` | число | Количество поднимаемых предметов |

#### `player.display_block`

**Показать блок** - Показать игроку блок, не влияя на других игроков.

```python
player.world.display_block(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `player.display_block` (краткая) · `action("player_display_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение, до 27 | Местоположения блоков |
| `block` | блок | Блок, который требуется отобразить |

#### `player.display_hologram`

**Показать голограмму** - Показывает игроку голограмму. Чтобы удалить голограмму в местоположении, оставьте текст пустым.

- Чтобы перенести текст на новую строку, используйте символы "
", например: "Строка1
Строка2".

```python
player.world.display_hologram(location(0, 64, 0))
```

Другие формы записи: `player.display_hologram` (краткая) · `action("player_display_hologram", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение голограммы |
| `text` | текст | Текст голограммы |

#### `player.show_debug_marker`

**Показать отладочный маркер** - Показывает игроку отладочный маркер в указанном местоположении на указанное время. Красный и синий цвета работают для игроков на версии 1.19.4 и выше.

- Оставьте аргумент "Отображаемое имя" пустым, чтобы полностью скрыть имя.

```python
player.world.show_debug_marker(location(0, 64, 0))
```

Другие формы записи: `player.show_debug_marker` (краткая) · `action("player_show_debug_marker", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение появления |
| `name` | текст | Отображаемое имя |
| `duration` | число | Длительность в миллисекундах (не обязательно) |
| `red` | число | Красный цвет (от 0 до 100) |
| `green` | число | Зелёный цвет (от 0 до 100) |
| `blue` | число | Синий цвет (от 0 до 100) |
| `alpha` | число | Непрозрачность (от 0 до 100) |

#### `player.display_sign_text`

**Показать текст таблички** - Показывает игроку изменённый текст таблички, не изменяя её текст для других игроков.

```python
player.world.display_sign_text(location(0, 64, 0))
```

Другие формы записи: `player.display_sign_text` (краткая) · `action("player_display_sign_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение таблички |
| `line_1` | текст | Первая строка таблички |
| `line_2` | текст | Вторая строка таблички |
| `line_3` | текст | Третья строка таблички |
| `line_4` | текст | Четвёртая строка таблички |
| `side` | [вариант](../enums.md#enumsside) | Сторона таблички:<br>`FRONT` Передняя<br>`BACK` Задняя<br>`ALL` Обе<br>по умолчанию `FRONT` |

#### `player.display_bell_ring`

**Показать удар в колокол** - Показывает игроку анимацию удара в колокол, не влияя на других игроков.

- Направление "Вниз (down)" останавливает анимацию удара.
- Работает с: Колоколами

```python
player.world.display_bell_ring(location(0, 64, 0))
```

Другие формы записи: `player.display_bell_ring` (краткая) · `action("player_display_bell_ring", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение колокола |
| `direction` | [вариант](../enums.md#enumsdirection) | Направление удара:<br>`DOWN` Вниз (down)<br>`NORTH` Север (north)<br>`SOUTH` Юг (south)<br>`WEST` Запад (west)<br>`EAST` Восток (east)<br>по умолчанию `DOWN` |

#### `player.remove_world_border`

**Сбросить границу мира** - Установить границу мира для игрока на значение по умолчанию.

```python
player.world.remove_world_border()
```

Другие формы записи: `player.remove_world_border` (краткая) · `action("player_remove_world_border", ...)`.

#### `player.reset_weather`

**Сбросить погоду** - Сбрасывает погоду игроку.

```python
player.world.reset_weather()
```

Другие формы записи: `player.reset_weather` (краткая) · `action("player_reset_weather", ...)`.

#### `player.remove_display_blocks`

**Скрыть отображаемые блоки** - Скрывает от игрока все отображаемые блоки в выбранной области, возвращая настоящие блоки, не влияя на других игроков (максимальный объём области - 500 блоков).

```python
player.world.remove_display_blocks(location(0, 64, 0))
```

Другие формы записи: `player.remove_display_blocks` (краткая) · `action("player_remove_display_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pos_1` | местоположение | Местоположение первого угла |
| `pos_2` | местоположение | Местоположение второго угла |

#### `player.hide_entity`

**Скрыть сущность от игрока** - Скрывает указанную сущность для игрока.

```python
player.world.hide_entity("Привет", "Привет")
```

Другие формы записи: `player.hide_entity` (краткая) · `action("player_hide_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 14 | Имена или UUID сущностей |
| `hide` | [вариант](../enums.md#enumshide) | Скрытие:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `player.clear_debug_markers`

**Удалить отладочные маркеры** - Удаляет все отладочные маркеры для игрока.

```python
player.world.clear_debug_markers()
```

Другие формы записи: `player.clear_debug_markers` (краткая) · `action("player_clear_debug_markers", ...)`.

#### `player.set_time`

**Установить время игрока** - Установить время игроку, не меняя его для остальных игроков.

```python
player.world.set_time(1)
```

Другие формы записи: `player.set_time` (краткая) · `action("player_set_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `time` | число | Время в тиках |

#### `player.set_world_border`

**Установить границу мира игроку** - Установить границу мира для игрока, не меняя её для других игроков.

```python
player.world.set_world_border(location(0, 64, 0))
```

Другие формы записи: `player.set_world_border` (краткая) · `action("player_set_world_border", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `center` | местоположение | Центр границы мира |
| `size` | число | Размер границы мира |
| `warning` | число | Расстояние до появления красной обводки |

#### `player.set_fog_distance`

**Установить дистанцию прорисовки** - Устанавливает дистанцию прорисовки чанков для игрока. Значение "-1" сбрасывает до стандартной.

```python
player.world.set_fog_distance(1)
```

Другие формы записи: `player.set_fog_distance` (краткая) · `action("player_set_fog_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `distance` | число | Дистанция прорисовки в чанках (2-32) |

#### `player.set_simulation_distance`

**Установить дистанцию симуляции** - Устанавливает дистанцию симуляции чанков для игрока.

```python
player.world.set_simulation_distance(1)
```

Другие формы записи: `player.set_simulation_distance` (краткая) · `action("player_set_simulation_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `distance` | число | Дистанция симуляции в чанках (2-32) |

#### `player.set_weather`

**Установить погоду** - Устанавливает погоду для игрока, не влияя на других игроков.

```python
player.world.set_weather(enums.weather_type.DOWNFALL)
```

Другие формы записи: `player.set_weather` (краткая) · `action("player_set_weather", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `weather_type` | [вариант](../enums.md#enumsweather_type) | Тип погоды:<br>`DOWNFALL` Дождливая<br>`CLEAR` Солнечная<br>по умолчанию `DOWNFALL` |

#### `player.set_entity_glowing`

**Установить свечение сущности** - Включает или выключает свечение сущности для данного игрока.

```python
player.world.set_entity_glowing("Привет", "Привет")
```

Другие формы записи: `player.set_entity_glowing` (краткая) · `action("player_set_entity_glowing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст, до 14 | Имена или UUID сущностей |
| `color` | [вариант](../enums.md#enumscolor) | Цвет свечения:<br>`WHITE` Белый<br>`GRAY` Светло-серый<br>`DARK_GRAY` Серый<br>`BLACK` Чёрный<br>`DARK_RED` Тёмно-красный<br>`RED` Красный<br>`GOLD` Золотой<br>`YELLOW` Жёлтый<br>`GREEN` Зелёный<br>`DARK_GREEN` Тёмно-зелёный<br>`DARK_AQUA` Бирюзовый<br>`AQUA` Светло-синий<br>`BLUE` Синий<br>`DARK_BLUE` Тёмно-синий<br>`DARK_PURPLE` Тёмно-фиолетовый<br>`PURPLE` Фиолетовый<br>по умолчанию `WHITE` |
| `glow` | [вариант](../enums.md#enumsglow) | Свечение:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `player.set_tick_rate`

**Установить тик-рейт** - Устанавливает игроку тик-рейт (от 1 до 20), не влияя на других игроков.

```python
player.world.set_tick_rate(1)
```

Другие формы записи: `player.set_tick_rate` (краткая) · `action("player_set_tick_rate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `tick_rate` | число | Тик-рейт |

#### `player.set_thunder_level`

**Установить уровень грозы** - Устанавливает игроку уровень грозы.

- Для установки уровня грозы необходима дождливая погода.

```python
player.world.set_thunder_level(1)
```

Другие формы записи: `player.set_thunder_level` (краткая) · `action("player_set_thunder_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `thunder_level` | число | Уровень грозы (от 0 до 100) |

#### `player.set_rain_level`

**Установить уровень дождя** - Устанавливает игроку уровень дождя.

```python
player.world.set_rain_level(1)
```

Другие формы записи: `player.set_rain_level` (краткая) · `action("player_set_rain_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rain_level` | число | Уровень дождя (от 0 до 100) |

#### `player.set_compass_target`

**Установить цель компаса** - Установить цель компаса для игрока, в сторону которой будет крутиться стрелка компаса.

```python
player.world.set_compass_target(location(0, 64, 0))
```

Другие формы записи: `player.set_compass_target` (краткая) · `action("player_set_compass_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Цель компаса |

### Настройки

Базовые настройки игрока, такие как режим игры, полёт и другое.

#### `player.set_nametag_visible`

**Отображение ника игрока** - Отобразит или скроет ник над головой.

```python
player.settings.set_nametag_visible(enums.visible.TRUE)
```

Другие формы записи: `player.set_nametag_visible` (краткая) · `action("player_set_nametag_visible", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `visible` | [вариант](../enums.md#enumsvisible) | Отображение ника:<br>`TRUE` Отображать<br>`FALSE` Не отображать<br>по умолчанию `TRUE` |

#### `player.allow_placing_breaking_blocks`

**Разрешить ставить и ломать блоки** - Разрешает или запрещает игроку ставить и ломать указанные блоки. Если блоки не указаны, действие применяется ко всем блокам.

```python
player.settings.allow_placing_breaking_blocks(enums.allow.TRUE)
```

Другие формы записи: `player.allow_placing_breaking_blocks` (краткая) · `action("player_allow_placing_breaking_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `allow` | [вариант](../enums.md#enumsallow) | Разрешить:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `blocks` | блок, до 18 | Блоки |

#### `player.reset_waypoint_color`

**Сбросить цвет значка на локаторе** - Сбрасывает игроку цвет значка, отображаемого на локаторе, на цвет по умолчанию.

- Для работы действия игровое правило "Видимость локатора" должно быть включено.

```python
player.settings.reset_waypoint_color()
```

Другие формы записи: `player.reset_waypoint_color` (краткая) · `action("player_reset_waypoint_color", ...)`.

#### `player.set_default_visible`

**Установить видимость** - Устанавливает игроку видимость.

- Видимость игрока для отдельных игроков может быть изменена действием "Скрыть сущность от игрока".

```python
player.settings.set_default_visible(enums.default_visible.TRUE)
```

Другие формы записи: `player.set_default_visible` (краткая) · `action("player_set_default_visible", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `default_visible` | [вариант](../enums.md#enumsdefault_visible) | Видимость:<br>`TRUE` Видимый<br>`FALSE` Невидимый<br>по умолчанию `FALSE` |

#### `player.set_death_drops`

**Установить выпадение предметов** - Устанавливает, будут ли выпадать предметы игрока при смерти.

```python
player.settings.set_death_drops(enums.death_drops.TRUE)
```

Другие формы записи: `player.set_death_drops` (краткая) · `action("player_set_death_drops", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `death_drops` | [вариант](../enums.md#enumsdeath_drops) | Выпадение предметов:<br>`TRUE` Выпадают<br>`FALSE` Не выпадают<br>по умолчанию `TRUE` |

#### `player.set_instant_respawn`

**Установить мгновенное возрождение** - Устанавливает мгновенное возрождение игроку.

```python
player.settings.set_instant_respawn(enums.instant_respawn.TRUE)
```

Другие формы записи: `player.set_instant_respawn` (краткая) · `action("player_set_instant_respawn", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `instant_respawn` | [вариант](../enums.md#enumsinstant_respawn) | Мгновенное возрождение:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.set_spawn_point`

**Установить местоположение возрождения** - Устанавливает игроку новое местоположение возрождения.

```python
player.settings.set_spawn_point(location(0, 64, 0))
```

Другие формы записи: `player.set_spawn_point` (краткая) · `action("player_set_spawn_point", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `spawn_point` | местоположение | Местоположение возрождения |

#### `player.set_pvp`

**Установить разрешение атаковать игроков** - Устанавливает, может ли игрок атаковать других игроков и наносить им урон.

```python
player.settings.set_pvp(enums.pvp.TRUE)
```

Другие формы записи: `player.set_pvp` (краткая) · `action("player_set_pvp", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pvp` | [вариант](../enums.md#enumspvp) | Может атаковать:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.set_allow_flying`

**Установить разрешение полёта** - Устанавливает разрешение полёта для игрока.

```python
player.settings.set_allow_flying(enums.allow_flying.TRUE)
```

Другие формы записи: `player.set_allow_flying` (краткая) · `action("player_set_allow_flying", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `allow_flying` | [вариант](../enums.md#enumsallow_flying) | Может летать:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.set_gamemode`

**Установить режим игры** - Устанавливает режим игры для игрока.

```python
player.settings.set_gamemode(enums.gamemode.SURVIVAL)
```

Другие формы записи: `player.set_gamemode` (краткая) · `action("player_set_gamemode", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gamemode` | [вариант](../enums.md#enumsgamemode) | Режим игры:<br>`SURVIVAL` Выживание<br>`CREATIVE` Творческий<br>`ADVENTURE` Приключение<br>`SPECTATOR` Наблюдатель<br>по умолчанию `SURVIVAL` |
| `flight_mode` | [вариант](../enums.md#enumsflight_mode) | Режим полёта:<br>`RESPECT_GAMEMODE` Учитывать режим игры<br>`KEEP_ORIGINAL` Оставить изначальный<br>по умолчанию `RESPECT_GAMEMODE` |

#### `player.set_collidable`

**Установить режим столкновения** - Устанавливает игроку режим столкновения с существами.

```python
player.settings.set_collidable(enums.collidable.TRUE)
```

Другие формы записи: `player.set_collidable` (краткая) · `action("player_set_collidable", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `collidable` | [вариант](../enums.md#enumscollidable) | Режим столкновения:<br>`TRUE` Сталкивается с другими сущностями<br>`FALSE` Не сталкивается с другими сущностями<br>по умолчанию `TRUE` |

#### `player.set_inventory_kept`

**Установить сохранение инвентаря** - Устанавливает игроку сохранение инвентаря при смерти.

```python
player.settings.set_inventory_kept(enums.kept.TRUE)
```

Другие формы записи: `player.set_inventory_kept` (краткая) · `action("player_set_inventory_kept", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `kept` | [вариант](../enums.md#enumskept) | Сохранение инвентаря:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.set_waypoint_style`

**Установить стиль значка на локаторе** - Устанавливает игроку стиль значка, отображаемого на локаторе.

- Оставьте аргумент "Ключ стиля" пустым, чтобы вернуть значение по умолчанию.
- По умолчанию в игре есть два стиля значка: "minecraft:default" и "minecraft:bowtie".
- Для работы действия игровое правило "Видимость локатора" должно быть включено.

```python
player.settings.set_waypoint_style("Привет")
```

Другие формы записи: `player.set_waypoint_style` (краткая) · `action("player_set_waypoint_style", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `style` | текст | Ключ стиля |

#### `player.set_waypoint_color`

**Установить цвет значка на локаторе** - Устанавливает игроку цвет значка, отображаемого на локаторе.

- Для работы действия игровое правило "Видимость локатора" должно быть включено.

```python
player.settings.set_waypoint_color(1)
```

Другие формы записи: `player.set_waypoint_color` (краткая) · `action("player_set_waypoint_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `red` | число | Красный (0-100) |
| `green` | число | Зелёный (0-100) |
| `blue` | число | Синий (0-100) |

### Параметры

Изменение параметров игрока, таких как здоровье, голод, опыт и другое.

#### `player.give_potion_effect`

**Выдать эффект** - Выдаёт выбранные эффекты игроку.

```python
player.parameters.give_potion_effect(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100))
```

Другие формы записи: `player.give_potion_effect` (краткая) · `action("player_give_potion_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `potions` | зелье, до 18 | Эффекты для выдачи |
| `overwrite` | [вариант](../enums.md#enumsoverwrite) | Перезаписывать существующие эффекты:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `show_icon` | [вариант](../enums.md#enumsshow_icon) | Показывать иконку эффекта:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `particle_mode` | [вариант](../enums.md#enumsparticle_mode) | Показывать частицы:<br>`REGULAR` Да<br>`AMBIENT` Полупрозрачными<br>`NONE` Нет<br>по умолчанию `REGULAR` |

#### `player.heal`

**Исцелить игрока** - Исцеляет игрока.

```python
player.parameters.heal(1)
```

Другие формы записи: `player.heal` (краткая) · `action("player_heal", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `heal` | число | Количество половинок сердец для исцеления |

#### `player.damage`

**Нанести урон** - Наносит урон игроку.

```python
player.parameters.damage(1)
```

Другие формы записи: `player.damage` (краткая) · `action("player_damage", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage` | число | Количество урона |
| `source` | текст | Источник урона (имя или UUID сущности) |

#### `player.clear_potion_effects`

**Очистить эффекты** - Очищает все эффекты у игрока.

```python
player.parameters.clear_potion_effects()
```

Другие формы записи: `player.clear_potion_effects` (краткая) · `action("player_clear_potion_effects", ...)`.

#### `player.set_fire_ticks`

**Поджечь игрока** - Поджигает игрока на выбранное время.

```python
player.parameters.set_fire_ticks(1)
```

Другие формы записи: `player.set_fire_ticks` (краткая) · `action("player_set_fire_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность (в тиках) |

#### `player.get_attribute`

**Получить значение атрибута игрока** - Получает значение указанного атрибута игрока и присваивает результат к переменной.

```python
x = player.parameters.get_attribute(enums.attribute_type.GENERIC_MAX_HEALTH)
```

Другие формы записи: `player.get_attribute` (краткая) · `action("player_get_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `attribute_type` | [вариант](../enums.md#enumsattribute_type) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби (zombie.spawn_reinforcements)<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние передачи локатором (waypoint_transmit_range)<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора (waypoint_receive_range)<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |
| `return_value` | [вариант](../enums.md#enumsreturn_value) | Тип значения:<br>`VALUE` Текущее значение<br>`BASE_VALUE` Базовое значение<br>`DEFAULT_VALUE` Значение по умолчанию<br>по умолчанию `VALUE` |

#### `player.give_experience`

**Прибавить опыт** - Прибавляет опыт игроку.

```python
player.parameters.give_experience(1)
```

Другие формы записи: `player.give_experience` (краткая) · `action("player_give_experience", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `experience` | число | Количество для прибавки |
| `mode` | [вариант](../enums.md#enumsmode) | Тип прибавления:<br>`POINTS` Как очки опыта<br>`LEVEL` Как уровень<br>`LEVEL_PERCENTAGE` Как доля уровня<br>по умолчанию `POINTS` |

#### `player.remove_potion_effect`

**Удалить эффект** - Удаляет выбранные эффекты у игрока.

```python
player.parameters.remove_potion_effect(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100))
```

Другие формы записи: `player.remove_potion_effect` (краткая) · `action("player_remove_potion_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `potions` | зелье, до 18 | Эффекты для удаления |

#### `player.set_attribute`

**Установить атрибут** - Устанавливает игроку указанное значение атрибута.

```python
player.parameters.set_attribute(1)
```

Другие формы записи: `player.set_attribute` (краткая) · `action("player_set_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Значение атрибута |
| `attribute_type` | [вариант](../enums.md#enumsattribute_type) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние передачи локатором (waypoint_transmit_range)<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора (waypoint_receive_range)<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |

#### `player.set_freeze_ticks`

**Установить время заморозки** - Устанавливает игроку время заморозки (количество тиков, которое игрок провёл в рыхлом снегу).

```python
player.parameters.set_freeze_ticks(1)
```

Другие формы записи: `player.set_freeze_ticks` (краткая) · `action("player_set_freeze_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Время заморозки в тиках |
| `ticking_locked` | [вариант](../enums.md#enumsticking_locked) | Блокировка состояния (время не будет изменяться):<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `player.set_food`

**Установить голод** - Устанавливает уровень голода игроку.

```python
player.parameters.set_food(1)
```

Другие формы записи: `player.set_food` (краткая) · `action("player_set_food", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `food` | число | Уровень голода |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Прибавление<br>по умолчанию `SET` |

#### `player.set_fall_distance`

**Установить дистанцию падения** - Устанавливает дистанцию, с которой падает игрок.

```python
player.parameters.set_fall_distance(1)
```

Другие формы записи: `player.set_fall_distance` (краткая) · `action("player_set_fall_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `distance` | число | Дистанция падения |

#### `player.set_invulnerability_ticks`

**Установить длительность неуязвимости** - Устанавливает длительность неуязвимости для игрока.

```python
player.parameters.set_invulnerability_ticks(1)
```

Другие формы записи: `player.set_invulnerability_ticks` (краткая) · `action("player_set_invulnerability_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность неуязвимости (в тиках) |

#### `player.set_absorption_health`

**Установить дополнительное здоровье** - Устанавливает дополнительное здоровье игрока.

```python
player.parameters.set_absorption_health(1)
```

Другие формы записи: `player.set_absorption_health` (краткая) · `action("player_set_absorption_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `health` | число | Количество дополнительного здоровья |

#### `player.set_health`

**Установить здоровье игрока** - Устанавливает здоровье игрока на выбранное количество.

```python
player.parameters.set_health(1)
```

Другие формы записи: `player.set_health` (краткая) · `action("player_set_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `health` | число | Количество здоровья |

#### `player.set_death_screen_score`

**Установить количество очков** - Устанавливает количество очков, которое отображается игроку на экране смерти.

- После установки значения число очков по-прежнему изменяется при получении опыта игроком.

```python
player.parameters.set_death_screen_score(1)
```

Другие формы записи: `player.set_death_screen_score` (краткая) · `action("player_set_death_screen_score", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `score` | число | Количество очков |

#### `player.set_max_health`

**Установить максимальное здоровье** - Устанавливает максимальное количество здоровья для игрока.

```python
player.parameters.set_max_health(1)
```

Другие формы записи: `player.set_max_health` (краткая) · `action("player_set_max_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `health` | число | Максимальное количество здоровья |
| `heal` | [вариант](../enums.md#enumsheal) | Исцелить игрока:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.set_max_invulnerability_ticks`

**Установить максимальную длительность неуязвимости** - Устанавливает максимальную длительность неуязвимости для игрока.

```python
player.parameters.set_max_invulnerability_ticks(1)
```

Другие формы записи: `player.set_max_invulnerability_ticks` (краткая) · `action("player_set_max_invulnerability_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность (в тиках) |

#### `player.set_saturation`

**Установить насыщение** - Устанавливает второстепенный уровень голода (насыщенность) игроку.

```python
player.parameters.set_saturation(1)
```

Другие формы записи: `player.set_saturation` (краткая) · `action("player_set_saturation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `saturation` | число | Уровень насыщения |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Прибавление<br>по умолчанию `SET` |

#### `player.set_experience`

**Установить опыт** - Устанавливает опыт игроку.

```python
player.parameters.set_experience(1)
```

Другие формы записи: `player.set_experience` (краткая) · `action("player_set_experience", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `experience` | число | Количество для установки |
| `mode` | [вариант](../enums.md#enumsmode) | Тип установки:<br>`POINTS` Как очки опыта<br>`LEVEL` Как уровень<br>`LEVEL_PERCENTAGE` Как доля уровня (от 0 до 1)<br>по умолчанию `POINTS` |

#### `player.set_air_ticks`

**Установить оставшийся воздух** - Устанавливает оставшийся воздух игроку.

```python
player.parameters.set_air_ticks(1)
```

Другие формы записи: `player.set_air_ticks` (краткая) · `action("player_set_air_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Количество оставшегося воздуха (в тиках) |

#### `player.set_enchantment_seed`

**Установить сид зачарований** - Устанавливает игроку сид зачарований, определяющий набор зачарований в чародейском столе.

```python
player.parameters.set_enchantment_seed(1)
```

Другие формы записи: `player.set_enchantment_seed` (краткая) · `action("player_set_enchantment_seed", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `seed` | число | Сид зачарований |

#### `player.set_attack_speed`

**Установить скорость атаки** - Устанавливает скорость атаки игроку.

```python
player.parameters.set_attack_speed(1)
```

Другие формы записи: `player.set_attack_speed` (краткая) · `action("player_set_attack_speed", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `speed` | число | Скорость атаки |

#### `player.set_starvation_rate`

**Установить скорость голодания** - Устанавливает игроку скорость голодания.

- Значение по умолчанию равно 80.

```python
player.parameters.set_starvation_rate(1)
```

Другие формы записи: `player.set_starvation_rate` (краткая) · `action("player_set_starvation_rate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rate` | число | Скорость голодания (в тиках) |

#### `player.set_movement_speed`

**Установить скорость передвижения** - Устанавливает скорость движения игрока.

```python
player.parameters.set_movement_speed(1)
```

Другие формы записи: `player.set_movement_speed` (краткая) · `action("player_set_movement_speed", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `distance` | число | Скорость передвижения |
| `movement_type` | [вариант](../enums.md#enumsmovement_type) | Тип передвижения:<br>`WALK` Ходьба<br>`FLY` Полёт<br>по умолчанию `WALK` |

#### `player.set_unsaturated_regen_rate`

**Установить скорость регенерации без насыщения** - Устанавливает игроку скорость регенерации без насыщения.

- Значение по умолчанию равно 80.

```python
player.parameters.set_unsaturated_regen_rate(1)
```

Другие формы записи: `player.set_unsaturated_regen_rate` (краткая) · `action("player_set_unsaturated_regen_rate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rate` | число | Скорость регенерации (в тиках) |

#### `player.set_saturated_regen_rate`

**Установить скорость регенерации с насыщением** - Устанавливает игроку скорость регенерации с насыщением.

- Значение по умолчанию равно 10.

```python
player.parameters.set_saturated_regen_rate(1)
```

Другие формы записи: `player.set_saturated_regen_rate` (краткая) · `action("player_set_saturated_regen_rate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rate` | число | Скорость регенерации (в тиках) |

#### `player.set_hotbar_slot`

**Установить слот** - Устанавливает выбранный слот игроку.

```python
player.parameters.set_hotbar_slot(1)
```

Другие формы записи: `player.set_hotbar_slot` (краткая) · `action("player_set_hotbar_slot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `slot` | число | Номер слота |

#### `player.set_exhaustion`

**Установить уровень истощения** - Устанавливает уровень истощения игроку.

```python
player.parameters.set_exhaustion(1)
```

Другие формы записи: `player.set_exhaustion` (краткая) · `action("player_set_exhaustion", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `exhaustion` | число | Уровень истощения |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>по умолчанию `SET` |

### Передвижение

Запуск, телепортация и другие взаимодействия, связанные с перемещением игрока.

#### `player.leave_vehicle`

**Высадить из транспорта** - Высаживает игрока из транспорта или с сущности.

```python
player.movement.leave_vehicle()
```

Другие формы записи: `player.leave_vehicle` (краткая) · `action("player_leave_vehicle", ...)`.

#### `player.launch_forward`

**Запустить вперёд** - Запускает игрока вперёд или назад по направлению взгляда в зависимости от силы.

```python
player.movement.launch_forward(1)
```

Другие формы записи: `player.launch_forward` (краткая) · `action("player_launch_forward", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила подбрасывания |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |
| `launch_axis` | [вариант](../enums.md#enumslaunch_axis) | Ось запуска:<br>`YAW_AND_PITCH` Все оси<br>`YAW` Только по горизонтали<br>по умолчанию `YAW_AND_PITCH` |

#### `player.launch_to_location`

**Запустить к местоположению** - Запускает игрока к выбранному местоположению.

```python
player.movement.launch_to_location(location(0, 64, 0))
```

Другие формы записи: `player.launch_to_location` (краткая) · `action("player_launch_to_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Конечная позиция |
| `power` | число | Сила запуска |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.set_velocity`

**Запустить по вектору** - Запускает игрока по указанному вектору скорости.

```python
player.movement.set_velocity(vector(0, 1, 0))
```

Другие формы записи: `player.set_velocity` (краткая) · `action("player_set_velocity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `velocity` | вектор | Вектор движения |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.face_location`

**Повернуть к местоположению** - Поворачивает взгляд игрока в сторону указанного местоположения.

```python
player.movement.face_location(location(0, 64, 0))
```

Другие формы записи: `player.face_location` (краткая) · `action("player_face_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |

#### `player.launch_up`

**Подбросить вверх** - Подбрасывает игрока вверх или вниз в зависимости от силы.

```python
player.movement.launch_up(1)
```

Другие формы записи: `player.launch_up` (краткая) · `action("player_launch_up", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила подбрасывания |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.ride_entity`

**Посадить на сущность** - Сажает игрока на сущность или другого игрока.

```python
player.movement.ride_entity("Привет")
```

Другие формы записи: `player.ride_entity` (краткая) · `action("player_ride_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID цели |

#### `player.teleport_sequence`

**Последовательность телепортаций** - Телепортирует игрока между местоположениями с заданной задержкой.

```python
player.movement.teleport_sequence(1)
```

Другие формы записи: `player.teleport_sequence` (краткая) · `action("player_teleport_sequence", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `delay` | число | Задержка в тиках |
| `locations` | местоположение, до 14 | Позиции для телепортации |

#### `player.spectate_target`

**Следить за целью** - Устанавливает цель слежения игрока в режиме наблюдателя.

```python
player.movement.spectate_target("Привет")
```

Другие формы записи: `player.spectate_target` (краткая) · `action("player_spectate_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID цели |

#### `player.randomized_teleport`

**Случайная телепортация** - Телепортирует игрока в случайное местоположение из указанных.

```python
player.movement.randomized_teleport(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `player.randomized_teleport` (краткая) · `action("player_randomized_teleport", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `locations` | местоположение, до 18 | Позиции для телепорта |
| `keep_rotation` | [вариант](../enums.md#enumskeep_rotation) | Оставить текущий поворот:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |
| `keep_velocity` | [вариант](../enums.md#enumskeep_velocity) | Сохранение инерции:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `dismount` | [вариант](../enums.md#enumsdismount) | Спешиться после телепортации:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.teleport`

**Телепортация** - Телепортирует игрока в указанное местоположение.

- Закрывает открытое инвентарное меню.

```python
player.movement.teleport(location(0, 64, 0))
```

Другие формы записи: `player.teleport` (краткая) · `action("player_teleport", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Новая позиция |
| `keep_rotation` | [вариант](../enums.md#enumskeep_rotation) | Оставить текущий поворот:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |
| `keep_velocity` | [вариант](../enums.md#enumskeep_velocity) | Сохранение инерции:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |
| `dismount` | [вариант](../enums.md#enumsdismount) | Спешиться после телепортации:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `player.boost_elytra`

**Ускорить полёт на элитрах** - Ускоряет полёт игрока на Элитрах с силой указанного фейерверка.

```python
player.movement.boost_elytra(item("stone"))
```

Другие формы записи: `player.boost_elytra` (краткая) · `action("player_boost_elytra", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `firework` | предмет | Фейерверк для ускорения |

#### `player.set_rotation`

**Установить поворот** - Устанавливает поворот игрока.

```python
player.movement.set_rotation(1)
```

Другие формы записи: `player.set_rotation` (краткая) · `action("player_set_rotation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `yaw` | число | Горизонтальный поворот (yaw) |
| `pitch` | число | Вертикальный поворот (pitch) |

#### `player.set_rotation_by_vector`

**Установить поворот по вектору** - Устанавливает поворот игрока по вектору.

```python
player.movement.set_rotation_by_vector(vector(0, 1, 0))
```

Другие формы записи: `player.set_rotation_by_vector` (краткая) · `action("player_set_rotation_by_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `vector` | вектор | Вектор для поворота |

#### `player.set_flying`

**Установить полёт** - Устанавливает для игрока состояние полёта.

```python
player.movement.set_flying(enums.is_flying.TRUE)
```

Другие формы записи: `player.set_flying` (краткая) · `action("player_set_flying", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `is_flying` | [вариант](../enums.md#enumsis_flying) | Полёт:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `player.set_gliding`

**Установить полёт на элитрах** - Устанавливает для игрока состояние полёта на элитрах.

```python
player.movement.set_gliding(enums.is_gliding.TRUE)
```

Другие формы записи: `player.set_gliding` (краткая) · `action("player_set_gliding", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `is_gliding` | [вариант](../enums.md#enumsis_gliding) | Полёт на элитрах:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

### Разное

Действия, которые не относятся к другим категориям.

#### `player.kick`

**Выгнать игрока** - Выгоняет игрока из мира.

```python
player.miscellaneous.kick()
```

Другие формы записи: `player.kick` (краткая) · `action("player_kick", ...)`.

#### `player.send_currency_transaction`

**Запросить транзакцию** - Отправляет игроку запрос на совершение транзакции в изумрудах.

```python
player.miscellaneous.send_currency_transaction(1)
```

Другие формы записи: `player.send_currency_transaction` (краткая) · `action("send_currency_transaction", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `amount` | число | Количество изумрудов |
| `description` | текст | Описание транзакции |
| `reason` | текст | Причина запроса транзакции |

#### `player.connect_to_server`

**Отправить игрока на другой сервер** - Отправляет игрока на сервер с указанным именем (например, "cr-0").

```python
player.miscellaneous.connect_to_server("Привет")
```

Другие формы записи: `player.connect_to_server` (краткая) · `action("player_connect_to_server", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `server_name` | текст | Имя сервера |

#### `player.redirect_world`

**Переместить игрока в другой мир** - Перемещает игрока в мир с указанным ID.

```python
player.miscellaneous.redirect_world("Привет")
```

Другие формы записи: `player.redirect_world` (краткая) · `action("player_redirect_world", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `world_id` | текст | ID мира |

#### `player.transfer_to_other_server`

**Переместить на другой сервер** - Перемещает игрока на указанный сервер.

- Если оставить аргумент "Порт сервера" пустым, будет применён порт по умолчанию (25565).

```python
player.miscellaneous.transfer_to_other_server("Привет")
```

Другие формы записи: `player.transfer_to_other_server` (краткая) · `action("player_transfer_to_other_server", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `domain` | текст | Домен/IP-адрес сервера |
| `port` | число | Порт сервера |

#### `player.show_custom_recipe`

**Показать кастомный рецепт** - Открывает игроку указанные рецепты в книге рецептов.

```python
player.miscellaneous.show_custom_recipe("Привет", "Привет")
```

Другие формы записи: `player.show_custom_recipe` (краткая) · `action("player_show_custom_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 27 | ID рецептов |
| `is_vanilla_recipe` | [вариант](../enums.md#enumsis_vanilla_recipe) | Тип рецепта:<br>`TRUE` Ванильный<br>`FALSE` Кастомный<br>по умолчанию `FALSE` |

#### `player.show_scoreboard`

**Показать скорборд** - Отображает определённый скорборд игроку. Для отображения указанный скорборд должен иметь минимум одно значение.

```python
player.miscellaneous.show_scoreboard("Привет")
```

Другие формы записи: `player.show_scoreboard` (краткая) · `action("player_show_scoreboard", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `id` | текст | ID скорборда |

#### `player.get_nbt`

**Получить NBT-теги игрока** - Получает NBT-теги игрока по введённому пути и присваивает результат к переменной.

```python
x = player.miscellaneous.get_nbt("Привет", "Привет")
```

Другие формы записи: `player.get_nbt` (краткая) · `action("player_get_nbt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `path` | текст, до 21 | Путь |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип данных:<br>`ANY_VALUE` Любое значение<br>`NBT_STRING` NBT-строка<br>по умолчанию `ANY_VALUE` |

#### `player.hide_custom_recipe`

**Скрыть кастомный рецепт** - Скрывает игроку рецепт.

```python
player.miscellaneous.hide_custom_recipe("Привет", "Привет")
```

Другие формы записи: `player.hide_custom_recipe` (краткая) · `action("player_hide_custom_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 27 | ID рецептов |
| `is_vanilla_recipe` | [вариант](../enums.md#enumsis_vanilla_recipe) | Тип рецепта:<br>`TRUE` Ванильный<br>`FALSE` Кастомный<br>по умолчанию `FALSE` |

#### `player.hide_scoreboard`

**Скрыть скорборд** - Скрывает текущий скорборд игрока.

```python
player.miscellaneous.hide_scoreboard()
```

Другие формы записи: `player.hide_scoreboard` (краткая) · `action("player_hide_scoreboard", ...)`.

### Управление инвентарём

Выдача, удаление, установка и сохранение предметов.

#### `player.give_items`

**Выдать предмет** - Выдаёт игроку предметы из сундука.

```python
player.item_management.give_items(item("stone"), item("stone"))
```

Другие формы записи: `player.give_items` (краткая) · `action("player_give_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 17 | Предметы для выдачи |
| `amount` | число | Количество предметов для выдачи |

#### `player.give_random_item`

**Выдать случайный предмет** - Выдаёт игроку случайный предмет или стак предметов из сундука.

```python
player.item_management.give_random_item(item("stone"), item("stone"))
```

Другие формы записи: `player.give_random_item` (краткая) · `action("player_give_random_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 27 | Предметы для выбора |

#### `player.complete_using_active_item`

**Завершить использование предмета** - Завершает использование текущего предмета, применяя его результат.

```python
player.item_management.complete_using_active_item()
```

Другие формы записи: `player.complete_using_active_item` (краткая) · `action("player_complete_using_active_item", ...)`.

#### `player.load_inventory`

**Загрузить сохранённый инвентарь** - Загружает сохранённый инвентарь.

- Если нет сохранённого инвентаря, инвентарь игрока будет очищен.

```python
player.item_management.load_inventory()
```

Другие формы записи: `player.load_inventory` (краткая) · `action("player_load_inventory", ...)`.

#### `player.replace_items`

**Заменить предметы** - Заменяет указанные предметы в инвентаре игрока на определённый предмет.

```python
player.item_management.replace_items(item("stone"), item("stone"))
```

Другие формы записи: `player.replace_items` (краткая) · `action("player_replace_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 28 | Заменяемые предметы |
| `replace` | предмет | Заменяющий предмет |
| `count` | число | Количество предметов для замены |

#### `player.start_using_item`

**Начать использование предмета** - Начинает использование предмета в указанной руке.

```python
player.item_management.start_using_item(enums.equipment.MAIN_HAND)
```

Другие формы записи: `player.start_using_item` (краткая) · `action("player_start_using_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `equipment` | [вариант](../enums.md#enumsequipment) | Тип руки:<br>`MAIN_HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>по умолчанию `MAIN_HAND` |

#### `player.clear_inventory`

**Очистить инвентарь** - Очищает инвентарь игрока.

```python
player.item_management.clear_inventory(enums.clear_mode.ENTIRE)
```

Другие формы записи: `player.clear_inventory` (краткая) · `action("player_clear_inventory", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `clear_mode` | [вариант](../enums.md#enumsclear_mode) | Режим очистки:<br>`ENTIRE` Весь инвентарь<br>`MAIN` Главный инвентарь<br>`UPPER` Верхний инвентарь<br>`HOTBAR` Хот-бар<br>`ARMOR` Броня<br>по умолчанию `ENTIRE` |

#### `player.clear_items`

**Очистить предметы** - Удаляет все выбранные предметы из инвентаря игрока.

```python
player.item_management.clear_items(item("stone"), item("stone"))
```

Другие формы записи: `player.clear_items` (краткая) · `action("player_clear_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для очистки |

#### `player.clear_ender_chest_contents`

**Очистить содержимое эндер-сундука** - Очищает предметы в инвентаре Эндер-сундука игрока.

```python
player.item_management.clear_ender_chest_contents()
```

Другие формы записи: `player.clear_ender_chest_contents` (краткая) · `action("player_clear_ender_chest_contents", ...)`.

#### `player.clear_active_item`

**Прервать использование предмета** - Прерывает использование текущего предмета.

```python
player.item_management.clear_active_item()
```

Другие формы записи: `player.clear_active_item` (краткая) · `action("player_clear_active_item", ...)`.

#### `player.save_inventory`

**Сохранить текущий инвентарь** - Сохраняет текущий инвентарь игрока. Его можно будет загрузить позже с помощью действия "Загрузить сохранённый инвентарь".

```python
player.item_management.save_inventory()
```

Другие формы записи: `player.save_inventory` (краткая) · `action("player_save_inventory", ...)`.

#### `player.remove_items`

**Удалить предметы** - Удаляет указанные предметы из инвентаря игрока.

```python
player.item_management.remove_items(item("stone"), item("stone"))
```

Другие формы записи: `player.remove_items` (краткая) · `action("player_remove_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для удаления |

#### `player.set_armor`

**Установить броню** - Устанавливает броню игрока.

- Любой предмет или блок будет отображаться на голове, если положить его в слот шлема.

```python
player.item_management.set_armor(item("stone"))
```

Другие формы записи: `player.set_armor` (краткая) · `action("player_set_armor", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `helmet` | предмет | Головной убор |
| `chestplate` | предмет | Нагрудник |
| `leggings` | предмет | Штаны |
| `boots` | предмет | Ботинки |

#### `player.set_item_group_cooldown`

**Установить задержку для группы предметов** - Применяет визуальный эффект шкалы задержки ко всем предметам указанной группы.

- Задержка будет применена ко всем предметам, которые относятся к указанной группе.

```python
player.item_management.set_item_group_cooldown("Привет")
```

Другие формы записи: `player.set_item_group_cooldown` (краткая) · `action("player_set_item_group_cooldown", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `key` | текст | Группа предметов |
| `cooldown` | число | Задержка |

#### `player.set_item_cooldown`

**Установить задержку предмета** - Применяет визуальный эффект шкалы задержки ко всем предметам выбранного типа.

- Задержка будет применена ко всем предметам выбранного типа.

```python
player.item_management.set_item_cooldown(item("stone"))
```

Другие формы записи: `player.set_item_cooldown` (краткая) · `action("player_set_item_cooldown", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Тип предмета для задержки |
| `cooldown` | число | Задержка в тиках |
| `sound` | звук | Звук сброса задержки |

#### `player.set_slot_item`

**Установить предмет в слот** - Устанавливает предмет в указанный слот инвентаря игрока.

```python
player.item_management.set_slot_item(item("stone"))
```

Другие формы записи: `player.set_slot_item` (краткая) · `action("player_set_slot_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для выдачи |
| `slot` | число | Слот для выдачи |

#### `player.set_cursor_item`

**Установить предмет на курсор** - Устанавливает предмет на курсор игрока.

```python
player.item_management.set_cursor_item(item("stone"))
```

Другие формы записи: `player.set_cursor_item` (краткая) · `action("player_set_cursor_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для установки |

#### `player.set_items`

**Установить предметы** - Устанавливает в инвентарь игрока соответственно предметы из сундука.

```python
player.item_management.set_items(item("stone"), item("stone"))
```

Другие формы записи: `player.set_items` (краткая) · `action("player_set_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 36 | Предметы для установки в соответствующие слоты |

#### `player.set_ender_chest_contents`

**Установить содержимое эндер-сундука** - Устанавливает предметы в эндер-сундук игрока.

```python
player.item_management.set_ender_chest_contents(item("stone"), item("stone"))
```

Другие формы записи: `player.set_ender_chest_contents` (краткая) · `action("player_set_ender_chest_contents", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 27 | Предметы для установки |

#### `player.set_equipment`

**Установить экипировку** - Устанавливает предмет в один из слотов экипировки игрока (броня и предметы в руках).

```python
player.item_management.set_equipment(item("stone"))
```

Другие формы записи: `player.set_equipment` (краткая) · `action("player_set_equipment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для выдачи |
| `slot` | [вариант](../enums.md#enumsslot) | Слот снаряжения:<br>`HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>`FEET` Ботинки<br>`LEGS` Поножи<br>`CHEST` Нагрудник<br>`HEAD` Шлем<br>`BODY` Тело<br>`SADDLE` Седло<br>по умолчанию `HAND` |

### Частицы

Отображение различных эффектов частиц для игроков.

#### `player.display_particle_cube`

**Отобразить куб частиц** - Отображает игроку куб из эффекта частиц с указанными параметрами.

```python
player.particle.display_particle_cube(particle("FLAME"))
```

Другие формы записи: `player.display_particle_cube` (краткая) · `action("player_display_particle_cube", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `first_corner` | местоположение | Первый угол куба |
| `second_corner` | местоположение | Второй угол куба |
| `spacing` | число | Расстояние между частицами |
| `type` | [вариант](../enums.md#enumstype) | Тип куба:<br>`SOLID` Заполненный<br>`HOLLOW` Полый<br>`WIREFRAME` Каркас<br>по умолчанию `SOLID` |

#### `player.display_particle_line`

**Отобразить линию частиц** - Отображает игроку линию из эффекта частиц от начального местоположения до конечного по количеству частиц или по расстоянию между ними.

```python
player.particle.display_particle_line(particle("FLAME"))
```

Другие формы записи: `player.display_particle_line` (краткая) · `action("player_display_particle_line", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `start` | местоположение | Начальное местоположение |
| `end` | местоположение | Конечное местоположение |
| `divider` | число | Количество/расстояние между частицами |
| `unit_of_measurement` | [вариант](../enums.md#enumsunit_of_measurement) | Тип отображения частиц:<br>`POINTS` По количеству<br>`DISTANCE` По расстоянию<br>по умолчанию `POINTS` |

#### `player.display_particle_ray`

**Отобразить луч частиц** - Отображает игроку луч из эффекта частиц от начального местоположения по указанному вектору, по количеству частиц или по расстоянию между ними.

```python
player.particle.display_particle_ray(particle("FLAME"))
```

Другие формы записи: `player.display_particle_ray` (краткая) · `action("player_display_particle_ray", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `start` | местоположение | Начальное местоположение |
| `ray` | вектор | Направление луча |
| `divider` | число | Количество/расстояние между частицами |
| `unit_of_measurement` | [вариант](../enums.md#enumsunit_of_measurement) | Тип отображения частиц:<br>`POINTS` По количеству<br>`DISTANCE` По расстоянию<br>по умолчанию `POINTS` |

#### `player.display_particle_circle`

**Отобразить окружность частиц** - Отображает игроку окружность из эффекта частиц с указанными параметрами.

```python
player.particle.display_particle_circle(particle("FLAME"))
```

Другие формы записи: `player.display_particle_circle` (краткая) · `action("player_display_particle_circle", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `center` | местоположение | Центр окружности |
| `radius` | число | Радиус круга |
| `points` | число | Количество точек окружности |
| `start_angle` | число | Начальный угол |
| `perpendicular` | вектор | Нормаль плоскости, к которой окружность будет перпендикулярна |
| `angle_unit` | [вариант](../enums.md#enumsangle_unit) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `player.display_particle_spiral`

**Отобразить спираль частиц** - Отображает игроку спираль из эффекта частиц с указанными параметрами.

```python
player.particle.display_particle_spiral(particle("FLAME"))
```

Другие формы записи: `player.display_particle_spiral` (краткая) · `action("player_display_particle_spiral", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `center` | местоположение | Центр спирали |
| `distance` | число | Дистанция спирали |
| `radius` | число | Радиус спирали |
| `points` | число | Количество точек спирали |
| `rotations` | число | Количество оборотов |
| `start_angle` | число | Начальный угол |
| `angle_unit` | [вариант](../enums.md#enumsangle_unit) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `player.display_particle_sphere`

**Отобразить сферу частиц** - Отображает игроку сферу из эффекта частиц с указанными параметрами.

```python
player.particle.display_particle_sphere(particle("FLAME"))
```

Другие формы записи: `player.display_particle_sphere` (краткая) · `action("player_display_particle_sphere", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица | Эффект частиц для отображения |
| `center` | местоположение | Центр сферы |
| `radius` | число | Радиус сферы |
| `points` | число | Количество точек сферы |

#### `player.display_vibration`

**Отобразить частицу вибрации** - Отображает игроку частицу вибрации, движущуюся из одной точки в другую.

```python
player.particle.display_vibration(location(0, 64, 0))
```

Другие формы записи: `player.display_vibration` (краткая) · `action("player_display_vibration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `from_` | местоположение | Начальное местоположение |
| `to` | местоположение | Конечное местоположение |
| `destination_time` | число | Время полёта до точки назначения (в тиках) |

#### `player.display_lightning`

**Отобразить эффект молнии** - Отобразить молнию игроку, не показывая её для других игроков и не поджигая местность.

```python
player.particle.display_lightning(location(0, 64, 0))
```

Другие формы записи: `player.display_lightning` (краткая) · `action("player_display_lightning", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Место удара молнии |

#### `player.display_particle`

**Отобразить эффект частиц** - Отображает игроку эффекты частиц в указанных местоположениях.

```python
player.particle.display_particle(particle("FLAME"), particle("FLAME"))
```

Другие формы записи: `player.display_particle` (краткая) · `action("player_display_particle", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `particle` | частица, до 20 | Эффекты частиц для отображения |
| `location` | местоположение, до 20 | Местоположения эффекта |

### Прочее

#### `player.send_hover`

**Отправить сообщение с наведением** - Отправляет игроку сообщение. Когда игрок наводит на него курсор, появляется второе сообщение.

```python
player.other.send_hover("Привет")
```

Другие формы записи: `player.send_hover` (краткая) · `action("player_send_hover", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `message` | текст | Сообщение для отправки |
| `hover` | текст | Сообщение при наведении курсором |

#### `player.send_minimessage`

**Отправить сообщение формата MiniMessage** - Отправляет игроку сообщение в чат в формате MiniMessage.

```python
player.other.send_minimessage("Привет")
```

Другие формы записи: `player.send_minimessage` (краткая) · `action("player_send_minimessage", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `minimessage` | текст | Сообщение формата MiniMessage |

## Условия

### Бинарные условия

Если крадётся, если плавает, если бежит и т.д.

#### `player.is_sprinting`

**Бежит** - Проверяет, бежит ли игрок или использует клавишу бега при плавании.

```python
if player.if_toggleable.is_sprinting():
    player.send_message("Да")
```

Другие формы записи: `player.is_sprinting` (краткая) · `action("if_player_is_sprinting", ...)`.

#### `player.is_disguised`

**Замаскирован для всех** - Проверяет, замаскирован ли игрок для остальных игроков.

```python
if player.if_toggleable.is_disguised():
    player.send_message("Да")
```

Другие формы записи: `player.is_disguised` (краткая) · `action("if_player_is_disguised", ...)`.

#### `player.is_self_disguised`

**Замаскирован для себя** - Проверяет, замаскирован ли игрок для себя.

```python
if player.if_toggleable.is_self_disguised():
    player.send_message("Да")
```

Другие формы записи: `player.is_self_disguised` (краткая) · `action("if_player_is_self_disguised", ...)`.

#### `player.is_transferred`

**Игрок перемещён на сервер** - Проверяет, перемещён ли игрок с другого сервера.

```python
if player.if_toggleable.is_transferred():
    player.send_message("Да")
```

Другие формы записи: `player.is_transferred` (краткая) · `action("if_player_is_transferred", ...)`.

#### `player.is_online_mode`

**Имеет лицензионный аккаунт** - Проверяет, имеет ли игрок лицензионный аккаунт.

```python
if player.if_toggleable.is_online_mode():
    player.send_message("Да")
```

Другие формы записи: `player.is_online_mode` (краткая) · `action("if_player_is_online_mode", ...)`.

#### `player.text_filtering_enabled`

**Имеет фильтр слов** - Проверяет, включён ли у игрока фильтр слов от Mojang.

```python
if player.if_toggleable.text_filtering_enabled():
    player.send_message("Да")
```

Другие формы записи: `player.text_filtering_enabled` (краткая) · `action("if_player_text_filtering_enabled", ...)`.

#### `player.chat_colors_enabled`

**Имеет цвета в чате** - Проверяет, включена ли у игрока настройка "Цвета в чате".

```python
if player.if_toggleable.chat_colors_enabled():
    player.send_message("Да")
```

Другие формы записи: `player.chat_colors_enabled` (краткая) · `action("if_player_chat_colors_enabled", ...)`.

#### `player.is_blocking`

**Использует щит** - Проверяет, использует ли игрок щит.

```python
if player.if_toggleable.is_blocking():
    player.send_message("Да")
```

Другие формы записи: `player.is_blocking` (краткая) · `action("if_player_is_blocking", ...)`.

#### `player.is_sneaking`

**Крадётся** - Проверяет, крадётся ли игрок.

```python
if player.if_toggleable.is_sneaking():
    player.send_message("Да")
```

Другие формы записи: `player.is_sneaking` (краткая) · `action("if_player_is_sneaking", ...)`.

#### `player.is_flying`

**Летит** - Проверяет, летит ли игрок.

```python
if player.if_toggleable.is_flying():
    player.send_message("Да")
```

Другие формы записи: `player.is_flying` (краткая) · `action("if_player_is_flying", ...)`.

#### `player.is_allow_server_listing`

**Отображается в списке игроков сервера** - Проверяет, включена ли у игрока настройка "Показывать в списках".

```python
if player.if_toggleable.is_allow_server_listing():
    player.send_message("Да")
```

Другие формы записи: `player.is_allow_server_listing` (краткая) · `action("if_player_is_allow_server_listing", ...)`.

#### `player.is_gliding`

**Парит** - Проверяет, парит ли игрок на элитрах.

```python
if player.if_toggleable.is_gliding():
    player.send_message("Да")
```

Другие формы записи: `player.is_gliding` (краткая) · `action("if_player_is_gliding", ...)`.

#### `player.is_swimming`

**Плавает** - Проверяет, плавает ли игрок в воде.

```python
if player.if_toggleable.is_swimming():
    player.send_message("Да")
```

Другие формы записи: `player.is_swimming` (краткая) · `action("if_player_is_swimming", ...)`.

#### `player.is_sleeping`

**Спит** - Проверяет, спит ли игрок.

```python
if player.if_toggleable.is_sleeping():
    player.send_message("Да")
```

Другие формы записи: `player.is_sleeping` (краткая) · `action("if_player_is_sleeping", ...)`.

#### `player.is_on_ground`

**Стоит на земле** - Проверяет, не находится ли игрок в воздухе.

```python
if player.if_toggleable.is_on_ground():
    player.send_message("Да")
```

Другие формы записи: `player.is_on_ground` (краткая) · `action("if_player_is_on_ground", ...)`.

### Предметные условия

Если имеет предмет, если держит предмет, если надет предмет и т.д.

#### `player.item_group_is_not_on_cooldown`

**Группа предметов не имеет задержку** - Проверяет, не имеет ли группа предметов у игрока задержку, применимую к определённому типу предметов.

```python
if player.if_item.item_group_is_not_on_cooldown("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.item_group_is_not_on_cooldown` (краткая) · `action("if_player_item_group_is_not_on_cooldown", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item_keys` | текст, до 18 | Группы предметов |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки предметов:<br>`ANY` Любые предметы<br>`ALL` Все предметы<br>по умолчанию `ALL` |

#### `player.is_holding`

**Держит предмет** - Проверяет, держит ли игрок предмет в руке.

```python
if player.if_item.is_holding(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.is_holding` (краткая) · `action("if_player_is_holding", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `hand_slot` | [вариант](../enums.md#enumshand_slot) | Рука:<br>`EITHER_HAND` Любая рука<br>`MAIN_HAND` Главная рука<br>`OFF_HAND` Второстепенная рука<br>по умолчанию `EITHER_HAND` |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.has_room_for_item`

**Имеет место для предметов** - Проверяет, имеет ли игрок в своём инвентаре место для одного или нескольких предметов.

```python
if player.if_item.has_room_for_item(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.has_room_for_item` (краткая) · `action("if_player_has_room_for_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки предметов:<br>`ANY` Любые предметы<br>`ALL` Все предметы<br>по умолчанию `ANY` |
| `checked_slots` | [вариант](../enums.md#enumschecked_slots) | Режим проверки слотов:<br>`ENTIRE_INVENTORY` Весь инвентарь<br>`MAIN_INVENTORY` Главный инвентарь<br>`UPPER_INVENTORY` Верхний инвентарь<br>`HOTBAR` Хот-бар<br>`ARMOR` Броня<br>по умолчанию `ENTIRE_INVENTORY` |

#### `player.has_item`

**Имеет предмет** - Проверяет, имеет ли игрок предмет в своём инвентаре.

```python
if player.if_item.has_item(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.has_item` (краткая) · `action("if_player_has_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любой предмет<br>`ALL` Все предметы<br>по умолчанию `ANY` |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.has_item_at_least`

**Имеет предмет в количестве** - Проверяет, имеет ли игрок предмет в определённом количестве.

```python
if player.if_item.has_item_at_least(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.has_item_at_least` (краткая) · `action("if_player_has_item_at_least", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для проверки |
| `count` | число | Минимальное количество |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.has_item_in_slot`

**Имеет предмет в слоте** - Проверяет, имеет ли игрок предмет в определённом слоте инвентаря.

```python
if player.if_item.has_item_in_slot(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.has_item_in_slot` (краткая) · `action("if_player_has_item_in_slot", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 12 | Предметы для проверки |
| `slots` | число, до 12 | Номера слотов для проверки |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.is_using_item`

**Использует предмет** - Проверяет, использует ли игрок лук, щит или любой другой предмет, который возможно использовать.

```python
if player.if_item.is_using_item(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.is_using_item` (краткая) · `action("if_player_is_using_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.is_wearing_item`

**Одет в предмет** - Проверяет, надет ли на игрока предмет.

```python
if player.if_item.is_wearing_item(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.is_wearing_item` (краткая) · `action("if_player_is_wearing_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Одет во что-либо<br>`ALL` Одет во все<br>по умолчанию `ANY` |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.cursor_item_equals`

**Предмет на курсоре равен** - Проверяет, равен ли предмет, находящийся на курсоре игрока, выбранному предмету.

```python
if player.if_item.cursor_item_equals(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.cursor_item_equals` (краткая) · `action("if_player_cursor_item_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `player.item_is_not_on_cooldown`

**Предмет не имеет задержку** - Проверяет, не имеет ли предмет у игрока задержку, применимую к определённому типу предметов.

```python
if player.if_item.item_is_not_on_cooldown(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.item_is_not_on_cooldown` (краткая) · `action("if_player_item_is_not_on_cooldown", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 18 | Предметы для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки предметов:<br>`ANY` Любые предметы<br>`ALL` Все предметы<br>по умолчанию `ALL` |

#### `player.inventory_menu_slot_equals`

**Слот в инвентаре содержит** - Проверяет, содержит ли сейчас игрок с открытым инвентарём определённый предмет в слоте.

```python
if player.if_item.inventory_menu_slot_equals(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `player.inventory_menu_slot_equals` (краткая) · `action("if_player_inventory_menu_slot_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `items` | предмет, до 12 | Предметы для проверки |
| `slots` | число, до 12 | Номера слотов для проверки |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать только количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

### Условия местоположения

Если рядом, если стоит на блоке, если смотрит на блок и т.д.

#### `player.in_area`

**Внутри региона** - Проверяет, находится ли игрок в определённом регионе.

```python
if player.if_location.in_area(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `player.in_area` (краткая) · `action("if_player_in_area", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location_1` | местоположение | Первый угол региона |
| `location_2` | местоположение | Второй угол региона |
| `ignore_y_axis` | [вариант](../enums.md#enumsignore_y_axis) | Игнорировать ось Y:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `intersect_type` | [вариант](../enums.md#enumsintersect_type) | Тип пересечения:<br>`POINT` Местоположение<br>`HITBOX` Хитбокс<br>по умолчанию `POINT` |
| `check_type` | [вариант](../enums.md#enumscheck_type) | Тип проверки хитбокса:<br>`OVERLAPS` Пересекается<br>`CONTAINS` Содержит<br>по умолчанию `OVERLAPS` |

#### `player.is_near`

**Рядом с местоположением** - Проверяет, находится ли игрок рядом с указанным местоположением (по умолчанию в радиусе 5 блоков).

```python
if player.if_location.is_near(enums.ignore_y_axis.TRUE):
    player.send_message("Да")
```

Другие формы записи: `player.is_near` (краткая) · `action("if_player_is_near", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ignore_y_axis` | [вариант](../enums.md#enumsignore_y_axis) | Игнорировать ось Y:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `location` | местоположение | Местоположение для проверки |
| `range` | число | Радиус проверки |

#### `player.is_looking_at_block`

**Смотрит на блок** - Проверяет, смотрит ли игрок на определённый блок или местоположение.

```python
if player.if_location.is_looking_at_block(block("minecraft:stone"), block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `player.is_looking_at_block` (краткая) · `action("if_player_is_looking_at_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `blocks` | блок, до 15 | Блоки для проверки |
| `locations` | местоположение, до 15 | Местоположения для проверки |
| `distance` | число | Максимальное расстояние до блока |
| `fluid_mode` | [вариант](../enums.md#enumsfluid_mode) | Режим жидкостей:<br>`NEVER` Игнорировать жидкости<br>`SOURCE_ONLY` Только источники жидкостей<br>`ALWAYS` Все виды жидкостей<br>по умолчанию `NEVER` |

#### `player.collides_at_location`

**Сталкивается в местоположении** - Проверяет, сталкивается ли игрок с блоками, шалкерами, лодками и границей мира в указанном местоположении.

```python
if player.if_location.collides_at_location(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `player.collides_at_location` (краткая) · `action("if_player_collides_at_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение для проверки |

#### `player.collides_with_entity`

**Сталкивается с сущностью** - Проверяет, сталкивается ли хитбокс игрока с хитбоксом указанной сущности.

```python
if player.if_location.collides_with_entity("Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.collides_with_entity` (краткая) · `action("if_player_collides_with_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности |
| `check_type` | [вариант](../enums.md#enumscheck_type) | Тип проверки столкновения:<br>`OVERLAPS` Пересекается<br>`CONTAINS` Содержит<br>по умолчанию `OVERLAPS` |

#### `player.collides_using_hitbox`

**Сталкивается, используя кастомный хитбокс** - Проверяет, сталкивается ли игрок с блоками, шалкерами, лодками и границей мира, используя кастомный хитбокс.

```python
if player.if_location.collides_using_hitbox(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `player.collides_using_hitbox` (краткая) · `action("if_player_collides_using_hitbox", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `min` | местоположение | Первый угол хитбокса |
| `max` | местоположение | Второй угол хитбокса |

#### `player.is_standing_on_block`

**Стоит на блоке** - Проверяет, стоит ли игрок на определённом блоке или в определённом местоположении.

```python
if player.if_location.is_standing_on_block(block("minecraft:stone"), block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `player.is_standing_on_block` (краткая) · `action("if_player_is_standing_on_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `blocks` | блок, до 20 | Блоки для проверки |
| `locations` | местоположение, до 20 | Местоположения для проверки |
| `only_solid` | [вариант](../enums.md#enumsonly_solid) | Учитывать проходимые блоки:<br>`TRUE` Не учитывать<br>`FALSE` Учитывать<br>по умолчанию `FALSE` |

### Прочие условия

Если имя равно, если имеет эффект и т.д.

#### `player.has_custom_recipe_discovered`

**Имеет отображаемый кастомный рецепт** - Проверяет, имеет ли игрок отображаемый кастомный рецепт в книге рецептов.

```python
if player.if_misc.has_custom_recipe_discovered("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.has_custom_recipe_discovered` (краткая) · `action("if_player_has_custom_recipe_discovered", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 27 | ID рецептов |
| `is_vanilla_recipe` | [вариант](../enums.md#enumsis_vanilla_recipe) | Учитывать ванильные рецепты:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Режим проверки:<br>`ANY` Любой рецепт<br>`ALL` Все рецепты<br>по умолчанию `ANY` |

#### `player.has_privilege`

**Имеет права** - Проверяет, имеет ли игрок определённые права в мире.

- При включённом маркере "Точность проверки" проверка на права строительства и разработки будет осуществляться, даже если игрок является оператором мира.

```python
if player.if_misc.has_privilege(enums.privilege.BUILDER):
    player.send_message("Да")
```

Другие формы записи: `player.has_privilege` (краткая) · `action("if_player_has_privilege", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `privilege` | [вариант](../enums.md#enumsprivilege) | Права:<br>`BUILDER` Строитель<br>`DEVELOPER` Разработчик<br>`BUILDER_AND_DEVELOPER` Строитель и разработчик<br>`WHITELISTED` Оператор мира<br>`OWNER` Владелец мира<br>по умолчанию `BUILDER` |
| `exact` | [вариант](../enums.md#enumsexact) | Точность проверки:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `player.has_potion_effect`

**Имеет эффект зелья** - Проверяет, имеет ли игрок эффект зелья.

```python
if player.if_misc.has_potion_effect(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100)):
    player.send_message("Да")
```

Другие формы записи: `player.has_potion_effect` (краткая) · `action("if_player_has_potion_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `potions` | зелье, до 18 | Зелья для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любой эффект<br>`ALL` Все эффекты<br>по умолчанию `ANY` |

#### `player.name_equals`

**Имя равно** - Проверяет, равно ли имя игрока имени в сундуке.

```python
if player.if_misc.name_equals("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.name_equals` (краткая) · `action("if_player_name_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names_or_uuids` | текст, до 18 | Имена или UUID для проверки |

#### `player.has_input`

**Клавиша передвижения нажата** - Проверяет, нажата ли выбранная кнопка передвижения у игрока.

```python
if player.if_misc.has_input(enums.input_type.FORWARD):
    player.send_message("Да")
```

Другие формы записи: `player.has_input` (краткая) · `action("if_player_has_input", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `input_type` | [вариант](../enums.md#enumsinput_type) | Клавиша передвижения:<br>`FORWARD` Вперёд<br>`BACKWARDS` Назад<br>`LEFT` Влево<br>`RIGHT` Вправо<br>`JUMP` Прыжок<br>`SNEAK` Приседание<br>`SPRINT` Бег<br>по умолчанию `FORWARD` |

#### `player.is_riding_entity`

**Оседлал существо** - Проверяет, сидит ли игрок верхом на сущности (включая транспорт).

```python
if player.if_misc.is_riding_entity("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.is_riding_entity` (краткая) · `action("if_player_is_riding_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_ids` | текст, до 18 | Имена, UUID или типы сущностей для проверки |
| `compare_mode` | [вариант](../enums.md#enumscompare_mode) | Режим сравнения:<br>`TYPE` Тип существа<br>`NAME_OR_UUID` Имя или UUID<br>по умолчанию `TYPE` |

#### `player.inventory_type_open`

**Открыт инвентарь типа** - Проверяет, открыт ли инвентарь определённого типа у игрока.

```python
if player.if_misc.inventory_type_open(enums.inventory_type.CHEST):
    player.send_message("Да")
```

Другие формы записи: `player.inventory_type_open` (краткая) · `action("if_player_inventory_type_open", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `inventory_type` | [вариант](../enums.md#enumsinventory_type) | Тип инвентаря:<br>`CHEST` Сундук<br>`DISPENSER` Раздатчик<br>`DROPPER` Выбрасыватель<br>`FURNACE` Печь<br>`WORKBENCH` Верстак<br>`CRAFTING` Не открыт<br>`ENCHANTING` Чародейский стол<br>`BREWING` Зельеварка<br>`PLAYER` Инвентарь игрока<br>`CREATIVE` Инвентарь креатива<br>`MERCHANT` Торговец<br>`ENDER_CHEST` Эндер-сундук<br>`ANVIL` Наковальня<br>`SMITHING` Стол кузнеца (старый)<br>`BEACON` Маяк<br>`HOPPER` Воронка<br>`SHULKER_BOX` Шалкеровый ящик<br>`BARREL` Бочка<br>`BLAST_FURNACE` Плавильная печь<br>`LECTERN` Кафедра<br>`SMOKER` Коптильня<br>`LOOM` Ткацкий станок<br>`CARTOGRAPHY` Стол картографа<br>`GRINDSTONE` Точило<br>`STONECUTTER` Камнерез<br>`COMPOSTER` Компостер<br>`CHISELED_BOOKSHELF` Резная книжная полка<br>`SHELF` Полка<br>`JUKEBOX` Проигрыватель<br>`DECORATED_POT` Ваза<br>`CRAFTER` Сборщик<br>`SMITHING_NEW` Стол кузнеца<br>по умолчанию `CHEST` |

#### `player.gamemode_equals`

**Режим игры равен** - Проверяет, совпадает ли режим игры игрока с выбранным.

```python
if player.if_misc.gamemode_equals(enums.gamemode.SURVIVAL):
    player.send_message("Да")
```

Другие формы записи: `player.gamemode_equals` (краткая) · `action("if_player_gamemode_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gamemode` | [вариант](../enums.md#enumsgamemode) | Режим игры:<br>`SURVIVAL` Выживание<br>`CREATIVE` Творческий<br>`ADVENTURE` Приключение<br>`SPECTATOR` Наблюдатель<br>по умолчанию `SURVIVAL` |

#### `player.hotbar_slot_equals`

**Слот в хот-баре равен** - Проверяет, совпадает ли текущий слот хот-бара игрока со слотом от 1 до 9 в сундуке.

```python
if player.if_misc.hotbar_slot_equals(1):
    player.send_message("Да")
```

Другие формы записи: `player.hotbar_slot_equals` (краткая) · `action("if_player_hotbar_slot_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `slot` | число | Номер слота для проверки |

#### `player.chat_message_equals`

**Сообщение в чате равно** - Проверяет, равно ли сообщение игрока выбранному.

```python
if player.if_misc.chat_message_equals("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `player.chat_message_equals` (краткая) · `action("if_player_chat_message_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `chat_messages` | текст, до 18 | Сообщение |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
