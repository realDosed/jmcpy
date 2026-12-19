# Перечисления

[Документация](README.md) · [Язык](guide.md) · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · **Перечисления** · [Плейсхолдеры](placeholders.md)

Вариант аргумента записывается строкой: внутри кавычек редактор предлагает только подходящие варианты.
Равнозначная форма - `enums.<аргумент>.<ВАРИАНТ>`.

```python
@event.player_join
def on_join():
    player.send_message("Привет", merging="SPACES")
    player.send_message("Привет", merging=enums.merging.SPACES)   # то же самое
```

Группа названа по идентификатору аргумента и объединяет варианты всех действий с таким аргументом.
Конкретное действие принимает только свои варианты; они перечислены в справочнике действий.

## `enums.able`

Используется в: [`entity.set_piglin_able_to_hunt`](actions/entity.md#entityset_piglin_able_to_hunt)

| Вариант | Название |
|:--|:--|
| `TRUE` | Охотится |
| `FALSE` | Не охотится |

## `enums.addition_match`

Используется в: [`world.add_custom_smithing_trim_recipe`](actions/world.md#worldadd_custom_smithing_trim_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.after_action`

Используется в: [`world.create_dialog`](actions/world.md#worldcreate_dialog)

| Вариант | Название |
|:--|:--|
| `CLOSE` | Закрыть окно |
| `NONE` | Ничего не делать |
| `WAIT_FOR_RESPONSE` | Ждать ответа |

## `enums.age_lock`

Используется в: [`entity.set_age_lock`](actions/entity.md#entityset_age_lock)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.aggressive`

Используется в: [`entity.set_mob_aggressive`](actions/entity.md#entityset_mob_aggressive)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.ai`

Используется в: [`entity.set_ai`](actions/entity.md#entityset_ai)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.algorithm`

Используется в: [`variable.hash`](actions/variable.md#variablehash)

| Вариант | Название |
|:--|:--|
| `MD5` | MD5 |
| `SHA1` | SHA-1 |
| `SHA256` | SHA-256 |

## `enums.align_mode`

Используется в: [`variable.align_location`](actions/variable.md#variablealign_location)

| Вариант | Название |
|:--|:--|
| `BLOCK_CENTER` | К центру блока |
| `CORNER` | К углу блока |

## `enums.allow`

Используется в: [`player.allow_placing_breaking_blocks`](actions/player.md#playerallow_placing_breaking_blocks)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.allow_flying`

Используется в: [`player.set_allow_flying`](actions/player.md#playerset_allow_flying)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.allowed`

Используется в: [`world.set_event_move_allowed`](actions/world.md#worldset_event_move_allowed)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.angle_unit`

Используется в: [`player.display_particle_circle`](actions/player.md#playerdisplay_particle_circle), [`player.display_particle_spiral`](actions/player.md#playerdisplay_particle_spiral), [`repeat.on_circle`](actions/repeat.md#repeaton_circle)

| Вариант | Название |
|:--|:--|
| `DEGREES` | Градусы |
| `RADIANS` | Радианы |

## `enums.angle_units`

Используется в: [`variable.get_angle_between_vectors`](actions/variable.md#variableget_angle_between_vectors), [`variable.rotate_vector_around_axis`](actions/variable.md#variablerotate_vector_around_axis), [`variable.rotate_vector_around_vector`](actions/variable.md#variablerotate_vector_around_vector)

| Вариант | Название |
|:--|:--|
| `DEGREES` | Градусы |
| `RADIANS` | Радианы |

## `enums.angry`

Используется в: [`entity.set_angry`](actions/entity.md#entityset_angry)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.animation`

Используется в: [`player.play_animation_action`](actions/player.md#playerplay_animation_action), [`variable.set_item_swing_animation`](actions/variable.md#variableset_item_swing_animation)

| Вариант | Название |
|:--|:--|
| `DAMAGE` | Получение урона |
| `WAKE_UP` | Подъём с кровати |
| `TOTEM` | Тотем |
| `JUMPSCARE` | Древний страж |
| `NONE` | Нет |
| `WHACK` | Выбивание (whack) |
| `STAB` | Укол (stab) |

## `enums.apply_motion`

Используется в: [`world.spawn_item`](actions/world.md#worldspawn_item)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.arms`

Используется в: [`entity.set_armor_stand_parts`](actions/entity.md#entityset_armor_stand_parts)

| Вариант | Название |
|:--|:--|
| `ENABLE` | Включить |
| `DISABLE` | Выключить |
| `DONT_CHANGE` | Не изменять |

## `enums.arms_raised`

Используется в: [`entity.set_zombie_arms_raised`](actions/entity.md#entityset_zombie_arms_raised)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.attribute`

Используется в: [`variable.get_item_attribute`](actions/variable.md#variableget_item_attribute), [`variable.remove_item_attribute`](actions/variable.md#variableremove_item_attribute), [`variable.set_item_attribute`](actions/variable.md#variableset_item_attribute)

| Вариант | Название |
|:--|:--|
| `GENERIC_MAX_HEALTH` | Максимальное здоровье (generic.max_health) |
| `GENERIC_MAX_ABSORPTION` | Максимальное поглощение (generic.max_absorption) |
| `GENERIC_FOLLOW_RANGE` | Расстояние следования (generic.follow_range) |
| `GENERIC_KNOCKBACK_RESISTANCE` | Сопротивление отталкиванию (generic.knockback_resistance) |
| `GENERIC_MOVEMENT_SPEED` | Скорость передвижения (generic.movement_speed) |
| `GENERIC_FLYING_SPEED` | Скорость полёта (generic.flying_speed) |
| `GENERIC_ATTACK_DAMAGE` | Урон атаки (generic.attack_damage) |
| `GENERIC_ATTACK_KNOCKBACK` | Отталкивание атаки (generic.attack_knockback) |
| `GENERIC_ATTACK_SPEED` | Скорость атаки (generic.attack_speed) |
| `GENERIC_ARMOR` | Очки защиты (generic.armor) |
| `GENERIC_ARMOR_TOUGHNESS` | Очки плотности защиты (generic.armor_toughness) |
| `GENERIC_LUCK` | Удача (generic.luck) |
| `GENERIC_JUMP_STRENGTH` | Сила прыжка |
| `ZOMBIE_SPAWN_REINFORCEMENTS` | Шанс подкрепления зомби (zombie.spawn_reinforcements) |
| `GENERIC_FALL_DAMAGE_MULTIPLIER` | Множитель урона от падения |
| `GENERIC_SAFE_FALL_DISTANCE` | Безопасная высота падения |
| `GENERIC_SCALE` | Масштаб |
| `GENERIC_STEP_HEIGHT` | Высота шага |
| `GENERIC_GRAVITY` | Гравитация |
| `PLAYER_BLOCK_INTERACTION_RANGE` | Расстояние взаимодействия с блоками |
| `PLAYER_ENTITY_INTERACTION_RANGE` | Расстояние взаимодействия с сущностями |
| `PLAYER_BLOCK_BREAK_SPEED` | Скорость ломания блоков |
| `GENERIC_BURNING_TIME` | Время горения |
| `GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` | Сопротивление отталкиванию от взрывов |
| `GENERIC_MOVEMENT_EFFICIENCY` | Скорость передвижения по замедляющим блокам |
| `GENERIC_OXYGEN_BONUS` | Воздух под водой |
| `GENERIC_WATER_MOVEMENT_EFFICIENCY` | Скорость передвижения под водой |
| `PLAYER_MINING_EFFICIENCY` | Скорость копания |
| `PLAYER_SNEAKING_SPEED` | Скорость передвижения крадучись |
| `PLAYER_SUBMERGED_MINING_SPEED` | Скорость копания под водой |
| `PLAYER_SWEEPING_DAMAGE_RATIO` | Коэффициент урона разящего удара |
| `TEMP_RANGE` | Расстояние приманивания |
| `WAYPOINT_TRANSMIT_RANGE` | Расстояние передачи сигнала локатором |
| `WAYPOINT_RECEIVE_RANGE` | Расстояние улавливания локатора |
| `CAMERA_DISTANCE` | Расстояние камеры при виде от третьего лица |
| `BOUNCINESS` | Упругость |
| `FRICTION_MODIFIER` | Трение |
| `AIR_DRAG_MODIFIER` | Сопротивление воздуха |
| `NAME_TAG_DISTANCE` | Дальность видимости ника |
| `BELOW_NAME_DISTANCE` | Дальность видимости строки под ником |

## `enums.attribute_type`

Используется в: [`entity.get_attribute`](actions/entity.md#entityget_attribute), [`entity.set_attribute`](actions/entity.md#entityset_attribute), [`player.get_attribute`](actions/player.md#playerget_attribute), [`player.set_attribute`](actions/player.md#playerset_attribute)

| Вариант | Название |
|:--|:--|
| `GENERIC_MAX_HEALTH` | Максимальное здоровье (generic.max_health) |
| `GENERIC_MAX_ABSORPTION` | Максимальное поглощение (generic.max_absorption) |
| `GENERIC_FOLLOW_RANGE` | Расстояние следования (generic.follow_range) |
| `GENERIC_KNOCKBACK_RESISTANCE` | Сопротивление отталкиванию (generic.knockback_resistance) |
| `GENERIC_MOVEMENT_SPEED` | Скорость передвижения (generic.movement_speed) |
| `GENERIC_FLYING_SPEED` | Скорость полёта (generic.flying_speed) |
| `GENERIC_ATTACK_DAMAGE` | Урон атаки (generic.attack_damage) |
| `GENERIC_ATTACK_KNOCKBACK` | Отталкивание атаки (generic.attack_knockback) |
| `GENERIC_ATTACK_SPEED` | Скорость атаки (generic.attack_speed) |
| `GENERIC_ARMOR` | Очки защиты (generic.armor) |
| `GENERIC_ARMOR_TOUGHNESS` | Очки плотности защиты (generic.armor_toughness) |
| `GENERIC_LUCK` | Удача (generic.luck) |
| `GENERIC_JUMP_STRENGTH` | Сила прыжка |
| `ZOMBIE_SPAWN_REINFORCEMENTS` | Шанс подкрепления зомби (zombie.spawn_reinforcements) |
| `GENERIC_FALL_DAMAGE_MULTIPLIER` | Множитель урона от падения |
| `GENERIC_SAFE_FALL_DISTANCE` | Безопасная высота падения |
| `GENERIC_SCALE` | Масштаб |
| `GENERIC_STEP_HEIGHT` | Высота шага |
| `GENERIC_GRAVITY` | Гравитация |
| `PLAYER_BLOCK_INTERACTION_RANGE` | Расстояние взаимодействия с блоками |
| `PLAYER_ENTITY_INTERACTION_RANGE` | Расстояние взаимодействия с сущностями |
| `PLAYER_BLOCK_BREAK_SPEED` | Скорость ломания блоков |
| `GENERIC_BURNING_TIME` | Время горения |
| `GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` | Сопротивление отталкиванию от взрывов |
| `GENERIC_MOVEMENT_EFFICIENCY` | Скорость передвижения по замедляющим блокам |
| `GENERIC_OXYGEN_BONUS` | Воздух под водой |
| `GENERIC_WATER_MOVEMENT_EFFICIENCY` | Скорость передвижения под водой |
| `PLAYER_MINING_EFFICIENCY` | Скорость копания |
| `PLAYER_SNEAKING_SPEED` | Скорость передвижения крадучись |
| `PLAYER_SUBMERGED_MINING_SPEED` | Скорость копания под водой |
| `PLAYER_SWEEPING_DAMAGE_RATIO` | Коэффициент урона разящего удара |
| `TEMP_RANGE` | Расстояние приманивания |
| `WAYPOINT_TRANSMIT_RANGE` | Расстояние передачи локатором (waypoint_transmit_range) |
| `WAYPOINT_RECEIVE_RANGE` | Расстояние улавливания локатора (waypoint_receive_range) |
| `CAMERA_DISTANCE` | Расстояние камеры при виде от третьего лица |
| `BOUNCINESS` | Упругость |
| `FRICTION_MODIFIER` | Трение |
| `AIR_DRAG_MODIFIER` | Сопротивление воздуха |
| `NAME_TAG_DISTANCE` | Дальность видимости ника |
| `BELOW_NAME_DISTANCE` | Дальность видимости строки под ником |

## `enums.aware`

Используется в: [`entity.set_aware`](actions/entity.md#entityset_aware)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.axis`

Используется в: [`variable.rotate_vector_around_axis`](actions/variable.md#variablerotate_vector_around_axis)

| Вариант | Название |
|:--|:--|
| `X` | Координата X |
| `Y` | Координата Y |
| `Z` | Координата Z |

## `enums.axolotl_type`

Используется в: [`entity.set_axolotl_type`](actions/entity.md#entityset_axolotl_type)

| Вариант | Название |
|:--|:--|
| `LUCY` | Лейкист |
| `WILD` | Коричневый |
| `GOLD` | Золотой |
| `CYAN` | Голубой |
| `BLUE` | Синий |

## `enums.baby`

Используется в: [`entity.set_baby`](actions/entity.md#entityset_baby)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.base_match`

Используется в: [`world.add_custom_smithing_transform_recipe`](actions/world.md#worldadd_custom_smithing_transform_recipe), [`world.add_custom_smithing_trim_recipe`](actions/world.md#worldadd_custom_smithing_trim_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.base_plate`

Используется в: [`entity.set_armor_stand_parts`](actions/entity.md#entityset_armor_stand_parts), [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `ENABLE` | Включить |
| `DISABLE` | Выключить |
| `DONT_CHANGE` | Не изменять |
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.billboard_type`

Используется в: [`entity.set_display_billboard`](actions/entity.md#entityset_display_billboard)

| Вариант | Название |
|:--|:--|
| `FIXED` | Фиксированный |
| `VERTICAL` | Фиксированный по вертикали |
| `HORIZONTAL` | Фиксированный по горизонтали |
| `CENTER` | Всегда повёрнут к игроку |

## `enums.biome`

Используется в: [`entity.set_villager_biome`](actions/entity.md#entityset_villager_biome)

| Вариант | Название |
|:--|:--|
| `DESERT` | Пустынный |
| `JUNGLE` | Джунгли |
| `PLAINS` | Равнины |
| `SAVANNA` | Саванна |
| `SNOW` | Снежный |
| `SWAMP` | Болото |
| `TAIGA` | Тайга |

## `enums.block_face`

Используется в: [`variable.location_relative`](actions/variable.md#variablelocation_relative), [`world.spawn_item_frame`](actions/world.md#worldspawn_item_frame), [`world.spawn_painting`](actions/world.md#worldspawn_painting)

| Вариант | Название |
|:--|:--|
| `NORTH` | Север |
| `EAST` | Восток |
| `SOUTH` | Юг |
| `WEST` | Запад |
| `UP` | Верх |
| `DOWN` | Низ |
| `NORTH_EAST` | Северо-восток |
| `NORTH_WEST` | Северо-запад |
| `SOUTH_EAST` | Юго-восток |
| `SOUTH_WEST` | Юго-запад |

## `enums.body_color`

Используется в: [`entity.set_tropical_fish_pattern`](actions/entity.md#entityset_tropical_fish_pattern)

| Вариант | Название |
|:--|:--|
| `WHITE` | Белый |
| `ORANGE` | Оранжевый |
| `MAGENTA` | Пурпурный |
| `LIGHT_BLUE` | Голубой |
| `YELLOW` | Жёлтый |
| `LIME` | Лаймовый |
| `PINK` | Розовый |
| `GRAY` | Серый |
| `LIGHT_GRAY` | Светло-серый |
| `CYAN` | Бирюзовый |
| `PURPLE` | Фиолетовый |
| `BLUE` | Синий |
| `BROWN` | Коричневый |
| `GREEN` | Зелёный |
| `RED` | Красный |
| `BLACK` | Чёрный |
| `DO_NOT_CHANGE` | Не изменять |

## `enums.body_part`

Используется в: [`entity.set_armor_stand_pose`](actions/entity.md#entityset_armor_stand_pose)

| Вариант | Название |
|:--|:--|
| `HEAD` | Голова |
| `BODY` | Тело |
| `LEFT_ARM` | Левая рука |
| `RIGHT_ARM` | Правая рука |
| `LEFT_LEG` | Левая нога |
| `RIGHT_LEG` | Правая нога |

## `enums.bold`

Используется в: [`variable.set_component_decorations`](actions/variable.md#variableset_component_decorations)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не установлено |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.border_handling`

Используется в: [`variable.location_in_range`](actions/variable.md#variablelocation_in_range)

| Вариант | Название |
|:--|:--|
| `EXACT` | Точные координаты |
| `BLOCK` | Округление до координат блока |
| `FULL_BLOCK_RANGE` | Округление до мин. и макс. угла блоков |

## `enums.break_blocks`

Используется в: [`world.create_explosion`](actions/world.md#worldcreate_explosion)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.button_type`

Используется в: [`world.add_dialog_button`](actions/world.md#worldadd_dialog_button)

| Вариант | Название |
|:--|:--|
| `ID` | Кастомный клик с ID из значения |
| `SUGGEST_TEXT` | Вставить значение в чат |
| `OPEN_URL` | Открыть ссылку из значения |
| `COPY_TO_CLIPBOARD` | Скопировать значение |
| `OPEN_DIALOG` | Открыть диалоговое окно с ID из значения |

## `enums.bypass_cost`

Используется в: [`world.set_event_anvil_repair_cost`](actions/world.md#worldset_event_anvil_repair_cost)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.can_always_eat`

Используется в: [`variable.set_item_food_properties`](actions/variable.md#variableset_item_food_properties)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.can_float`

Используется в: [`entity.set_pathfinder_settings`](actions/entity.md#entityset_pathfinder_settings)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не задано |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.can_mob_pickup`

Используется в: [`entity.set_pickup`](actions/entity.md#entityset_pickup), [`world.spawn_item`](actions/world.md#worldspawn_item)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включён |
| `FALSE` | Отключен |

## `enums.can_open_door`

Используется в: [`entity.set_pathfinder_settings`](actions/entity.md#entityset_pathfinder_settings)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не задано |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.can_pass_door`

Используется в: [`entity.set_pathfinder_settings`](actions/entity.md#entityset_pathfinder_settings)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не задано |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.can_player_pickup`

Используется в: [`entity.set_pickup`](actions/entity.md#entityset_pickup), [`world.spawn_item`](actions/world.md#worldspawn_item)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включён |
| `FALSE` | Отключен |

## `enums.can_sprint`

Используется в: [`variable.set_item_use_effects`](actions/variable.md#variableset_item_use_effects)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.can_summon`

Используется в: [`world.set_sculk_shrieker_can_summon`](actions/world.md#worldset_sculk_shrieker_can_summon)

| Вариант | Название |
|:--|:--|
| `TRUE` | Может призывать |
| `FALSE` | Не может призывать |

## `enums.cannon_eq`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.cape`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.carrying`

Используется в: [`entity.set_carrying_chest`](actions/entity.md#entityset_carrying_chest)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.case_type`

Используется в: [`variable.text_case`](actions/variable.md#variabletext_case)

| Вариант | Название |
|:--|:--|
| `UPPER` | Верхний |
| `LOWER` | Нижний |
| `PROPER` | Первый символ каждого слова |
| `INVERT` | Инвертировать |
| `RANDOM` | Случайный |

## `enums.cat_type`

Используется в: [`entity.set_cat_type`](actions/entity.md#entityset_cat_type)

| Вариант | Название |
|:--|:--|
| `TABBY` | Полосатая |
| `BLACK` | Чёрно-белая |
| `RED` | Рыжая |
| `SIAMESE` | Сиамская |
| `BRITISH_SHORTHAIR` | Британская короткошёрстная |
| `CALICO` | Ситцевая |
| `PERSIAN` | Персидская |
| `RAGDOLL` | Тряпичная |
| `WHITE` | Белая |
| `JELLIE` | Бело-серая |
| `ALL_BLACK` | Чёрная |

## `enums.category`

Используется в: [`world.add_custom_cooking_recipe`](actions/world.md#worldadd_custom_cooking_recipe), [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe), [`world.add_custom_transmute_recipe`](actions/world.md#worldadd_custom_transmute_recipe)

| Вариант | Название |
|:--|:--|
| `FOOD` | Еда |
| `BLOCKS` | Блоки |
| `MISC` | Разное |
| `BUILDING` | Строительство |
| `REDSTONE` | Редстоун |
| `EQUIPMENT` | Снаряжение |

## `enums.cause`

Используется в: [`world.damage_cause_equals`](actions/world.md#worlddamage_cause_equals), [`world.ignite_cause_equals`](actions/world.md#worldignite_cause_equals)

| Вариант | Название |
|:--|:--|
| `KILL` | Команда |
| `WORLD_BORDER` | Граница мира |
| `CONTACT` | Контакт |
| `ENTITY_ATTACK` | Атака сущности |
| `ENTITY_SWEEP_ATTACK` | Обширная атака сущности |
| `PROJECTILE` | Снаряд |
| `SUFFOCATION` | Удушение |
| `FALL` | Падение |
| `FIRE` | Прямой огонь |
| `FIRE_TICK` | Горение |
| `MELTING` | Таяние |
| `LAVA` | Лава |
| `DROWNING` | Утопление |
| `BLOCK_EXPLOSION` | Взрыв блока |
| `ENTITY_EXPLOSION` | Взрыв сущности |
| `VOID` | Бездна |
| `LIGHTNING` | Молния |
| `SUICIDE` | Суицид (грех) |
| `STARVATION` | Голод |
| `POISON` | Отравление |
| `MAGIC` | Магия |
| `WITHER` | Иссушение |
| `FALLING_BLOCK` | Падающий блок |
| `THORNS` | Шипы |
| `DRAGON_BREATH` | Дыхание дракона |
| `FLY_INTO_WALL` | Кинетическая энергия |
| `HOT_FLOOR` | Магма |
| `CAMPFIRE` | Костёр |
| `CRAMMING` | Толпёжка |
| `DRYOUT` | Высыхание |
| `FREEZE` | Замерзание |
| `SONIC_BOOM` | Взрывная волна |
| `CUSTOM` | Кастомный |
| `FLINT_AND_STEEL` | Зажигалка |
| `SPREAD` | Распространение огня |
| `FIREBALL` | Огненный шар |
| `ENDER_CRYSTAL` | Кристалл Энда |
| `EXPLOSION` | Взрыв |
| `ARROW` | Стрела |

## `enums.celebrating`

Используется в: [`entity.set_celebrating`](actions/entity.md#entityset_celebrating)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.change_rotation`

Используется в: [`repeat.adjacently`](actions/repeat.md#repeatadjacently)

| Вариант | Название |
|:--|:--|
| `TRUE` | Поворачивать |
| `FALSE` | Не поворачивать |

## `enums.charged`

Используется в: [`entity.set_creeper_charge`](actions/entity.md#entityset_creeper_charge)

| Вариант | Название |
|:--|:--|
| `TRUE` | Заряжен |
| `FALSE` | Не заряжен |

## `enums.charging`

Используется в: [`entity.set_piglin_charging_crossbow`](actions/entity.md#entityset_piglin_charging_crossbow), [`entity.set_vex_charging`](actions/entity.md#entityset_vex_charging)

| Вариант | Название |
|:--|:--|
| `TRUE` | Заряжает |
| `FALSE` | Не заряжает |

## `enums.chars_type`

Используется в: [`variable.text_to_chars`](actions/variable.md#variabletext_to_chars)

| Вариант | Название |
|:--|:--|
| `CHARS` | Символы (UTF-16) |
| `CODES` | Коды символов (UTF-16) |
| `CODEPOINTS_CHARS` | Символы (Unicode) |
| `CODEPOINTS` | Кодовые точки (Unicode) |

## `enums.charset`

Используется в: [`variable.bytes_to_text`](actions/variable.md#variablebytes_to_text), [`variable.text_to_bytes`](actions/variable.md#variabletext_to_bytes)

| Вариант | Название |
|:--|:--|
| `UTF_16` | UTF-16 |
| `UTF_8` | UTF-8 |
| `ASCII` | ASCII |

## `enums.check_mode`

Используется в: [`entity.has_potion_effect`](actions/entity.md#entityhas_potion_effect), [`player.has_item`](actions/player.md#playerhas_item), [`player.has_potion_effect`](actions/player.md#playerhas_potion_effect), [`player.has_room_for_item`](actions/player.md#playerhas_room_for_item), [`player.is_wearing_item`](actions/player.md#playeris_wearing_item), [`player.item_group_is_not_on_cooldown`](actions/player.md#playeritem_group_is_not_on_cooldown), [`player.item_is_not_on_cooldown`](actions/player.md#playeritem_is_not_on_cooldown), [`variable.list_contains_value`](actions/variable.md#variablelist_contains_value), [`variable.map_has_key`](actions/variable.md#variablemap_has_key), [`world.container_has`](actions/world.md#worldcontainer_has), [`world.container_has_room_for_item`](actions/world.md#worldcontainer_has_room_for_item), [`world.has_entity`](actions/world.md#worldhas_entity), [`world.has_player`](actions/world.md#worldhas_player), [`world.sign_contains`](actions/world.md#worldsign_contains)

| Вариант | Название |
|:--|:--|
| `ANY` | Любой эффект |
| `ALL` | Все эффекты |
| `CONTAINS` | Сравнение по содержанию |
| `EQUALS` | Полное сравнение |

## `enums.check_side`

Используется в: [`variable.get_sign_text`](actions/variable.md#variableget_sign_text), [`world.sign_contains`](actions/world.md#worldsign_contains)

| Вариант | Название |
|:--|:--|
| `ANY` | Любая |
| `FRONT` | Передняя |
| `BACK` | Задняя |
| `ALL` | Все |

## `enums.check_type`

Используется в: [`entity.collides_with_entity`](actions/entity.md#entitycollides_with_entity), [`entity.in_area`](actions/entity.md#entityin_area), [`player.collides_with_entity`](actions/player.md#playercollides_with_entity), [`player.in_area`](actions/player.md#playerin_area), [`variable.range_intersects_range`](actions/variable.md#variablerange_intersects_range)

| Вариант | Название |
|:--|:--|
| `OVERLAPS` | Пересекается |
| `CONTAINS` | Содержит |

## `enums.checked_slots`

Используется в: [`player.has_room_for_item`](actions/player.md#playerhas_room_for_item)

| Вариант | Название |
|:--|:--|
| `ENTIRE_INVENTORY` | Весь инвентарь |
| `MAIN_INVENTORY` | Главный инвентарь |
| `UPPER_INVENTORY` | Верхний инвентарь |
| `HOTBAR` | Хот-бар |
| `ARMOR` | Броня |

## `enums.clear_mode`

Используется в: [`player.clear_inventory`](actions/player.md#playerclear_inventory)

| Вариант | Название |
|:--|:--|
| `ENTIRE` | Весь инвентарь |
| `MAIN` | Главный инвентарь |
| `UPPER` | Верхний инвентарь |
| `HOTBAR` | Хот-бар |
| `ARMOR` | Броня |

## `enums.click_action`

Используется в: [`variable.set_component_click`](actions/variable.md#variableset_component_click)

| Вариант | Название |
|:--|:--|
| `COPY_TO_CLIPBOARD` | Скопировать в буфер обмена |
| `SUGGEST_COMMAND` | Предложить сообщение |
| `OPEN_URL` | Открыть ссылку |
| `CHANGE_PAGE` | Изменить страницу книги |

## `enums.close_with_escape`

Используется в: [`world.create_dialog`](actions/world.md#worldcreate_dialog)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.codec`

Используется в: [`variable.code_bytes`](actions/variable.md#variablecode_bytes)

| Вариант | Название |
|:--|:--|
| `BASE64_ENCODE` | Кодирование в Base64 |
| `BASE64_DECODE` | Раскодирование из Base64 |
| `ZLIB_COMPRESS` | Сжатие в zlib |
| `ZLIB_DECOMPRESS` | Разжатие из zlib |

## `enums.collidable`

Используется в: [`entity.set_collidable`](actions/entity.md#entityset_collidable), [`player.set_collidable`](actions/player.md#playerset_collidable)

| Вариант | Название |
|:--|:--|
| `TRUE` | Сталкивается с другими сущностями |
| `FALSE` | Не сталкивается с другими сущностями |

## `enums.collision_mode`

Используется в: [`variable.raycast_result`](actions/variable.md#variableraycast_result)

| Вариант | Название |
|:--|:--|
| `ONLY_BLOCKS` | Только с блоками |
| `BLOCKS_AND_ENTITIES` | С блоками и сущностями |
| `ONLY_ENTITIES` | Только с сущностями |

## `enums.color`

Используется в: [`entity.set_dye_color`](actions/entity.md#entityset_dye_color), [`player.display_end_gateway_beam`](actions/player.md#playerdisplay_end_gateway_beam), [`player.set_boss_bar`](actions/player.md#playerset_boss_bar), [`player.set_entity_glowing`](actions/player.md#playerset_entity_glowing)

| Вариант | Название |
|:--|:--|
| `WHITE` | Белый |
| `ORANGE` | Оранжевый |
| `MAGENTA` | Пурпурный |
| `LIGHT_BLUE` | Голубой |
| `YELLOW` | Жёлтый |
| `LIME` | Лаймовый |
| `PINK` | Розовый |
| `GRAY` | Серый |
| `LIGHT_GRAY` | Светло-серый |
| `CYAN` | Бирюзовый |
| `PURPLE` | Фиолетовый |
| `BLUE` | Синий |
| `BROWN` | Коричневый |
| `GREEN` | Зелёный |
| `RED` | Красный |
| `BLACK` | Чёрный |
| `LIGHT_PURPLE` | Светло-фиолетовый |
| `DARK_PURPLE` | Тёмно-фиолетовый |
| `DARK_GRAY` | Серый |
| `DARK_RED` | Тёмно-красный |
| `GOLD` | Золотой |
| `DARK_GREEN` | Тёмно-зелёный |
| `DARK_AQUA` | Бирюзовый |
| `AQUA` | Светло-синий |
| `DARK_BLUE` | Тёмно-синий |

## `enums.color_channels`

Используется в: [`variable.get_color_channels`](actions/variable.md#variableget_color_channels)

| Вариант | Название |
|:--|:--|
| `RGB` | RGB |
| `HSB` | HSB |
| `HSL` | HSL |

## `enums.color_type`

Используется в: [`variable.get_particle_color`](actions/variable.md#variableget_particle_color), [`variable.set_particle_color`](actions/variable.md#variableset_particle_color)

| Вариант | Название |
|:--|:--|
| `COLOR` | Обычный цвет |
| `TO_COLOR` | Цвет перехода |

## `enums.comments`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.compare_mode`

Используется в: [`entity.is_riding_entity`](actions/entity.md#entityis_riding_entity), [`player.is_riding_entity`](actions/player.md#playeris_riding_entity), [`select.filter_by_distance`](actions/select.md#selectfilter_by_distance), [`variable.find_nearest_location`](actions/variable.md#variablefind_nearest_location)

| Вариант | Название |
|:--|:--|
| `TYPE` | Тип существа |
| `NAME_OR_UUID` | Имя или UUID |
| `NEAREST` | Ближайшие цели |
| `FARTHEST` | Дальние цели |

## `enums.compare_type`

Используется в: [`entity.has_custom_tag`](actions/entity.md#entityhas_custom_tag), [`player.has_custom_recipe_discovered`](actions/player.md#playerhas_custom_recipe_discovered), [`variable.equals`](actions/variable.md#variableequals), [`variable.exists`](actions/variable.md#variableexists), [`variable.is_type`](actions/variable.md#variableis_type), [`variable.item_has_tag`](actions/variable.md#variableitem_has_tag), [`variable.list_is_empty`](actions/variable.md#variablelist_is_empty), [`variable.multiple_equals`](actions/variable.md#variablemultiple_equals), [`variable.not_equals`](actions/variable.md#variablenot_equals), [`world.chunk_has_custom_tag`](actions/world.md#worldchunk_has_custom_tag), [`world.has_custom_recipe`](actions/world.md#worldhas_custom_recipe), [`world.tile_block_has_custom_tag`](actions/world.md#worldtile_block_has_custom_tag)

| Вариант | Название |
|:--|:--|
| `EQUALS` | Точное соответствие |
| `CONTAINS` | Содержит |
| `STARTS_WITH` | Начинается на |
| `ENDS_WITH` | Заканчивается на |
| `ANY` | Любой рецепт |
| `ALL` | Все рецепты |

## `enums.comparison_mode`

Используется в: [`player.cursor_item_equals`](actions/player.md#playercursor_item_equals), [`player.has_item`](actions/player.md#playerhas_item), [`player.has_item_at_least`](actions/player.md#playerhas_item_at_least), [`player.has_item_in_slot`](actions/player.md#playerhas_item_in_slot), [`player.inventory_menu_slot_equals`](actions/player.md#playerinventory_menu_slot_equals), [`player.is_holding`](actions/player.md#playeris_holding), [`player.is_using_item`](actions/player.md#playeris_using_item), [`player.is_wearing_item`](actions/player.md#playeris_wearing_item), [`variable.item_equals`](actions/variable.md#variableitem_equals), [`world.container_has`](actions/world.md#worldcontainer_has), [`world.event_item_equals`](actions/world.md#worldevent_item_equals)

| Вариант | Название |
|:--|:--|
| `EXACTLY` | Полное сравнение |
| `IGNORE_STACK_SIZE` | Игнорировать только количество |
| `IGNORE_DURABILITY_AND_STACK_SIZE` | Игнорировать количество и прочность |
| `TYPE_ONLY` | Только тип предмета |

## `enums.consider_blocks`

Используется в: [`select.filter_by_raycast`](actions/select.md#selectfilter_by_raycast)

| Вариант | Название |
|:--|:--|
| `TRUE` | Учитывать |
| `FALSE` | Не учитывать |

## `enums.content_type`

Используется в: [`world.send_web_request`](actions/world.md#worldsend_web_request)

| Вариант | Название |
|:--|:--|
| `TEXT_PLAIN` | Обычный текст (text/plain) |
| `APPLICATION_JSON` | JSON (application/json) |

## `enums.coordinates_mode`

Используется в: [`variable.align_location`](actions/variable.md#variablealign_location), [`variable.clamp_location`](actions/variable.md#variableclamp_location)

| Вариант | Название |
|:--|:--|
| `ALL` | Все координаты |
| `X_Z` | Координаты X и Z |
| `Y` | Координата Y |
| `XYZ` | Все координаты |
| `XZ` | Координаты X и Z |

## `enums.copy_data_components`

Используется в: [`world.add_custom_smithing_transform_recipe`](actions/world.md#worldadd_custom_smithing_transform_recipe), [`world.add_custom_smithing_trim_recipe`](actions/world.md#worldadd_custom_smithing_trim_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.copy_entity`

Используется в: [`world.clone_region`](actions/world.md#worldclone_region)

| Вариант | Название |
|:--|:--|
| `TRUE` | Клонировать |
| `FALSE` | Не клонировать |

## `enums.cow_type`

Используется в: [`entity.set_mushroom_cow_type`](actions/entity.md#entityset_mushroom_cow_type)

| Вариант | Название |
|:--|:--|
| `RED` | Красная |
| `BROWN` | Коричневая |

## `enums.damage_state`

Используется в: [`world.set_event_anvil_damage_state`](actions/world.md#worldset_event_anvil_damage_state)

| Вариант | Название |
|:--|:--|
| `FULL` | Целая (full) |
| `CHIPPED` | Сколотая (chipped) |
| `DAMAGED` | Повреждённая (damaged) |
| `BROKEN` | Сломанная (broken) |

## `enums.damage_type`

Используется в: [`entity.play_damage_animation`](actions/entity.md#entityplay_damage_animation)

| Вариант | Название |
|:--|:--|
| `DAMAGE` | Обычный |
| `CRITICAL_DAMAGE` | Критический |
| `MAGICAL_DAMAGE` | Магический |

## `enums.dance`

Используется в: [`entity.set_allay_dancing`](actions/entity.md#entityset_allay_dancing)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.dashing`

Используется в: [`entity.set_camel_dashing`](actions/entity.md#entityset_camel_dashing)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.deals_knockback`

Используется в: [`variable.set_item_piercing_weapon`](actions/variable.md#variableset_item_piercing_weapon)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.death_drops`

Используется в: [`player.set_death_drops`](actions/player.md#playerset_death_drops)

| Вариант | Название |
|:--|:--|
| `TRUE` | Выпадают |
| `FALSE` | Не выпадают |

## `enums.deep`

Используется в: [`variable.flatten_list`](actions/variable.md#variableflatten_list)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.default_visible`

Используется в: [`entity.set_default_visible`](actions/entity.md#entityset_default_visible), [`player.set_default_visible`](actions/player.md#playerset_default_visible)

| Вариант | Название |
|:--|:--|
| `TRUE` | Видимый |
| `FALSE` | Невидимый |

## `enums.despawning`

Используется в: [`entity.set_despawning`](actions/entity.md#entityset_despawning)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.difficulty`

Используется в: [`world.set_world_difficulty`](actions/world.md#worldset_world_difficulty)

| Вариант | Название |
|:--|:--|
| `PEACEFUL` | Мирная |
| `EASY` | Лёгкая |
| `NORMAL` | Нормальная |
| `HARD` | Сложная |

## `enums.digging`

Используется в: [`entity.set_warden_digging`](actions/entity.md#entityset_warden_digging)

| Вариант | Название |
|:--|:--|
| `EMERGE` | Появление |
| `DIG_DOWN` | Закапывание |

## `enums.direction`

Используется в: [`player.display_bell_ring`](actions/player.md#playerdisplay_bell_ring), [`variable.shift_location_in_direction`](actions/variable.md#variableshift_location_in_direction)

| Вариант | Название |
|:--|:--|
| `DOWN` | Вниз (down) |
| `NORTH` | Север (north) |
| `SOUTH` | Юг (south) |
| `WEST` | Запад (west) |
| `EAST` | Восток (east) |
| `FORWARD` | Вперёд/Назад |
| `UPWARD` | Вверх/Вниз |
| `SIDEWAYS` | Вправо/Влево |

## `enums.disguise`

Используется в: [`player.mimic_disguise_from_entity`](actions/player.md#playermimic_disguise_from_entity)

| Вариант | Название |
|:--|:--|
| `ALL` | Все |
| `EVERYONE_BUT_NOT_SELF` | Все, кроме игрока |
| `ONLY_SELF` | Только игрок |

## `enums.dismount`

Используется в: [`player.randomized_teleport`](actions/player.md#playerrandomized_teleport), [`player.teleport`](actions/player.md#playerteleport)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.dismounts`

Используется в: [`variable.set_item_piercing_weapon`](actions/variable.md#variableset_item_piercing_weapon)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.display_model_type`

Используется в: [`entity.set_item_display_model_type`](actions/entity.md#entityset_item_display_model_type)

| Вариант | Название |
|:--|:--|
| `NONE` | Стандартный |
| `THIRDPERSON_LEFTHAND` | Левая рука от третьего лица |
| `THIRDPERSON_RIGHTHAND` | Правая рука от третьего лица |
| `FIRSTPERSON_LEFTHAND` | Левая рука от первого лица |
| `FIRSTPERSON_RIGHTHAND` | Правая рука от первого лица |
| `HEAD` | Голова |
| `GUI` | Инвентарь |
| `GROUND` | На земле |
| `FIXED` | Фиксированный |

## `enums.distance_type`

Используется в: [`variable.find_nearest_location`](actions/variable.md#variablefind_nearest_location)

| Вариант | Название |
|:--|:--|
| `XYZ` | В объёме |
| `XZ` | В плоскости |
| `Y` | По высоте (Y) |

## `enums.distribution`

Используется в: [`variable.gaussian_distribution`](actions/variable.md#variablegaussian_distribution)

| Вариант | Название |
|:--|:--|
| `NORMAL` | Полное отклонение |
| `FOLDER_NORMAL` | Отклонение только в сторону >= μ |

## `enums.division_mode`

Используется в: [`variable.divide`](actions/variable.md#variabledivide)

| Вариант | Название |
|:--|:--|
| `DEFAULT` | Без округления |
| `ROUND_TO_INT` | Обычное округление |
| `FLOOR` | Округлить до меньшего |
| `CEIL` | Округлить до большего |

## `enums.dot_matches_all`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.drop_exp`

Используется в: [`world.break_block`](actions/world.md#worldbreak_block)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.drops`

Используется в: [`entity.set_death_drops`](actions/entity.md#entityset_death_drops)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.durability_type`

Используется в: [`variable.get_item_durability`](actions/variable.md#variableget_item_durability), [`variable.set_item_durability`](actions/variable.md#variableset_item_durability)

| Вариант | Название |
|:--|:--|
| `DAMAGE` | Потраченная прочность |
| `DAMAGE_PERCENTAGE` | Процент потраченной прочности |
| `REMAINING` | Оставшаяся прочность |
| `REMAINING_PERCENTAGE` | Остаточный процент прочности |
| `MAXIMUM` | Максимальная прочность |
| `MAX_DAMAGE` | Максимальная прочность |

## `enums.duration`

Используется в: [`controller.measure_time`](actions/controller.md#controllermeasure_time)

| Вариант | Название |
|:--|:--|
| `NANOSECONDS` | Наносекунды |
| `MICROSECONDS` | Микросекунды |
| `MILLISECONDS` | Миллисекунды |

## `enums.easing`

Используется в: [`variable.lerp_number`](actions/variable.md#variablelerp_number)

| Вариант | Название |
|:--|:--|
| `NONE` | Без плавности |
| `EASE_IN_SINE` | Синусоидальное ускорение |
| `EASE_OUT_SINE` | Синусоидальное замедление |
| `EASE_IN_OUT_SINE` | Синусоидальное ускорение и замедление |
| `EASE_IN_QUAD` | Квадратичное ускорение |
| `EASE_OUT_QUAD` | Квадратичное замедление |
| `EASE_IN_OUT_QUAD` | Квадратичное ускорение и замедление |
| `EASE_IN_CUBIC` | Кубическое ускорение |
| `EASE_OUT_CUBIC` | Кубическое замедление |
| `EASE_IN_OUT_CUBIC` | Кубическое ускорение и замедление |
| `EASE_IN_EXPO` | Экспоненциальное ускорение |
| `EASE_OUT_EXPO` | Экспоненциальное замедление |
| `EASE_IN_OUT_EXPO` | Экспоненциальное ускорение и замедление |
| `EASE_IN_CIRC` | Круговое ускорение |
| `EASE_OUT_CIRC` | Круговое замедление |
| `EASE_IN_OUT_CIRC` | Круговое ускорение и замедление |
| `EASE_IN_BACK` | Ускорение с отскоком назад |
| `EASE_OUT_BACK` | Замедление с перелётом |
| `EASE_IN_OUT_BACK` | Ускорение и замедление с отскоком |
| `EASE_IN_ELASTIC` | Ускорение с упругостью |
| `EASE_OUT_ELASTIC` | Замедление с упругостью |
| `EASE_IN_OUT_ELASTIC` | Ускорение и замедление с упругостью |
| `EASE_IN_BOUNCE` | Ускорение с отскоками |
| `EASE_OUT_BOUNCE` | Замедление с отскоками |
| `EASE_IN_OUT_BOUNCE` | Ускорение и замедление с отскоками |

## `enums.enable`

Используется в: [`entity.use_item`](actions/entity.md#entityuse_item), [`world.set_block_drops_enabled`](actions/world.md#worldset_block_drops_enabled)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.enable_distance`

Используется в: [`variable.voronoi_noise_3d`](actions/variable.md#variablevoronoi_noise_3d)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.enable_see_through`

Используется в: [`entity.set_text_display_see_through`](actions/entity.md#entityset_text_display_see_through)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.enable_text_shadow`

Используется в: [`entity.set_text_display_text_shadow`](actions/entity.md#entityset_text_display_text_shadow)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.enchantment_type`

Используется в: [`variable.add_item_enchantment`](actions/variable.md#variableadd_item_enchantment), [`variable.get_item_enchantment`](actions/variable.md#variableget_item_enchantment), [`variable.get_item_enchantments`](actions/variable.md#variableget_item_enchantments), [`variable.item_has_enchantment`](actions/variable.md#variableitem_has_enchantment), [`variable.remove_enchantment`](actions/variable.md#variableremove_enchantment), [`variable.set_item_enchantments`](actions/variable.md#variableset_item_enchantments)

| Вариант | Название |
|:--|:--|
| `NORMAL` | Нормальное |
| `STORED` | Хранящийся |
| `BOTH` | Любой тип |

## `enums.end_of_lifespan`

Используется в: [`world.spawn_eye_of_ender`](actions/world.md#worldspawn_eye_of_ender)

| Вариант | Название |
|:--|:--|
| `DROP` | Выпасть предметом |
| `SHATTER` | Расколоться |
| `RANDOM` | Случайно |

## `enums.equipment`

Используется в: [`player.start_using_item`](actions/player.md#playerstart_using_item)

| Вариант | Название |
|:--|:--|
| `MAIN_HAND` | Основная рука |
| `OFF_HAND` | Второстепенная рука |

## `enums.exact`

Используется в: [`player.has_privilege`](actions/player.md#playerhas_privilege)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.experience_reward`

Используется в: [`entity.set_merchant_recipe`](actions/entity.md#entityset_merchant_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.facing`

Используется в: [`entity.set_hanging_facing_location`](actions/entity.md#entityset_hanging_facing_location)

| Вариант | Название |
|:--|:--|
| `NORTH` | Север |
| `EAST` | Восток |
| `SOUTH` | Юг |
| `WEST` | Запад |
| `UP` | Верх |
| `DOWN` | Низ |

## `enums.fetch_mode`

Используется в: [`variable.get_item_nbt_tags`](actions/variable.md#variableget_item_nbt_tags)

| Вариант | Название |
|:--|:--|
| `ALL` | Все |
| `CUSTOM_DATA` | Кастомные теги |

## `enums.find_mode`

Используется в: [`variable.get_map_keys_by_value`](actions/variable.md#variableget_map_keys_by_value)

| Вариант | Название |
|:--|:--|
| `FIRST` | С начала (получает первый ключ) |
| `LAST` | С конца (получает последний ключ) |
| `ALL` | Все (получает список всех ключей) |

## `enums.fire`

Используется в: [`world.create_explosion`](actions/world.md#worldcreate_explosion)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.first`

Используется в: [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text), [`variable.replace_text`](actions/variable.md#variablereplace_text)

| Вариант | Название |
|:--|:--|
| `ANY` | Заменить все совпадения |
| `FIRST` | Заменить только первое совпадение |

## `enums.fixed`

Используется в: [`world.spawn_item_frame`](actions/world.md#worldspawn_item_frame)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.flight_mode`

Используется в: [`player.set_gamemode`](actions/player.md#playerset_gamemode)

| Вариант | Название |
|:--|:--|
| `RESPECT_GAMEMODE` | Учитывать режим игры |
| `KEEP_ORIGINAL` | Оставить изначальный |

## `enums.fluid_collision_mode`

Используется в: [`select.filter_by_raycast`](actions/select.md#selectfilter_by_raycast), [`variable.ray_trace_result`](actions/variable.md#variableray_trace_result), [`variable.raycast_result`](actions/variable.md#variableraycast_result)

| Вариант | Название |
|:--|:--|
| `NEVER` | Полностью игнорировать |
| `SOURCE_ONLY` | Учитывать только источник жидкости |
| `ALWAYS` | Не игнорировать |

## `enums.fluid_mode`

Используется в: [`player.is_looking_at_block`](actions/player.md#playeris_looking_at_block)

| Вариант | Название |
|:--|:--|
| `NEVER` | Игнорировать жидкости |
| `SOURCE_ONLY` | Только источники жидкостей |
| `ALWAYS` | Все виды жидкостей |

## `enums.force`

Используется в: [`entity.set_hanging_facing_location`](actions/entity.md#entityset_hanging_facing_location), [`entity.set_painting_art`](actions/entity.md#entityset_painting_art)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.format`

Используется в: [`variable.format_timestamp`](actions/variable.md#variableformat_timestamp), [`world.set_scoreboard_line`](actions/world.md#worldset_scoreboard_line), [`world.set_scoreboard_line_format`](actions/world.md#worldset_scoreboard_line_format), [`world.set_scoreboard_number_format`](actions/world.md#worldset_scoreboard_number_format)

| Вариант | Название |
|:--|:--|
| `BLANK` | Пустое |
| `FIXED` | Текстовое |
| `STYLED` | Стиль |
| `RESET` | Обычное |
| `CUSTOM` | Настраиваемое |
| `DD_MM_YYYY_HH_MM_S` | 01/01/1970 00:00:00 (dd_mm_yyyy_hh_mm_s) |
| `DD_MM_YYYY` | 01/01/1970 (dd_mm_yyyy) |
| `YYYY_MM_DD_HH_MM_S` | 1970/01/01 00:00:00 (yyyy_mm_dd_hh_mm_s) |
| `YYYY_MM_DD` | 1970/01/01 (yyyy_mm_dd) |
| `EEE_D_MMMM` | Thu, 01 January (eee_d_mmmm) |
| `EEE_MMMM_D` | Thu, January 01 (eee_mmmm_d) |
| `EEEE` | Thursday (eeee) |
| `HH_MM_SS` | 00:00:00 (hh_mm_ss) |
| `H_MM_A` | 00:00 AM (h_mm_a) |
| `H_H_M_M_S_S` | 00h00m00s (h_h_m_m_s_s) |
| `S_S` | 00.00 (s_s) |

## `enums.fox_type`

Используется в: [`entity.set_fox_type`](actions/entity.md#entityset_fox_type)

| Вариант | Название |
|:--|:--|
| `RED` | Стандартный |
| `SNOW` | Зимний |

## `enums.frame`

Используется в: [`player.add_advancement`](actions/player.md#playeradd_advancement), [`player.send_advancement`](actions/player.md#playersend_advancement)

| Вариант | Название |
|:--|:--|
| `TASK` | Обычное достижение |
| `CHALLENGE` | Испытание |
| `GOAL` | Цель |

## `enums.friction`

Используется в: [`entity.set_friction`](actions/entity.md#entityset_friction)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.frog_variant`

Используется в: [`entity.set_frog_type`](actions/entity.md#entityset_frog_type)

| Вариант | Название |
|:--|:--|
| `TEMPERATE` | Умеренный |
| `WARM` | Тёплый |
| `COLD` | Холодный |

## `enums.gamemode`

Используется в: [`player.gamemode_equals`](actions/player.md#playergamemode_equals), [`player.set_gamemode`](actions/player.md#playerset_gamemode), [`world.set_event_gamemode`](actions/world.md#worldset_event_gamemode)

| Вариант | Название |
|:--|:--|
| `SURVIVAL` | Выживание |
| `CREATIVE` | Творческий |
| `ADVENTURE` | Приключение |
| `SPECTATOR` | Наблюдатель |

## `enums.gamerule`

Используется в: [`world.set_world_gamerule`](actions/world.md#worldset_world_gamerule)

| Вариант | Название |
|:--|:--|
| `DISABLE_RAIDS` | Рейды (raids) |
| `DO_DAYLIGHT_CYCLE` | Смена дня и ночи (advance_time) |
| `DO_ENTITY_DROPS` | Выпадение предметов из сущностей (entity_drops) |
| `DO_FIRE_TICK` | Радиус распространения огня вокруг игроков (fire_spread_radius_around_player) |
| `DO_IMMEDIATE_RESPAWN` | Мгновенное возрождение (immediate_respawn) |
| `DO_INSOMNIA` | Появление фантомов (spawn_phantoms) |
| `DO_MOB_LOOT` | Выпадение добычи с мобов (mob_drops) |
| `DO_MOB_SPAWNING` | Появление мобов (spawn_mobs) |
| `DO_PATROL_SPAWNING` | Патрули Разбойников (spawn_patrols) |
| `DO_TILE_DROPS` | Выпадение блоков (block_drops) |
| `DO_TRADER_SPAWNING` | Странствующие торговцы (spawn_wandering_traders) |
| `DO_WEATHER_CYCLE` | Изменения погоды (advance_weather) |
| `DROWNING_DAMAGE` | Урон от утопления (drowning_damage) |
| `FALL_DAMAGE` | Урон от падения (fall_damage) |
| `FIRE_DAMAGE` | Урон от огня (fire_damage) |
| `FORGIVE_DEAD_PLAYERS` | Прощение умерших игроков (forgive_dead_players) |
| `KEEP_INVENTORY` | Сохранение инвентаря при смерти (keep_inventory) |
| `MOB_GRIEFING` | Разрушительные действия мобов (mob_griefing) |
| `PROJECTILES_CAN_BREAK_BLOCKS` | Снаряды могут разрушать блоки (projectiles_can_break_blocks) |
| `SHOW_DEATH_MESSAGES` | Сообщения о смерти (show_death_messages) |
| `NATURAL_REGENERATION` | Регенерация здоровья (natural_health_regeneration) |
| `UNIVERSAL_ANGER` | Слепая ярость (universal_anger) |
| `PLAYERS_SLEEPING_PERCENTAGE` | Процент спящих игроков (players_sleeping_percentage) |
| `REDUCED_DEBUG_INFO` | Сокращённый экран отладки (reduced_debug_info) |
| `FREEZE_DAMAGE` | Урон от замерзания (freeze_damage) |
| `RANDOM_TICK_SPEED` | Частота случайных тиков (random_tick_speed) |
| `MAX_ENTITY_CRAMMING` | Предел сущностей в одном блоке (max_entity_cramming) |
| `SPAWN_RADIUS` | Радиус возрождения (respawn_radius) |
| `LAVA_SOURCE_CONVERSION` | Возобновление источников лавы (lava_source_conversion) |
| `WATER_SOURCE_CONVERSION` | Возобновление источников воды (water_source_conversion) |
| `TNT_EXPLOSION_DROP_DECAY` | Потеря части добычи при взрыве динамита (tnt_explosion_drop_decay) |
| `BLOCK_EXPLOSION_DROP_DECAY` | Потеря части добычи при взрыве от взаимодействия с блоком (block_explosion_drop_decay) |
| `MOB_EXPLOSION_DROP_DECAY` | Потеря части добычи при взрыве от моба (mob_explosion_drop_decay) |
| `DO_LIMITED_CRAFTING` | Создание только по рецепту (limited_crafting) |
| `PLAYERS_NETHER_PORTAL_DEFAULT_DELAY` | Время прохождения портала Незера вне творческого режима (players_nether_portal_default_delay) |
| `PLAYERS_NETHER_PORTAL_CREATIVE_DELAY` | Время прохождения портала Незера в творческом режиме (players_nether_portal_creative_delay) |
| `SNOW_ACCUMULATION_HEIGHT` | Высота снежного покрова (max_snow_accumulation_height) |
| `DO_WARDEN_SPAWNING` | Появление Хранителей (spawn_wardens) |
| `ENDER_PEARLS_VANISH_ON_DEATH` | Исчезновение брошенных эндер-жемчугов при смерти (ender_pearls_vanish_on_death) |
| `DO_VINES_SPREAD` | Распространение лозы (spread_vines) |
| `TNT_EXPLODER` | Активация и взрыв динамита (tnt_explodes) |
| `LOCATOR_BAR` | Видимость локатора (locator_bar) |
| `SPAWN_MONSTERS` | Появление монстров (spawn_monsters) |
| `PVP` | PvP (pvp) |
| `SPAWNER_BLOCKS_WORK` | Работа спавнеров (spawner_blocks_work) |

## `enums.gene`

Используется в: [`entity.set_panda_gene`](actions/entity.md#entityset_panda_gene)

| Вариант | Название |
|:--|:--|
| `MAIN` | Главный ген |
| `HIDDEN` | Скрытый ген |
| `BOTH` | Оба гена |

## `enums.gene_type`

Используется в: [`entity.set_panda_gene`](actions/entity.md#entityset_panda_gene)

| Вариант | Название |
|:--|:--|
| `NORMAL` | Нормальный |
| `LAZY` | Ленивый |
| `WORRIED` | Тревожный |
| `PLAYFUL` | Игривый |
| `BROWN` | Коричневый |
| `WEAK` | Слабый |
| `AGGRESSIVE` | Агрессивный |

## `enums.get_group_by`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups)

| Вариант | Название |
|:--|:--|
| `INDEX` | Номеру |
| `NAME` | Имени |

## `enums.glider`

Используется в: [`variable.set_item_glider`](actions/variable.md#variableset_item_glider)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.glow`

Используется в: [`player.set_entity_glowing`](actions/player.md#playerset_entity_glowing)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.glowing`

Используется в: [`entity.set_glowing`](actions/entity.md#entityset_glowing), [`variable.set_item_glint_override`](actions/variable.md#variableset_item_glint_override), [`world.set_sign_text_color`](actions/world.md#worldset_sign_text_color), [`world.spawn_item_frame`](actions/world.md#worldspawn_item_frame)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |
| `NOT_SET` | По умолчанию |

## `enums.granted`

Используется в: [`player.add_advancement`](actions/player.md#playeradd_advancement), [`player.set_advancement_granted`](actions/player.md#playerset_advancement_granted)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.gravity`

Используется в: [`entity.set_gravity`](actions/entity.md#entityset_gravity), [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.growth_type`

Используется в: [`world.block_growth`](actions/world.md#worldblock_growth)

| Вариант | Название |
|:--|:--|
| `STAGE_NUMBER` | Номер стадии роста |
| `PERCENTAGE` | Процент роста |

## `enums.growth_unit`

Используется в: [`variable.get_block_growth`](actions/variable.md#variableget_block_growth)

| Вариант | Название |
|:--|:--|
| `GROWTH_STAGE` | Стадия роста |
| `GROWTH_PERCENTAGE` | Процент роста |

## `enums.hand`

Используется в: [`entity.set_mannequin_main_hand`](actions/entity.md#entityset_mannequin_main_hand), [`entity.use_item`](actions/entity.md#entityuse_item)

| Вариант | Название |
|:--|:--|
| `RIGHT` | Правая |
| `LEFT` | Левая |
| `MAIN_HAND` | Основная рука |
| `OFF_HAND` | Второстепенная рука |

## `enums.hand_slot`

Используется в: [`player.is_holding`](actions/player.md#playeris_holding)

| Вариант | Название |
|:--|:--|
| `EITHER_HAND` | Любая рука |
| `MAIN_HAND` | Главная рука |
| `OFF_HAND` | Второстепенная рука |

## `enums.hand_type`

Используется в: [`entity.swing_hand`](actions/entity.md#entityswing_hand), [`player.swing_hand`](actions/player.md#playerswing_hand)

| Вариант | Название |
|:--|:--|
| `MAIN` | Главная |
| `OFF` | Второстепенная |

## `enums.hardcore`

Используется в: [`world.set_hardcore`](actions/world.md#worldset_hardcore)

| Вариант | Название |
|:--|:--|
| `TRUE` |  |
| `FALSE` |  |

## `enums.hat`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts), [`variable.create_head_object_component`](actions/variable.md#variablecreate_head_object_component)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.heal`

Используется в: [`player.set_max_health`](actions/player.md#playerset_max_health)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.heal_cause`

Используется в: [`world.heal_cause_equals`](actions/world.md#worldheal_cause_equals)

| Вариант | Название |
|:--|:--|
| `REGEN` | Исцеление в мирном режиме |
| `SATIATED` | Исцеление при утолённом голоде |
| `EATING` | От употребления пищи |
| `ENDER_CRYSTAL` | От кристалла Энда |
| `MAGIC` | От зелья или заклинания |
| `MAGIC_REGEN` | Со временем от зелья или заклинания |
| `WITHER_SPAWN` | При появлении иссушителя |
| `WITHER` | От эффекта иссушения |
| `CUSTOM` | Кастомный |

## `enums.heal_to_max`

Используется в: [`entity.set_max_health`](actions/entity.md#entityset_max_health)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.heart_state`

Используется в: [`world.set_creaking_heart_state`](actions/world.md#worldset_creaking_heart_state)

| Вариант | Название |
|:--|:--|
| `UPROOTED` | Неактивная |
| `DORMANT` | Спящая |
| `AWAKE` | Активная |

## `enums.hidden`

Используется в: [`player.add_advancement`](actions/player.md#playeradd_advancement)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.hide`

Используется в: [`player.hide_entity`](actions/player.md#playerhide_entity), [`world.hide_event_message`](actions/world.md#worldhide_event_message)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.hide_armor_trim`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_attributes`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_destroys`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_dye`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_enchantments`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_place_on`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_potion_effects`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_unbreakable`

Используется в: [`variable.set_item_visibility_flags`](actions/variable.md#variableset_item_visibility_flags)

| Вариант | Название |
|:--|:--|
| `ON` | Включено |
| `NO_CHANGE` | Без изменений |
| `OFF` | Выключено |

## `enums.hide_unspecified`

Используется в: [`variable.get_all_block_data`](actions/variable.md#variableget_all_block_data)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.horse_color`

Используется в: [`entity.set_horse_pattern`](actions/entity.md#entityset_horse_pattern)

| Вариант | Название |
|:--|:--|
| `WHITE` | Белый |
| `CREAMY` | Бежевый |
| `CHESTNUT` | Рыжий |
| `BROWN` | Коричневый |
| `DARK_BROWN` | Тёмно-коричневый |
| `GRAY` | Серый |
| `BLACK` | Чёрный |
| `DO_NOT_CHANGE` | Не изменять |

## `enums.horse_style`

Используется в: [`entity.set_horse_pattern`](actions/entity.md#entityset_horse_pattern)

| Вариант | Название |
|:--|:--|
| `NONE` | Без узора |
| `WHITE` | Белые полосы на ногах и голове |
| `WHITEFIELD` | Крупные белые пятна |
| `WHITE_DOTS` | Мелкие белые пятна |
| `BLACK_DOTS` | Тёмные пятна на спине |
| `DO_NOT_CHANGE` | Не изменять |

## `enums.ignore_air`

Используется в: [`world.clone_region`](actions/world.md#worldclone_region)

| Вариант | Название |
|:--|:--|
| `TRUE` | Игнорировать |
| `FALSE` | Не игнорировать |

## `enums.ignore_case`

Используется в: [`player.chat_message_equals`](actions/player.md#playerchat_message_equals), [`variable.get_list_variables`](actions/variable.md#variableget_list_variables), [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.purge`](actions/variable.md#variablepurge), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text), [`variable.replace_text`](actions/variable.md#variablereplace_text), [`variable.text_contains`](actions/variable.md#variabletext_contains), [`variable.text_ends_with`](actions/variable.md#variabletext_ends_with), [`variable.text_matches`](actions/variable.md#variabletext_matches), [`variable.text_starts_with`](actions/variable.md#variabletext_starts_with)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.ignore_discounts`

Используется в: [`entity.set_merchant_recipe`](actions/entity.md#entityset_merchant_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.ignore_empty_slots`

Используется в: [`variable.get_container_contents`](actions/variable.md#variableget_container_contents)

| Вариант | Название |
|:--|:--|
| `TRUE` | Игнорировать |
| `FALSE` | Не игнорировать |

## `enums.ignore_passable_blocks`

Используется в: [`select.filter_by_raycast`](actions/select.md#selectfilter_by_raycast), [`variable.ray_trace_result`](actions/variable.md#variableray_trace_result), [`variable.raycast_result`](actions/variable.md#variableraycast_result)

| Вариант | Название |
|:--|:--|
| `TRUE` | Игнорировать |
| `FALSE` | Не игнорировать |

## `enums.ignore_y_axis`

Используется в: [`entity.in_area`](actions/entity.md#entityin_area), [`entity.is_near_location`](actions/entity.md#entityis_near_location), [`player.in_area`](actions/player.md#playerin_area), [`player.is_near`](actions/player.md#playeris_near), [`select.filter_by_distance`](actions/select.md#selectfilter_by_distance)

| Вариант | Название |
|:--|:--|
| `TRUE` | Игнорировать |
| `FALSE` | Не игнорировать |

## `enums.immovable`

Используется в: [`entity.set_mannequin_immovable`](actions/entity.md#entityset_mannequin_immovable)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.include_disguise`

Используется в: [`entity.mimic_disguise_from_entity`](actions/entity.md#entitymimic_disguise_from_entity), [`player.mimic_disguise_from_entity`](actions/player.md#playermimic_disguise_from_entity)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.include_self`

Используется в: [`repeat.adjacently`](actions/repeat.md#repeatadjacently)

| Вариант | Название |
|:--|:--|
| `TRUE` | Учитывать |
| `FALSE` | Не учитывать |

## `enums.including`

Используется в: [`variable.number_in_range`](actions/variable.md#variablenumber_in_range)

| Вариант | Название |
|:--|:--|
| `NOT_INCLUDE` | Не учитывать "от" и "до" |
| `INCLUDE_FIRST` | Учитывать "от" |
| `INCLUDE_LAST` | Учитывать "до" |
| `INCLUDE_ALL` | Учитывать "от" и "до" |

## `enums.increment`

Используется в: [`entity.launch_forward`](actions/entity.md#entitylaunch_forward), [`entity.launch_to_location`](actions/entity.md#entitylaunch_to_location), [`entity.launch_up`](actions/entity.md#entitylaunch_up), [`entity.set_location`](actions/entity.md#entityset_location), [`player.launch_forward`](actions/player.md#playerlaunch_forward), [`player.launch_to_location`](actions/player.md#playerlaunch_to_location), [`player.launch_up`](actions/player.md#playerlaunch_up), [`player.set_velocity`](actions/player.md#playerset_velocity)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.initial_value`

Используется в: [`world.add_boolean_option_dialog_input`](actions/world.md#worldadd_boolean_option_dialog_input)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.input`

Используется в: [`entity.set_display_rotation_from_axis_angle`](actions/entity.md#entityset_display_rotation_from_axis_angle), [`entity.set_display_rotation_from_euler_angles`](actions/entity.md#entityset_display_rotation_from_euler_angles), [`variable.cosine`](actions/variable.md#variablecosine), [`variable.cotangent`](actions/variable.md#variablecotangent), [`variable.sine`](actions/variable.md#variablesine), [`variable.tangent`](actions/variable.md#variabletangent)

| Вариант | Название |
|:--|:--|
| `DEGREES` | Градусы |
| `RADIANS` | Радианы |

## `enums.input_match`

Используется в: [`world.add_custom_cooking_recipe`](actions/world.md#worldadd_custom_cooking_recipe), [`world.add_custom_stonecutting_recipe`](actions/world.md#worldadd_custom_stonecutting_recipe), [`world.add_custom_transmute_recipe`](actions/world.md#worldadd_custom_transmute_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.input_type`

Используется в: [`player.has_input`](actions/player.md#playerhas_input), [`world.event_has_input`](actions/world.md#worldevent_has_input)

| Вариант | Название |
|:--|:--|
| `FORWARD` | Вперёд |
| `BACKWARDS` | Назад |
| `LEFT` | Влево |
| `RIGHT` | Вправо |
| `JUMP` | Прыжок |
| `SNEAK` | Приседание |
| `SPRINT` | Бег |

## `enums.instant`

Используется в: [`world.launch_firework`](actions/world.md#worldlaunch_firework)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.instant_respawn`

Используется в: [`player.set_instant_respawn`](actions/player.md#playerset_instant_respawn)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.instrument`

Используется в: [`world.instrument_equals`](actions/world.md#worldinstrument_equals)

| Вариант | Название |
|:--|:--|
| `PIANO` | Пианино |
| `BASS_DRUM` | Бас-барабан |
| `SNARE_DRUM` | Малый барабан |
| `STICKS` | Клаве |
| `BASS_GUITAR` | Бас-гитара |
| `FLUTE` | Флейта |
| `BELL` | Колокол |
| `GUITAR` | Гитара |
| `CHIME` | Чаймс |
| `XYLOPHONE` | Ксилофон |
| `IRON_XYLOPHONE` | Железный ксилофон |
| `COW_BELL` | Ковбелл |
| `DIDGERIDOO` | Диджериду |
| `BIT` | Бит |
| `BANJO` | Банджо |
| `PLING` | Плинг |
| `TRUMPET` | Труба |
| `TRUMPET_EXPOSED` | Потускневшая труба |
| `TRUMPET_OXIDIZED` | Окислившаяся труба |
| `TRUMPET_WEATHERED` | Состаренная труба |
| `ZOMBIE` | Зомби |
| `SKELETON` | Скелет |
| `CREEPER` | Крипер |
| `DRAGON` | Эндер-дракон |
| `WITHER_SKELETON` | Визер-скелет |
| `PIGLIN` | Пиглин |
| `CUSTOM_HEAD` | Кастомная голова |

## `enums.integer`

Используется в: [`variable.random_location`](actions/variable.md#variablerandom_location), [`variable.random_number`](actions/variable.md#variablerandom_number)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.interact_vibrations`

Используется в: [`variable.set_item_use_effects`](actions/variable.md#variableset_item_use_effects)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.intersect_type`

Используется в: [`entity.in_area`](actions/entity.md#entityin_area), [`player.in_area`](actions/player.md#playerin_area)

| Вариант | Название |
|:--|:--|
| `POINT` | Местоположение |
| `HITBOX` | Хитбокс |

## `enums.inventory_type`

Используется в: [`player.inventory_type_open`](actions/player.md#playerinventory_type_open), [`player.show_inventory_menu`](actions/player.md#playershow_inventory_menu)

| Вариант | Название |
|:--|:--|
| `CHEST` | Сундук |
| `DISPENSER` | Раздатчик |
| `DROPPER` | Выбрасыватель |
| `FURNACE` | Печь |
| `WORKBENCH` | Верстак |
| `CRAFTING` | Не открыт |
| `ENCHANTING` | Чародейский стол |
| `BREWING` | Зельеварка |
| `PLAYER` | Инвентарь игрока |
| `CREATIVE` | Инвентарь креатива |
| `MERCHANT` | Торговец |
| `ENDER_CHEST` | Эндер-сундук |
| `ANVIL` | Наковальня |
| `SMITHING` | Стол кузнеца (старый) |
| `BEACON` | Маяк |
| `HOPPER` | Воронка |
| `SHULKER_BOX` | Шалкеровый ящик |
| `BARREL` | Бочка |
| `BLAST_FURNACE` | Плавильная печь |
| `LECTERN` | Кафедра |
| `SMOKER` | Коптильня |
| `LOOM` | Ткацкий станок |
| `CARTOGRAPHY` | Стол картографа |
| `GRINDSTONE` | Точило |
| `STONECUTTER` | Камнерез |
| `COMPOSTER` | Компостер |
| `CHISELED_BOOKSHELF` | Резная книжная полка |
| `SHELF` | Полка |
| `JUKEBOX` | Проигрыватель |
| `DECORATED_POT` | Ваза |
| `CRAFTER` | Сборщик |
| `SMITHING_NEW` | Стол кузнеца |

## `enums.invert_block_filter`

Используется в: [`variable.raycast_result`](actions/variable.md#variableraycast_result)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.invert_entity_filter`

Используется в: [`variable.raycast_result`](actions/variable.md#variableraycast_result)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.invisible`

Используется в: [`entity.set_invisible`](actions/entity.md#entityset_invisible), [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.invulnerable`

Используется в: [`entity.set_invulnerable`](actions/entity.md#entityset_invulnerable)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.is_flying`

Используется в: [`player.set_flying`](actions/player.md#playerset_flying)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.is_gliding`

Используется в: [`entity.set_gliding`](actions/entity.md#entityset_gliding), [`player.set_gliding`](actions/player.md#playerset_gliding)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.is_immune`

Используется в: [`entity.set_immune_to_zombification`](actions/entity.md#entityset_immune_to_zombification)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.is_opened`

Используется в: [`player.set_block_opened_state`](actions/player.md#playerset_block_opened_state)

| Вариант | Название |
|:--|:--|
| `TRUE` | Открытый |
| `FALSE` | Закрытый |

## `enums.is_vanilla_recipe`

Используется в: [`player.has_custom_recipe_discovered`](actions/player.md#playerhas_custom_recipe_discovered), [`player.hide_custom_recipe`](actions/player.md#playerhide_custom_recipe), [`player.show_custom_recipe`](actions/player.md#playershow_custom_recipe), [`world.has_custom_recipe`](actions/world.md#worldhas_custom_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.is_vanilla_recipes`

Используется в: [`variable.get_custom_recipes`](actions/variable.md#variableget_custom_recipes)

| Вариант | Название |
|:--|:--|
| `TRUE` | Ванильные |
| `FALSE` | Кастомные |

## `enums.italic`

Используется в: [`variable.set_component_decorations`](actions/variable.md#variableset_component_decorations)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не установлено |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.jacket`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.keep_rotation`

Используется в: [`entity.teleport`](actions/entity.md#entityteleport), [`player.randomized_teleport`](actions/player.md#playerrandomized_teleport), [`player.teleport`](actions/player.md#playerteleport)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.keep_velocity`

Используется в: [`player.randomized_teleport`](actions/player.md#playerrandomized_teleport), [`player.teleport`](actions/player.md#playerteleport)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.kept`

Используется в: [`player.set_inventory_kept`](actions/player.md#playerset_inventory_kept)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.launch_axis`

Используется в: [`entity.launch_forward`](actions/entity.md#entitylaunch_forward), [`player.launch_forward`](actions/player.md#playerlaunch_forward)

| Вариант | Название |
|:--|:--|
| `YAW_AND_PITCH` | Все оси |
| `YAW` | Только по горизонтали |

## `enums.leaping`

Используется в: [`entity.set_fox_leaping`](actions/entity.md#entityset_fox_leaping)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.left_pants`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.left_sleeve`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.length_type`

Используется в: [`variable.get_vector_length`](actions/variable.md#variableget_vector_length)

| Вариант | Название |
|:--|:--|
| `LENGTH` | Реальная длина |
| `LENGTH_SQUARED` | Длина в квадрате |

## `enums.lines`

Используется в: [`world.sign_contains`](actions/world.md#worldsign_contains)

| Вариант | Название |
|:--|:--|
| `FIRST` | 1 строка |
| `SECOND` | 2 строка |
| `THIRD` | 3 строка |
| `FOURTH` | 4 строка |
| `ALL` | Все строки |

## `enums.literal`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.local_variables_mode`

| Вариант | Название |
|:--|:--|
| `DONT_COPY` | Не дублировать |
| `COPY` | Дублировать |
| `SHARE` | Общие |

## `enums.lock`

Используется в: [`entity.set_animal_age`](actions/entity.md#entityset_animal_age), [`variable.cell_load`](actions/variable.md#variablecell_load), [`variable.cell_load_all`](actions/variable.md#variablecell_load_all)

| Вариант | Название |
|:--|:--|
| `ENABLE` | Включено |
| `DISABLE` | Выключено |
| `DONT_CHANGE` | Не изменять |
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.locked`

Используется в: [`player.set_pose`](actions/player.md#playerset_pose)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.lying_down`

Используется в: [`entity.set_cat_lying_down`](actions/entity.md#entityset_cat_lying_down)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.marker`

Используется в: [`entity.set_marker`](actions/entity.md#entityset_marker), [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.match`

Используется в: [`variable.get_list_variables`](actions/variable.md#variableget_list_variables), [`variable.purge`](actions/variable.md#variablepurge)

| Вариант | Название |
|:--|:--|
| `EQUALS` | Точное соответствие |
| `NAME_CONTAINS` | Содержит |
| `PART_CONTAINS` | Содержит часть |
| `STARTS_WITH` | Имя начинается на |
| `ENDS_WITH` | Имя заканчивается на |

## `enums.match_mode`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups)

| Вариант | Название |
|:--|:--|
| `ALL` | Все совпадения |
| `FIRST` | Только первое совпадение |

## `enums.material_match`

Используется в: [`world.add_custom_transmute_recipe`](actions/world.md#worldadd_custom_transmute_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.menu_type`

Используется в: [`player.open_working_menu`](actions/player.md#playeropen_working_menu)

| Вариант | Название |
|:--|:--|
| `CRAFTING` | Верстак |
| `ANVIL` | Наковальня |
| `SMITHING` | Кузнечный стол |
| `CARTOGRAPHY_TABLE` | Стол картографа |
| `LOOM` | Ткацкий станок |
| `GRINDSTONE` | Точило |
| `STONECUTTER` | Камнерез |
| `ENCHANTMENT` | Чародейский стол |

## `enums.merging`

Используется в: [`player.send_action_bar`](actions/player.md#playersend_action_bar), [`player.send_message`](actions/player.md#playersend_message), [`player.set_player_list_info`](actions/player.md#playerset_player_list_info), [`variable.append_component`](actions/variable.md#variableappend_component), [`variable.text`](actions/variable.md#variabletext)

| Вариант | Название |
|:--|:--|
| `SPACES` | Разделение пробелом |
| `CONCATENATION` | Объединение |
| `SEPARATE_LINES` | Разделение на строки |

## `enums.merging_mode`

Используется в: [`entity.set_text_display_text`](actions/entity.md#entityset_text_display_text), [`world.spawn_text_display`](actions/world.md#worldspawn_text_display)

| Вариант | Название |
|:--|:--|
| `SPACES` | Разделение пробелом |
| `CONCATENATION` | Объединение |
| `SEPARATE_LINES` | Разделение на строки |

## `enums.mode`

Используется в: [`entity.set_display_rotation_from_axis_angle`](actions/entity.md#entityset_display_rotation_from_axis_angle), [`entity.set_display_rotation_from_euler_angles`](actions/entity.md#entityset_display_rotation_from_euler_angles), [`entity.set_display_scale`](actions/entity.md#entityset_display_scale), [`entity.set_display_translation`](actions/entity.md#entityset_display_translation), [`entity.set_merchant_recipe`](actions/entity.md#entityset_merchant_recipe), [`player.give_experience`](actions/player.md#playergive_experience), [`player.set_exhaustion`](actions/player.md#playerset_exhaustion), [`player.set_experience`](actions/player.md#playerset_experience), [`player.set_food`](actions/player.md#playerset_food), [`player.set_saturation`](actions/player.md#playerset_saturation), [`variable.cell_save`](actions/variable.md#variablecell_save), [`variable.cell_unload`](actions/variable.md#variablecell_unload), [`variable.hide_item_components`](actions/variable.md#variablehide_item_components), [`variable.set_book_page`](actions/variable.md#variableset_book_page), [`variable.set_item_lore_line`](actions/variable.md#variableset_item_lore_line)

| Вариант | Название |
|:--|:--|
| `SET` | Установка |
| `ADD` | Добавление |
| `ADD_LOCAL` | Добавление по локальной оси |
| `MERGE` | Замена |
| `APPEND` | Добавление |
| `POINTS` | Как очки опыта |
| `LEVEL` | Как уровень |
| `LEVEL_PERCENTAGE` | Как доля уровня |
| `REPLACE` | Очистить и заменить |
| `REMOVE` | Удаление |

## `enums.model`

Используется в: [`entity.set_mannequin_skin_model`](actions/entity.md#entityset_mannequin_skin_model)

| Вариант | Название |
|:--|:--|
| `CLASSIC` | Классическая (Стив) |
| `SLIM` | Тонкая (Алекс) |
| `UNSET` | По умолчанию |

## `enums.modification_mode`

Используется в: [`entity.modify_piglin_barter_materials`](actions/entity.md#entitymodify_piglin_barter_materials), [`entity.modify_piglin_interested_materials`](actions/entity.md#entitymodify_piglin_interested_materials)

| Вариант | Название |
|:--|:--|
| `ADD` | Добавление |
| `REMOVE` | Удаление |

## `enums.movement`

Используется в: [`world.launch_firework`](actions/world.md#worldlaunch_firework)

| Вариант | Название |
|:--|:--|
| `UPWARDS` | Вверх |
| `DIRECTIONAL` | Направленное |

## `enums.movement_type`

Используется в: [`player.set_movement_speed`](actions/player.md#playerset_movement_speed)

| Вариант | Название |
|:--|:--|
| `WALK` | Ходьба |
| `FLY` | Полёт |

## `enums.multiline`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.natural`

Используется в: [`world.set_creaking_heart_natural`](actions/world.md#worldset_creaking_heart_natural)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.natural_equipment`

Используется в: [`world.spawn_mob`](actions/world.md#worldspawn_mob)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.navigation_mode`

Используется в: [`entity.move_to_location`](actions/entity.md#entitymove_to_location)

| Вариант | Название |
|:--|:--|
| `PATHFINDING` | Поиск пути |
| `WAYPOINTS` | Точки маршрута |

## `enums.navigation_type`

Используется в: [`entity.set_pathfinder_settings`](actions/entity.md#entityset_pathfinder_settings)

| Вариант | Название |
|:--|:--|
| `DEFAULT` | Стандартный |
| `GROUND` | Наземный |
| `FLYING` | Летающий |
| `WATER_BOUND` | Водный |
| `AMPHIBIOUS` | Амфибия |
| `SPIDER` | Паук |
| `CLIMBER` | Лазающий |

## `enums.nectar`

Используется в: [`entity.set_bee_nectar`](actions/entity.md#entityset_bee_nectar)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.no_physics`

Используется в: [`entity.set_no_physics`](actions/entity.md#entityset_no_physics)

| Вариант | Название |
|:--|:--|
| `TRUE` | Нет |
| `FALSE` | Да |

## `enums.normalize`

Используется в: [`variable.align_to_axis_vector`](actions/variable.md#variablealign_to_axis_vector), [`variable.get_random_vector`](actions/variable.md#variableget_random_vector)

| Вариант | Название |
|:--|:--|
| `TRUE` | Нормализованный |
| `FALSE` | Исходной длины |

## `enums.normalized`

Используется в: [`variable.perlin_noise_3d`](actions/variable.md#variableperlin_noise_3d), [`variable.simplex_noise_3d`](actions/variable.md#variablesimplex_noise_3d)

| Вариант | Название |
|:--|:--|
| `TRUE` | Нормализовать |
| `FALSE` | Не нормализовать |

## `enums.obfuscated`

Используется в: [`variable.set_component_decorations`](actions/variable.md#variableset_component_decorations)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не установлено |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.on_back`

Используется в: [`entity.set_panda_on_back`](actions/entity.md#entityset_panda_on_back)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.only_solid`

Используется в: [`entity.is_standing_on_block`](actions/entity.md#entityis_standing_on_block), [`player.is_standing_on_block`](actions/player.md#playeris_standing_on_block)

| Вариант | Название |
|:--|:--|
| `TRUE` | Не учитывать |
| `FALSE` | Учитывать |

## `enums.operation`

Используется в: [`variable.set_item_attribute`](actions/variable.md#variableset_item_attribute)

| Вариант | Название |
|:--|:--|
| `ADD_NUMBER` | Количество (amount) |
| `ADD_SCALAR` | Процент (percentage) |
| `MULTIPLY_SCALAR_1` | Произведение (multiplicative) |

## `enums.operator`

Используется в: [`variable.bitwise_operation`](actions/variable.md#variablebitwise_operation)

| Вариант | Название |
|:--|:--|
| `OR` | ИЛИ (or) |
| `AND` | И (and) |
| `NOT` | НЕ (not) |
| `XOR` | Исключающее ИЛИ (xor) |
| `LEFT_SHIFT` | Сдвиг влево (left_shift) |
| `RIGHT_SHIFT` | Сдвиг вправо (right_shift) |
| `UNSIGNED_RIGHT_SHIFT` | Беззнаковый сдвиг вправо (unsigned_right_shift) |
| `LEFT_ROTATE` | Левое вращение (left_rotate) |
| `RIGHT_ROTATE` | Правое вращение (right_rotate) |

## `enums.overwrite`

Используется в: [`entity.give_potion_effects`](actions/entity.md#entitygive_potion_effects), [`player.give_potion_effect`](actions/player.md#playergive_potion_effect), [`variable.add_item_potion_effects`](actions/variable.md#variableadd_item_potion_effects)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.oxidizing_state`

Используется в: [`entity.set_copper_golem_oxidizing`](actions/entity.md#entityset_copper_golem_oxidizing)

| Вариант | Название |
|:--|:--|
| `WAXED` | Да |
| `UNSET` | Нет |

## `enums.parrot_type`

Используется в: [`entity.set_parrot_type`](actions/entity.md#entityset_parrot_type)

| Вариант | Название |
|:--|:--|
| `RED` | Красный |
| `BLUE` | Синий |
| `GREEN` | Зелёный |
| `CYAN` | Бирюзовый |
| `GRAY` | Серый |

## `enums.parsing`

Используется в: [`variable.change_component_parsing`](actions/variable.md#variablechange_component_parsing), [`variable.parse_to_component`](actions/variable.md#variableparse_to_component)

| Вариант | Название |
|:--|:--|
| `PLAIN` | Обычный |
| `LEGACY` | Цветной (&) |
| `MINIMESSAGE` | Стилизуемый |
| `JSON` | JSON |

## `enums.particle_mode`

Используется в: [`entity.give_potion_effects`](actions/entity.md#entitygive_potion_effects), [`player.give_potion_effect`](actions/player.md#playergive_potion_effect), [`variable.add_item_potion_effects`](actions/variable.md#variableadd_item_potion_effects)

| Вариант | Название |
|:--|:--|
| `REGULAR` | Да |
| `AMBIENT` | Прозрачными |
| `NONE` | Нет |

## `enums.patch_target`

Используется в: [`entity.set_mannequin_skin_patch`](actions/entity.md#entityset_mannequin_skin_patch)

| Вариант | Название |
|:--|:--|
| `BODY` | Тело |
| `CAPE` | Плащ |
| `ELYTRA` | Элитры |

## `enums.pattern`

Используется в: [`entity.set_tropical_fish_pattern`](actions/entity.md#entityset_tropical_fish_pattern), [`repeat.adjacently`](actions/repeat.md#repeatadjacently)

| Вариант | Название |
|:--|:--|
| `KOB` | Kob |
| `SUNSTREAK` | Sunstreak |
| `SNOOPER` | Snooper |
| `DASHER` | Dasher |
| `BRINELY` | Brinely |
| `SPOTTY` | Spotty |
| `FLOPPER` | Flopper |
| `STRIPEY` | Stripey |
| `GLITTER` | Glitter |
| `BLOCKFISH` | Blockfish |
| `BETTY` | Betty |
| `CLAYFISH` | Clayfish |
| `DO_NOT_CHANGE` | Не изменять |
| `CARDINAL` | Кардинальный |
| `SQUARE` | Квадратный |
| `ADJACENT` | Примыкающий |
| `CUBE` | Кубический |

## `enums.pattern_color`

Используется в: [`entity.set_tropical_fish_pattern`](actions/entity.md#entityset_tropical_fish_pattern)

| Вариант | Название |
|:--|:--|
| `WHITE` | Белый |
| `ORANGE` | Оранжевый |
| `MAGENTA` | Пурпурный |
| `LIGHT_BLUE` | Голубой |
| `YELLOW` | Жёлтый |
| `LIME` | Лаймовый |
| `PINK` | Розовый |
| `GRAY` | Серый |
| `LIGHT_GRAY` | Светло-серый |
| `CYAN` | Бирюзовый |
| `PURPLE` | Фиолетовый |
| `BLUE` | Синий |
| `BROWN` | Коричневый |
| `GREEN` | Зелёный |
| `RED` | Красный |
| `BLACK` | Чёрный |
| `DO_NOT_CHANGE` | Не изменять |

## `enums.persistence`

Используется в: [`entity.set_persistence`](actions/entity.md#entityset_persistence)

| Вариант | Название |
|:--|:--|
| `TRUE` | Не будет исчезать |
| `FALSE` | Будет исчезать |

## `enums.persistent`

Используется в: [`entity.set_persistent`](actions/entity.md#entityset_persistent)

| Вариант | Название |
|:--|:--|
| `TRUE` | Сохранять |
| `FALSE` | Удалять |

## `enums.phase`

Используется в: [`entity.set_dragon_phase`](actions/entity.md#entityset_dragon_phase)

| Вариант | Название |
|:--|:--|
| `CIRCLING` | Кружение |
| `STRAFING` | Обстрел |
| `FLY_TO_PORTAL` | Полёт к порталу |
| `LAND_ON_PORTAL` | Приземление на портал |
| `LEAVE_PORTAL` | Покидание портала |
| `BREATH_ATTACK` | Атака дыханием |
| `SEARCH_FOR_BREATH_ATTACK_TARGET` | Поиск цели для атаки дыханием |
| `ROAR_BEFORE_ATTACK` | Крик перед атакой |
| `CHARGE_PLAYER` | Атака на игрока |
| `DYING` | Смерть |
| `HOVER` | Зависание |

## `enums.play_sound`

Используется в: [`entity.set_item_in_frame`](actions/entity.md#entityset_item_in_frame)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.pose`

Используется в: [`entity.set_pose`](actions/entity.md#entityset_pose), [`player.set_pose`](actions/player.md#playerset_pose), [`world.set_copper_golem_statue_pose`](actions/world.md#worldset_copper_golem_statue_pose)

| Вариант | Название |
|:--|:--|
| `STANDING` | Обычное состояние |
| `FALL_FLYING` | Полёт на элитрах |
| `SLEEPING` | Лежание |
| `SWIMMING` | Плавание |
| `SPIN_ATTACK` | Использование Тягуна |
| `CROUCHING` | Приседание |
| `LONG_JUMPING` | Длинный прыжок |
| `DYING` | Смерть |
| `CROAKING` | Кваканье (для Лягушек) |
| `USING_TONGUE` | Использование языка (для лягушек) |
| `SITTING` | Сидение |
| `ROARING` | Рёв (для Хранителя) |
| `SNIFFING` | Нюханье (для Хранителя) |
| `EMERGING` | Появление из земли (для Хранителя) |
| `DIGGING` | Зарывание в землю (для Хранителя) |
| `SLIDING` | Скольжение (для вихря) |
| `SHOOTING` | Выстрел (для вихря) |
| `INHALING` | Вдыхание (для вихря) |
| `RUNNING` | Бег |
| `STAR` | Поза "Звёздочка" |

## `enums.position`

Используется в: [`player.add_inventory_menu_row`](actions/player.md#playeradd_inventory_menu_row), [`player.remove_inventory_menu_row`](actions/player.md#playerremove_inventory_menu_row), [`player.set_player_list_info`](actions/player.md#playerset_player_list_info)

| Вариант | Название |
|:--|:--|
| `HEADER` | Сверху |
| `FOOTER` | Снизу |
| `TOP` | Добавить строку сверху |
| `BUTTON` | Добавить строку снизу |

## `enums.power_mode`

Используется в: [`world.block_powered`](actions/world.md#worldblock_powered)

| Вариант | Название |
|:--|:--|
| `DIRECT` | Прямое запитывание |
| `INDIRECT` | Непрямое запитывание |

## `enums.powered`

Используется в: [`world.set_block_powered`](actions/world.md#worldset_block_powered)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.pretty_print`

Используется в: [`variable.to_json`](actions/variable.md#variableto_json)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.privilege`

Используется в: [`player.has_privilege`](actions/player.md#playerhas_privilege)

| Вариант | Название |
|:--|:--|
| `BUILDER` | Строитель |
| `DEVELOPER` | Разработчик |
| `BUILDER_AND_DEVELOPER` | Строитель и разработчик |
| `WHITELISTED` | Оператор мира |
| `OWNER` | Владелец мира |

## `enums.profession`

Используется в: [`entity.set_villager_profession`](actions/entity.md#entityset_villager_profession)

| Вариант | Название |
|:--|:--|
| `NONE` | Без профессии |
| `ARMORER` | Бронник |
| `BUTCHER` | Мясник |
| `CARTOGRAPHER` | Картограф |
| `CLERIC` | Священник |
| `FARMER` | Фермер |
| `FISHERMAN` | Рыбак |
| `FLETCHER` | Лучник |
| `LEATHERWORKER` | Кожевник |
| `LIBRARIAN` | Библиотекарь |
| `MASON` | Каменщик |
| `NITWIT` | Нищий |
| `SHEPHERD` | Пастух |
| `TOOLSMITH` | Инструментальщик |
| `WEAPONSMITH` | Оружейник |

## `enums.property`

Используется в: [`variable.get_block_material_property`](actions/variable.md#variableget_block_material_property), [`variable.get_item_attack_range`](actions/variable.md#variableget_item_attack_range), [`variable.get_item_food_properties`](actions/variable.md#variableget_item_food_properties), [`variable.get_item_swing_animation`](actions/variable.md#variableget_item_swing_animation), [`variable.get_item_weapon`](actions/variable.md#variableget_item_weapon)

| Вариант | Название |
|:--|:--|
| `HARDNESS` | Прочность |
| `BLAST_RESISTANCE` | Устойчивость к взрыву |
| `SLIPPERINESS` | Скользкость |
| `MIN_RANGE` | Минимальный радиус |
| `MAX_RANGE` | Максимальный радиус |
| `MIN_CREATIVE_RANGE` | Минимальный радиус в творческом режиме |
| `MAX_CREATIVE_RANGE` | Максимальный радиус в творческом режиме |
| `HITBOX_MARGIN` | Смещение хитбокса |
| `MOB_FACTORY` | Множитель радиуса для мобов |
| `NUTRITION` | Питательность |
| `SATURATION` | Насыщение |
| `DURATION` | Длительность анимации |
| `ANIMATION` | Анимация |
| `ITEM_DAMAGE_PER_ATTACK` | Потеря прочности за атаку |
| `DISABLE_BLOCKING` | Задержка щита после удара |

## `enums.pumpkin`

Используется в: [`entity.set_snowman_pumpkin`](actions/entity.md#entityset_snowman_pumpkin)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.pvp`

Используется в: [`player.set_pvp`](actions/player.md#playerset_pvp)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.rabbit_type`

Используется в: [`entity.set_rabbit_type`](actions/entity.md#entityset_rabbit_type)

| Вариант | Название |
|:--|:--|
| `BROWN` | Коричневый |
| `WHITE` | Белый |
| `BLACK` | Чёрный |
| `BLACK_AND_WHITE` | Чёрно-белый |
| `GOLD` | Золотой |
| `SALT_AND_PEPPER` | Бело-коричневый |
| `THE_KILLER_BUNNY` | Кролик-убийца |

## `enums.range_mode`

Используется в: [`variable.perlin_noise_3d`](actions/variable.md#variableperlin_noise_3d), [`variable.simplex_noise_3d`](actions/variable.md#variablesimplex_noise_3d), [`variable.voronoi_noise_3d`](actions/variable.md#variablevoronoi_noise_3d)

| Вариант | Название |
|:--|:--|
| `ZERO_TO_ONE` | От 0 до 1 |
| `FULL_RANGE` | Полный диапазон (от -1 до 1 или больше) |

## `enums.rarity`

Используется в: [`variable.set_item_rarity`](actions/variable.md#variableset_item_rarity)

| Вариант | Название |
|:--|:--|
| `NONE` | Никакая (none) |
| `COMMON` | Обычная (common) |
| `UNCOMMON` | Необычная (uncommon) |
| `RARE` | Редкая (rare) |
| `EPIC` | Эпическая (epic) |

## `enums.ray_collision_mode`

Используется в: [`variable.ray_trace_result`](actions/variable.md#variableray_trace_result)

| Вариант | Название |
|:--|:--|
| `ONLY_BLOCKS` | Только с блоками |
| `BLOCKS_AND_ENTITIES` | С блоками и сущностями |
| `ONLY_ENTITIES` | Только с сущностями |

## `enums.rearing`

Используется в: [`entity.set_rearing`](actions/entity.md#entityset_rearing)

| Вариант | Название |
|:--|:--|
| `TRUE` | Стоит на задних ногах |
| `FALSE` | Обычное состояние |

## `enums.reason`

Используется в: [`entity.spawn_reason_equals`](actions/entity.md#entityspawn_reason_equals)

| Вариант | Название |
|:--|:--|
| `BEEHIVE` | Появление из улья |
| `BREEDING` | От размножения |
| `BUILD_IRONGOLEM` | Постройка железного голема |
| `BUILD_SNOWMAN` | Постройка снежного голема |
| `BUILD_WITHER` | От постройки Иссушителя |
| `COMMAND` | От команды |
| `CURED` | Вылечивание Жителя |
| `CUSTOM` | Кастомная |
| `DEFAULT` | Стандартная |
| `DISPENSE_EGG` | Появление из Раздатчика |
| `DROWNED` | От утопления |
| `EGG` | Появление из яйца |
| `ENDER_PEARL` | Появление из Жемчуга Энда |
| `EXPLOSION` | После взрыва |
| `FROZEN` | От заморозки |
| `INFECTION` | От заражения Зомби |
| `JOCKEY` | Как жокей сущности |
| `LIGHTNING` | От молнии |
| `MOUNT` | Как транспорт сущности |
| `NATURAL` | Натуральный спавн |
| `NETHER_PORTAL` | Портал в Незер |
| `OCELOT_BABY` | Ребёнок Оцелота |
| `PATROL` | Патруль разбойников |
| `PIGLIN_ZOMBIFIED` | Зомбифицирование |
| `RAID` | От рейда |
| `REINFORCEMENTS` | Подкрепление зомби |
| `SHEARED` | От подстригания |
| `SHOULDER_ENTITY` | Спрыгивание с плеча |
| `SILVERFISH_BLOCK` | Из блока |
| `SLIME_SPLIT` | Разделение слизня |
| `SPAWNER` | Спавнер мобов |
| `SPAWNER_EGG` | Из яйца Призыва |
| `TRAP` | Ловушка |
| `VILLAGER_DEFENSE` | Защита деревни |
| `VILLAGE_INVASION` | Нашествие на деревню |

## `enums.receive_type`

Используется в: [`variable.get_player_head`](actions/variable.md#variableget_player_head), [`world.set_player_head`](actions/world.md#worldset_player_head)

| Вариант | Название |
|:--|:--|
| `NAME_OR_UUID` | Имя или UUID игрока |
| `VALUE` | Параметр "value" скина |

## `enums.recipe_match`

Используется в: [`world.add_custom_smithing_transform_recipe`](actions/world.md#worldadd_custom_smithing_transform_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_1`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_2`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_3`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_4`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_5`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_6`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_7`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_8`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_match_slot_9`

Используется в: [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.recipe_type`

Используется в: [`world.add_custom_cooking_recipe`](actions/world.md#worldadd_custom_cooking_recipe), [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe)

| Вариант | Название |
|:--|:--|
| `FURNACE` | Печь |
| `BLASTING` | Плавильная печь |
| `SMOKING` | Коптильня |
| `CAMPFIRE` | Костёр |
| `SHAPED` | С формой |
| `SHAPELESS` | Без формы |

## `enums.regex`

Используется в: [`variable.remove_text`](actions/variable.md#variableremove_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.regular_expressions`

Используется в: [`variable.text_matches`](actions/variable.md#variabletext_matches)

| Вариант | Название |
|:--|:--|
| `TRUE` | Регулярное выражение |
| `FALSE` | Текст |

## `enums.remainder_mode`

Используется в: [`variable.remainder`](actions/variable.md#variableremainder)

| Вариант | Название |
|:--|:--|
| `REMAINDER` | Остаток от деления (оставляет знак делимого) |
| `MODULO` | Остаток по модулю (оставляет знак делителя) |

## `enums.remove_mode`

Используется в: [`variable.remove_list_value`](actions/variable.md#variableremove_list_value)

| Вариант | Название |
|:--|:--|
| `FIRST` | Первое совпадение |
| `LAST` | Последнее совпадение |
| `ALL` | Все совпадения |

## `enums.remove_original_entity`

Используется в: [`entity.mimic_disguise_from_entity`](actions/entity.md#entitymimic_disguise_from_entity), [`player.mimic_disguise_from_entity`](actions/player.md#playermimic_disguise_from_entity)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.remove_vanilla`

Используется в: [`world.remove_custom_recipe`](actions/world.md#worldremove_custom_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Ванильный |
| `FALSE` | Кастомный |

## `enums.repair_cost_type`

Используется в: [`world.set_event_anvil_repair_cost`](actions/world.md#worldset_event_anvil_repair_cost)

| Вариант | Название |
|:--|:--|
| `REPAIR_COST` | Конечная стоимость |
| `REPAIR_ITEM_COUNT_COST` | Расход предметов для починки |
| `MAXIMUM_REPAIR_COST` | Максимальная стоимость |

## `enums.replace_vanilla`

Используется в: [`world.add_custom_cooking_recipe`](actions/world.md#worldadd_custom_cooking_recipe), [`world.add_custom_crafting_recipe`](actions/world.md#worldadd_custom_crafting_recipe), [`world.add_custom_smithing_transform_recipe`](actions/world.md#worldadd_custom_smithing_transform_recipe), [`world.add_custom_smithing_trim_recipe`](actions/world.md#worldadd_custom_smithing_trim_recipe), [`world.add_custom_stonecutting_recipe`](actions/world.md#worldadd_custom_stonecutting_recipe), [`world.add_custom_transmute_recipe`](actions/world.md#worldadd_custom_transmute_recipe)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.request_type`

Используется в: [`world.send_web_request`](actions/world.md#worldsend_web_request)

| Вариант | Название |
|:--|:--|
| `GET` | GET |
| `HEAD` | HEAD |
| `POST` | POST |
| `PUT` | PUT |
| `PATCH` | PATCH |
| `DELETE` | DELETE |

## `enums.responsive`

Используется в: [`entity.set_interaction_responsive`](actions/entity.md#entityset_interaction_responsive), [`world.spawn_interaction_entity`](actions/world.md#worldspawn_interaction_entity)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.result_type`

Используется в: [`variable.get_blocks_by_tag`](actions/variable.md#variableget_blocks_by_tag), [`variable.get_entity_types_by_tag`](actions/variable.md#variableget_entity_types_by_tag), [`variable.get_items_by_tag`](actions/variable.md#variableget_items_by_tag)

| Вариант | Название |
|:--|:--|
| `ID` | ID блока |
| `TRANSLATION_KEY` | Переводимое название блока |
| `ITEM` | Предмет блока |

## `enums.return_type`

Используется в: [`variable.get_template_code`](actions/variable.md#variableget_template_code)

| Вариант | Название |
|:--|:--|
| `TEXT` | Текст JSON |
| `MAP` | Словарь |

## `enums.return_value`

Используется в: [`entity.get_attribute`](actions/entity.md#entityget_attribute), [`player.get_attribute`](actions/player.md#playerget_attribute), [`variable.get_player_head_owner`](actions/variable.md#variableget_player_head_owner), [`variable.get_player_head_value`](actions/variable.md#variableget_player_head_value)

| Вариант | Название |
|:--|:--|
| `VALUE` | Текущее значение |
| `BASE_VALUE` | Базовое значение |
| `DEFAULT_VALUE` | Значение по умолчанию |
| `NAME` | Имя владельца |
| `UUID` | UUID владельца |

## `enums.right_pants`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.right_sleeve`

Используется в: [`entity.set_mannequin_skin_parts`](actions/entity.md#entityset_mannequin_skin_parts)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Не отображать |
| `TRUE` | Отображать |

## `enums.riptiding`

Используется в: [`entity.set_riptiding`](actions/entity.md#entityset_riptiding)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.roll`

Используется в: [`entity.roll_armadillo`](actions/entity.md#entityroll_armadillo)

| Вариант | Название |
|:--|:--|
| `ROLL_OUT` | Развёрнутый |
| `ROLL_UP` | Свёрнутый |

## `enums.rolling`

Используется в: [`entity.set_panda_rolling`](actions/entity.md#entityset_panda_rolling)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.rotate_location`

Используется в: [`repeat.on_sphere`](actions/repeat.md#repeaton_sphere)

| Вариант | Название |
|:--|:--|
| `NO_CHANGES` | Как в местоположении |
| `INWARDS` | К центру |
| `OUTWARDS` | От центра |

## `enums.rotation`

Используется в: [`entity.set_display_rotation_from_axis_angle`](actions/entity.md#entityset_display_rotation_from_axis_angle), [`entity.set_display_rotation_from_euler_angles`](actions/entity.md#entityset_display_rotation_from_euler_angles), [`entity.set_display_rotation_from_vector`](actions/entity.md#entityset_display_rotation_from_vector), [`repeat.on_path`](actions/repeat.md#repeaton_path), [`world.spawn_item_frame`](actions/world.md#worldspawn_item_frame)

| Вариант | Название |
|:--|:--|
| `LEFT_ROTATION` | Левый поворот (Поворот x Масштаб) |
| `RIGHT_ROTATION` | Правый поворот (Масштаб x Поворот) |
| `NONE` | Нет |
| `CLOCKWISE_45` | 45 градусов |
| `CLOCKWISE` | 90 градусов |
| `CLOCKWISE_135` | 135 градусов |
| `FLIPPED` | 180 градусов |
| `FLIPPED_45` | 225 градусов |
| `COUNTER_CLOCKWISE` | 270 градусов |
| `COUNTER_CLOCKWISE_45` | 315 градусов |
| `TRUE` | Сохранять |
| `FALSE` | Не сохранять |

## `enums.rotation_mode`

Используется в: [`variable.align_location`](actions/variable.md#variablealign_location)

| Вариант | Название |
|:--|:--|
| `KEEP` | Включить |
| `REMOVE` | Выключить |

## `enums.round_type`

Используется в: [`variable.round`](actions/variable.md#variableround)

| Вариант | Название |
|:--|:--|
| `ROUND` | Обычное округление |
| `FLOOR` | Округление до меньшего |
| `CEIL` | Округление до большего |

## `enums.scope`

Используется в: [`variable.cell_load_all`](actions/variable.md#variablecell_load_all), [`variable.get_list_variables`](actions/variable.md#variableget_list_variables), [`variable.purge`](actions/variable.md#variablepurge)

| Вариант | Название |
|:--|:--|
| `GAME` | Игровые |
| `SAVE` | Сохранённые |
| `LOCAL` | Локальные |
| `LINE` | Строчные |

## `enums.screams`

Используется в: [`entity.set_goat_screaming`](actions/entity.md#entityset_goat_screaming)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.search_mode`

Используется в: [`variable.get_index_of_subtext`](actions/variable.md#variableget_index_of_subtext), [`variable.get_list_index_of_value`](actions/variable.md#variableget_list_index_of_value)

| Вариант | Название |
|:--|:--|
| `FIRST` | С начала (первый индекс) |
| `LAST` | С конца (последний индекс) |

## `enums.selection_mode`

Используется в: [`controller.isolated_selection`](actions/controller.md#controllerisolated_selection)

| Вариант | Название |
|:--|:--|
| `DEFAULT` | По умолчанию |
| `CURRENT` | Текущая выборка |
| `EMPTY` | Пустая выборка |
| `FOR_EACH` | Проход по выборке |

## `enums.selection_type`

Используется в: [`select.add_event_target`](actions/select.md#selectadd_event_target), [`select.event_target`](actions/select.md#selectevent_target)

| Вариант | Название |
|:--|:--|
| `DEFAULT` | По умолчанию |
| `KILLER` | Убийца |
| `DAMAGER` | Атакующий |
| `VICTIM` | Жертва |
| `SHOOTER` | Стрелок |
| `PROJECTILE` | Снаряд стрелка |

## `enums.server_type`

Используется в: [`entity.disguise_as_player`](actions/entity.md#entitydisguise_as_player), [`entity.set_mannequin_skin`](actions/entity.md#entityset_mannequin_skin), [`player.set_skin`](actions/player.md#playerset_skin)

| Вариант | Название |
|:--|:--|
| `MOJANG` | Скин Mojang |
| `SERVER` | Скин JustMC |
| `SERVER_DEFAULT` | Скин JustMC (по умолчанию) |

## `enums.setting_mode`

Используется в: [`player.set_chat_completions`](actions/player.md#playerset_chat_completions), [`variable.set_bundle_items`](actions/variable.md#variableset_bundle_items), [`variable.set_item_contents`](actions/variable.md#variableset_item_contents)

| Вариант | Название |
|:--|:--|
| `ADD` | Добавить |
| `SET` | Установить |
| `REMOVE` | Удалить |

## `enums.setup_mode`

Используется в: [`variable.edit_item_custom_model_data`](actions/variable.md#variableedit_item_custom_model_data)

| Вариант | Название |
|:--|:--|
| `SET` | Установка |
| `ADD` | Добавление |
| `REMOVE_ALL` | Удалить все |
| `REMOVE_FIRST` | Удалить первую запись |
| `REMOVE_LAST` | Удалить последнюю запись |

## `enums.shape`

Используется в: [`variable.location_is_near`](actions/variable.md#variablelocation_is_near)

| Вариант | Название |
|:--|:--|
| `SPHERE` | Сфера |
| `CIRCLE` | Круг |
| `CUBE` | Куб |
| `SQUARE` | Квадрат |

## `enums.sheared`

Используется в: [`entity.set_sheep_sheared`](actions/entity.md#entityset_sheep_sheared)

| Вариант | Название |
|:--|:--|
| `TRUE` | Без шерсти |
| `FALSE` | С шерстью |

## `enums.should_burn`

Используется в: [`entity.set_should_burn_in_day`](actions/entity.md#entityset_should_burn_in_day)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.should_drop_leash`

Используется в: [`world.set_event_should_drop_leash`](actions/world.md#worldset_event_should_drop_leash)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.should_expire`

Используется в: [`world.spawn_falling_block`](actions/world.md#worldspawn_falling_block)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.should_play_effect`

Используется в: [`world.set_event_should_play_effect`](actions/world.md#worldset_event_should_play_effect)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.show_arms`

Используется в: [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.show_bottom`

Используется в: [`world.spawn_end_crystal`](actions/world.md#worldspawn_end_crystal)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.show_decorations`

Используется в: [`world.add_item_dialog_body`](actions/world.md#worldadd_item_dialog_body)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.show_icon`

Используется в: [`entity.give_potion_effects`](actions/entity.md#entitygive_potion_effects), [`player.give_potion_effect`](actions/player.md#playergive_potion_effect), [`variable.add_item_potion_effects`](actions/variable.md#variableadd_item_potion_effects)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.show_label`

Используется в: [`world.add_single_option_dialog_input`](actions/world.md#worldadd_single_option_dialog_input), [`world.add_text_box_dialog_input`](actions/world.md#worldadd_text_box_dialog_input)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.show_tooltip`

Используется в: [`world.add_item_dialog_body`](actions/world.md#worldadd_item_dialog_body)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.shrieking`

Используется в: [`world.set_sculk_shrieker_shrieking`](actions/world.md#worldset_sculk_shrieker_shrieking)

| Вариант | Название |
|:--|:--|
| `TRUE` | Кричащий |
| `FALSE` | Не кричит |

## `enums.side`

Используется в: [`player.display_sign_text`](actions/player.md#playerdisplay_sign_text), [`variable.get_decorate_pot_sherd`](actions/variable.md#variableget_decorate_pot_sherd), [`world.set_decorate_pot_sherd`](actions/world.md#worldset_decorate_pot_sherd), [`world.set_sign_text`](actions/world.md#worldset_sign_text), [`world.set_sign_text_color`](actions/world.md#worldset_sign_text_color)

| Вариант | Название |
|:--|:--|
| `BACK` | Задняя сторона |
| `LEFT` | Левая сторона |
| `RIGHT` | Правая сторона |
| `FRONT` | Передняя сторона |
| `ALL` | Все |

## `enums.sign_line`

Используется в: [`variable.get_sign_text`](actions/variable.md#variableget_sign_text)

| Вариант | Название |
|:--|:--|
| `FIRST` | Первая строка |
| `SECOND` | Вторая строка |
| `THIRD` | Третья строка |
| `FOURTH` | Четвёртая строка |
| `ALL` | Все строки |

## `enums.sign_text_color`

Используется в: [`world.set_sign_text_color`](actions/world.md#worldset_sign_text_color)

| Вариант | Название |
|:--|:--|
| `WHITE` | Белый |
| `ORANGE` | Оранжевый |
| `MAGENTA` | Пурпурный |
| `LIGHT_BLUE` | Голубой |
| `YELLOW` | Жёлтый |
| `LIME` | Лаймовый |
| `PINK` | Розовый |
| `GRAY` | Серый |
| `LIGHT_GRAY` | Светло-серый |
| `CYAN` | Бирюзовый |
| `PURPLE` | Фиолетовый |
| `BLUE` | Синий |
| `BROWN` | Коричневый |
| `GREEN` | Зелёный |
| `RED` | Красный |
| `BLACK` | Чёрный |

## `enums.silenced`

Используется в: [`entity.set_silenced`](actions/entity.md#entityset_silenced)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.silent`

Используется в: [`entity.set_armor_items`](actions/entity.md#entityset_armor_items), [`entity.set_shulker_peek`](actions/entity.md#entityset_shulker_peek)

| Вариант | Название |
|:--|:--|
| `TRUE` | Нет |
| `FALSE` | Да |

## `enums.sitting`

Используется в: [`entity.set_sitting`](actions/entity.md#entityset_sitting)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.sky_effect`

Используется в: [`player.set_boss_bar`](actions/player.md#playerset_boss_bar)

| Вариант | Название |
|:--|:--|
| `NONE` | Отсутствует |
| `FOG` | Туман |
| `DARK_SKY` | Тёмное небо |
| `FOG_AND_DARK_SKY` | Туман и тёмное небо |

## `enums.sleep`

Используется в: [`entity.sleep`](actions/entity.md#entitysleep)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.slot`

Используется в: [`entity.get_equipment_item`](actions/entity.md#entityget_equipment_item), [`entity.retrieve_fishing_hook`](actions/entity.md#entityretrieve_fishing_hook), [`entity.set_equipment_item`](actions/entity.md#entityset_equipment_item), [`player.set_equipment`](actions/player.md#playerset_equipment), [`variable.get_item_attribute`](actions/variable.md#variableget_item_attribute), [`variable.set_item_attribute`](actions/variable.md#variableset_item_attribute), [`world.set_campfire_item`](actions/world.md#worldset_campfire_item)

| Вариант | Название |
|:--|:--|
| `MAIN_HAND` | Основная рука |
| `OFF_HAND` | Второстепенная рука |
| `HAND` | Основная рука |
| `FEET` | Ботинки |
| `LEGS` | Поножи |
| `CHEST` | Нагрудник |
| `HEAD` | Шлем |
| `BODY` | Тело |
| `SADDLE` | Седло |
| `FIRST` | Первый |
| `SECOND` | Второй |
| `THIRD` | Третий |
| `FOURTH` | Четвёртый |
| `ALL` | Все |
| `BOOTS` | Ботинки |
| `LEGGINGS` | Поножи |
| `ARMOR` | Любая броня |

## `enums.small`

Используется в: [`world.spawn_armor_stand`](actions/world.md#worldspawn_armor_stand)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.sort_mode`

Используется в: [`variable.sort_any_list`](actions/variable.md#variablesort_any_list)

| Вариант | Название |
|:--|:--|
| `ASCENDING` | По возрастанию |
| `DESCENDING` | По убыванию |

## `enums.sort_order`

Используется в: [`variable.sort_any_map`](actions/variable.md#variablesort_any_map)

| Вариант | Название |
|:--|:--|
| `ASCENDING` | По возрастанию |
| `DESCENDING` | По убыванию |

## `enums.sort_type`

Используется в: [`variable.sort_any_map`](actions/variable.md#variablesort_any_map)

| Вариант | Название |
|:--|:--|
| `KEYS` | По ключам |
| `VALUES` | По значениям |

## `enums.sound_variant`

Используется в: [`entity.set_wolf_sound_variant`](actions/entity.md#entityset_wolf_sound_variant)

| Вариант | Название |
|:--|:--|
| `ANGRY` | Злой |
| `BIG` | Большой |
| `CLASSIC` | Обычный |
| `CUTE` | Добрый |
| `GRUMPY` | Сварливый |
| `PUGLIN` | Мопс |
| `SAD` | Грустный |

## `enums.source`

Используется в: [`player.stop_sounds_by_source`](actions/player.md#playerstop_sounds_by_source), [`variable.get_block_sound`](actions/variable.md#variableget_block_sound), [`variable.set_sound_source`](actions/variable.md#variableset_sound_source)

| Вариант | Название |
|:--|:--|
| `MASTER` | Общий (master) |
| `MUSIC` | Музыка (music) |
| `RECORD` | Музыкальные блоки (record) |
| `WEATHER` | Погода (weather) |
| `BLOCK` | Блоки (block) |
| `HOSTILE` | Враждебные существа (hostile) |
| `NEUTRAL` | Дружелюбные существа (neutral) |
| `PLAYER` | Игроки (player) |
| `AMBIENT` | Окружение (ambient) |
| `VOICE` | Голос/Речь (voice) |
| `UI` | Интерфейс (ui) |
| `BREAK` | Ломание |
| `PLACE` | Установка |
| `HIT` | Процесс ломания |
| `FALL` | Падение на блок |
| `STEP` | Передвижение по блоку |

## `enums.state`

Используется в: [`entity.set_sniffer_state`](actions/entity.md#entityset_sniffer_state), [`world.set_potent_sulfur_state`](actions/world.md#worldset_potent_sulfur_state)

| Вариант | Название |
|:--|:--|
| `IDLING` | Обычное состояние |
| `FEELING_HAPPY` | Чувствует себя счастливым |
| `SCENTING` | Идёт по следу |
| `SNIFFING` | Нюхает |
| `SEARCHING` | Ищет |
| `DIGGING` | Копает |
| `RISING` | Поднимается |
| `DRY` | Сухое |
| `WET` | Мокрое |
| `DORMANT` | Бездействующее |
| `ERUPTING` | Извергающееся |
| `CONTINUOUS` | Непрерывное |

## `enums.stinger`

Используется в: [`entity.set_bee_has_stinger`](actions/entity.md#entityset_bee_has_stinger)

| Вариант | Название |
|:--|:--|
| `TRUE` | Есть |
| `FALSE` | Нет |

## `enums.stop_on_arrival`

Используется в: [`entity.move_to_location`](actions/entity.md#entitymove_to_location)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.strikethrough`

Используется в: [`variable.set_component_decorations`](actions/variable.md#variableset_component_decorations)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не установлено |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.strip_type`

Используется в: [`variable.strip_text`](actions/variable.md#variablestrip_text)

| Вариант | Название |
|:--|:--|
| `ALL` | В начале и в конце |
| `START` | В начале |
| `END` | В конце |
| `INDENT` | Отступы |

## `enums.style`

Используется в: [`player.set_boss_bar`](actions/player.md#playerset_boss_bar), [`world.wobble_decorated_pot`](actions/world.md#worldwobble_decorated_pot)

| Вариант | Название |
|:--|:--|
| `POSITIVE` | Позитивное |
| `NEGATIVE` | Негативное |
| `PROGRESS` | Сплошной |
| `NOTCHED_6` | 6 сегментов |
| `NOTCHED_10` | 10 сегментов |
| `NOTCHED_12` | 12 сегментов |
| `NOTCHED_20` | 20 сегментов |

## `enums.target_mode`

| Вариант | Название |
|:--|:--|
| `CURRENT_TARGET` | Цель события |
| `CURRENT_SELECTION` | Текущая цель |
| `NO_TARGET` | Без цели |
| `FOR_EACH_IN_SELECTION` | Каждая цель в выборке |

## `enums.template_match`

Используется в: [`world.add_custom_smithing_transform_recipe`](actions/world.md#worldadd_custom_smithing_transform_recipe), [`world.add_custom_smithing_trim_recipe`](actions/world.md#worldadd_custom_smithing_trim_recipe)

| Вариант | Название |
|:--|:--|
| `EXACT` | Полное соответствие |
| `IGNORE_NAME_DURABILITY` | Игнорировать имя и прочность |
| `IGNORE_NAME_DURABILITY_ENCHANTMENTS` | Игнорировать имя, прочность и зачарования |
| `CUSTOM_TAGS_CONTAINS` | По содержанию кастомных тегов |
| `MINECRAFT_TAG` | По содержанию Minecraft-тегов |
| `ITEM_TYPE` | Тип предмета |

## `enums.text_alignment`

Используется в: [`entity.set_text_display_alignment`](actions/entity.md#entityset_text_display_alignment)

| Вариант | Название |
|:--|:--|
| `CENTER` | По центру |
| `LEFT` | Слева |
| `RIGHT` | Справа |

## `enums.ticking_locked`

Используется в: [`entity.set_freeze_ticks`](actions/entity.md#entityset_freeze_ticks), [`player.set_freeze_ticks`](actions/player.md#playerset_freeze_ticks)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.time_unit`

Используется в: [`code.wait`](actions/code.md#codewait)

| Вариант | Название |
|:--|:--|
| `TICKS` | Тики |
| `SECONDS` | Секунды |
| `MINUTES` | Минуты |

## `enums.tooltip_hidden`

Используется в: [`variable.set_item_hidden_tooltip`](actions/variable.md#variableset_item_hidden_tooltip)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.tracked`

Используется в: [`variable.set_compass_lodestone`](actions/variable.md#variableset_compass_lodestone)

| Вариант | Название |
|:--|:--|
| `TRUE` | Проверять |
| `FALSE` | Не проверять |

## `enums.tree_type`

Используется в: [`world.generate_tree`](actions/world.md#worldgenerate_tree)

| Вариант | Название |
|:--|:--|
| `TREE` | Обычное дерево |
| `BIG_TREE` | Большое дерево |
| `REDWOOD` | Обычная ель |
| `TALL_REDWOOD` | Высокая ель |
| `BIRCH` | Обычная берёза |
| `JUNGLE` | Дерево джунглей |
| `SMALL_JUNGLE` | Маленькое дерево джунглей |
| `COCOA_TREE` | Дерево джунглей с какао-бобами |
| `JUNGLE_BUSH` | Куст джунглей |
| `RED_MUSHROOM` | Красный гриб |
| `BROWN_MUSHROOM` | Коричневый гриб |
| `SWAMP` | Болотное дерево |
| `ACACIA` | Акация |
| `DARK_OAK` | Тёмный дуб |
| `MEGA_REDWOOD` | Огромная секвойя |
| `MEGA_PINE` | Огромная сосна |
| `TALL_BIRCH` | Высокая берёза |
| `CHORUS_PLANT` | Дерево хоруса |
| `CRIMSON_FUNGUS` | Багровый гриб |
| `WARPED_FUNGUS` | Искажённый гриб |
| `AZALEA` | Азалия |
| `MANGROVE` | Мангровое дерево |
| `TALL_MANGROVE` | Высокое мангровое дерево |
| `CHERRY` | Вишня |
| `PALE_OAK` | Бледный дуб |
| `PALE_OAK_CREAKING` | Бледный дуб со скрипцевиной |

## `enums.type`

Используется в: [`code.call_exception`](actions/code.md#codecall_exception), [`entity.set_llama_type`](actions/entity.md#entityset_llama_type), [`player.display_particle_cube`](actions/player.md#playerdisplay_particle_cube), [`variable.average`](actions/variable.md#variableaverage), [`variable.get_coordinate`](actions/variable.md#variableget_coordinate), [`variable.get_particle_spread`](actions/variable.md#variableget_particle_spread), [`variable.locations_distance`](actions/variable.md#variablelocations_distance), [`variable.set_coordinate`](actions/variable.md#variableset_coordinate), [`variable.shift_coordinate`](actions/variable.md#variableshift_coordinate), [`world.create_dialog`](actions/world.md#worldcreate_dialog), [`world.set_dialog_type`](actions/world.md#worldset_dialog_type)

| Вариант | Название |
|:--|:--|
| `WARNING` | Предупреждение |
| `ERROR` | Ошибка |
| `FATAL` | Критическая |
| `CREAMY` | Бежевый |
| `WHITE` | Белый |
| `BROWN` | Коричневый |
| `GRAY` | Серый |
| `MULTI_ACTION` | Несколько кнопок |
| `MULTI_ACTION_WITH_EXIT` | Несколько кнопок и кнопка выхода |
| `CONFIRMATION` | Подтверждение (да/нет) |
| `NOTICE` | Уведомление (одна кнопка) |
| `SOLID` | Заполненный |
| `HOLLOW` | Полый |
| `WIREFRAME` | Каркас |
| `X` | Ось X |
| `Y` | Ось Y |
| `Z` | Ось Z |
| `YAW` | Горизонтальный поворот |
| `PITCH` | Вертикальный поворот |
| `THREE_D` | В объёме |
| `TWO_D` | В плоскости |
| `ALTITUDE` | По высоте (Y) |
| `SQUARED_3D` | Квадрат расстояния в объёме (x²+y²+z²) |
| `SQUARED_2D` | Квадрат расстояния в плоскости (x²+z²) |
| `ARITHMETIC` | Среднее арифметическое |
| `GEOMETRIC` | Среднее геометрическое |
| `HARMONIC` | Среднее гармоническое |
| `QUADRATIC` | Среднее квадратическое |
| `VERTICAL` | Вертикальная |
| `HORIZONTAL` | Горизонтальная |

## `enums.unbreakable`

Используется в: [`variable.set_item_unbreakable`](actions/variable.md#variableset_item_unbreakable)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.underlined`

Используется в: [`variable.set_component_decorations`](actions/variable.md#variableset_component_decorations)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | Не установлено |
| `FALSE` | Нет |
| `TRUE` | Да |

## `enums.unit_of_measurement`

Используется в: [`player.display_particle_line`](actions/player.md#playerdisplay_particle_line), [`player.display_particle_ray`](actions/player.md#playerdisplay_particle_ray)

| Вариант | Название |
|:--|:--|
| `POINTS` | По количеству |
| `DISTANCE` | По расстоянию |

## `enums.unix_lines`

Используется в: [`variable.get_text_regex_groups`](actions/variable.md#variableget_text_regex_groups), [`variable.regex_replace_text`](actions/variable.md#variableregex_replace_text)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включено |
| `FALSE` | Выключено |

## `enums.update_blocks`

Используется в: [`world.set_block`](actions/world.md#worldset_block)

| Вариант | Название |
|:--|:--|
| `TRUE` | Обновлять |
| `FALSE` | Не обновлять |

## `enums.value`

Используется в: [`variable.get_item_type`](actions/variable.md#variableget_item_type)

| Вариант | Название |
|:--|:--|
| `ID` | ID предмета |
| `NAME` | Имя предмета |
| `ITEM` | Предмет |

## `enums.value_type`

Используется в: [`entity.get_nbt`](actions/entity.md#entityget_nbt), [`player.get_nbt`](actions/player.md#playerget_nbt), [`variable.edit_item_custom_model_data`](actions/variable.md#variableedit_item_custom_model_data), [`variable.get_block_material`](actions/variable.md#variableget_block_material), [`variable.get_light_level`](actions/variable.md#variableget_light_level), [`variable.get_text_similarity`](actions/variable.md#variableget_text_similarity), [`variable.get_tile_block_nbt`](actions/variable.md#variableget_tile_block_nbt), [`variable.obtain_item_custom_model_data`](actions/variable.md#variableobtain_item_custom_model_data)

| Вариант | Название |
|:--|:--|
| `ANY_VALUE` | Любое значение |
| `NBT_STRING` | NBT-строка |
| `FLOATS` | Плавающие значения (floats) |
| `BOOLEANS` | Булевые значения (booleans) |
| `STRINGS` | Строковые значения (strings) |
| `COLORS` | Список цветов (colors) |
| `SIMILARITY` | Коэффициент схожести |
| `LEVENSHTEIN_DISTANCE` | Расстояние Левенштейна |
| `ID` | ID блока |
| `ID_WITH_DATA` | ID и данные блока |
| `NAME` | Имя блока |
| `ITEM` | Как предмет |
| `TOTAL` | Полное освещение |
| `SKY` | Свет от неба |
| `BLOCKS` | Свет от блоков |

## `enums.variable_type`

Используется в: [`variable.is_type`](actions/variable.md#variableis_type)

| Вариант | Название |
|:--|:--|
| `NUMBER` | Число |
| `TEXT` | Текст |
| `LOCATION` | Местоположение |
| `ITEM` | Предмет |
| `POTION` | Зелье |
| `SOUND` | Звук |
| `PARTICLE` | Частица |
| `VECTOR` | Вектор |
| `ARRAY` | Список |
| `MAP` | Словарь |

## `enums.variant`

Используется в: [`entity.set_chicken_type`](actions/entity.md#entityset_chicken_type), [`entity.set_cow_type`](actions/entity.md#entityset_cow_type), [`entity.set_pig_type`](actions/entity.md#entityset_pig_type), [`entity.set_zombie_nautilus_variant`](actions/entity.md#entityset_zombie_nautilus_variant), [`variable.cosine`](actions/variable.md#variablecosine), [`variable.cotangent`](actions/variable.md#variablecotangent), [`variable.sine`](actions/variable.md#variablesine), [`variable.tangent`](actions/variable.md#variabletangent)

| Вариант | Название |
|:--|:--|
| `COLD` | Снежная |
| `WARM` | Тропическая |
| `TEMPERATE` | Обычная |
| `COSINE` | Косинус |
| `ARCCOSINE` | Арккосинус |
| `HYPERBOLIC_COSINE` | Гиперболический косинус |
| `HYPERBOLIC_ARCCOSINE` | Гиперболический арккосинус |
| `COTANGENT` | Котангенс |
| `ARCCOTANGENT` | Арккотангенс |
| `HYPERBOLIC_COTANGENT` | Гиперболический котангенс |
| `HYPERBOLIC_ARCCOTANGENT` | Гиперболический арккотангенс |
| `SINE` | Синус |
| `ARCSINE` | Арксинус |
| `HYPERBOLIC_SINE` | Гиперболический синус |
| `HYPERBOLIC_ARCSINE` | Гиперболический арксинус |
| `TANGENT` | Тангенс |
| `ARCTANGENT` | Арктангенс |
| `HYPERBOLIC_TANGENT` | Гиперболический тангенс |
| `HYPERBOLIC_ARCTANGENT` | Гиперболический арктангенс |

## `enums.vector_component`

Используется в: [`variable.get_vector_component`](actions/variable.md#variableget_vector_component), [`variable.set_vector_component`](actions/variable.md#variableset_vector_component)

| Вариант | Название |
|:--|:--|
| `X` | Координата X |
| `Y` | Координата Y |
| `Z` | Координата Z |

## `enums.visibility`

Используется в: [`entity.set_custom_name_visibility`](actions/entity.md#entityset_custom_name_visibility)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.visible`

Используется в: [`player.set_nametag_visible`](actions/player.md#playerset_nametag_visible), [`world.spawn_item_frame`](actions/world.md#worldspawn_item_frame)

| Вариант | Название |
|:--|:--|
| `TRUE` | Да |
| `FALSE` | Нет |

## `enums.visible_to_self`

Используется в: [`player.disguise_as_block`](actions/player.md#playerdisguise_as_block), [`player.disguise_as_entity`](actions/player.md#playerdisguise_as_entity), [`player.disguise_as_item`](actions/player.md#playerdisguise_as_item)

| Вариант | Название |
|:--|:--|
| `TRUE` | Видно |
| `FALSE` | Не видно |

## `enums.visual_fire`

Используется в: [`entity.set_visual_fire`](actions/entity.md#entityset_visual_fire), [`player.set_visual_fire`](actions/player.md#playerset_visual_fire)

| Вариант | Название |
|:--|:--|
| `NOT_SET` | По умолчанию |
| `FALSE` | Выключить |
| `TRUE` | Включить |

## `enums.wait_type`

Используется в: [`entity.set_fishing_wait`](actions/entity.md#entityset_fishing_wait)

| Вариант | Название |
|:--|:--|
| `MIN_MAX_WAIT` | Минимальная и максимальная задержка |
| `WAIT` | Текущая задержка |
| `MIN_WAIT` | Минимальная задержка |
| `MAX_WAIT` | Максимальная задержка |

## `enums.waxed`

Используется в: [`world.set_sign_waxed`](actions/world.md#worldset_sign_waxed)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.wearing`

Используется в: [`entity.set_wearing_saddle`](actions/entity.md#entityset_wearing_saddle)

| Вариант | Название |
|:--|:--|
| `TRUE` | Включить |
| `FALSE` | Выключить |

## `enums.weather_type`

Используется в: [`player.set_weather`](actions/player.md#playerset_weather), [`world.set_world_weather`](actions/world.md#worldset_world_weather)

| Вариант | Название |
|:--|:--|
| `CLEAR` | Ясная |
| `RAINING` | Дождливая |
| `THUNDER` | Гроза |
| `DOWNFALL` | Дождливая |

## `enums.weathering_state`

Используется в: [`entity.set_copper_golem_weathering`](actions/entity.md#entityset_copper_golem_weathering)

| Вариант | Название |
|:--|:--|
| `UNAFFECTED` | Нет (unaffected) |
| `EXPOSED` | Небольшое окисление (exposed) |
| `WEATHERED` | Сильное окисление (weathered) |
| `OXIDIZED` | Окисленный (oxidized) |

## `enums.wolf_type`

Используется в: [`entity.set_wolf_type`](actions/entity.md#entityset_wolf_type)

| Вариант | Название |
|:--|:--|
| `ASHEN` | Пепельный |
| `SNOWY` | Снежный |
| `RUSTY` | Рыжий |
| `BLACK` | Чёрный |
| `CHESTNUT` | Каштановый |
| `SPOTTED` | Пятнистый |
| `STRIPED` | Полосатый |
| `PALE` | Обычный |
| `WOODS` | Лесной |
