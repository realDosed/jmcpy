# Сущность

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · [Игрок](player.md) · **Сущность** · [Мир](world.md) · [Переменные](variable.md) · [Выборка](select.md) · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

**Цели** (`select=`): `target.current` · `target.default_entity` · `target.killer_entity` · `target.damager_entity` · `target.shooter_entity` · `target.victim_entity` · `target.projectile` · `target.last_entity` · `target.random_entity` · `target.all_entities` · `target.all_mobs`

## Содержание

- [Действия](#действия) - 224
  - [Внешний вид](#внешний-вид) - 50
  - [Настройки](#настройки) - 53
  - [Параметры](#параметры) - 32
  - [Передвижение](#передвижение) - 14
  - [Разное](#разное) - 18
  - [Сущности-визуализаторы](#сущности-визуализаторы) - 27
  - [Цели](#цели) - 26
  - [Прочее](#прочее) - 4
- [Условия](#условия) - 22

## Действия

### Внешний вид

Изменение внешнего вида сущности.

#### `entity.set_primed_tnt_block`

**Замаскировать зажжённый динамит под блок** - Маскирует зажжённый динамит под указанный блок.

- Работает с: Зажжённым динамитом

```python
entity.appearance.set_primed_tnt_block(block("minecraft:stone"))
```

Другие формы записи: `entity.set_primed_tnt_block` (краткая) · `action("entity_set_primed_tnt_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок |

#### `entity.disguise_as_block`

**Замаскировать сущность под блок** - Маскирует сущность под блок.

```python
entity.appearance.disguise_as_block(block("minecraft:stone"))
```

Другие формы записи: `entity.disguise_as_block` (краткая) · `action("entity_disguise_as_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для маскировки |

#### `entity.disguise_as_player`

**Замаскировать сущность под игрока** - Маскирует сущность под игрока.

```python
entity.appearance.disguise_as_player("Привет")
```

Другие формы записи: `entity.disguise_as_player` (краткая) · `action("entity_disguise_as_player", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя, UUID или ссылка на изображение |
| `display_name` | текст | Отображаемое имя сущности |
| `server_type` | [вариант](../enums.md#enumsserver_type) | Тип сервера скинов:<br>`MOJANG` Скин Mojang<br>`SERVER` Скин JustMC<br>`SERVER_DEFAULT` Скин JustMC (по умолчанию)<br>по умолчанию `MOJANG` |

#### `entity.disguise_as_item`

**Замаскировать сущность под предмет** - Маскирует сущность под предмет.

```python
entity.appearance.disguise_as_item(item("stone"))
```

Другие формы записи: `entity.disguise_as_item` (краткая) · `action("entity_disguise_as_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для маскировки |

#### `entity.disguise_as_entity`

**Замаскировать сущность под сущность** - Замаскировать сущность под сущность.

```python
entity.appearance.disguise_as_entity(item("stone"))
```

Другие формы записи: `entity.disguise_as_entity` (краткая) · `action("entity_disguise_as_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_type` | предмет | Тип сущности для маскировки |

#### `entity.mimic_disguise_from_entity`

**Замаскировать сущность под сущность из мира** - Маскирует сущность под указанную сущность из мира.

```python
entity.appearance.mimic_disguise_from_entity("Привет")
```

Другие формы записи: `entity.mimic_disguise_from_entity` (краткая) · `action("entity_mimic_disguise_from_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности для маскировки |
| `include_disguise` | [вариант](../enums.md#enumsinclude_disguise) | Учитывать маскировку сущности:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `remove_original_entity` | [вариант](../enums.md#enumsremove_original_entity) | Удалить настоящую сущность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `entity.set_visual_fire`

**Отображать огонь** - Отображает огонь на существе.

```python
entity.appearance.set_visual_fire(enums.visual_fire.NOT_SET)
```

Другие формы записи: `entity.set_visual_fire` (краткая) · `action("entity_set_visual_fire", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `visual_fire` | [вариант](../enums.md#enumsvisual_fire) | Отображение огня:<br>`NOT_SET` По умолчанию<br>`FALSE` Выключить<br>`TRUE` Включить<br>по умолчанию `TRUE` |

#### `entity.play_hurt_animation`

**Отобразить анимацию получения урона** - Отображает существу анимацию получения урона с определённым наклоном.

```python
entity.appearance.play_hurt_animation(1)
```

Другие формы записи: `entity.play_hurt_animation` (краткая) · `action("entity_play_hurt_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `yaw` | число | Угол получения урона (0-360) |

#### `entity.play_damage_animation`

**Отобразить анимацию урона** - Отображает анимацию урона существу.

```python
entity.appearance.play_damage_animation(enums.damage_type.DAMAGE)
```

Другие формы записи: `entity.play_damage_animation` (краткая) · `action("entity_play_damage_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage_type` | [вариант](../enums.md#enumsdamage_type) | Тип урона:<br>`DAMAGE` Обычный<br>`CRITICAL_DAMAGE` Критический<br>`MAGICAL_DAMAGE` Магический<br>по умолчанию `DAMAGE` |

#### `entity.reset_mannequin_description`

**Очистить описание манекена** - Очищает описание манекена.

- Работает с: Манекенами

```python
entity.appearance.reset_mannequin_description()
```

Другие формы записи: `entity.reset_mannequin_description` (краткая) · `action("entity_reset_mannequin_description", ...)`.

#### `entity.swing_hand`

**Проиграть анимацию взмаха руки** - Проигрывает для сущности анимацию взмаха рукой.

```python
entity.appearance.swing_hand(enums.hand_type.MAIN)
```

Другие формы записи: `entity.swing_hand` (краткая) · `action("entity_swing_hand", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hand_type` | [вариант](../enums.md#enumshand_type) | Тип руки:<br>`MAIN` Главная<br>`OFF` Второстепенная<br>по умолчанию `MAIN` |

#### `entity.remove_disguise`

**Убрать маскировку** - Убирает маскировку с сущности.

```python
entity.appearance.remove_disguise()
```

Другие формы записи: `entity.remove_disguise` (краткая) · `action("entity_remove_disguise", ...)`.

#### `entity.set_mob_aggressive`

**Установить агрессивность** - Устанавливает агрессивность сущности.

- Работает с: Утопленниками, Иллюзорами, Пандами, Пиглинами, Брутальными пиглинами, Разбойниками, Скелетами, Поборниками, Зомби, Зомби-жителями

```python
entity.appearance.set_mob_aggressive(enums.aggressive.TRUE)
```

Другие формы записи: `entity.set_mob_aggressive` (краткая) · `action("entity_set_mob_aggressive", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `aggressive` | [вариант](../enums.md#enumsaggressive) | Агрессивность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_fox_leaping`

**Установить анимацию прыжка лисе** - Устанавливает анимацию прыжка лисе.

- Работает с: Лисами

```python
entity.appearance.set_fox_leaping(enums.leaping.TRUE)
```

Другие формы записи: `entity.set_fox_leaping` (краткая) · `action("entity_set_fox_leaping", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `leaping` | [вариант](../enums.md#enumsleaping) | Анимация прыжка:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_villager_biome`

**Установить биом жителю** - Устанавливает жителю окрас в зависимости от выбранного биома.

- Работает с: Жителями

```python
entity.appearance.set_villager_biome(enums.biome.DESERT)
```

Другие формы записи: `entity.set_villager_biome` (краткая) · `action("entity_set_villager_biome", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `biome` | [вариант](../enums.md#enumsbiome) | Биом:<br>`DESERT` Пустынный<br>`JUNGLE` Джунгли<br>`PLAINS` Равнины<br>`SAVANNA` Саванна<br>`SNOW` Снежный<br>`SWAMP` Болото<br>`TAIGA` Тайга<br>по умолчанию `DESERT` |

#### `entity.set_minecart_block`

**Установить блок в вагонетку** - Устанавливает отображаемый блок в вагонетке.

- Работает с: Вагонетками

```python
entity.appearance.set_minecart_block(block("minecraft:stone"))
```

Другие формы записи: `entity.set_minecart_block` (краткая) · `action("entity_set_minecart_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для установки |
| `block_offset` | число | Смещение блока по высоте (в пикселях) |

#### `entity.set_enderman_block`

**Установить блок эндермену** - Устанавливает отображаемый блок Эндермену.

- Работает с: Эндерменами

```python
entity.appearance.set_enderman_block(block("minecraft:stone"))
```

Другие формы записи: `entity.set_enderman_block` (краткая) · `action("entity_set_enderman_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Отображаемый блок |

#### `entity.set_glow_squid_dark`

**Установить время затемнения спрута** - Устанавливает время тьмы в тиках светящемуся спруту.

- Работает с: Светящимися спрутами

```python
entity.appearance.set_glow_squid_dark(1)
```

Другие формы записи: `entity.set_glow_squid_dark` (краткая) · `action("entity_set_glow_squid_dark", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dark_ticks` | число | Время тьмы (в тиках) |

#### `entity.set_armor_stand_parts`

**Установить детали стойки для брони** - Установить детали стойки для брони.

- Работает с: Стойками для брони

```python
entity.appearance.set_armor_stand_parts(enums.arms.ENABLE)
```

Другие формы записи: `entity.set_armor_stand_parts` (краткая) · `action("entity_set_armor_stand_parts", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `arms` | [вариант](../enums.md#enumsarms) | Видимость рук:<br>`ENABLE` Включить<br>`DISABLE` Выключить<br>`DONT_CHANGE` Не изменять<br>по умолчанию `ENABLE` |
| `base_plate` | [вариант](../enums.md#enumsbase_plate) | Видимость плиты:<br>`ENABLE` Включить<br>`DISABLE` Выключить<br>`DONT_CHANGE` Не изменять<br>по умолчанию `ENABLE` |

#### `entity.set_mannequin_skin_model`

**Установить модель скина манекена** - Устанавливает тип модели скина манекена.

- Работает с: Манекенами

```python
entity.appearance.set_mannequin_skin_model(enums.model.CLASSIC)
```

Другие формы записи: `entity.set_mannequin_skin_model` (краткая) · `action("entity_set_mannequin_skin_model", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `model` | [вариант](../enums.md#enumsmodel) | Тип модели:<br>`CLASSIC` Классическая (Стив)<br>`SLIM` Тонкая (Алекс)<br>`UNSET` По умолчанию<br>по умолчанию `SLIM` |

#### `entity.set_mannequin_description`

**Установить описание манекена** - Устанавливает описание манекена.

- Работает с: Манекенами

```python
entity.appearance.set_mannequin_description("Привет")
```

Другие формы записи: `entity.set_mannequin_description` (краткая) · `action("entity_set_mannequin_description", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `description` | текст | Описание манекена |

#### `entity.set_mannequin_main_hand`

**Установить основную руку манекена** - Устанавливает основную руку манекена.

- Работает с: Манекенами

```python
entity.appearance.set_mannequin_main_hand(enums.hand.RIGHT)
```

Другие формы записи: `entity.set_mannequin_main_hand` (краткая) · `action("entity_set_mannequin_main_hand", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hand` | [вариант](../enums.md#enumshand) | Рука:<br>`RIGHT` Правая<br>`LEFT` Левая<br>по умолчанию `RIGHT` |

#### `entity.set_armor_stand_pose`

**Установить позу стойки для брони** - Устанавливает позу выбранной части стойки для брони.

- Работает с: Стойками для брони

```python
entity.appearance.set_armor_stand_pose(1)
```

Другие формы записи: `entity.set_armor_stand_pose` (краткая) · `action("entity_set_armor_stand_pose", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `x_rotation` | число | Поворот по оси X |
| `y_rotation` | число | Поворот по оси Y |
| `z_rotation` | число | Поворот по оси Z |
| `body_part` | [вариант](../enums.md#enumsbody_part) | Часть стойки для изменения:<br>`HEAD` Голова<br>`BODY` Тело<br>`LEFT_ARM` Левая рука<br>`RIGHT_ARM` Правая рука<br>`LEFT_LEG` Левая нога<br>`RIGHT_LEG` Правая нога<br>по умолчанию `HEAD` |

#### `entity.set_pose`

**Установить позу сущности** - Устанавливает определённую позу существу.

```python
entity.appearance.set_pose(enums.pose.STANDING)
```

Другие формы записи: `entity.set_pose` (краткая) · `action("entity_set_pose", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pose` | [вариант](../enums.md#enumspose) | Отображаемая поза:<br>`STANDING` Обычное состояние<br>`FALL_FLYING` Полёт на элитрах<br>`SLEEPING` Лежание<br>`SWIMMING` Плавание<br>`SPIN_ATTACK` Использование Тягуна<br>`CROUCHING` Приседание<br>`LONG_JUMPING` Длинный прыжок<br>`DYING` Смерть<br>`CROAKING` Кваканье (для Лягушек)<br>`USING_TONGUE` Использование языка (для лягушек)<br>`SITTING` Сидение<br>`ROARING` Рёв (для Хранителя)<br>`SNIFFING` Нюханье (для Хранителя)<br>`EMERGING` Появление из земли (для Хранителя)<br>`DIGGING` Зарывание в землю (для Хранителя)<br>`SLIDING` Скольжение (для вихря)<br>`SHOOTING` Выстрел (для вихря)<br>`INHALING` Вдыхание (для вихря)<br>по умолчанию `STANDING` |

#### `entity.set_item_in_frame`

**Установить предмет в рамку** - Устанавливает указанный предмет в рамку.

- Работает с: Рамками

```python
entity.appearance.set_item_in_frame(item("stone"))
```

Другие формы записи: `entity.set_item_in_frame` (краткая) · `action("entity_set_item_in_frame", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет |
| `play_sound` | [вариант](../enums.md#enumsplay_sound) | Проиграть звук:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `entity.set_projectile_display_item`

**Установить предмет снаряда** - Устанавливает видимый предмет снаряду.

- Работает с: Яйцами, Эндер-жемчугами, Пузырьками опыта, Очами Края, Огненными шарами гаста, Огненными шарами, Снежками, Брошенными зельями

```python
entity.appearance.set_projectile_display_item(item("stone"))
```

Другие формы записи: `entity.set_projectile_display_item` (краткая) · `action("entity_set_projectile_display_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для установки |

#### `entity.set_shulker_peek`

**Установить процент открытия шалкера** - Устанавливает шалкеру процент, на который он открыт.

- Работает с: Шалкерами

```python
entity.appearance.set_shulker_peek(1)
```

Другие формы записи: `entity.set_shulker_peek` (краткая) · `action("entity_set_shulker_peek", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rolling` | число | Процент открытия |
| `silent` | [вариант](../enums.md#enumssilent) | Звук от изменения открытости:<br>`TRUE` Нет<br>`FALSE` Да<br>по умолчанию `TRUE` |

#### `entity.set_bee_nectar`

**Установить пыльцу пчеле** - Устанавливает видимость пыльцы пчеле.

- Работает с: Пчёлами

```python
entity.appearance.set_bee_nectar(enums.nectar.TRUE)
```

Другие формы записи: `entity.set_bee_nectar` (краткая) · `action("entity_set_bee_nectar", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `nectar` | [вариант](../enums.md#enumsnectar) | Видимость пыльцы:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_cat_lying_down`

**Установить режим лежания кошке** - Устанавливает режим лежания кошке.

- Работает с: Кошками

```python
entity.appearance.set_cat_lying_down(enums.lying_down.TRUE)
```

Другие формы записи: `entity.set_cat_lying_down` (краткая) · `action("entity_set_cat_lying_down", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `lying_down` | [вариант](../enums.md#enumslying_down) | Режим лежания:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_glowing`

**Установить свечение сущности** - Устанавливает существу эффект свечения.

```python
entity.appearance.set_glowing(enums.glowing.TRUE)
```

Другие формы записи: `entity.set_glowing` (краткая) · `action("entity_set_glowing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `glowing` | [вариант](../enums.md#enumsglowing) | Свечение:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_mannequin_skin`

**Установить скин манекена** - Устанавливает скин манекена.

- Работает с: Манекенами

```python
entity.appearance.set_mannequin_skin("Привет")
```

Другие формы записи: `entity.set_mannequin_skin` (краткая) · `action("entity_set_mannequin_skin", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID скина |
| `server_type` | [вариант](../enums.md#enumsserver_type) | Тип сервера скинов:<br>`MOJANG` Скин Mojang<br>`SERVER` Скин JustMC<br>`SERVER_DEFAULT` Скин JustMC (по умолчанию)<br>по умолчанию `MOJANG` |

#### `entity.set_mannequin_skin_parts`

**Установить слои скина манекена** - Устанавливает отображение слоёв скина манекена.

- Работает с: Манекенами

```python
entity.appearance.set_mannequin_skin_parts(enums.hat.NOT_SET)
```

Другие формы записи: `entity.set_mannequin_skin_parts` (краткая) · `action("entity_set_mannequin_skin_parts", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hat` | [вариант](../enums.md#enumshat) | Голова:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `jacket` | [вариант](../enums.md#enumsjacket) | Туловище:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `left_sleeve` | [вариант](../enums.md#enumsleft_sleeve) | Левая рука:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `right_sleeve` | [вариант](../enums.md#enumsright_sleeve) | Правая рука:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `left_pants` | [вариант](../enums.md#enumsleft_pants) | Левая нога:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `right_pants` | [вариант](../enums.md#enumsright_pants) | Правая нога:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |
| `cape` | [вариант](../enums.md#enumscape) | Плащ:<br>`NOT_SET` По умолчанию<br>`FALSE` Не отображать<br>`TRUE` Отображать<br>по умолчанию `NOT_SET` |

#### `entity.set_mannequin_skin_patch`

**Установить текстуру части манекена** - Устанавливает текстуру для указанной части манекена.

- Если не указать аргумент "Ключ текстуры", будет применена текстура по умолчанию.
- Работает с: Манекенами

```python
entity.appearance.set_mannequin_skin_patch("Привет")
```

Другие формы записи: `entity.set_mannequin_skin_patch` (краткая) · `action("entity_set_mannequin_skin_patch", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `texture_key` | текст | Ключ текстуры |
| `patch_target` | [вариант](../enums.md#enumspatch_target) | Часть манекена:<br>`BODY` Тело<br>`CAPE` Плащ<br>`ELYTRA` Элитры<br>по умолчанию `BODY` |

#### `entity.set_axolotl_type`

**Установить тип аксолотля** - Устанавливает тип аксолотля.

- Работает с: Аксолотлями

```python
entity.appearance.set_axolotl_type(enums.axolotl_type.LUCY)
```

Другие формы записи: `entity.set_axolotl_type` (краткая) · `action("entity_set_axolotl_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `axolotl_type` | [вариант](../enums.md#enumsaxolotl_type) | Тип аксолотля:<br>`LUCY` Лейкист<br>`WILD` Коричневый<br>`GOLD` Золотой<br>`CYAN` Голубой<br>`BLUE` Синий<br>по умолчанию `LUCY` |

#### `entity.set_wolf_type`

**Установить тип волка** - Устанавливает тип окраски волка.

- Работает с: Волками

```python
entity.appearance.set_wolf_type(enums.wolf_type.ASHEN)
```

Другие формы записи: `entity.set_wolf_type` (краткая) · `action("entity_set_wolf_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `wolf_type` | [вариант](../enums.md#enumswolf_type) | Тип волка:<br>`ASHEN` Пепельный<br>`SNOWY` Снежный<br>`RUSTY` Рыжий<br>`BLACK` Чёрный<br>`CHESTNUT` Каштановый<br>`SPOTTED` Пятнистый<br>`STRIPED` Полосатый<br>`PALE` Обычный<br>`WOODS` Лесной<br>по умолчанию `ASHEN` |

#### `entity.set_mushroom_cow_type`

**Установить тип грибной коровы** - Устанавливает тип грибной коровы.

- Работает с: Грибными коровами

```python
entity.appearance.set_mushroom_cow_type(enums.cow_type.RED)
```

Другие формы записи: `entity.set_mushroom_cow_type` (краткая) · `action("entity_set_mushroom_cow_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cow_type` | [вариант](../enums.md#enumscow_type) | Тип грибной коровы:<br>`RED` Красная<br>`BROWN` Коричневая<br>по умолчанию `RED` |

#### `entity.set_frog_type`

**Установить тип жабы** - Устанавливает тип (окрас) жабы.

- Работает с: Лягушками

```python
entity.appearance.set_frog_type(enums.frog_variant.TEMPERATE)
```

Другие формы записи: `entity.set_frog_type` (краткая) · `action("entity_set_frog_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `frog_variant` | [вариант](../enums.md#enumsfrog_variant) | Тип жабы:<br>`TEMPERATE` Умеренный<br>`WARM` Тёплый<br>`COLD` Холодный<br>по умолчанию `TEMPERATE` |

#### `entity.set_zombie_nautilus_variant`

**Установить тип зомби-наутилуса** - Устанавливает тип зомби-наутилуса.

- Работает с: Зомби-наутилусами

```python
entity.appearance.set_zombie_nautilus_variant(enums.variant.TEMPERATE)
```

Другие формы записи: `entity.set_zombie_nautilus_variant` (краткая) · `action("entity_set_zombie_nautilus_variant", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variant` | [вариант](../enums.md#enumsvariant) | Тип зомби-наутилуса:<br>`TEMPERATE` Умеренный<br>`WARM` Тёплый<br>по умолчанию `TEMPERATE` |

#### `entity.set_cow_type`

**Установить тип коровы** - Устанавливает корове тип окраски.

- Работает с: Коровами

```python
entity.appearance.set_cow_type(enums.variant.COLD)
```

Другие формы записи: `entity.set_cow_type` (краткая) · `action("entity_set_cow_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variant` | [вариант](../enums.md#enumsvariant) | Тип окраски:<br>`COLD` Снежная<br>`WARM` Тропическая<br>`TEMPERATE` Обычная<br>по умолчанию `COLD` |

#### `entity.set_cat_type`

**Установить тип кошки** - Устанавливает тип (окрас) кошки.

- Работает с: Кошками

```python
entity.appearance.set_cat_type(enums.cat_type.TABBY)
```

Другие формы записи: `entity.set_cat_type` (краткая) · `action("entity_set_cat_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cat_type` | [вариант](../enums.md#enumscat_type) | Тип кошки:<br>`TABBY` Полосатая<br>`BLACK` Чёрно-белая<br>`RED` Рыжая<br>`SIAMESE` Сиамская<br>`BRITISH_SHORTHAIR` Британская короткошёрстная<br>`CALICO` Ситцевая<br>`PERSIAN` Персидская<br>`RAGDOLL` Тряпичная<br>`WHITE` Белая<br>`JELLIE` Бело-серая<br>`ALL_BLACK` Чёрная<br>по умолчанию `TABBY` |

#### `entity.set_rabbit_type`

**Установить тип кролика** - Устанавливает тип окраски кролика.

- Работает с: Кроликами

```python
entity.appearance.set_rabbit_type(enums.rabbit_type.BROWN)
```

Другие формы записи: `entity.set_rabbit_type` (краткая) · `action("entity_set_rabbit_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rabbit_type` | [вариант](../enums.md#enumsrabbit_type) | Тип кролика:<br>`BROWN` Коричневый<br>`WHITE` Белый<br>`BLACK` Чёрный<br>`BLACK_AND_WHITE` Чёрно-белый<br>`GOLD` Золотой<br>`SALT_AND_PEPPER` Бело-коричневый<br>`THE_KILLER_BUNNY` Кролик-убийца<br>по умолчанию `BROWN` |

#### `entity.set_chicken_type`

**Установить тип курицы** - Устанавливает курице тип окраски.

- Работает с: Курицами

```python
entity.appearance.set_chicken_type(enums.variant.COLD)
```

Другие формы записи: `entity.set_chicken_type` (краткая) · `action("entity_set_chicken_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variant` | [вариант](../enums.md#enumsvariant) | Тип окраски:<br>`COLD` Снежная<br>`WARM` Тропическая<br>`TEMPERATE` Обычная<br>по умолчанию `COLD` |

#### `entity.set_fox_type`

**Установить тип лисы** - Устанавливает тип лисы.

- Работает с: Лисами

```python
entity.appearance.set_fox_type(enums.fox_type.RED)
```

Другие формы записи: `entity.set_fox_type` (краткая) · `action("entity_set_fox_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `fox_type` | [вариант](../enums.md#enumsfox_type) | Тип лисы:<br>`RED` Стандартный<br>`SNOW` Зимний<br>по умолчанию `RED` |

#### `entity.set_parrot_type`

**Установить тип попугая** - Устанавливает тип попугая.

- Работает с: Попугаями

```python
entity.appearance.set_parrot_type(enums.parrot_type.RED)
```

Другие формы записи: `entity.set_parrot_type` (краткая) · `action("entity_set_parrot_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `parrot_type` | [вариант](../enums.md#enumsparrot_type) | Тип попугая:<br>`RED` Красный<br>`BLUE` Синий<br>`GREEN` Зелёный<br>`CYAN` Бирюзовый<br>`GRAY` Серый<br>по умолчанию `RED` |

#### `entity.set_pig_type`

**Установить тип свиньи** - Устанавливает свинье тип окраски.

- Работает с: Свиньями

```python
entity.appearance.set_pig_type(enums.variant.COLD)
```

Другие формы записи: `entity.set_pig_type` (краткая) · `action("entity_set_pig_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variant` | [вариант](../enums.md#enumsvariant) | Тип окраски:<br>`COLD` Снежная<br>`WARM` Тропическая<br>`TEMPERATE` Обычная<br>по умолчанию `COLD` |

#### `entity.set_snowman_pumpkin`

**Установить тыкву снеговику** - Устанавливает видимость тыквы снеговику.

- Работает с: Снежными големами

```python
entity.appearance.set_snowman_pumpkin(enums.pumpkin.TRUE)
```

Другие формы записи: `entity.set_snowman_pumpkin` (краткая) · `action("entity_set_snowman_pumpkin", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pumpkin` | [вариант](../enums.md#enumspumpkin) | Видимость тыквы:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_horse_pattern`

**Установить узор лошади** - Устанавливает окрас и узор лошади.

- Работает с: Лошадьми

```python
entity.appearance.set_horse_pattern(enums.horse_color.WHITE)
```

Другие формы записи: `entity.set_horse_pattern` (краткая) · `action("entity_set_horse_pattern", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `horse_color` | [вариант](../enums.md#enumshorse_color) | Цвет лошади:<br>`WHITE` Белый<br>`CREAMY` Бежевый<br>`CHESTNUT` Рыжий<br>`BROWN` Коричневый<br>`DARK_BROWN` Тёмно-коричневый<br>`GRAY` Серый<br>`BLACK` Чёрный<br>`DO_NOT_CHANGE` Не изменять<br>по умолчанию `WHITE` |
| `horse_style` | [вариант](../enums.md#enumshorse_style) | Узор лошади:<br>`NONE` Без узора<br>`WHITE` Белые полосы на ногах и голове<br>`WHITEFIELD` Крупные белые пятна<br>`WHITE_DOTS` Мелкие белые пятна<br>`BLACK_DOTS` Тёмные пятна на спине<br>`DO_NOT_CHANGE` Не изменять<br>по умолчанию `NONE` |

#### `entity.set_tropical_fish_pattern`

**Установить узор рыбы** - Устанавливает окрас и узор тропической рыбе.

- Работает с: Тропическими рыбами

```python
entity.appearance.set_tropical_fish_pattern(enums.pattern_color.WHITE)
```

Другие формы записи: `entity.set_tropical_fish_pattern` (краткая) · `action("entity_set_tropical_fish_pattern", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pattern_color` | [вариант](../enums.md#enumspattern_color) | Цвет узора:<br>`WHITE` Белый<br>`ORANGE` Оранжевый<br>`MAGENTA` Пурпурный<br>`LIGHT_BLUE` Голубой<br>`YELLOW` Жёлтый<br>`LIME` Лаймовый<br>`PINK` Розовый<br>`GRAY` Серый<br>`LIGHT_GRAY` Светло-серый<br>`CYAN` Бирюзовый<br>`PURPLE` Фиолетовый<br>`BLUE` Синий<br>`BROWN` Коричневый<br>`GREEN` Зелёный<br>`RED` Красный<br>`BLACK` Чёрный<br>`DO_NOT_CHANGE` Не изменять<br>по умолчанию `WHITE` |
| `body_color` | [вариант](../enums.md#enumsbody_color) | Цвет тела:<br>`WHITE` Белый<br>`ORANGE` Оранжевый<br>`MAGENTA` Пурпурный<br>`LIGHT_BLUE` Голубой<br>`YELLOW` Жёлтый<br>`LIME` Лаймовый<br>`PINK` Розовый<br>`GRAY` Серый<br>`LIGHT_GRAY` Светло-серый<br>`CYAN` Бирюзовый<br>`PURPLE` Фиолетовый<br>`BLUE` Синий<br>`BROWN` Коричневый<br>`GREEN` Зелёный<br>`RED` Красный<br>`BLACK` Чёрный<br>`DO_NOT_CHANGE` Не изменять<br>по умолчанию `WHITE` |
| `pattern` | [вариант](../enums.md#enumspattern) | Узор:<br>`KOB` Kob<br>`SUNSTREAK` Sunstreak<br>`SNOOPER` Snooper<br>`DASHER` Dasher<br>`BRINELY` Brinely<br>`SPOTTY` Spotty<br>`FLOPPER` Flopper<br>`STRIPEY` Stripey<br>`GLITTER` Glitter<br>`BLOCKFISH` Blockfish<br>`BETTY` Betty<br>`CLAYFISH` Clayfish<br>`DO_NOT_CHANGE` Не изменять<br>по умолчанию `KOB` |

#### `entity.set_llama_type`

**Установить цвет ламы** - Устанавливает цвет ламы.

- Работает с: Ламами

```python
entity.appearance.set_llama_type(enums.type.CREAMY)
```

Другие формы записи: `entity.set_llama_type` (краткая) · `action("entity_set_llama_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `type` | [вариант](../enums.md#enumstype) | Цвет для установки:<br>`CREAMY` Бежевый<br>`WHITE` Белый<br>`BROWN` Коричневый<br>`GRAY` Серый<br>по умолчанию `CREAMY` |

#### `entity.set_dye_color`

**Установить цвет сущности** - Устанавливает определённый цвет существу.

- Работает с: Ошейниками кошек, Ошейниками собак, Овцами, Шалкерами

```python
entity.appearance.set_dye_color(enums.color.WHITE)
```

Другие формы записи: `entity.set_dye_color` (краткая) · `action("entity_set_dye_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `color` | [вариант](../enums.md#enumscolor) | Цвет сущности:<br>`WHITE` Белый<br>`ORANGE` Оранжевый<br>`MAGENTA` Пурпурный<br>`LIGHT_BLUE` Голубой<br>`YELLOW` Жёлтый<br>`LIME` Лаймовый<br>`PINK` Розовый<br>`GRAY` Серый<br>`LIGHT_GRAY` Светло-серый<br>`CYAN` Бирюзовый<br>`PURPLE` Фиолетовый<br>`BLUE` Синий<br>`BROWN` Коричневый<br>`GREEN` Зелёный<br>`RED` Красный<br>`BLACK` Чёрный<br>по умолчанию `WHITE` |

### Настройки

Базовые настройки сущности, такие как имя, неуязвимость и другое.

#### `entity.set_silenced`

**Заглушить сущность** - Убирает звуки сущности.

```python
entity.settings.set_silenced(enums.silenced.TRUE)
```

Другие формы записи: `entity.set_silenced` (краткая) · `action("entity_set_silenced", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `silenced` | [вариант](../enums.md#enumssilenced) | Заглушение:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.modify_piglin_interested_materials`

**Изменить интересующие пиглина предметы** - Изменяет предметы, которые интересуют пиглина.

- Нельзя изменить предметы, которые интересуют пиглина по умолчанию.
- Работает с: Пиглинами

```python
entity.settings.modify_piglin_interested_materials(item("stone"), item("stone"))
```

Другие формы записи: `entity.modify_piglin_interested_materials` (краткая) · `action("entity_modify_piglin_interested_materials", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `materials` | предмет, до 18 | Предметы для изменения |
| `modification_mode` | [вариант](../enums.md#enumsmodification_mode) | Режим изменения:<br>`ADD` Добавление<br>`REMOVE` Удаление<br>по умолчанию `ADD` |

#### `entity.modify_piglin_barter_materials`

**Изменить торги пиглина** - Изменяет предметы, которые пиглин может принять при обмене.

- Нельзя удалить предметы, которые пиглин принимает для обмена по умолчанию.
- Работает с: Пиглинами

```python
entity.settings.modify_piglin_barter_materials(item("stone"), item("stone"))
```

Другие формы записи: `entity.modify_piglin_barter_materials` (краткая) · `action("entity_modify_piglin_barter_materials", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `materials` | предмет, до 18 | Предметы для изменения |
| `modification_mode` | [вариант](../enums.md#enumsmodification_mode) | Режим изменения:<br>`ADD` Добавление<br>`REMOVE` Удаление<br>по умолчанию `ADD` |

#### `entity.clear_merchant_recipes`

**Очистить торги Жителю** - Очищает все торги Жителю.

- Работает с: Жителями, Странствующими торговцами

```python
entity.settings.clear_merchant_recipes()
```

Другие формы записи: `entity.clear_merchant_recipes` (краткая) · `action("entity_clear_merchant_recipes", ...)`.

#### `entity.set_panda_on_back`

**Положить панду на спину** - Устанавливает, лежит ли панда на спине.

- Работает с: Пандами

```python
entity.settings.set_panda_on_back(enums.on_back.TRUE)
```

Другие формы записи: `entity.set_panda_on_back` (краткая) · `action("entity_set_panda_on_back", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `on_back` | [вариант](../enums.md#enumson_back) | Лежит на спине:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_tame`

**Приручить сущность** - Устанавливает привязанность существа к указанному хозяину.

- Работает с: Кошками, Лошадьми, Ламами, Мулами, Попугаями, Волками

```python
entity.settings.set_tame("Привет")
```

Другие формы записи: `entity.set_tame` (краткая) · `action("entity_set_tame", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID хозяина |

#### `entity.reset_waypoint_color`

**Сбросить цвет значка на локаторе** - Устанавливает сущности цвет значка, отображаемого на локаторе, по умолчанию.

- Для работы действия игровое правило "Видимость локатора" должно быть включено.
- Работает с: Мобами

```python
entity.settings.reset_waypoint_color()
```

Другие формы записи: `entity.reset_waypoint_color` (краткая) · `action("entity_reset_waypoint_color", ...)`.

#### `entity.remove_merchant_recipe`

**Удалить товар у Жителя** - Удаляет товар у Жителя по указанному индексу.

- Работает с: Жителями, Странствующими торговцами

```python
entity.settings.remove_merchant_recipe(1)
```

Другие формы записи: `entity.remove_merchant_recipe` (краткая) · `action("entity_remove_merchant_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `recipe_index` | число | Индекс торга |

#### `entity.set_bee_has_stinger`

**Установить Пчеле жало** - Устанавливает состояние жала пчеле.

- Работает с: Пчёлами

```python
entity.settings.set_bee_has_stinger(enums.stinger.TRUE)
```

Другие формы записи: `entity.set_bee_has_stinger` (краткая) · `action("entity_set_bee_has_stinger", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `stinger` | [вариант](../enums.md#enumsstinger) | Состояние жала:<br>`TRUE` Есть<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_riptiding`

**Установить анимацию "Тягун"** - Устанавливает сущности анимацию зачарования трезубца "Тягун".

```python
entity.settings.set_riptiding(enums.riptiding.TRUE)
```

Другие формы записи: `entity.set_riptiding` (краткая) · `action("entity_set_riptiding", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `riptiding` | [вариант](../enums.md#enumsriptiding) | Анимация "Тягун":<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_camel_dashing`

**Установить анимацию рывка верблюду** - Устанавливает анимацию рывка верблюду.

- Работает с: Верблюдами

```python
entity.settings.set_camel_dashing(enums.dashing.TRUE)
```

Другие формы записи: `entity.set_camel_dashing` (краткая) · `action("entity_set_camel_dashing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dashing` | [вариант](../enums.md#enumsdashing) | Анимация рывка:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_age_lock`

**Установить блокировку роста** - Устанавливает блокировку роста существу.

- Работает с: Стареющими

```python
entity.settings.set_age_lock(enums.age_lock.TRUE)
```

Другие формы записи: `entity.set_age_lock` (краткая) · `action("entity_set_age_lock", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `age_lock` | [вариант](../enums.md#enumsage_lock) | Блокировка роста:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_default_visible`

**Установить видимость** - Устанавливает сущности видимость.

- Видимость сущности для отдельных игроков может быть изменена действием "Скрыть сущность от игрока".

```python
entity.settings.set_default_visible(enums.default_visible.TRUE)
```

Другие формы записи: `entity.set_default_visible` (краткая) · `action("entity_set_default_visible", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `default_visible` | [вариант](../enums.md#enumsdefault_visible) | Видимость:<br>`TRUE` Видимый<br>`FALSE` Невидимый<br>по умолчанию `FALSE` |

#### `entity.set_custom_name_visibility`

**Установить видимость имени** - Устанавливает видимость имени существа.

```python
entity.settings.set_custom_name_visibility(enums.visibility.TRUE)
```

Другие формы записи: `entity.set_custom_name_visibility` (краткая) · `action("entity_set_custom_name_visibility", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `visibility` | [вариант](../enums.md#enumsvisibility) | Видимость имени:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_wearing_saddle`

**Установить видимость седла** - Устанавливает существу седло.

- Работает с: Лошадьми, Свиньями, Лавомерками

```python
entity.settings.set_wearing_saddle(enums.wearing.TRUE)
```

Другие формы записи: `entity.set_wearing_saddle` (краткая) · `action("entity_set_wearing_saddle", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `wearing` | [вариант](../enums.md#enumswearing) | Наличие седла:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_carrying_chest`

**Установить видимость сундука** - Устанавливает видимость сундука на сущности.

- Работает с: Ослами, Ламами, Мулами

```python
entity.settings.set_carrying_chest(enums.carrying.TRUE)
```

Другие формы записи: `entity.set_carrying_chest` (краткая) · `action("entity_set_carrying_chest", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `carrying` | [вариант](../enums.md#enumscarrying) | Наличие сундука:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_item_owner`

**Установить владельца предмета** - Устанавливает сущности предмета владельца.

- Работает с: Предметами

```python
entity.settings.set_item_owner("Привет")
```

Другие формы записи: `entity.set_item_owner` (краткая) · `action("entity_set_item_owner", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID владельца |

#### `entity.set_pickup`

**Установить возможность подбора** - Устанавливает сущности возможность подбора.

- Работает с: Сущностями предметов

```python
entity.settings.set_pickup(enums.can_mob_pickup.TRUE)
```

Другие формы записи: `entity.set_pickup` (краткая) · `action("entity_set_pickup", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `can_mob_pickup` | [вариант](../enums.md#enumscan_mob_pickup) | Подбор мобами:<br>`TRUE` Включён<br>`FALSE` Отключен<br>по умолчанию `TRUE` |
| `can_player_pickup` | [вариант](../enums.md#enumscan_player_pickup) | Подбор игроками:<br>`TRUE` Включён<br>`FALSE` Отключен<br>по умолчанию `TRUE` |

#### `entity.set_copper_golem_oxidizing`

**Установить вощённость медного голема** - Устанавливает вощённость медного голема.

- Работает с: Медными големами

```python
entity.settings.set_copper_golem_oxidizing(enums.oxidizing_state.WAXED)
```

Другие формы записи: `entity.set_copper_golem_oxidizing` (краткая) · `action("entity_set_copper_golem_oxidizing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `oxidizing_state` | [вариант](../enums.md#enumsoxidizing_state) | Вощённость:<br>`WAXED` Да<br>`UNSET` Нет<br>по умолчанию `WAXED` |

#### `entity.set_copper_golem_oxidizing_at_time`

**Установить время окисления медного голема** - Устанавливает игровое время мира в тиках, когда медный голем в следующий раз повысит уровень окисления.

- Работает с: Медными големами

```python
entity.settings.set_copper_golem_oxidizing_at_time(1)
```

Другие формы записи: `entity.set_copper_golem_oxidizing_at_time` (краткая) · `action("entity_set_copper_golem_oxidizing_at_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `time` | число | Количество тиков |

#### `entity.set_death_drops`

**Установить выпадение предметов** - Устанавливает, будут ли выпадать предметы из сущности.

```python
entity.settings.set_death_drops(enums.drops.TRUE)
```

Другие формы записи: `entity.set_death_drops` (краткая) · `action("entity_set_death_drops", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `drops` | [вариант](../enums.md#enumsdrops) | Выпадение предметов:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_panda_gene`

**Установить ген панды** - Устанавливает ген панды, который влияет на её поведение и внешний вид.

- Работает с: Пандами

```python
entity.settings.set_panda_gene(enums.gene.MAIN)
```

Другие формы записи: `entity.set_panda_gene` (краткая) · `action("entity_set_panda_gene", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gene` | [вариант](../enums.md#enumsgene) | Ген:<br>`MAIN` Главный ген<br>`HIDDEN` Скрытый ген<br>`BOTH` Оба гена<br>по умолчанию `MAIN` |
| `gene_type` | [вариант](../enums.md#enumsgene_type) | Тип гена:<br>`NORMAL` Нормальный<br>`LAZY` Ленивый<br>`WORRIED` Тревожный<br>`PLAYFUL` Игривый<br>`BROWN` Коричневый<br>`WEAK` Слабый<br>`AGGRESSIVE` Агрессивный<br>по умолчанию `NORMAL` |

#### `entity.set_should_burn_in_day`

**Установить горение сущности днём** - Устанавливает сущности возможность гореть днём.

```python
entity.settings.set_should_burn_in_day(enums.should_burn.TRUE)
```

Другие формы записи: `entity.set_should_burn_in_day` (краткая) · `action("entity_set_should_burn_in_day", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `should_burn` | [вариант](../enums.md#enumsshould_burn) | Горение днём:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `entity.set_creeper_charge`

**Установить заряженность криперу** - Устанавливает, будет ли крипер заряженным.

- Работает с: Криперами

```python
entity.settings.set_creeper_charge(enums.charged.TRUE)
```

Другие формы записи: `entity.set_creeper_charge` (краткая) · `action("entity_set_creeper_charge", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `charged` | [вариант](../enums.md#enumscharged) | Заряженность крипера:<br>`TRUE` Заряжен<br>`FALSE` Не заряжен<br>по умолчанию `TRUE` |

#### `entity.set_wolf_sound_variant`

**Установить звуки волка** - Устанавливает тип издаваемых звуков волку.

- Работает с: Волками

```python
entity.settings.set_wolf_sound_variant(enums.sound_variant.ANGRY)
```

Другие формы записи: `entity.set_wolf_sound_variant` (краткая) · `action("entity_set_wolf_sound_variant", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sound_variant` | [вариант](../enums.md#enumssound_variant) | Тип издаваемых звуков:<br>`ANGRY` Злой<br>`BIG` Большой<br>`CLASSIC` Обычный<br>`CUTE` Добрый<br>`GRUMPY` Сварливый<br>`PUGLIN` Мопс<br>`SAD` Грустный<br>по умолчанию `ANGRY` |

#### `entity.set_immune_to_zombification`

**Установить иммунитет к зомбификации** - Устанавливает сущности иммунитет к зомбификации.

- Работает с: Хоглинами, Пиглинами, Брутальными пиглинами

```python
entity.settings.set_immune_to_zombification(enums.is_immune.TRUE)
```

Другие формы записи: `entity.set_immune_to_zombification` (краткая) · `action("entity_set_immune_to_zombification", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `is_immune` | [вариант](../enums.md#enumsis_immune) | Иммунитет к зомбификации:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_custom_name`

**Установить имя** - Устанавливает имя сущности.

```python
entity.settings.set_custom_name("Привет")
```

Другие формы записи: `entity.set_custom_name` (краткая) · `action("entity_set_custom_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `custom_name` | текст | Имя существа |

#### `entity.set_persistence`

**Установить исчезновение существа** - Устанавливает, будет ли предмет или падающий блок исчезать со временем.

- Работает с: Падающими блоками, Предметами

```python
entity.settings.set_persistence(enums.persistence.TRUE)
```

Другие формы записи: `entity.set_persistence` (краткая) · `action("entity_set_persistence", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `persistence` | [вариант](../enums.md#enumspersistence) | Исчезновение существа:<br>`TRUE` Не будет исчезать<br>`FALSE` Будет исчезать<br>по умолчанию `TRUE` |

#### `entity.set_goat_screaming`

**Установить козла кричащим** - Устанавливает тег "кричащий" козлу.

- Работает с: Козами

```python
entity.settings.set_goat_screaming(enums.screams.TRUE)
```

Другие формы записи: `entity.set_goat_screaming` (краткая) · `action("entity_set_goat_screaming", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `screams` | [вариант](../enums.md#enumsscreams) | Тег "Кричащий":<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_end_crystal_beam`

**Установить луч кристалла Энда** - Указывает луч кристалла Энда на определённое местоположение.

- Работает с: Кристаллами Энда

```python
entity.settings.set_end_crystal_beam(location(0, 64, 0))
```

Другие формы записи: `entity.set_end_crystal_beam` (краткая) · `action("entity_set_end_crystal_beam", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `beam` | местоположение | Местоположение для указания |

#### `entity.set_mannequin_immovable`

**Установить неподвижность манекена** - Устанавливает возможность передвижения для манекена.

- Работает с: Манекенами

```python
entity.settings.set_mannequin_immovable(enums.immovable.TRUE)
```

Другие формы записи: `entity.set_mannequin_immovable` (краткая) · `action("entity_set_mannequin_immovable", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `immovable` | [вариант](../enums.md#enumsimmovable) | Неподвижность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_invulnerable`

**Установить неуязвимость сущности** - Устанавливает неуязвимость сущности, но в режиме креатива можно нанести урон.

```python
entity.settings.set_invulnerable(enums.invulnerable.TRUE)
```

Другие формы записи: `entity.set_invulnerable` (краткая) · `action("entity_set_invulnerable", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `invulnerable` | [вариант](../enums.md#enumsinvulnerable) | Неуязвимость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_copper_golem_weathering`

**Установить окисление медного голема** - Устанавливает степень окисления медного голема.

- Работает с: Медными големами

```python
entity.settings.set_copper_golem_weathering(enums.weathering_state.UNAFFECTED)
```

Другие формы записи: `entity.set_copper_golem_weathering` (краткая) · `action("entity_set_copper_golem_weathering", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `weathering_state` | [вариант](../enums.md#enumsweathering_state) | Степень окисления:<br>`UNAFFECTED` Нет (unaffected)<br>`EXPOSED` Небольшое окисление (exposed)<br>`WEATHERED` Сильное окисление (weathered)<br>`OXIDIZED` Окисленный (oxidized)<br>по умолчанию `UNAFFECTED` |

#### `entity.set_interaction_responsive`

**Установить отзывчивость сущности взаимодействия** - Устанавливает, будет ли сущность взаимодействия отзываться на взаимодействия.

- Работает с: Сущностями взаимодействия

```python
entity.settings.set_interaction_responsive(enums.responsive.TRUE)
```

Другие формы записи: `entity.set_interaction_responsive` (краткая) · `action("entity_set_interaction_responsive", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `responsive` | [вариант](../enums.md#enumsresponsive) | Отзывчивость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_rearing`

**Установить позу лошади** - Устанавливает, будет ли лошадь стоять на задних ногах.

- Работает с: Лошадьми

```python
entity.settings.set_rearing(enums.rearing.TRUE)
```

Другие формы записи: `entity.set_rearing` (краткая) · `action("entity_set_rearing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rearing` | [вариант](../enums.md#enumsrearing) | Поза лошади:<br>`TRUE` Стоит на задних ногах<br>`FALSE` Обычное состояние<br>по умолчанию `TRUE` |

#### `entity.set_despawning`

**Установить пропадание существа** - Устанавливает, будет ли пропадать существо.

```python
entity.settings.set_despawning(enums.despawning.TRUE)
```

Другие формы записи: `entity.set_despawning` (краткая) · `action("entity_set_despawning", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `despawning` | [вариант](../enums.md#enumsdespawning) | Пропадание существа:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_villager_profession`

**Установить профессию жителю** - Устанавливает жителю определённую профессию.

- Работает с: Жителями, Зомби-жителями

```python
entity.settings.set_villager_profession(enums.profession.NONE)
```

Другие формы записи: `entity.set_villager_profession` (краткая) · `action("entity_set_villager_profession", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `profession` | [вариант](../enums.md#enumsprofession) | Профессия жителя:<br>`NONE` Без профессии<br>`ARMORER` Бронник<br>`BUTCHER` Мясник<br>`CARTOGRAPHER` Картограф<br>`CLERIC` Священник<br>`FARMER` Фермер<br>`FISHERMAN` Рыбак<br>`FLETCHER` Лучник<br>`LEATHERWORKER` Кожевник<br>`LIBRARIAN` Библиотекарь<br>`MASON` Каменщик<br>`NITWIT` Нищий<br>`SHEPHERD` Пастух<br>`TOOLSMITH` Инструментальщик<br>`WEAPONSMITH` Оружейник<br>по умолчанию `NONE` |

#### `entity.set_size`

**Установить размер сущности** - Устанавливает размер существу.

- Работает с: Фантомами, Слизнями

```python
entity.settings.set_size(1)
```

Другие формы записи: `entity.set_size` (краткая) · `action("entity_set_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `size` | число | Размер |

#### `entity.set_interaction_size`

**Установить размер сущности взаимодействия** - Устанавливает горизонтальный и вертикальный размеры сущности взаимодействия в блоках.

- Работает с: Сущностями взаимодействия

```python
entity.settings.set_interaction_size(1)
```

Другие формы записи: `entity.set_interaction_size` (краткая) · `action("entity_set_interaction_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `width` | число | Горизонтальный размер |
| `height` | число | Вертикальный размер |

#### `entity.set_angry`

**Установить режим гнева** - Устанавливает существу режим гнева на определённую цель.

- Для корректной работы сущности необходима цель.
- Работает с: Пчёлами, Эндерменами, Мобами, Волками, Зомбифицированными пиглинами

```python
entity.settings.set_angry(enums.angry.TRUE)
```

Другие формы записи: `entity.set_angry` (краткая) · `action("entity_set_angry", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `angry` | [вариант](../enums.md#enumsangry) | Режим гнева:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |
| `target` | текст | Имя цели |

#### `entity.set_baby`

**Установить режим детёныша** - Устанавливает существу режим ребёнка.

```python
entity.settings.set_baby(enums.baby.TRUE)
```

Другие формы записи: `entity.set_baby` (краткая) · `action("entity_set_baby", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `baby` | [вариант](../enums.md#enumsbaby) | Режим ребёнка:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_marker`

**Установить режим маркера** - Устанавливает режим маркера стойке для брони.

- Работает с: Стойками для брони

```python
entity.settings.set_marker(enums.marker.TRUE)
```

Другие формы записи: `entity.set_marker` (краткая) · `action("entity_set_marker", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `marker` | [вариант](../enums.md#enumsmarker) | Режим маркера:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_invisible`

**Установить режим невидимости** - Устанавливает сущности режим невидимости.

```python
entity.settings.set_invisible(enums.invisible.TRUE)
```

Другие формы записи: `entity.set_invisible` (краткая) · `action("entity_set_invisible", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `invisible` | [вариант](../enums.md#enumsinvisible) | Режим невидимости:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_sitting`

**Установить режим сидения** - Устанавливает сущности режим сидения.

- Работает с: Кошками, Лисами, Пандами, Попугаями, Волками

```python
entity.settings.set_sitting(enums.sitting.TRUE)
```

Другие формы записи: `entity.set_sitting` (краткая) · `action("entity_set_sitting", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sitting` | [вариант](../enums.md#enumssitting) | Режим сидения:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_collidable`

**Установить режим столкновения** - Устанавливает существу режим столкновения с другими существами.

```python
entity.settings.set_collidable(enums.collidable.TRUE)
```

Другие формы записи: `entity.set_collidable` (краткая) · `action("entity_set_collidable", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `collidable` | [вариант](../enums.md#enumscollidable) | Режим столкновения:<br>`TRUE` Сталкивается с другими сущностями<br>`FALSE` Не сталкивается с другими сущностями<br>по умолчанию `TRUE` |

#### `entity.set_sniffer_state`

**Установить состояние нюхача** - Устанавливает нюхачу определённое состояние.

- Работает с: Нюхачами

```python
entity.settings.set_sniffer_state(enums.state.IDLING)
```

Другие формы записи: `entity.set_sniffer_state` (краткая) · `action("entity_set_sniffer_state", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `state` | [вариант](../enums.md#enumsstate) | Состояние нюхача:<br>`IDLING` Обычное состояние<br>`FEELING_HAPPY` Чувствует себя счастливым<br>`SCENTING` Идёт по следу<br>`SNIFFING` Нюхает<br>`SEARCHING` Ищет<br>`DIGGING` Копает<br>`RISING` Поднимается<br>по умолчанию `IDLING` |

#### `entity.set_waypoint_style`

**Установить стиль значка на локаторе** - Устанавливает сущности стиль значка, отображаемого на локаторе.

- Оставьте аргумент "Ключ стиля" пустым, чтобы вернуть стиль по умолчанию.
- По умолчанию в игре есть два стиля значка: "minecraft:default" и "minecraft:bowtie".
- Для работы действия игровое правило "Видимость локатора" должно быть включено.
- Работает с: Мобами

```python
entity.settings.set_waypoint_style("Привет")
```

Другие формы записи: `entity.set_waypoint_style` (краткая) · `action("entity_set_waypoint_style", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `style` | текст | Ключ стиля |

#### `entity.set_hanging_facing_location`

**Установить сторону блока для висящей сущности** - Устанавливает висящей сущности сторону блока, на которой она размещена.

- Картины не могут быть размещены сверху или снизу блока.
- Работает с: Светящимися рамками, Рамками, Картинами

```python
entity.settings.set_hanging_facing_location(enums.facing.NORTH)
```

Другие формы записи: `entity.set_hanging_facing_location` (краткая) · `action("entity_set_hanging_facing_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `facing` | [вариант](../enums.md#enumsfacing) | Сторона блока:<br>`NORTH` Север<br>`EAST` Восток<br>`SOUTH` Юг<br>`WEST` Запад<br>`UP` Верх<br>`DOWN` Низ<br>по умолчанию `NORTH` |
| `force` | [вариант](../enums.md#enumsforce) | Игнорировать доступность размещения:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_projectile_shooter`

**Установить стрелка снаряду** - Устанавливает указанное существо как стрелка для снаряда.

```python
entity.settings.set_projectile_shooter("Привет")
```

Другие формы записи: `entity.set_projectile_shooter` (краткая) · `action("entity_set_projectile_shooter", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `uuid` | текст | UUID стрелка |

#### `entity.set_persistent`

**Установить сущности сохранение** - Устанавливает сущности состояние, будет ли она сохранена после выгрузки мира.

```python
entity.settings.set_persistent(enums.persistent.TRUE)
```

Другие формы записи: `entity.set_persistent` (краткая) · `action("entity_set_persistent", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `persistent` | [вариант](../enums.md#enumspersistent) | Сохранение сущности:<br>`TRUE` Сохранять<br>`FALSE` Удалять<br>по умолчанию `FALSE` |

#### `entity.set_merchant_recipe`

**Установить товар Жителю** - Устанавливает товар Жителю за определённые предметы по указанному индексу.

- Работает с: Жителями, Странствующими торговцами

```python
entity.settings.set_merchant_recipe(item("stone"))
```

Другие формы записи: `entity.set_merchant_recipe` (краткая) · `action("entity_set_merchant_recipe", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `result` | предмет | Покупаемый товар |
| `ingredient_one` | предмет | Первый предмет |
| `ingredient_two` | предмет | Второй предмет |
| `index` | число | Индекс торга |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`MERGE` Замена<br>`APPEND` Добавление<br>по умолчанию `APPEND` |
| `uses` | число | Количество использований |
| `max_uses` | число | Максимальное количество использований |
| `villager_experience` | число | Опыт для жителя |
| `price_multiplifier` | число | Множитель цены |
| `demand` | число | Спрос на товар |
| `special_price` | число | Особая цена |
| `ignore_discounts` | [вариант](../enums.md#enumsignore_discounts) | Игнорирование скидок:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |
| `experience_reward` | [вариант](../enums.md#enumsexperience_reward) | Награда опытом:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_no_physics`

**Установить физику для сущности** - Устанавливает существу физику.

```python
entity.settings.set_no_physics(enums.no_physics.TRUE)
```

Другие формы записи: `entity.set_no_physics` (краткая) · `action("entity_set_no_physics", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `no_physics` | [вариант](../enums.md#enumsno_physics) | Физика:<br>`TRUE` Нет<br>`FALSE` Да<br>по умолчанию `TRUE` |

#### `entity.set_waypoint_color`

**Установить цвет значка на локаторе** - Устанавливает сущности цвет значка, отображаемого на локаторе.

- Для работы действия игровое правило "Видимость локатора" должно быть включено.
- Работает с: Мобами

```python
entity.settings.set_waypoint_color(1)
```

Другие формы записи: `entity.set_waypoint_color` (краткая) · `action("entity_set_waypoint_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `red` | число | Красный (0-100) |
| `green` | число | Зелёный (0-100) |
| `blue` | число | Синий (0-100) |

### Параметры

Изменение параметров сущности, таких как здоровье, эффекты, горение и другое.

#### `entity.give_potion_effects`

**Выдать эффекты** - Выдаёт выбранные эффекты существу.

```python
entity.parameters.give_potion_effects(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100))
```

Другие формы записи: `entity.give_potion_effects` (краткая) · `action("entity_give_potion_effects", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `potions` | зелье, до 14 | Эффекты для выдачи |
| `overwrite` | [вариант](../enums.md#enumsoverwrite) | Перезаписывать существующие эффекты:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `show_icon` | [вариант](../enums.md#enumsshow_icon) | Показывать иконку эффекта:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `particle_mode` | [вариант](../enums.md#enumsparticle_mode) | Показывать частицы:<br>`REGULAR` Да<br>`AMBIENT` Прозрачными<br>`NONE` Нет<br>по умолчанию `REGULAR` |

#### `entity.heal`

**Исцелить сущность** - Исцеляет существо.

```python
entity.parameters.heal(1)
```

Другие формы записи: `entity.heal` (краткая) · `action("entity_heal", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `heal` | число | Количество половинок сердец для исцеления |

#### `entity.damage`

**Нанести урон** - Наносит урон существу.

```python
entity.parameters.damage(1)
```

Другие формы записи: `entity.damage` (краткая) · `action("entity_damage", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage` | число | Количество урона |
| `source` | текст | Источник урона (имя или UUID сущности) |

#### `entity.celar_potion_effects`

**Очистить эффекты** - Очищает все эффекты у существа.

```python
entity.parameters.celar_potion_effects()
```

Другие формы записи: `entity.celar_potion_effects` (краткая) · `action("entity_celar_potion_effects", ...)`.

#### `entity.set_fire_ticks`

**Поджечь сущность** - Поджигает существо на выбранное время.

```python
entity.parameters.set_fire_ticks(1)
```

Другие формы записи: `entity.set_fire_ticks` (краткая) · `action("entity_set_fire_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность в тиках |

#### `entity.get_attribute`

**Получить значение атрибута сущности** - Получает значение указанного атрибута сущности и присваивает результат к переменной.

```python
x = entity.parameters.get_attribute(enums.attribute_type.GENERIC_MAX_HEALTH)
```

Другие формы записи: `entity.get_attribute` (краткая) · `action("entity_get_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `attribute_type` | [вариант](../enums.md#enumsattribute_type) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби (zombie.spawn_reinforcements)<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние передачи локатором (waypoint_transmit_range)<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора (waypoint_receive_range)<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |
| `return_value` | [вариант](../enums.md#enumsreturn_value) | Тип значения:<br>`VALUE` Текущее значение<br>`BASE_VALUE` Базовое значение<br>`DEFAULT_VALUE` Значение по умолчанию<br>по умолчанию `VALUE` |

#### `entity.remove_potion_effect`

**Удалить эффекты** - Удаляет выбранные эффекты у существа.

```python
entity.parameters.remove_potion_effect(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100))
```

Другие формы записи: `entity.remove_potion_effect` (краткая) · `action("entity_remove_potion_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `effects` | зелье, до 18 | Эффекты для удаления |

#### `entity.set_attribute`

**Установить атрибут** - Устанавливает указанный атрибут на указанное значение существу.

```python
entity.parameters.set_attribute(1)
```

Другие формы записи: `entity.set_attribute` (краткая) · `action("entity_set_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Значение атрибута |
| `attribute_type` | [вариант](../enums.md#enumsattribute_type) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние передачи локатором (waypoint_transmit_range)<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора (waypoint_receive_range)<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |

#### `entity.set_base_arrow_damage`

**Установить базовый урон снаряду** - Устанавливает снаряду базовый урон, который используется в формуле урона при попадании.

- Формула для стрел: базовый_урон * скорость_снаряда = наносимый урон.
- Формула для трезубцев: базовый_урон = наносимый урон.
- Работает с: Стрелами, Трезубцами

```python
entity.parameters.set_base_arrow_damage(1)
```

Другие формы записи: `entity.set_base_arrow_damage` (краткая) · `action("entity_set_base_arrow_damage", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `damage` | число | Урон |

#### `entity.set_animal_age`

**Установить возраст животному** - Устанавливает возраст животному.

```python
entity.parameters.set_animal_age(1)
```

Другие формы записи: `entity.set_animal_age` (краткая) · `action("entity_set_animal_age", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `age` | число | Возраст |
| `lock` | [вариант](../enums.md#enumslock) | Остановить взросление:<br>`ENABLE` Включено<br>`DISABLE` Выключено<br>`DONT_CHANGE` Не изменять<br>по умолчанию `ENABLE` |

#### `entity.set_panda_sad_ticks`

**Установить время грусти панды** - Устанавливает панде время грусти в тиках.

- Работает с: Пандами

```python
entity.parameters.set_panda_sad_ticks(1)
```

Другие формы записи: `entity.set_panda_sad_ticks` (краткая) · `action("entity_set_panda_sad_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sad_ticks` | число | Время грусти |

#### `entity.set_fuse_ticks`

**Установить время до взрыва** - Устанавливает время до взрыва сущности.

- Работает с: Криперами, Фейерверками, Серными слаймами, Динамитом, Вагонетками с динамитом

```python
entity.parameters.set_fuse_ticks(1)
```

Другие формы записи: `entity.set_fuse_ticks` (краткая) · `action("entity_set_fuse_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `fuse_ticks` | число | Время до взрыва в тиках |

#### `entity.set_vex_limited_lifetime_ticks`

**Установить время жизни вредины** - Устанавливает время жизни Вредины в тиках.

- Работает с: Врединами

```python
entity.parameters.set_vex_limited_lifetime_ticks(1)
```

Другие формы записи: `entity.set_vex_limited_lifetime_ticks` (краткая) · `action("entity_set_vex_limited_lifetime_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `lifetime` | число | Время жизни |

#### `entity.set_freeze_ticks`

**Установить время заморозки** - Устанавливает существу время заморозки (количество тиков, которое сущность провела в рыхлом снегу).

```python
entity.parameters.set_freeze_ticks(1)
```

Другие формы записи: `entity.set_freeze_ticks` (краткая) · `action("entity_set_freeze_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Время заморозки в тиках |
| `ticking_locked` | [вариант](../enums.md#enumsticking_locked) | Блокировка состояния (время не будет изменяться):<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_fall_distance`

**Установить дистанцию падения** - Устанавливает дистанцию, с которой падает существо.

```python
entity.parameters.set_fall_distance(1)
```

Другие формы записи: `entity.set_fall_distance` (краткая) · `action("entity_set_fall_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `fall_distance` | число | Дистанция падения |

#### `entity.set_invulnerability_ticks`

**Установить длительность неуязвимости** - Устанавливает длительность неуязвимости для существа.

```python
entity.parameters.set_invulnerability_ticks(1)
```

Другие формы записи: `entity.set_invulnerability_ticks` (краткая) · `action("entity_set_invulnerability_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность неуязвимости в тиках |

#### `entity.set_death_time`

**Установить длительность смерти** - Устанавливает длительность смерти для существа.

```python
entity.parameters.set_death_time(1)
```

Другие формы записи: `entity.set_death_time` (краткая) · `action("entity_set_death_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `death_time` | число | Длительность смерти в тиках |

#### `entity.set_absorption_health`

**Установить дополнительное здоровье** - Устанавливает дополнительное здоровье существа.

```python
entity.parameters.set_absorption_health(1)
```

Другие формы записи: `entity.set_absorption_health` (краткая) · `action("entity_set_absorption_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `health` | число | Количество дополнительного здоровья |

#### `entity.set_pickup_delay`

**Установить задержку для поднятия** - Устанавливает количество тиков, за которое предмет не может быть поднят.

- Работает с: Предметами

```python
entity.parameters.set_pickup_delay(1)
```

Другие формы записи: `entity.set_pickup_delay` (краткая) · `action("entity_set_pickup_delay", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `delay` | число | Задержка |

#### `entity.set_fishing_wait`

**Установить задержку рыбалки** - Устанавливает задержку рыбалки существу в тиках.

- Работает с: Поплавками удочки

```python
entity.parameters.set_fishing_wait(1)
```

Другие формы записи: `entity.set_fishing_wait` (краткая) · `action("entity_set_fishing_wait", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `time` | число | Задержка |
| `wait_type` | [вариант](../enums.md#enumswait_type) | Тип задержки:<br>`MIN_MAX_WAIT` Минимальная и максимальная задержка<br>`WAIT` Текущая задержка<br>`MIN_WAIT` Минимальная задержка<br>`MAX_WAIT` Максимальная задержка<br>по умолчанию `MIN_MAX_WAIT` |

#### `entity.set_current_health`

**Установить здоровье сущности** - Устанавливает здоровье существа на выбранное количество.

```python
entity.parameters.set_current_health(1)
```

Другие формы записи: `entity.set_current_health` (краткая) · `action("entity_set_current_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `health` | число | Количество здоровья |

#### `entity.set_horse_jump`

**Установить лошади силу прыжка** - Устанавливает лошади силу прыжка (от 0 до 2).

- Работает с: Ослами, Лошадьми, Ламами, Мулами

```python
entity.parameters.set_horse_jump(1)
```

Другие формы записи: `entity.set_horse_jump` (краткая) · `action("entity_set_horse_jump", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила прыжка |

#### `entity.set_creeper_fuse`

**Установить максимальное время взрыва криперу** - Устанавливает максимальное время взрыва криперу.

- Работает с: Криперами

```python
entity.parameters.set_creeper_fuse(1)
```

Другие формы записи: `entity.set_creeper_fuse` (краткая) · `action("entity_set_creeper_fuse", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `fuse_ticks` | число | Время до взрыва в тиках |

#### `entity.set_max_health`

**Установить максимальное здоровье сущности** - Устанавливает максимальное количество здоровья для существа.

```python
entity.parameters.set_max_health(1)
```

Другие формы записи: `entity.set_max_health` (краткая) · `action("entity_set_max_health", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `max_health` | число | Максимальное количество здоровья |
| `heal_to_max` | [вариант](../enums.md#enumsheal_to_max) | Исцелить сущность:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_max_invulnerability_ticks`

**Установить максимальную длительность неуязвимости** - Устанавливает максимальную длительность неуязвимости для существа.

```python
entity.parameters.set_max_invulnerability_ticks(1)
```

Другие формы записи: `entity.set_max_invulnerability_ticks` (краткая) · `action("entity_set_max_invulnerability_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность в тиках |

#### `entity.set_wither_invulnerability_ticks`

**Установить неуязвимость иссушителю** - Устанавливает длительность неуязвимости иссушителю.

- Работает с: Иссушителями

```python
entity.parameters.set_wither_invulnerability_ticks(1)
```

Другие формы записи: `entity.set_wither_invulnerability_ticks` (краткая) · `action("entity_set_wither_invulnerability_ticks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ticks` | число | Длительность неуязвимости (в тиках) |

#### `entity.set_villager_experience`

**Установить опыт жителю** - Устанавливает жителю количество опыта.

- Работает с: Жителями

```python
entity.parameters.set_villager_experience(1)
```

Другие формы записи: `entity.set_villager_experience` (краткая) · `action("entity_set_villager_experience", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `experience` | число | Количество опыта |

#### `entity.set_potion_cloud_radius`

**Установить радиус облака эффекта** - Устанавливает радиус облака эффекта и скорость его расширения.

- Работает с: Облаками эффекта

```python
entity.parameters.set_potion_cloud_radius(1)
```

Другие формы записи: `entity.set_potion_cloud_radius` (краткая) · `action("entity_set_potion_cloud_radius", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `radius` | число | Радиус |
| `shrinking_speed` | число | Скорость |

#### `entity.set_explosive_power`

**Установить силу взрыва** - Устанавливает силу взрыва сущности.

- Работает с: Криперами, Огненными шарами, Динамитом

```python
entity.parameters.set_explosive_power(1)
```

Другие формы записи: `entity.set_explosive_power` (краткая) · `action("entity_set_explosive_power", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила взрыва |

#### `entity.set_projectile_power`

**Установить снаряду вектор движения** - Устанавливает снаряду вектор движения.

- Работает с: Зарядами дракона, Огненными шарами, Головами Иссушителя

```python
entity.parameters.set_projectile_power(vector(0, 1, 0))
```

Другие формы записи: `entity.set_projectile_power` (краткая) · `action("entity_set_projectile_power", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | вектор | Вектор движения |

#### `entity.set_arrow_pierce`

**Установить стреле количество пронзаний** - Устанавливает стреле количество раз, которые она может пронзить сущность (от 0 до 127).

```python
entity.parameters.set_arrow_pierce(1)
```

Другие формы записи: `entity.set_arrow_pierce` (краткая) · `action("entity_set_arrow_pierce", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `pierce` | число | Количество пронзаний |

#### `entity.set_warden_anger_level`

**Установить уровень гнева Хранителя** - Устанавливает определённый уровень гнева Хранителя на указанное существо.

- Если уровень гнева на сущность достигает 80, Хранитель начинает активно её преследовать.
- Работает с: Хранителями

```python
entity.parameters.set_warden_anger_level("Привет")
```

Другие формы записи: `entity.set_warden_anger_level` (краткая) · `action("entity_set_warden_anger_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности |
| `anger` | число | Уровень гнева (от 0 до 150) |

### Передвижение

Запуск, телепортация и другие взаимодействия, связанные с перемещением сущности.

#### `entity.leave_vehicle`

**Высадить из транспорта** - Высаживает сущность из транспорта или с другой сущности.

```python
entity.movement.leave_vehicle()
```

Другие формы записи: `entity.leave_vehicle` (краткая) · `action("entity_leave_vehicle", ...)`.

#### `entity.launch_forward`

**Запустить вперёд** - Запускает существо вперёд или назад по направлению взгляда в зависимости от силы.

```python
entity.movement.launch_forward(1)
```

Другие формы записи: `entity.launch_forward` (краткая) · `action("entity_launch_forward", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила подбрасывания |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |
| `launch_axis` | [вариант](../enums.md#enumslaunch_axis) | Ось запуска:<br>`YAW_AND_PITCH` Все оси<br>`YAW` Только по горизонтали<br>по умолчанию `YAW_AND_PITCH` |

#### `entity.launch_to_location`

**Запустить к местоположению** - Запускает сущность к указанному местоположению.

```python
entity.movement.launch_to_location(location(0, 64, 0))
```

Другие формы записи: `entity.launch_to_location` (краткая) · `action("entity_launch_to_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Конечная позиция |
| `power` | число | Сила запуска |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `entity.set_location`

**Запустить по вектору** - Запускает существо по указанному вектору.

```python
entity.movement.set_location(vector(0, 1, 0))
```

Другие формы записи: `entity.set_location` (краткая) · `action("entity_set_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `velocity` | вектор | Вектор движения |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `entity.face_location`

**Повернуть к местоположению** - Поворачивает существо в сторону к местоположению.

```python
entity.movement.face_location(location(0, 64, 0))
```

Другие формы записи: `entity.face_location` (краткая) · `action("entity_face_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение |

#### `entity.launch_up`

**Подбросить вверх** - Подбрасывает существо вверх или вниз в зависимости от силы.

```python
entity.movement.launch_up(1)
```

Другие формы записи: `entity.launch_up` (краткая) · `action("entity_launch_up", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `power` | число | Сила подбрасывания |
| `increment` | [вариант](../enums.md#enumsincrement) | Учитывать текущую инерцию:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `entity.ride_entity`

**Посадить на сущность** - Сажает сущность на другую сущность или игрока.

```python
entity.movement.ride_entity("Привет")
```

Другие формы записи: `entity.ride_entity` (краткая) · `action("entity_ride_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID цели |

#### `entity.attach_lead`

**Привязать на поводок** - Привязывает существо на поводок к забору или существу.

```python
entity.movement.attach_lead("Привет")
```

Другие формы записи: `entity.attach_lead` (краткая) · `action("entity_attach_lead", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя существа или UUID |
| `location` | местоположение | Местоположение забора |

#### `entity.teleport`

**Телепортация** - Телепортирует сущность в указанное местоположение.

```python
entity.movement.teleport(location(0, 64, 0))
```

Другие формы записи: `entity.teleport` (краткая) · `action("entity_teleport", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Новая позиция |
| `keep_rotation` | [вариант](../enums.md#enumskeep_rotation) | Оставить текущий поворот:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `entity.set_gravity`

**Установить гравитацию** - Устанавливает, будет ли сущность подчиняться гравитации.

```python
entity.movement.set_gravity(enums.gravity.TRUE)
```

Другие формы записи: `entity.set_gravity` (краткая) · `action("entity_set_gravity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `gravity` | [вариант](../enums.md#enumsgravity) | Гравитация:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_rotation`

**Установить поворот** - Устанавливает поворот сущности.

```python
entity.movement.set_rotation(1)
```

Другие формы записи: `entity.set_rotation` (краткая) · `action("entity_set_rotation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `yaw` | число | Горизонтальный поворот (yaw) |
| `pitch` | число | Вертикальный поворот (pitch) |

#### `entity.set_rotation_by_vector`

**Установить поворот по вектору** - Устанавливает поворот сущности по вектору.

```python
entity.movement.set_rotation_by_vector(vector(0, 1, 0))
```

Другие формы записи: `entity.set_rotation_by_vector` (краткая) · `action("entity_set_rotation_by_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `vector` | вектор | Вектор для поворота |

#### `entity.set_gliding`

**Установить полёт на элитрах** - Устанавливает для существа состояние полёта на элитрах.

```python
entity.movement.set_gliding(enums.is_gliding.TRUE)
```

Другие формы записи: `entity.set_gliding` (краткая) · `action("entity_set_gliding", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `is_gliding` | [вариант](../enums.md#enumsis_gliding) | Полёт на элитрах:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `entity.set_friction`

**Установить трение** - Устанавливает, будет ли сущность испытывать трение.

```python
entity.movement.set_friction(enums.friction.NOT_SET)
```

Другие формы записи: `entity.set_friction` (краткая) · `action("entity_set_friction", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `friction` | [вариант](../enums.md#enumsfriction) | Испытывать трение:<br>`NOT_SET` По умолчанию<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |

### Разное

Действия, которые не относятся к другим категориям.

#### `entity.launch_projectile`

**Запустить снаряд** - Запустить снаряд из указанного местоположения от лица существа.

```python
entity.miscellaneous.launch_projectile(item("stone"))
```

Другие формы записи: `entity.launch_projectile` (краткая) · `action("entity_launch_projectile", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `projectile` | предмет | Снаряд для запуска |
| `location` | местоположение | Место запуска |
| `name` | текст | Имя снаряда |
| `speed` | число | Скорость снаряда |
| `inaccuracy` | число | Отклонение снаряда (0, чтобы снаряд летел ровно) |
| `trail` | частица | След, который будет оставаться за снарядом |

#### `entity.shear`

**Подстричь сущность** - Стрижёт сущность.

- Работает с: Болотниками, Грибными коровами, Овцами, Снеговиками

```python
entity.miscellaneous.shear()
```

Другие формы записи: `entity.shear` (краткая) · `action("entity_shear", ...)`.

#### `entity.get_nbt`

**Получить NBT-теги сущности** - Получает NBT-теги сущности по указанному пути и присваивает результат к переменной.

```python
x = entity.miscellaneous.get_nbt("Привет", "Привет")
```

Другие формы записи: `entity.get_nbt` (краткая) · `action("entity_get_nbt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `path` | текст, до 21 | Путь |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип данных:<br>`ANY_VALUE` Любое значение<br>`NBT_STRING` NBT-строка<br>по умолчанию `ANY_VALUE` |

#### `entity.get_custom_tags`

**Получить кастомные теги** - Получает все кастомные теги сущности в виде словаря и присваивает результат к переменной.

```python
x = entity.miscellaneous.get_custom_tags()
```

Другие формы записи: `entity.get_custom_tags` (краткая) · `action("entity_get_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |

#### `entity.get_custom_tag`

**Получить кастомный тег** - Получает кастомный нбт-тег существа.

```python
x = entity.miscellaneous.get_custom_tag("Привет")
```

Другие формы записи: `entity.get_custom_tag` (краткая) · `action("entity_get_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `name` | текст | Имя тега |
| `default` | любое | Значение по умолчанию |

#### `entity.get_equipment_item`

**Получить снаряжение сущности** - Получает снаряжение сущности из указанного слота и присваивает результат к переменной.

```python
x = entity.miscellaneous.get_equipment_item(enums.slot.HAND)
```

Другие формы записи: `entity.get_equipment_item` (краткая) · `action("entity_get_equipment_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `slot` | [вариант](../enums.md#enumsslot) | Слот снаряжения:<br>`HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>`FEET` Ботинки<br>`LEGS` Поножи<br>`CHEST` Нагрудник<br>`HEAD` Шлем<br>`BODY` Тело<br>`SADDLE` Седло<br>по умолчанию `HAND` |

#### `entity.remove_custom_tags`

**Удалить кастомные теги** - Удаляет все кастомные теги сущности.

```python
entity.miscellaneous.remove_custom_tags()
```

Другие формы записи: `entity.remove_custom_tags` (краткая) · `action("entity_remove_custom_tags", ...)`.

#### `entity.remove_custom_tag`

**Удалить кастомный тег** - Удаляет кастомный нбт-тег у существа.

```python
entity.miscellaneous.remove_custom_tag("Привет", "Привет")
```

Другие формы записи: `entity.remove_custom_tag` (краткая) · `action("entity_remove_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст, до 45 | Имя тега |

#### `entity.remove`

**Удалить сущность** - Удаляет сущность из мира.

```python
entity.miscellaneous.remove()
```

Другие формы записи: `entity.remove` (краткая) · `action("entity_remove", ...)`.

#### `entity.set_warden_digging`

**Установить Хранителю состояние копания** - Устанавливает Хранителю тип копания.

- Работает с: Хранителями

```python
entity.miscellaneous.set_warden_digging(enums.digging.EMERGE)
```

Другие формы записи: `entity.set_warden_digging` (краткая) · `action("entity_set_warden_digging", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `digging` | [вариант](../enums.md#enumsdigging) | Состояние копания:<br>`EMERGE` Появление<br>`DIG_DOWN` Закапывание<br>по умолчанию `EMERGE` |

#### `entity.set_armor_items`

**Установить броню** - Устанавливает броню сущности.

- Любой предмет или блок будет отображаться на голове, если положить его в слот шлема.

```python
entity.miscellaneous.set_armor_items(item("stone"))
```

Другие формы записи: `entity.set_armor_items` (краткая) · `action("entity_set_armor_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `helmet` | предмет | Головной убор |
| `chestplate` | предмет | Нагрудник |
| `leggings` | предмет | Штаны |
| `boots` | предмет | Ботинки |
| `silent` | [вариант](../enums.md#enumssilent) | Звук установки брони:<br>`TRUE` Заглушить<br>`FALSE` Проигрывать<br>по умолчанию `FALSE` |

#### `entity.set_arrow_hit_sound`

**Установить звук попадания снаряда** - Устанавливает снаряду звук, издаваемый при попадании в сущность.

- Работает с: Стрелами, Трезубцами

```python
entity.miscellaneous.set_arrow_hit_sound(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `entity.set_arrow_hit_sound` (краткая) · `action("entity_set_arrow_hit_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sound` | звук | Звук попадания |

#### `entity.set_custom_tag`

**Установить кастомный тег** - Устанавливает кастомный нбт-тег существу.

```python
entity.miscellaneous.set_custom_tag("Привет", "Привет")
```

Другие формы записи: `entity.set_custom_tag` (краткая) · `action("entity_set_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name` | текст, до 20 | Имя тега |
| `value` | текст, до 20 | Значения тегов |

#### `entity.set_painting_art`

**Установить рисунок картины** - Устанавливает рисунок для картины.

- Работает с: Картинами

```python
entity.miscellaneous.set_painting_art("Привет")
```

Другие формы записи: `entity.set_painting_art` (краткая) · `action("entity_set_painting_art", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `art` | текст | Ключ рисунка картины |
| `force` | [вариант](../enums.md#enumsforce) | Игнорировать доступность размещения:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_falling_block_type`

**Установить тип существу Падающий блок** - Устанавливает новый тип блока существу Падающий блок.

- Работает с: Падающими блоками

```python
entity.miscellaneous.set_falling_block_type(block("minecraft:stone"))
```

Другие формы записи: `entity.set_falling_block_type` (краткая) · `action("entity_set_falling_block_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Новый блок |

#### `entity.set_item`

**Установить тип существу Предмет** - Устанавливает определённый тип (ID) существу Предмет.

- Работает с: Предметами

```python
entity.miscellaneous.set_item(item("stone"))
```

Другие формы записи: `entity.set_item` (краткая) · `action("entity_set_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для установки |

#### `entity.set_item_frame_item_drop_chance`

**Установить шанс выпадения предмета из рамки** - Устанавливает шанс выпадения предмета из рамки при разрушении.

- Работает с: Светящимися рамками, Рамками

```python
entity.miscellaneous.set_item_frame_item_drop_chance(1)
```

Другие формы записи: `entity.set_item_frame_item_drop_chance` (краткая) · `action("entity_set_item_frame_item_drop_chance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `drop_chance` | число | Шанс (0-100) |

#### `entity.set_equipment_item`

**Установить экипировку** - Устанавливает предмет в один из слотов экипировки сущности (броня и предметы в руках).

```python
entity.miscellaneous.set_equipment_item(item("stone"))
```

Другие формы записи: `entity.set_equipment_item` (краткая) · `action("entity_set_equipment_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для выдачи |
| `slot` | [вариант](../enums.md#enumsslot) | Слот снаряжения:<br>`HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>`FEET` Ботинки<br>`LEGS` Поножи<br>`CHEST` Нагрудник<br>`HEAD` Шлем<br>`BODY` Тело<br>`SADDLE` Седло<br>по умолчанию `HAND` |

### Сущности-визуализаторы

Различные настройки, связанные с сущностями-визуализаторами.

#### `entity.reset_display_glow_color`

**Сбросить цвет свечения** - Сбросить цвет свечения сущности-визуализатора.

- Работает с: Визуализаторами блока, Визуализаторами предмета

```python
entity.display_entity.reset_display_glow_color()
```

Другие формы записи: `entity.reset_display_glow_color` (краткая) · `action("entity_reset_display_glow_color", ...)`.

#### `entity.reset_text_display_background`

**Сбросить цвет фона** - Сбрасывает цвет и прозрачность фона визуализатора текста до стандартных.

- Работает с: Визуализаторами текста

```python
entity.display_entity.reset_text_display_background()
```

Другие формы записи: `entity.reset_text_display_background` (краткая) · `action("entity_reset_text_display_background", ...)`.

#### `entity.reset_display_brightness`

**Сбросить яркость** - Сбросить яркость сущности-визуализатора.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.reset_display_brightness()
```

Другие формы записи: `entity.reset_display_brightness` (краткая) · `action("entity_reset_display_brightness", ...)`.

#### `entity.set_text_display_see_through`

**Установить видимость через блоки** - Устанавливает видимость текста через блоки визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_see_through(enums.enable_see_through.TRUE)
```

Другие формы записи: `entity.set_text_display_see_through` (краткая) · `action("entity_set_text_display_see_through", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `enable_see_through` | [вариант](../enums.md#enumsenable_see_through) | Видимость через блоки:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_text_display_alignment`

**Установить выравнивание текста** - Устанавливает выравнивание текста визуализатора текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_alignment(enums.text_alignment.CENTER)
```

Другие формы записи: `entity.set_text_display_alignment` (краткая) · `action("entity_set_text_display_alignment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `text_alignment` | [вариант](../enums.md#enumstext_alignment) | Выравнивание текста:<br>`CENTER` По центру<br>`LEFT` Слева<br>`RIGHT` Справа<br>по умолчанию `CENTER` |

#### `entity.set_display_view_range`

**Установить дальность видимости** - Устанавливает дальность видимости сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_view_range(1)
```

Другие формы записи: `entity.set_display_view_range` (краткая) · `action("entity_set_display_view_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `view_range` | число | Дальность видимости |

#### `entity.set_display_teleport_duration`

**Установить длительность телепорта визуализатора** - Устанавливает длительность телепорта визуализатора.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_teleport_duration(1)
```

Другие формы записи: `entity.set_display_teleport_duration` (краткая) · `action("entity_set_display_teleport_duration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `duration` | число | Длительность телепорта в тиках |

#### `entity.set_display_interpolation`

**Установить интерполяцию** - Устанавливает длительность и задержку интерполяции сущности-визуализатора в тиках.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_interpolation(1)
```

Другие формы записи: `entity.set_display_interpolation` (краткая) · `action("entity_set_display_interpolation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `interpolation_duration` | число | Длительность интерполяции в тиках |
| `interpolation_delay` | число | Задержка перед интерполяцией в тиках |

#### `entity.set_display_correct_transformation_matrix`

**Установить матрицу преобразования** - Устанавливает матрицу преобразования сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_correct_transformation_matrix(1, 2)
```

Другие формы записи: `entity.set_display_correct_transformation_matrix` (краткая) · `action("entity_set_display_correct_transformation_matrix", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `matrix` | число, до 16 | Матрица из 16 чисел |

#### `entity.set_display_shadow`

**Установить настройки тени** - Устанавливает радиус и непрозрачность тени сущности-визуализатора.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_shadow(1)
```

Другие формы записи: `entity.set_display_shadow` (краткая) · `action("entity_set_display_shadow", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `shadow_radius` | число | Радиус тени |
| `shadow_opacity_percentage` | число | Процент непрозрачности |

#### `entity.set_block_display_block`

**Установить отображаемый блок** - Устанавливает отображаемый блок визуализатору блока.

- Работает с: Визуализаторами блока

```python
entity.display_entity.set_block_display_block(block("minecraft:stone"))
```

Другие формы записи: `entity.set_block_display_block` (краткая) · `action("entity_set_block_display_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `displayed_block` | блок | Отображаемый блок |

#### `entity.set_item_display_item`

**Установить отображаемый предмет** - Устанавливает отображаемый предмет визуализатору предмета.

- Работает с: Визуализаторами предмета

```python
entity.display_entity.set_item_display_item(item("stone"))
```

Другие формы записи: `entity.set_item_display_item` (краткая) · `action("entity_set_item_display_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `displayed_item` | предмет | Отображаемый предмет |

#### `entity.set_text_display_text`

**Установить отображаемый текст** - Устанавливает отображаемый текст визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_text("Привет", "Привет")
```

Другие формы записи: `entity.set_text_display_text` (краткая) · `action("entity_set_text_display_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `displayed_text` | текст, до 27 | Отображаемый текст |
| `merging_mode` | [вариант](../enums.md#enumsmerging_mode) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |

#### `entity.set_display_rotation_from_vector`

**Установить поворот по вектору** - Устанавливает визуализатору поворот по заданному вектору направления и вектору "Вверх".

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_rotation_from_vector(vector(0, 1, 0))
```

Другие формы записи: `entity.set_display_rotation_from_vector` (краткая) · `action("entity_set_display_rotation_from_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `direction` | вектор | Направление |
| `up` | вектор | Вверх |
| `rotation` | [вариант](../enums.md#enumsrotation) | Порядок применения поворота:<br>`LEFT_ROTATION` Левый поворот (Поворот x Масштаб)<br>`RIGHT_ROTATION` Правый поворот (Масштаб x Поворот)<br>по умолчанию `LEFT_ROTATION` |

#### `entity.set_display_rotation_from_axis_angle`

**Установить поворот по осевому вектору** - Устанавливает левый или правый поворот по осевому вектору и углу сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_rotation_from_axis_angle(vector(0, 1, 0))
```

Другие формы записи: `entity.set_display_rotation_from_axis_angle` (краткая) · `action("entity_set_display_rotation_from_axis_angle", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `axis_vector` | вектор | Осевой вектор |
| `angle` | число | Угол поворота |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>`ADD_LOCAL` Добавление по локальной оси<br>по умолчанию `SET` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |
| `rotation` | [вариант](../enums.md#enumsrotation) | Порядок применения поворота:<br>`LEFT_ROTATION` Левый поворот (Поворот x Масштаб)<br>`RIGHT_ROTATION` Правый поворот (Масштаб x Поворот)<br>по умолчанию `LEFT_ROTATION` |

#### `entity.set_display_rotation_from_euler_angles`

**Установить поворот по углам Эйлера** - Устанавливает левый или правый поворот по углам Эйлера сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_rotation_from_euler_angles(1)
```

Другие формы записи: `entity.set_display_rotation_from_euler_angles` (краткая) · `action("entity_set_display_rotation_from_euler_angles", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `yaw` | число | Угол рыскания (yaw) |
| `pitch` | число | Угол тангажа (pitch) |
| `roll` | число | Угол крена (roll) |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>`ADD_LOCAL` Добавление по локальной оси<br>по умолчанию `SET` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |
| `rotation` | [вариант](../enums.md#enumsrotation) | Порядок применения поворота:<br>`LEFT_ROTATION` Левый поворот (Поворот x Масштаб)<br>`RIGHT_ROTATION` Правый поворот (Масштаб x Поворот)<br>по умолчанию `LEFT_ROTATION` |

#### `entity.set_text_display_opacity`

**Установить прозрачность текста** - Устанавливает прозрачность текста визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_opacity(1)
```

Другие формы записи: `entity.set_text_display_opacity` (краткая) · `action("entity_set_text_display_opacity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `text_opacity` | число | Непрозрачность текста |

#### `entity.set_display_scale`

**Установить размер** - Устанавливает размер сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_scale(vector(0, 1, 0))
```

Другие формы записи: `entity.set_display_scale` (краткая) · `action("entity_set_display_scale", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `scale_vector` | вектор | Новый размер |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>по умолчанию `SET` |

#### `entity.set_display_culling_suze`

**Установить размер области видимости** - Устанавливает размер области видимости модели сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_culling_suze(1)
```

Другие формы записи: `entity.set_display_culling_suze` (краткая) · `action("entity_set_display_culling_suze", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `width` | число | Горизонтальный размер |
| `height` | число | Вертикальный размер |

#### `entity.set_display_billboard`

**Установить режим отображения** - Устанавливает режим отображения сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_billboard(enums.billboard_type.FIXED)
```

Другие формы записи: `entity.set_display_billboard` (краткая) · `action("entity_set_display_billboard", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `billboard_type` | [вариант](../enums.md#enumsbillboard_type) | Режим отображения:<br>`FIXED` Фиксированный<br>`VERTICAL` Фиксированный по вертикали<br>`HORIZONTAL` Фиксированный по горизонтали<br>`CENTER` Всегда повёрнут к игроку<br>по умолчанию `FIXED` |

#### `entity.set_display_translation`

**Установить смещение** - Устанавливает смещение сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_translation(vector(0, 1, 0))
```

Другие формы записи: `entity.set_display_translation` (краткая) · `action("entity_set_display_translation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `translation_vector` | вектор | Новое смещение |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>по умолчанию `SET` |

#### `entity.set_text_display_text_shadow`

**Установить тень текста** - Устанавливает видимость тени текста визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_text_shadow(enums.enable_text_shadow.TRUE)
```

Другие формы записи: `entity.set_text_display_text_shadow` (краткая) · `action("entity_set_text_display_text_shadow", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `enable_text_shadow` | [вариант](../enums.md#enumsenable_text_shadow) | Тень текста:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_item_display_model_type`

**Установить тип модели предмета** - Устанавливает тип отображаемой модели предмета визуализатору предмета.

- Работает с: Визуализаторами предмета

```python
entity.display_entity.set_item_display_model_type(enums.display_model_type.NONE)
```

Другие формы записи: `entity.set_item_display_model_type` (краткая) · `action("entity_set_item_display_model_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `display_model_type` | [вариант](../enums.md#enumsdisplay_model_type) | Тип модели:<br>`NONE` Стандартный<br>`THIRDPERSON_LEFTHAND` Левая рука от третьего лица<br>`THIRDPERSON_RIGHTHAND` Правая рука от третьего лица<br>`FIRSTPERSON_LEFTHAND` Левая рука от первого лица<br>`FIRSTPERSON_RIGHTHAND` Правая рука от первого лица<br>`HEAD` Голова<br>`GUI` Инвентарь<br>`GROUND` На земле<br>`FIXED` Фиксированный<br>по умолчанию `NONE` |

#### `entity.set_display_glow_color`

**Установить цвет свечения** - Устанавливает цвет свечения сущности-визуализатору.

- Работает с: Визуализаторами блока, Визуализаторами предмета

```python
entity.display_entity.set_display_glow_color("Привет")
```

Другие формы записи: `entity.set_display_glow_color` (краткая) · `action("entity_set_display_glow_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `color_hexadecimal` | текст | HEX-цвет |

#### `entity.set_text_display_background`

**Установить цвет фона** - Устанавливает цвет и прозрачность фона визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_background("Привет")
```

Другие формы записи: `entity.set_text_display_background` (краткая) · `action("entity_set_text_display_background", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `color_hexadecimal` | текст | HEX-цвет |
| `opacity` | число | Процент непрозрачности |

#### `entity.set_text_display_line_width`

**Установить ширину строки** - Устанавливает максимальную ширину строки визуализатору текста.

- Работает с: Визуализаторами текста

```python
entity.display_entity.set_text_display_line_width(1)
```

Другие формы записи: `entity.set_text_display_line_width` (краткая) · `action("entity_set_text_display_line_width", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `line_width` | число | Ширина строки |

#### `entity.set_display_brightness`

**Установить яркость** - Устанавливает яркость сущности-визуализатору.

- Работает с: Любыми сущностями-визуализаторами

```python
entity.display_entity.set_display_brightness(1)
```

Другие формы записи: `entity.set_display_brightness` (краткая) · `action("entity_set_display_brightness", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block_light_level` | число | Уровень света от блоков |
| `sky_light_level` | число | Уровень света от неба |

### Цели

Установка различных целей поведения сущности.

#### `entity.retrieve_fishing_hook`

**Вернуть поплавок** - Возвращает закинутый поплавок удочки, находящейся в указанной руке сущности.

- Работает с: Поплавками удочек

```python
entity.goals.retrieve_fishing_hook(enums.slot.MAIN_HAND)
```

Другие формы записи: `entity.retrieve_fishing_hook` (краткая) · `action("entity_retrieve_fishing_hook", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `slot` | [вариант](../enums.md#enumsslot) | Тип руки:<br>`MAIN_HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>по умолчанию `MAIN_HAND` |

#### `entity.explode`

**Взорваться** - Заставляет сущность взорваться.

- Работает с: Криперами, Фейерверками, Серными слаймами, Динамитом, Вагонетками с динамитом

```python
entity.goals.explode()
```

Другие формы записи: `entity.explode` (краткая) · `action("entity_explode", ...)`.

#### `entity.complete_using_active_item`

**Завершить использование предмета** - Завершает использование текущего предмета в руке с результатом.

- Работает с: Мобами

```python
entity.goals.complete_using_active_item()
```

Другие формы записи: `entity.complete_using_active_item` (краткая) · `action("entity_complete_using_active_item", ...)`.

#### `entity.use_item`

**Использовать предмет** - Инструктирует ИИ существа на использование предмета в его руке.

- Работает с: Мобами

```python
entity.goals.use_item(enums.hand.MAIN_HAND)
```

Другие формы записи: `entity.use_item` (краткая) · `action("entity_use_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `hand` | [вариант](../enums.md#enumshand) | Тип руки:<br>`MAIN_HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>по умолчанию `MAIN_HAND` |
| `enable` | [вариант](../enums.md#enumsenable) | Использование:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_pathfinder_settings`

**Настроить поиск пути** - Устанавливает параметры и ограничения для поиска пути сущности.

- Работает с: Мобами

```python
entity.goals.set_pathfinder_settings(enums.navigation_type.DEFAULT)
```

Другие формы записи: `entity.set_pathfinder_settings` (краткая) · `action("entity_set_pathfinder_settings", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `navigation_type` | [вариант](../enums.md#enumsnavigation_type) | Тип навигации:<br>`DEFAULT` Стандартный<br>`GROUND` Наземный<br>`FLYING` Летающий<br>`WATER_BOUND` Водный<br>`AMPHIBIOUS` Амфибия<br>`SPIDER` Паук<br>`CLIMBER` Лазающий<br>по умолчанию `DEFAULT` |
| `can_float` | [вариант](../enums.md#enumscan_float) | Может плавать:<br>`NOT_SET` Не задано<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `can_open_door` | [вариант](../enums.md#enumscan_open_door) | Может открывать двери:<br>`NOT_SET` Не задано<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `can_pass_door` | [вариант](../enums.md#enumscan_pass_door) | Может проходить через двери:<br>`NOT_SET` Не задано<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |

#### `entity.move_to_location_stop`

**Остановить движение к местоположению** - Останавливает сущность, идущую к местоположению.

- Работает с: Мобами

```python
entity.goals.move_to_location_stop()
```

Другие формы записи: `entity.move_to_location_stop` (краткая) · `action("entity_move_to_location_stop", ...)`.

#### `entity.ignite_creeper`

**Поджечь крипера** - Поджигает крипера, заставляя его взорваться после определённого периода.

- Работает с: Криперами, Серными слаймами, Вагонетками с динамитом

```python
entity.goals.ignite_creeper()
```

Другие формы записи: `entity.ignite_creeper` (краткая) · `action("entity_ignite_creeper", ...)`.

#### `entity.jump`

**Прыгнуть** - Заставляет сущность прыгнуть.

- Работает с: Мобами

```python
entity.goals.jump()
```

Другие формы записи: `entity.jump` (краткая) · `action("entity_jump", ...)`.

#### `entity.set_allay_dancing`

**Сделать Тихоню танцующим** - Заставляет Тихоню отображать анимацию танца.

- Работает с: Тихонями

```python
entity.goals.set_allay_dancing(enums.dance.TRUE)
```

Другие формы записи: `entity.set_allay_dancing` (краткая) · `action("entity_set_allay_dancing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dance` | [вариант](../enums.md#enumsdance) | Анимация танца:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.eat_grass`

**Съесть траву** - Заставляет овцу съесть траву.

- Работает с: Овцами

```python
entity.goals.eat_grass()
```

Другие формы записи: `entity.eat_grass` (краткая) · `action("entity_eat_grass", ...)`.

#### `entity.ram_target`

**Таранить сущность** - Заставляет козу протаранить указанную сущность.

- Работает с: Козами

```python
entity.goals.ram_target("Привет")
```

Другие формы записи: `entity.ram_target` (краткая) · `action("entity_ram_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности |

#### `entity.sleep`

**Установить анимацию сна** - Устанавливает, спит ли лиса. Лучше всего использовать это действие в цикле.

- Работает с: Лисами

```python
entity.goals.sleep(enums.sleep.TRUE)
```

Другие формы записи: `entity.sleep` (краткая) · `action("entity_sleep", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sleep` | [вариант](../enums.md#enumssleep) | Режим сна:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.roll_armadillo`

**Установить броненосцу состояние защиты** - Устанавливает броненосцу состояние защиты (свёрнут ли он в клубок).

- Работает с: Броненосцами

```python
entity.goals.roll_armadillo(enums.roll.ROLL_OUT)
```

Другие формы записи: `entity.roll_armadillo` (краткая) · `action("entity_roll_armadillo", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `roll` | [вариант](../enums.md#enumsroll) | Состояние защиты:<br>`ROLL_OUT` Развёрнутый<br>`ROLL_UP` Свёрнутый<br>по умолчанию `ROLL_OUT` |

#### `entity.set_vex_charging`

**Установить вредине злость** - Устанавливает Вредине стадию злости.

- Работает с: Врединами

```python
entity.goals.set_vex_charging(enums.charging.TRUE)
```

Другие формы записи: `entity.set_vex_charging` (краткая) · `action("entity_set_vex_charging", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `charging` | [вариант](../enums.md#enumscharging) | Стадия злости:<br>`TRUE` Злой<br>`FALSE` Не злой<br>по умолчанию `TRUE` |

#### `entity.move_to_location`

**Установить движение к местоположению** - Инструктирует ИИ существа всегда находить путь к определённому местоположению с определённой скоростью.

- Работает с: Мобами

```python
entity.goals.move_to_location(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `entity.move_to_location` (краткая) · `action("entity_move_to_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение, до 21 | Местоположения маршрута |
| `navigation_mode` | [вариант](../enums.md#enumsnavigation_mode) | Режим навигации:<br>`PATHFINDING` Поиск пути<br>`WAYPOINTS` Точки маршрута<br>по умолчанию `PATHFINDING` |
| `stop_on_arrival` | [вариант](../enums.md#enumsstop_on_arrival) | Остановка при прибытии:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `speed` | число | Скорость передвижения |

#### `entity.set_ai`

**Установить интеллект сущности** - Устанавливает интеллект сущности.

```python
entity.goals.set_ai(enums.ai.TRUE)
```

Другие формы записи: `entity.set_ai` (краткая) · `action("entity_set_ai", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ai` | [вариант](../enums.md#enumsai) | Интеллект:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_aware`

**Установить осведомлённость моба** - В выключенном состоянии отключает ИИ моба, но оставляет взаимодействие с гравитацией, толканием и т.д.

- Работает с: Мобами

```python
entity.goals.set_aware(enums.aware.TRUE)
```

Другие формы записи: `entity.set_aware` (краткая) · `action("entity_set_aware", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `aware` | [вариант](../enums.md#enumsaware) | Осведомлённость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_panda_rolling`

**Установить панде состояние переката** - Устанавливает Панде состояние переката.

- Работает с: Пандами

```python
entity.goals.set_panda_rolling(enums.rolling.TRUE)
```

Другие формы записи: `entity.set_panda_rolling` (краткая) · `action("entity_set_panda_rolling", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `rolling` | [вариант](../enums.md#enumsrolling) | Состояние переката:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `entity.set_celebrating`

**Установить режим празднования** - Устанавливает режим празднования существу.

- Работает с: Пиглинами, Рейдерами

```python
entity.goals.set_celebrating(enums.celebrating.TRUE)
```

Другие формы записи: `entity.set_celebrating` (краткая) · `action("entity_set_celebrating", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `celebrating` | [вариант](../enums.md#enumscelebrating) | Режим празднования:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_piglin_charging_crossbow`

**Установить состояние зарядки арбалета** - Устанавливает пиглину состояние зарядки арбалета.

- Работает с: Пиглинами

```python
entity.goals.set_piglin_charging_crossbow(enums.charging.TRUE)
```

Другие формы записи: `entity.set_piglin_charging_crossbow` (краткая) · `action("entity_set_piglin_charging_crossbow", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `charging` | [вариант](../enums.md#enumscharging) | Состояние зарядки:<br>`TRUE` Заряжает<br>`FALSE` Не заряжает<br>по умолчанию `TRUE` |

#### `entity.set_piglin_able_to_hunt`

**Установить состояние охоты** - Устанавливает пиглину состояние охоты на хоглинов.

- Работает с: Пиглинами

```python
entity.goals.set_piglin_able_to_hunt(enums.able.TRUE)
```

Другие формы записи: `entity.set_piglin_able_to_hunt` (краткая) · `action("entity_set_piglin_able_to_hunt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `able` | [вариант](../enums.md#enumsable) | Состояние охоты:<br>`TRUE` Охотится<br>`FALSE` Не охотится<br>по умолчанию `TRUE` |

#### `entity.set_piglin_dancing`

**Установить стадию танца** - Устанавливает пиглину стадию танца на указанное время.

- Если значение продолжительности меньше 0, то танец будет длиться бесконечно.
- Работает с: Пиглинами

```python
entity.goals.set_piglin_dancing(1)
```

Другие формы записи: `entity.set_piglin_dancing` (краткая) · `action("entity_set_piglin_dancing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `dancing_time` | число | Длительность танца в тиках |

#### `entity.set_dragon_phase`

**Установить фазу эндер-дракона** - Устанавливает определённую фазу Эндер-дракону.

- Работает с: Эндер-драконами

```python
entity.goals.set_dragon_phase(enums.phase.CIRCLING)
```

Другие формы записи: `entity.set_dragon_phase` (краткая) · `action("entity_set_dragon_phase", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `phase` | [вариант](../enums.md#enumsphase) | Фаза эндер-дракона:<br>`CIRCLING` Кружение<br>`STRAFING` Обстрел<br>`FLY_TO_PORTAL` Полёт к порталу<br>`LAND_ON_PORTAL` Приземление на портал<br>`LEAVE_PORTAL` Покидание портала<br>`BREATH_ATTACK` Атака дыханием<br>`SEARCH_FOR_BREATH_ATTACK_TARGET` Поиск цели для атаки дыханием<br>`ROAR_BEFORE_ATTACK` Крик перед атакой<br>`CHARGE_PLAYER` Атака на игрока<br>`DYING` Смерть<br>`HOVER` Зависание<br>по умолчанию `CIRCLING` |

#### `entity.eat_target`

**Установить цель поедания** - Устанавливает существу цель для поедания.

- Работает с: Лягушками

```python
entity.goals.eat_target("Привет")
```

Другие формы записи: `entity.eat_target` (краткая) · `action("entity_eat_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID цели |

#### `entity.set_shulker_bullet_target`

**Установить цель снаряду шалкера** - Устанавливает цель атаки снаряду Шалкера.

- Работает с: Снарядами шалкера

```python
entity.goals.set_shulker_bullet_target("Привет")
```

Другие формы записи: `entity.set_shulker_bullet_target` (краткая) · `action("entity_set_shulker_bullet_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `target` | текст | Имя или UUID цели |

#### `entity.set_target`

**Установить цель существу** - Инструктирует ИИ существа нацеливаться на определённое существо.

- Оставьте пустой слот в поле Текст, чтобы убрать цель.
- Работает с: Мобами

```python
entity.goals.set_target("Привет")
```

Другие формы записи: `entity.set_target` (краткая) · `action("entity_set_target", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID цели |

### Прочее

#### `entity.shear_sheep`

**Подстричь овцу** - Подстригает овцу.

```python
entity.other.shear_sheep()
```

Другие формы записи: `entity.shear_sheep` (краткая) · `action("entity_shear_sheep", ...)`.

#### `entity.set_display_transformation_matrix`

**Установить матрицу преобразования** - Устанавливает матрицу преобразования (ряд-столбец) сущности-визуализатору.

```python
entity.other.set_display_transformation_matrix(1, 2)
```

Другие формы записи: `entity.set_display_transformation_matrix` (краткая) · `action("entity_set_display_transformation_matrix", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `row_major_matrix` | число, до 16 | Матрица из 16 чисел |

#### `entity.set_zombie_arms_raised`

**Установить поднятие рук зомби** - Устанавливает анимацию поднятия рук для зомби.

```python
entity.other.set_zombie_arms_raised(enums.arms_raised.TRUE)
```

Другие формы записи: `entity.set_zombie_arms_raised` (краткая) · `action("entity_set_zombie_arms_raised", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `arms_raised` | [вариант](../enums.md#enumsarms_raised) | Поднятие рук:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `entity.set_sheep_sheared`

**Установить шерсть овце** - Устанавливает, будет ли шерсть на овце.

```python
entity.other.set_sheep_sheared(enums.sheared.TRUE)
```

Другие формы записи: `entity.set_sheep_sheared` (краткая) · `action("entity_set_sheep_sheared", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `sheared` | [вариант](../enums.md#enumssheared) | Овца острижена:<br>`TRUE` Без шерсти<br>`FALSE` С шерстью<br>по умолчанию `TRUE` |

## Условия

#### `entity.in_area`

**Внутри региона** - Проверяет, находится ли сущность в указанном регионе.

```python
if entity.conditions.in_area(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `entity.in_area` (краткая) · `action("if_entity_in_area", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location_1` | местоположение | Первый угол региона |
| `location_2` | местоположение | Второй угол региона |
| `ignore_y_axis` | [вариант](../enums.md#enumsignore_y_axis) | Игнорировать ось Y:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `intersect_type` | [вариант](../enums.md#enumsintersect_type) | Тип пересечения:<br>`POINT` Местоположение<br>`HITBOX` Хитбокс<br>по умолчанию `POINT` |
| `check_type` | [вариант](../enums.md#enumscheck_type) | Тип проверки хитбокса:<br>`OVERLAPS` Пересекается<br>`CONTAINS` Содержит<br>по умолчанию `OVERLAPS` |

#### `entity.is_disguised`

**Замаскирована** - Проверяет, замаскирована ли сущность.

```python
if entity.conditions.is_disguised():
    player.send_message("Да")
```

Другие формы записи: `entity.is_disguised` (краткая) · `action("if_entity_is_disguised", ...)`.

#### `entity.is_minecraft_tagged`

**Имеет Minecraft-тег** - Проверяет, имеет ли тип сущности указанный Minecraft-тег (например, "aquatic").

- Тег можно указывать с "#" и пространством имён или без них, например "#minecraft:aquatic" или "aquatic".

```python
if entity.conditions.is_minecraft_tagged("Привет"):
    player.send_message("Да")
```

Другие формы записи: `entity.is_minecraft_tagged` (краткая) · `action("if_entity_is_minecraft_tagged", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `namespace` | текст | Minecraft-тег |

#### `entity.has_available_path`

**Имеет доступный путь** - Проверяет, может ли моб дойти до конечной точки своего текущего пути.

```python
if entity.conditions.has_available_path():
    player.send_message("Да")
```

Другие формы записи: `entity.has_available_path` (краткая) · `action("if_entity_has_available_path", ...)`.

#### `entity.has_custom_tag`

**Имеет кастомный тег** - Проверяет, имеет ли существо кастомный тег с указанным значением.

```python
if entity.conditions.has_custom_tag("Привет"):
    player.send_message("Да")
```

Другие формы записи: `entity.has_custom_tag` (краткая) · `action("if_entity_has_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `tag` | текст | Название тега |
| `tag_value` | текст, до 21 | Значение тега |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип сравнения:<br>`EQUALS` Точное соответствие<br>`CONTAINS` Содержит<br>`STARTS_WITH` Начинается на<br>`ENDS_WITH` Заканчивается на<br>по умолчанию `EQUALS` |

#### `entity.has_potion_effect`

**Имеет эффект зелья** - Проверяет, имеет ли существо эффект от зелья.

```python
if entity.conditions.has_potion_effect(potion("minecraft:speed", duration=100), potion("minecraft:speed", duration=100)):
    player.send_message("Да")
```

Другие формы записи: `entity.has_potion_effect` (краткая) · `action("if_entity_has_potion_effect", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `potions` | зелье, до 18 | Зелья для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любой эффект<br>`ALL` Все эффекты<br>по умолчанию `ANY` |

#### `entity.name_equals`

**Имя равно** - Проверяет, равно ли имя существа имени в сундуке.

```python
if entity.conditions.name_equals("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `entity.name_equals` (краткая) · `action("if_entity_name_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names_or_uuids` | текст, до 18 | Имена или UUID для проверки |

#### `entity.is_grounded`

**Касается поверхности блока** - Проверяет, касается ли сущность поверхности блока.

```python
if entity.conditions.is_grounded():
    player.send_message("Да")
```

Другие формы записи: `entity.is_grounded` (краткая) · `action("if_entity_is_grounded", ...)`.

#### `entity.spawn_reason_equals`

**Причина появления равна** - Проверяет, равна ли причина появления существа определённому значению.

```python
if entity.conditions.spawn_reason_equals(enums.reason.BEEHIVE):
    player.send_message("Да")
```

Другие формы записи: `entity.spawn_reason_equals` (краткая) · `action("if_entity_spawn_reason_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `reason` | [вариант](../enums.md#enumsreason) | Причина спавна:<br>`BEEHIVE` Появление из улья<br>`BREEDING` От размножения<br>`BUILD_IRONGOLEM` Постройка железного голема<br>`BUILD_SNOWMAN` Постройка снежного голема<br>`BUILD_WITHER` От постройки Иссушителя<br>`COMMAND` От команды<br>`CURED` Вылечивание Жителя<br>`CUSTOM` Кастомная<br>`DEFAULT` Стандартная<br>`DISPENSE_EGG` Появление из Раздатчика<br>`DROWNED` От утопления<br>`EGG` Появление из яйца<br>`ENDER_PEARL` Появление из Жемчуга Энда<br>`EXPLOSION` После взрыва<br>`FROZEN` От заморозки<br>`INFECTION` От заражения Зомби<br>`JOCKEY` Как жокей сущности<br>`LIGHTNING` От молнии<br>`MOUNT` Как транспорт сущности<br>`NATURAL` Натуральный спавн<br>`NETHER_PORTAL` Портал в Незер<br>`OCELOT_BABY` Ребёнок Оцелота<br>`PATROL` Патруль разбойников<br>`PIGLIN_ZOMBIFIED` Зомбифицирование<br>`RAID` От рейда<br>`REINFORCEMENTS` Подкрепление зомби<br>`SHEARED` От подстригания<br>`SHOULDER_ENTITY` Спрыгивание с плеча<br>`SILVERFISH_BLOCK` Из блока<br>`SLIME_SPLIT` Разделение слизня<br>`SPAWNER` Спавнер мобов<br>`SPAWNER_EGG` Из яйца Призыва<br>`TRAP` Ловушка<br>`VILLAGER_DEFENSE` Защита деревни<br>`VILLAGE_INVASION` Нашествие на деревню<br>по умолчанию `BEEHIVE` |

#### `entity.is_near_location`

**Рядом с местоположением** - Проверяет, находится ли существо рядом с указанным местоположением.

```python
if entity.conditions.is_near_location(enums.ignore_y_axis.TRUE):
    player.send_message("Да")
```

Другие формы записи: `entity.is_near_location` (краткая) · `action("if_entity_is_near_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `ignore_y_axis` | [вариант](../enums.md#enumsignore_y_axis) | Игнорировать ось Y:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `location` | местоположение | Местоположение для проверки |
| `range` | число | Радиус проверки |

#### `entity.collides_at_location`

**Сталкивается в местоположении** - Проверяет, сталкивается ли сущность с блоками, шалкерами, лодками и границей мира на указанном местоположении.

```python
if entity.conditions.collides_at_location(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `entity.collides_at_location` (краткая) · `action("if_entity_collides_at_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение для проверки |

#### `entity.collides_with_entity`

**Сталкивается с сущностью** - Проверяет, пересекается ли хитбокс сущности с хитбоксом другой указанной сущности или полностью содержит его.

```python
if entity.conditions.collides_with_entity("Привет"):
    player.send_message("Да")
```

Другие формы записи: `entity.collides_with_entity` (краткая) · `action("if_entity_collides_with_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `name_or_uuid` | текст | Имя или UUID сущности |
| `check_type` | [вариант](../enums.md#enumscheck_type) | Тип проверки столкновения:<br>`OVERLAPS` Пересекается<br>`CONTAINS` Содержит<br>по умолчанию `OVERLAPS` |

#### `entity.collides_using_hitbox`

**Сталкивается, используя кастомный хитбокс** - Проверяет, сталкивается ли сущность с блоками, шалкерами, лодками и границей мира, используя кастомный хитбокс.

```python
if entity.conditions.collides_using_hitbox(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `entity.collides_using_hitbox` (краткая) · `action("if_entity_collides_using_hitbox", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `min` | местоположение | Первый угол хитбокса |
| `max` | местоположение | Второй угол хитбокса |

#### `entity.is_standing_on_block`

**Стоит на блоке** - Проверяет, стоит ли сущность на определённом блоке или местоположении.

```python
if entity.conditions.is_standing_on_block(block("minecraft:stone"), block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `entity.is_standing_on_block` (краткая) · `action("if_entity_is_standing_on_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `blocks` | блок, до 20 | Блоки для проверки |
| `locations` | местоположение, до 20 | Местоположения для проверки |
| `only_solid` | [вариант](../enums.md#enumsonly_solid) | Учитывать проходимые блоки:<br>`TRUE` Не учитывать<br>`FALSE` Учитывать<br>по умолчанию `FALSE` |

#### `entity.exists`

**Существует** - Проверяет, находится ли существо в мире.

```python
if entity.conditions.exists():
    player.send_message("Да")
```

Другие формы записи: `entity.exists` (краткая) · `action("if_entity_exists", ...)`.

#### `entity.is_riding_entity`

**Сущность оседлала сущность** - Проверяет, оседлала ли сущность любую из других указанных сущностей.

```python
if entity.conditions.is_riding_entity("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `entity.is_riding_entity` (краткая) · `action("if_entity_is_riding_entity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_ids` | текст, до 18 | Имя или UUID сущностей |
| `compare_mode` | [вариант](../enums.md#enumscompare_mode) | Режим проверки:<br>`TYPE` Тип существа<br>`NAME_OR_UUID` Имя или UUID<br>по умолчанию `TYPE` |

#### `entity.is_type`

**Тип сущности равен** - Проверяет, равен ли тип существа типу в сундуке.

```python
if entity.conditions.is_type(item("stone"), item("stone")):
    player.send_message("Да")
```

Другие формы записи: `entity.is_type` (краткая) · `action("if_entity_is_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `entity_types` | предмет, до 18 | Тип существа |

#### `entity.is_mob`

**Является мобом** - Проверяет, является ли сущность мобом.

```python
if entity.conditions.is_mob():
    player.send_message("Да")
```

Другие формы записи: `entity.is_mob` (краткая) · `action("if_entity_is_mob", ...)`.

#### `entity.is_undead`

**Является нежитью** - Проверяет, является ли сущность нежитью.

```python
if entity.conditions.is_undead():
    player.send_message("Да")
```

Другие формы записи: `entity.is_undead` (краткая) · `action("if_entity_is_undead", ...)`.

#### `entity.is_item`

**Является предметом** - Проверяет, является ли сущность выброшенным предметом.

```python
if entity.conditions.is_item():
    player.send_message("Да")
```

Другие формы записи: `entity.is_item` (краткая) · `action("if_entity_is_item", ...)`.

#### `entity.is_projectile`

**Является снарядом** - Проверяет, является ли сущность снарядом.

```python
if entity.conditions.is_projectile():
    player.send_message("Да")
```

Другие формы записи: `entity.is_projectile` (краткая) · `action("if_entity_is_projectile", ...)`.

#### `entity.is_vehicle`

**Является транспортом** - Проверяет, является ли сущность транспортом.

```python
if entity.conditions.is_vehicle():
    player.send_message("Да")
```

Другие формы записи: `entity.is_vehicle` (краткая) · `action("if_entity_is_vehicle", ...)`.
