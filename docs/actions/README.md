# Действия

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

**Все действия** · [Игрок](player.md) · [Сущность](entity.md) · [Мир](world.md) · [Переменные](variable.md) · [Выборка](select.md) · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

Имя действия в jmcpy состоит из раздела и идентификатора без префикса: `player_send_message` →
`player.send_message`, `if_player_is_sneaking` → `player.is_sneaking`, `game_set_block` →
`world.set_block`, `set_variable_add` → `variable.add`. Первый аргумент передаётся по позиции,
остальные - по имени, цель - параметром `select`.

| Раздел | Действий | Условий |
|:--|--:|--:|
| [Игрок](player.md) (`player`) | 181 | 43 |
| [Сущность](entity.md) (`entity`) | 224 | 22 |
| [Мир](world.md) (`world`) | 145 | 23 |
| [Переменные](variable.md) (`variable`) | 345 | 34 |
| [Выборка](select.md) (`select`) | 34 | - |
| [Повторения](repeat.md) (`repeat`) | 11 | - |
| [Контроллер](controller.md) (`controller`) | 6 | - |
| [Код](code.md) (`code`) | 7 | - |

## Цели

Цель действия задаётся параметром `select=target.killer_player` (допустима строка
`select="killer_player"`), для целого блока - `with target.killer_player:`. Без параметра действие
выполняется для цели события.

| Цель | Название | Описание |
|:--|:--|:--|
| `target.all_entities` | Все сущности | Все сущности в мире, кроме игроков. |
| `target.all_mobs` | Все мобы | Все мобы в мире. |
| `target.all_players` | Все игроки | Все игроки в мире. |
| `target.current` | Текущая цель | Игроки, мобы и существа, выбранные с помощью "Выбрать цель". |
| `target.damager_entity` | Атакующая сущность | Сущность, которая атаковала жертву в этом событии. |
| `target.damager_player` | Атакующий | Игрок, который атаковал жертву в этом событии. |
| `target.default` | По умолчанию | Цель события. |
| `target.default_entity` | Сущность по умолчанию | Сущность, которая спровоцировала данное событие. |
| `target.default_player` | Игрок по умолчанию | Игрок, который спровоцировал данное событие. |
| `target.killer_entity` | Убийца | Сущность, которая убила жертву в этом событии. |
| `target.killer_player` | Убийца | Игрок, который убил жертву в этом событии. |
| `target.last_entity` | Последняя сущность | Последняя появившаяся сущность в мире, кроме игроков. |
| `target.projectile` | Снаряд стрелка | Выбирает сущность, которую запустил стрелок. |
| `target.random_entity` | Случайная сущность | Случайная сущность в мире. |
| `target.random_player` | Случайный игрок | Случайный игрок в мире. |
| `target.shooter_entity` | Стрелок | Сущность, которая выстрелила в этом событии. |
| `target.shooter_player` | Стрелок | Игрок, который выстрелил в этом событии. |
| `target.victim_entity` | Жертва | Сущность, которая получила урон или погибла в этом событии. |
| `target.victim_player` | Жертва | Игрок, который получил урон или погиб в этом событии. |

## Указатель по названиям

| Название | jmcpy | Раздел |
|:--|:--|:--|
| game_set_hardcore | [`world.set_hardcore`](world.md#worldset_hardcore) | Мир |
| Адамарово произведение векторов | [`variable.hadamard_vector_product`](variable.md#variablehadamard_vector_product) | Переменные |
| Активировать блок | [`world.set_block_powered`](world.md#worldset_block_powered) | Мир |
| Арктангенс значений (atan2) | [`variable.atan2`](variable.md#variableatan2) | Переменные |
| Атака была критической | [`world.event_attack_is_critical`](world.md#worldevent_attack_is_critical) | Мир |
| Бежит | [`player.is_sprinting`](player.md#playeris_sprinting) | Игрок |
| Ближайшее число | [`variable.find_nearest_number`](variable.md#variablefind_nearest_number) | Переменные |
| Блок запитан редстоуном | [`world.block_powered`](world.md#worldblock_powered) | Мир |
| Блок имеет Minecraft-тег | [`variable.block_is_minecraft_tagged`](variable.md#variableblock_is_minecraft_tagged) | Переменные |
| Блок равен | [`variable.block_equals`](variable.md#variableblock_equals) | Переменные |
| Блок равен | [`world.block_equals`](world.md#worldblock_equals) | Мир |
| Блок события равен | [`world.event_block_equals`](world.md#worldevent_block_equals) | Мир |
| Блок является твёрдым | [`variable.block_is_solid`](variable.md#variableblock_is_solid) | Переменные |
| Блок-сущность имеет кастомный тег | [`world.tile_block_has_custom_tag`](world.md#worldtile_block_has_custom_tag) | Мир |
| Больше | [`variable.greater`](variable.md#variablegreater) | Переменные |
| Больше или равна | [`variable.greater_or_equals`](variable.md#variablegreater_or_equals) | Переменные |
| В диапазоне | [`variable.in_range`](variable.md#variablein_range) | Переменные |
| В диапазоне | [`variable.number_in_range`](variable.md#variablenumber_in_range) | Переменные |
| Векторное произведение двух векторов | [`variable.vector_cross_product`](variable.md#variablevector_cross_product) | Переменные |
| Вернуть поплавок | [`entity.retrieve_fishing_hook`](entity.md#entityretrieve_fishing_hook) | Сущность |
| Вернуться до вызова | [`code.return_function`](code.md#codereturn_function) | Код |
| Взорваться | [`entity.explode`](entity.md#entityexplode) | Сущность |
| Внутри региона | [`entity.in_area`](entity.md#entityin_area) | Сущность |
| Внутри региона | [`player.in_area`](player.md#playerin_area) | Игрок |
| Возврат события | [`world.uncancel_event`](world.md#worlduncancel_event) | Мир |
| Вставить значение в список | [`variable.insert_list_value`](variable.md#variableinsert_list_value) | Переменные |
| Выбрать вкладку достижений | [`player.select_advancement_tab`](player.md#playerselect_advancement_tab) | Игрок |
| Выбрать все сущности | [`select.all_entities`](select.md#selectall_entities) | Выборка |
| Выбрать всех игроков | [`select.all_players`](select.md#selectall_players) | Выборка |
| Выбрать всех мобов | [`select.all_mobs`](select.md#selectall_mobs) | Выборка |
| Выбрать игрока по имени | [`select.player_by_name`](select.md#selectplayer_by_name) | Выборка |
| Выбрать игрока по условию | [`select.player_by_conditional`](select.md#selectplayer_by_conditional) | Выборка |
| Выбрать моба по имени | [`select.mob_by_name`](select.md#selectmob_by_name) | Выборка |
| Выбрать последнего появившегося моба | [`select.last_mob`](select.md#selectlast_mob) | Выборка |
| Выбрать последнюю появившуюся сущность | [`select.last_entity`](select.md#selectlast_entity) | Выборка |
| Выбрать случайного игрока | [`select.random_player`](select.md#selectrandom_player) | Выборка |
| Выбрать случайного моба | [`select.random_mob`](select.md#selectrandom_mob) | Выборка |
| Выбрать случайную сущность | [`select.random_entity`](select.md#selectrandom_entity) | Выборка |
| Выбрать сущность по имени | [`select.entity_by_name`](select.md#selectentity_by_name) | Выборка |
| Выбрать сущность по условию | [`select.entity_by_conditional`](select.md#selectentity_by_conditional) | Выборка |
| Выбрать цель события | [`select.event_target`](select.md#selectevent_target) | Выборка |
| Выгнать игрока | [`player.kick`](player.md#playerkick) | Игрок |
| Выгрузить все ячейки | [`variable.cell_unload_all`](variable.md#variablecell_unload_all) | Переменные |
| Выгрузить ячейку | [`variable.cell_unload`](variable.md#variablecell_unload) | Переменные |
| Выдать предмет | [`player.give_items`](player.md#playergive_items) | Игрок |
| Выдать случайный предмет | [`player.give_random_item`](player.md#playergive_random_item) | Игрок |
| Выдать эффект | [`player.give_potion_effect`](player.md#playergive_potion_effect) | Игрок |
| Выдать эффекты | [`entity.give_potion_effects`](entity.md#entitygive_potion_effects) | Сущность |
| Вызвать ошибку | [`code.call_exception`](code.md#codecall_exception) | Код |
| Вызвать случайный тик блока | [`world.random_tick_block`](world.md#worldrandom_tick_block) | Мир |
| Выйти из блока с меткой | [`code.break_label`](code.md#codebreak_label) | Код |
| Выровнять вектор | [`variable.align_to_axis_vector`](variable.md#variablealign_to_axis_vector) | Переменные |
| Высадить из транспорта | [`entity.leave_vehicle`](entity.md#entityleave_vehicle) | Сущность |
| Высадить из транспорта | [`player.leave_vehicle`](player.md#playerleave_vehicle) | Игрок |
| Вычитание чисел (-) | [`variable.subtract`](variable.md#variablesubtract) | Переменные |
| Гамма-функция | [`variable.gamma_function`](variable.md#variablegamma_function) | Переменные |
| Группа предметов не имеет задержку | [`player.item_group_is_not_on_cooldown`](player.md#playeritem_group_is_not_on_cooldown) | Игрок |
| Деление векторов | [`variable.divide_vector`](variable.md#variabledivide_vector) | Переменные |
| Деление чисел (÷) | [`variable.divide`](variable.md#variabledivide) | Переменные |
| Держит предмет | [`player.is_holding`](player.md#playeris_holding) | Игрок |
| Диалог | [`player.send_dialogue`](player.md#playersend_dialogue) | Игрок |
| Добавить атрибут предмету | [`variable.set_item_attribute`](variable.md#variableset_item_attribute) | Переменные |
| Добавить все сущности | [`select.add_all_entities`](select.md#selectadd_all_entities) | Выборка |
| Добавить всех игроков | [`select.add_all_players`](select.md#selectadd_all_players) | Выборка |
| Добавить всех мобов | [`select.add_all_mobs`](select.md#selectadd_all_mobs) | Выборка |
| Добавить выбор варианта | [`world.add_single_option_dialog_input`](world.md#worldadd_single_option_dialog_input) | Мир |
| Добавить достижение | [`player.add_advancement`](player.md#playeradd_advancement) | Игрок |
| Добавить зачарование предмету | [`variable.add_item_enchantment`](variable.md#variableadd_item_enchantment) | Переменные |
| Добавить значение | [`variable.append_value`](variable.md#variableappend_value) | Переменные |
| Добавить игрока по имени/UUID | [`select.add_player_by_name`](select.md#selectadd_player_by_name) | Выборка |
| Добавить игрока по условию | [`select.add_player_by_conditional`](select.md#selectadd_player_by_conditional) | Выборка |
| Добавить кнопку в диалоговое окно | [`world.add_dialog_button`](world.md#worldadd_dialog_button) | Мир |
| Добавить кузнечный рецепт отделки | [`world.add_custom_smithing_trim_recipe`](world.md#worldadd_custom_smithing_trim_recipe) | Мир |
| Добавить кузнечный рецепт улучшения | [`world.add_custom_smithing_transform_recipe`](world.md#worldadd_custom_smithing_transform_recipe) | Мир |
| Добавить моба по имени/UUID | [`select.add_mob_by_name`](select.md#selectadd_mob_by_name) | Выборка |
| Добавить переключатель | [`world.add_boolean_option_dialog_input`](world.md#worldadd_boolean_option_dialog_input) | Мир |
| Добавить поле ввода текста | [`world.add_text_box_dialog_input`](world.md#worldadd_text_box_dialog_input) | Мир |
| Добавить ползунок числа | [`world.add_number_range_dialog_input`](world.md#worldadd_number_range_dialog_input) | Мир |
| Добавить последнего появившегося моба | [`select.add_last_mob`](select.md#selectadd_last_mob) | Выборка |
| Добавить последнюю появившуюся сущность | [`select.add_last_entity`](select.md#selectadd_last_entity) | Выборка |
| Добавить предмет | [`world.add_item_dialog_body`](world.md#worldadd_item_dialog_body) | Мир |
| Добавить рецепт выплавки | [`world.add_custom_cooking_recipe`](world.md#worldadd_custom_cooking_recipe) | Мир |
| Добавить рецепт камнереза | [`world.add_custom_stonecutting_recipe`](world.md#worldadd_custom_stonecutting_recipe) | Мир |
| Добавить рецепт крафта | [`world.add_custom_crafting_recipe`](world.md#worldadd_custom_crafting_recipe) | Мир |
| Добавить рецепт трансмутации | [`world.add_custom_transmute_recipe`](world.md#worldadd_custom_transmute_recipe) | Мир |
| Добавить случайного игрока | [`select.add_random_player`](select.md#selectadd_random_player) | Выборка |
| Добавить случайного моба | [`select.add_random_mob`](select.md#selectadd_random_mob) | Выборка |
| Добавить случайную сущность | [`select.add_random_entity`](select.md#selectadd_random_entity) | Выборка |
| Добавить строку меню | [`player.add_inventory_menu_row`](player.md#playeradd_inventory_menu_row) | Игрок |
| Добавить сущность по имени/UUID | [`select.add_entity_by_name`](select.md#selectadd_entity_by_name) | Выборка |
| Добавить сущность по условию | [`select.add_entity_by_conditional`](select.md#selectadd_entity_by_conditional) | Выборка |
| Добавить текст | [`world.add_text_dialog_body`](world.md#worldadd_text_dialog_body) | Мир |
| Добавить хранимое зачарование предмету | [`variable.add_item_stored_enchantment`](variable.md#variableadd_item_stored_enchantment) | Переменные |
| Добавить цель события | [`select.add_event_target`](select.md#selectadd_event_target) | Выборка |
| Добавить эффекты зелий предмету | [`variable.add_item_potion_effects`](variable.md#variableadd_item_potion_effects) | Переменные |
| Ждать | [`code.wait`](code.md#codewait) | Код |
| Завершить использование предмета | [`entity.complete_using_active_item`](entity.md#entitycomplete_using_active_item) | Сущность |
| Завершить использование предмета | [`player.complete_using_active_item`](player.md#playercomplete_using_active_item) | Игрок |
| Заглушить сущность | [`entity.set_silenced`](entity.md#entityset_silenced) | Сущность |
| Загрузить все переменные ячейки | [`variable.cell_load_all`](variable.md#variablecell_load_all) | Переменные |
| Загрузить сохранённый инвентарь | [`player.load_inventory`](player.md#playerload_inventory) | Игрок |
| Загрузить ячейку | [`variable.cell_load`](variable.md#variablecell_load) | Переменные |
| Закодировать байты | [`variable.code_bytes`](variable.md#variablecode_bytes) | Переменные |
| Закрыть диалоговое окно | [`player.close_dialog_menu`](player.md#playerclose_dialog_menu) | Игрок |
| Закрыть меню | [`player.close_inventory`](player.md#playerclose_inventory) | Игрок |
| Замаскирован для всех | [`player.is_disguised`](player.md#playeris_disguised) | Игрок |
| Замаскирован для себя | [`player.is_self_disguised`](player.md#playeris_self_disguised) | Игрок |
| Замаскирована | [`entity.is_disguised`](entity.md#entityis_disguised) | Сущность |
| Замаскировать зажжённый динамит под блок | [`entity.set_primed_tnt_block`](entity.md#entityset_primed_tnt_block) | Сущность |
| Замаскировать игрока под блок | [`player.disguise_as_block`](player.md#playerdisguise_as_block) | Игрок |
| Замаскировать игрока под предмет | [`player.disguise_as_item`](player.md#playerdisguise_as_item) | Игрок |
| Замаскировать игрока под сущность | [`player.disguise_as_entity`](player.md#playerdisguise_as_entity) | Игрок |
| Замаскировать игрока под сущность из мира | [`player.mimic_disguise_from_entity`](player.md#playermimic_disguise_from_entity) | Игрок |
| Замаскировать себя под блок | [`player.self_disguise_as_block`](player.md#playerself_disguise_as_block) | Игрок |
| Замаскировать себя под предмет | [`player.self_disguise_as_item`](player.md#playerself_disguise_as_item) | Игрок |
| Замаскировать себя под сущность | [`player.self_disguise_as_entity`](player.md#playerself_disguise_as_entity) | Игрок |
| Замаскировать сущность под блок | [`entity.disguise_as_block`](entity.md#entitydisguise_as_block) | Сущность |
| Замаскировать сущность под игрока | [`entity.disguise_as_player`](entity.md#entitydisguise_as_player) | Сущность |
| Замаскировать сущность под предмет | [`entity.disguise_as_item`](entity.md#entitydisguise_as_item) | Сущность |
| Замаскировать сущность под сущность | [`entity.disguise_as_entity`](entity.md#entitydisguise_as_entity) | Сущность |
| Замаскировать сущность под сущность из мира | [`entity.mimic_disguise_from_entity`](entity.md#entitymimic_disguise_from_entity) | Сущность |
| Заменить блоки в регионе | [`world.replace_blocks_in_region`](world.md#worldreplace_blocks_in_region) | Мир |
| Заменить значение в словаре | [`variable.put_map_value`](variable.md#variableput_map_value) | Переменные |
| Заменить предметы | [`player.replace_items`](player.md#playerreplace_items) | Игрок |
| Заменить предметы в контейнере | [`world.replace_container_items`](world.md#worldreplace_container_items) | Мир |
| Заменить совпадение с регулярным выражением | [`variable.regex_replace_text`](variable.md#variableregex_replace_text) | Переменные |
| Заменить текст | [`variable.replace_text`](variable.md#variablereplace_text) | Переменные |
| Замерить время выполнения | [`controller.measure_time`](controller.md#controllermeasure_time) | Контроллер |
| Заполнить контейнер | [`world.fill_container`](world.md#worldfill_container) | Мир |
| Запросить транзакцию | [`player.send_currency_transaction`](player.md#playersend_currency_transaction) | Игрок |
| Запуск в отдельном потоке | [`controller.async_run`](controller.md#controllerasync_run) | Контроллер |
| Запустить вперёд | [`entity.launch_forward`](entity.md#entitylaunch_forward) | Сущность |
| Запустить вперёд | [`player.launch_forward`](player.md#playerlaunch_forward) | Игрок |
| Запустить к местоположению | [`entity.launch_to_location`](entity.md#entitylaunch_to_location) | Сущность |
| Запустить к местоположению | [`player.launch_to_location`](player.md#playerlaunch_to_location) | Игрок |
| Запустить по вектору | [`entity.set_location`](entity.md#entityset_location) | Сущность |
| Запустить по вектору | [`player.set_velocity`](player.md#playerset_velocity) | Игрок |
| Запустить снаряд | [`entity.launch_projectile`](entity.md#entitylaunch_projectile) | Сущность |
| Запустить снаряд | [`player.launch_projectile`](player.md#playerlaunch_projectile) | Игрок |
| Запустить снаряд | [`world.launch_projectile`](world.md#worldlaunch_projectile) | Мир |
| Значение пустое | [`variable.list_is_empty`](variable.md#variablelist_is_empty) | Переменные |
| Значение элемента словаря равно | [`variable.map_value_equals`](variable.md#variablemap_value_equals) | Переменные |
| Значение элемента списка равно | [`variable.list_value_equals`](variable.md#variablelist_value_equals) | Переменные |
| Игнорировать выполнение | [`controller.do_not_run`](controller.md#controllerdo_not_run) | Контроллер |
| Игрок в игре | [`world.has_player`](world.md#worldhas_player) | Мир |
| Игрок перемещён на сервер | [`player.is_transferred`](player.md#playeris_transferred) | Игрок |
| Изменить данные модели предмета | [`variable.edit_item_custom_model_data`](variable.md#variableedit_item_custom_model_data) | Переменные |
| Изменить заголовок скорборда | [`world.set_scoreboard_title`](world.md#worldset_scoreboard_title) | Мир |
| Изменить интересующие пиглина предметы | [`entity.modify_piglin_interested_materials`](entity.md#entitymodify_piglin_interested_materials) | Сущность |
| Изменить содержимое мешка | [`variable.set_bundle_items`](variable.md#variableset_bundle_items) | Переменные |
| Изменить тип стилизуемого текста | [`variable.change_component_parsing`](variable.md#variablechange_component_parsing) | Переменные |
| Изменить торги пиглина | [`entity.modify_piglin_barter_materials`](entity.md#entitymodify_piglin_barter_materials) | Сущность |
| Изолировать выборку | [`controller.isolated_selection`](controller.md#controllerisolated_selection) | Контроллер |
| Имеет Minecraft-тег | [`entity.is_minecraft_tagged`](entity.md#entityis_minecraft_tagged) | Сущность |
| Имеет доступный путь | [`entity.has_available_path`](entity.md#entityhas_available_path) | Сущность |
| Имеет кастомный тег | [`entity.has_custom_tag`](entity.md#entityhas_custom_tag) | Сущность |
| Имеет лицензионный аккаунт | [`player.is_online_mode`](player.md#playeris_online_mode) | Игрок |
| Имеет место для предметов | [`player.has_room_for_item`](player.md#playerhas_room_for_item) | Игрок |
| Имеет отображаемый кастомный рецепт | [`player.has_custom_recipe_discovered`](player.md#playerhas_custom_recipe_discovered) | Игрок |
| Имеет права | [`player.has_privilege`](player.md#playerhas_privilege) | Игрок |
| Имеет предмет | [`player.has_item`](player.md#playerhas_item) | Игрок |
| Имеет предмет в количестве | [`player.has_item_at_least`](player.md#playerhas_item_at_least) | Игрок |
| Имеет предмет в слоте | [`player.has_item_in_slot`](player.md#playerhas_item_in_slot) | Игрок |
| Имеет фильтр слов | [`player.text_filtering_enabled`](player.md#playertext_filtering_enabled) | Игрок |
| Имеет цвета в чате | [`player.chat_colors_enabled`](player.md#playerchat_colors_enabled) | Игрок |
| Имеет эффект зелья | [`entity.has_potion_effect`](entity.md#entityhas_potion_effect) | Сущность |
| Имеет эффект зелья | [`player.has_potion_effect`](player.md#playerhas_potion_effect) | Игрок |
| Имя равно | [`entity.name_equals`](entity.md#entityname_equals) | Сущность |
| Имя равно | [`player.name_equals`](player.md#playername_equals) | Игрок |
| Инвертировать выборку | [`select.invert`](select.md#selectinvert) | Выборка |
| Инструмент равен | [`world.instrument_equals`](world.md#worldinstrument_equals) | Мир |
| Интерполировать число | [`variable.lerp_number`](variable.md#variablelerp_number) | Переменные |
| Использовать предмет | [`entity.use_item`](entity.md#entityuse_item) | Сущность |
| Использует предмет | [`player.is_using_item`](player.md#playeris_using_item) | Игрок |
| Использует щит | [`player.is_blocking`](player.md#playeris_blocking) | Игрок |
| Источник исцеления равен | [`world.heal_cause_equals`](world.md#worldheal_cause_equals) | Мир |
| Источник огня равен | [`world.ignite_cause_equals`](world.md#worldignite_cause_equals) | Мир |
| Источник урона события равен | [`world.damage_cause_equals`](world.md#worlddamage_cause_equals) | Мир |
| Исцелить игрока | [`player.heal`](player.md#playerheal) | Игрок |
| Исцелить сущность | [`entity.heal`](entity.md#entityheal) | Сущность |
| Касается поверхности блока | [`entity.is_grounded`](entity.md#entityis_grounded) | Сущность |
| Клавиша передвижения нажата | [`player.has_input`](player.md#playerhas_input) | Игрок |
| Клавиша передвижения равна | [`world.event_has_input`](world.md#worldevent_has_input) | Мир |
| Клонировать блоки региона | [`world.clone_region`](world.md#worldclone_region) | Мир |
| Контейнер имеет место для предметов | [`world.container_has_room_for_item`](world.md#worldcontainer_has_room_for_item) | Мир |
| Контейнер имеет предмет | [`world.container_has`](world.md#worldcontainer_has) | Мир |
| Корень числа (√) | [`variable.root`](variable.md#variableroot) | Переменные |
| Косинус числа | [`variable.cosine`](variable.md#variablecosine) | Переменные |
| Котангенс числа | [`variable.cotangent`](variable.md#variablecotangent) | Переменные |
| Крадётся | [`player.is_sneaking`](player.md#playeris_sneaking) | Игрок |
| Летит | [`player.is_flying`](player.md#playeris_flying) | Игрок |
| Логарифм числа (log) | [`variable.log`](variable.md#variablelog) | Переменные |
| Максимальное значение | [`variable.max`](variable.md#variablemax) | Переменные |
| Математическое ожидание | [`variable.mathematical_expectation`](variable.md#variablemathematical_expectation) | Переменные |
| Медианное значение | [`variable.median`](variable.md#variablemedian) | Переменные |
| Меньше | [`variable.less`](variable.md#variableless) | Переменные |
| Меньше или равна | [`variable.less_or_equals`](variable.md#variableless_or_equals) | Переменные |
| Местоположение в диапазоне | [`variable.location_in_range`](variable.md#variablelocation_in_range) | Переменные |
| Местоположение внутри блока | [`world.location_in_block`](world.md#worldlocation_in_block) | Мир |
| Минимальное значение | [`variable.min`](variable.md#variablemin) | Переменные |
| Модуль числа | [`variable.absolute`](variable.md#variableabsolute) | Переменные |
| Нанести урон | [`entity.damage`](entity.md#entitydamage) | Сущность |
| Нанести урон | [`player.damage`](player.md#playerdamage) | Игрок |
| Направить местоположение | [`variable.face_location`](variable.md#variableface_location) | Переменные |
| Настроить поиск пути | [`entity.set_pathfinder_settings`](entity.md#entityset_pathfinder_settings) | Сущность |
| Начать использование предмета | [`player.start_using_item`](player.md#playerstart_using_item) | Игрок |
| Не равна | [`variable.not_equals`](variable.md#variablenot_equals) | Переменные |
| Нормально распределённое случайное число | [`variable.gaussian_distribution`](variable.md#variablegaussian_distribution) | Переменные |
| Обернуть число | [`variable.warp`](variable.md#variablewarp) | Переменные |
| Обновить смежные блоки | [`world.update_block`](world.md#worldupdate_block) | Мир |
| Обновление подсказок в чате | [`player.set_chat_completions`](player.md#playerset_chat_completions) | Игрок |
| Обрезать список | [`variable.trim_list`](variable.md#variabletrim_list) | Переменные |
| Обрезать текст | [`variable.trim_text`](variable.md#variabletrim_text) | Переменные |
| Объединить два списка | [`variable.append_list`](variable.md#variableappend_list) | Переменные |
| Объединить словари | [`variable.append_map`](variable.md#variableappend_map) | Переменные |
| Объединить словари | [`variable.append_maps`](variable.md#variableappend_maps) | Переменные |
| Объединить списки | [`variable.append_lists`](variable.md#variableappend_lists) | Переменные |
| Объединить список в текст | [`variable.join_text`](variable.md#variablejoin_text) | Переменные |
| Объединить стилизуемые тексты | [`variable.append_component`](variable.md#variableappend_component) | Переменные |
| Ограничить местоположение | [`variable.clamp_location`](variable.md#variableclamp_location) | Переменные |
| Ограничить число | [`variable.clamp`](variable.md#variableclamp) | Переменные |
| Одет в предмет | [`player.is_wearing_item`](player.md#playeris_wearing_item) | Игрок |
| Округлить местоположение | [`variable.align_location`](variable.md#variablealign_location) | Переменные |
| Округлить число | [`variable.round`](variable.md#variableround) | Переменные |
| Оседлал существо | [`player.is_riding_entity`](player.md#playeris_riding_entity) | Игрок |
| Остановить движение к местоположению | [`entity.move_to_location_stop`](entity.md#entitymove_to_location_stop) | Сущность |
| Остановить звук | [`player.stop_sound`](player.md#playerstop_sound) | Игрок |
| Остановить звуки по источнику | [`player.stop_sounds_by_source`](player.md#playerstop_sounds_by_source) | Игрок |
| Остановить повторение | [`code.stop_repeat`](code.md#codestop_repeat) | Код |
| Остановить последовательность | [`code.end_thread`](code.md#codeend_thread) | Код |
| Остаток от деления (%) | [`variable.remainder`](variable.md#variableremainder) | Переменные |
| Открыт инвентарь типа | [`player.inventory_type_open`](player.md#playerinventory_type_open) | Игрок |
| Открыть книгу | [`player.open_book`](player.md#playeropen_book) | Игрок |
| Открыть меню блока | [`player.open_container_inventory`](player.md#playeropen_container_inventory) | Игрок |
| Открыть функциональное меню | [`player.open_working_menu`](player.md#playeropen_working_menu) | Игрок |
| Открыть эндер-сундук | [`player.open_ender_chest`](player.md#playeropen_ender_chest) | Игрок |
| Открыть/закрыть блок | [`player.set_block_opened_state`](player.md#playerset_block_opened_state) | Игрок |
| Отменить событие | [`world.cancel_event`](world.md#worldcancel_event) | Мир |
| Отнимание (-=) | [`variable.decrement`](variable.md#variabledecrement) | Переменные |
| Отображается в списке игроков сервера | [`player.is_allow_server_listing`](player.md#playeris_allow_server_listing) | Игрок |
| Отображать огонь | [`entity.set_visual_fire`](entity.md#entityset_visual_fire) | Сущность |
| Отображение ника игрока | [`player.set_nametag_visible`](player.md#playerset_nametag_visible) | Игрок |
| Отобразить анимацию получения урона | [`entity.play_hurt_animation`](entity.md#entityplay_hurt_animation) | Сущность |
| Отобразить анимацию урона | [`entity.play_damage_animation`](entity.md#entityplay_damage_animation) | Сущность |
| Отобразить куб частиц | [`player.display_particle_cube`](player.md#playerdisplay_particle_cube) | Игрок |
| Отобразить линию частиц | [`player.display_particle_line`](player.md#playerdisplay_particle_line) | Игрок |
| Отобразить луч частиц | [`player.display_particle_ray`](player.md#playerdisplay_particle_ray) | Игрок |
| Отобразить окружность частиц | [`player.display_particle_circle`](player.md#playerdisplay_particle_circle) | Игрок |
| Отобразить спираль частиц | [`player.display_particle_spiral`](player.md#playerdisplay_particle_spiral) | Игрок |
| Отобразить сферу частиц | [`player.display_particle_sphere`](player.md#playerdisplay_particle_sphere) | Игрок |
| Отобразить частицу вибрации | [`player.display_vibration`](player.md#playerdisplay_vibration) | Игрок |
| Отобразить эффект молнии | [`player.display_lightning`](player.md#playerdisplay_lightning) | Игрок |
| Отобразить эффект частиц | [`player.display_particle`](player.md#playerdisplay_particle) | Игрок |
| Отправить веб-запрос | [`world.send_web_request`](world.md#worldsend_web_request) | Мир |
| Отправить достижение игроку | [`player.send_advancement`](player.md#playersend_advancement) | Игрок |
| Отправить игрока на другой сервер | [`player.connect_to_server`](player.md#playerconnect_to_server) | Игрок |
| Отправить сообщение | [`player.send_message`](player.md#playersend_message) | Игрок |
| Отправить сообщение с наведением | [`player.send_hover`](player.md#playersend_hover) | Игрок |
| Отправить сообщение формата MiniMessage | [`player.send_minimessage`](player.md#playersend_minimessage) | Игрок |
| Отправить титул | [`player.send_title`](player.md#playersend_title) | Игрок |
| Отправить экшн-бар | [`player.send_action_bar`](player.md#playersend_action_bar) | Игрок |
| Отразить вектор относительно второго вектора | [`variable.reflect_vector_product`](variable.md#variablereflect_vector_product) | Переменные |
| Отсортировать список | [`variable.sort_any_list`](variable.md#variablesort_any_list) | Переменные |
| Отфильтровать выборку по расстоянию | [`select.filter_by_distance`](select.md#selectfilter_by_distance) | Выборка |
| Отфильтровать выборку по условию | [`select.filter_by_conditional`](select.md#selectfilter_by_conditional) | Выборка |
| Отфильтровать выборку случайно | [`select.filter_randomly`](select.md#selectfilter_randomly) | Выборка |
| Очистить взорванные блоки | [`world.clear_exploded_blocks`](world.md#worldclear_exploded_blocks) | Мир |
| Очистить значения скорборда | [`world.clear_scoreboard_scores`](world.md#worldclear_scoreboard_scores) | Мир |
| Очистить инвентарь | [`player.clear_inventory`](player.md#playerclear_inventory) | Игрок |
| Очистить кастомные рецепты | [`world.clear_custom_recipes`](world.md#worldclear_custom_recipes) | Мир |
| Очистить контейнер | [`world.clear_container`](world.md#worldclear_container) | Мир |
| Очистить описание манекена | [`entity.reset_mannequin_description`](entity.md#entityreset_mannequin_description) | Сущность |
| Очистить переменные | [`variable.remove`](variable.md#variableremove) | Переменные |
| Очистить переменные по имени | [`variable.purge`](variable.md#variablepurge) | Переменные |
| Очистить предметы | [`player.clear_items`](player.md#playerclear_items) | Игрок |
| Очистить предметы в контейнере | [`world.clear_container_items`](world.md#worldclear_container_items) | Мир |
| Очистить регион | [`world.clear_region`](world.md#worldclear_region) | Мир |
| Очистить словарь | [`variable.clear_map`](variable.md#variableclear_map) | Переменные |
| Очистить содержимое эндер-сундука | [`player.clear_ender_chest_contents`](player.md#playerclear_ender_chest_contents) | Игрок |
| Очистить торги Жителю | [`entity.clear_merchant_recipes`](entity.md#entityclear_merchant_recipes) | Сущность |
| Очистить цвета текста | [`variable.clear_color_codes`](variable.md#variableclear_color_codes) | Переменные |
| Очистить чат | [`player.clear_chat`](player.md#playerclear_chat) | Игрок |
| Очистить эффекты | [`entity.celar_potion_effects`](entity.md#entitycelar_potion_effects) | Сущность |
| Очистить эффекты | [`player.clear_potion_effects`](player.md#playerclear_potion_effects) | Игрок |
| Парит | [`player.is_gliding`](player.md#playeris_gliding) | Игрок |
| Перевернуть словарь | [`variable.reverse_map`](variable.md#variablereverse_map) | Переменные |
| Перевернуть список | [`variable.reverse_list`](variable.md#variablereverse_list) | Переменные |
| Перевести число в другой диапазон | [`variable.map_range`](variable.md#variablemap_range) | Переменные |
| Передвинуть границу мира | [`player.shift_world_border`](player.md#playershift_world_border) | Игрок |
| Переключатель диалога включён | [`world.dialog_input_is_true`](world.md#worlddialog_input_is_true) | Мир |
| Переменная существует | [`variable.exists`](variable.md#variableexists) | Переменные |
| Переместить игрока в другой мир | [`player.redirect_world`](player.md#playerredirect_world) | Игрок |
| Переместить на другой сервер | [`player.transfer_to_other_server`](player.md#playertransfer_to_other_server) | Игрок |
| Перенос по словам | [`variable.split_text_by_length`](variable.md#variablesplit_text_by_length) | Переменные |
| Переопределить свечение предмета | [`variable.set_item_glint_override`](variable.md#variableset_item_glint_override) | Переменные |
| Плавает | [`player.is_swimming`](player.md#playeris_swimming) | Игрок |
| Побитовая операция над числами | [`variable.bitwise_operation`](variable.md#variablebitwise_operation) | Переменные |
| Повернуть вектор вокруг другого вектора | [`variable.rotate_vector_around_vector`](variable.md#variablerotate_vector_around_vector) | Переменные |
| Повернуть вектор вокруг оси | [`variable.rotate_vector_around_axis`](variable.md#variablerotate_vector_around_axis) | Переменные |
| Повернуть к местоположению | [`entity.face_location`](entity.md#entityface_location) | Сущность |
| Повернуть к местоположению | [`player.face_location`](player.md#playerface_location) | Игрок |
| Повторить текст | [`variable.repeat_text`](variable.md#variablerepeat_text) | Переменные |
| Повторять вечно | [`repeat.forever`](repeat.md#repeatforever) | Повторения |
| Подбросить вверх | [`entity.launch_up`](entity.md#entitylaunch_up) | Сущность |
| Подбросить вверх | [`player.launch_up`](player.md#playerlaunch_up) | Игрок |
| Поджечь игрока | [`player.set_fire_ticks`](player.md#playerset_fire_ticks) | Игрок |
| Поджечь крипера | [`entity.ignite_creeper`](entity.md#entityignite_creeper) | Сущность |
| Поджечь сущность | [`entity.set_fire_ticks`](entity.md#entityset_fire_ticks) | Сущность |
| Подстричь овцу | [`entity.shear_sheep`](entity.md#entityshear_sheep) | Сущность |
| Подстричь сущность | [`entity.shear`](entity.md#entityshear) | Сущность |
| Показать анимацию ломания блока | [`player.send_break_animation`](player.md#playersend_break_animation) | Игрок |
| Показать анимацию луча Врат Энда | [`player.display_end_gateway_beam`](player.md#playerdisplay_end_gateway_beam) | Игрок |
| Показать анимацию подбора предмета | [`player.display_pick_up_animation`](player.md#playerdisplay_pick_up_animation) | Игрок |
| Показать блок | [`player.display_block`](player.md#playerdisplay_block) | Игрок |
| Показать голограмму | [`player.display_hologram`](player.md#playerdisplay_hologram) | Игрок |
| Показать диалоговое окно из NBT | [`player.show_dialog_menu_from_nbt`](player.md#playershow_dialog_menu_from_nbt) | Игрок |
| Показать кастомный рецепт | [`player.show_custom_recipe`](player.md#playershow_custom_recipe) | Игрок |
| Показать меню | [`player.show_inventory_menu`](player.md#playershow_inventory_menu) | Игрок |
| Показать отладочный маркер | [`player.show_debug_marker`](player.md#playershow_debug_marker) | Игрок |
| Показать скорборд | [`player.show_scoreboard`](player.md#playershow_scoreboard) | Игрок |
| Показать созданное диалоговое окно | [`player.show_dialog_menu`](player.md#playershow_dialog_menu) | Игрок |
| Показать текст таблички | [`player.display_sign_text`](player.md#playerdisplay_sign_text) | Игрок |
| Показать удар в колокол | [`player.display_bell_ring`](player.md#playerdisplay_bell_ring) | Игрок |
| Показать экран демо-режима | [`player.show_demo_screen`](player.md#playershow_demo_screen) | Игрок |
| Показать экран титров | [`player.show_win_screen`](player.md#playershow_win_screen) | Игрок |
| Положить панду на спину | [`entity.set_panda_on_back`](entity.md#entityset_panda_on_back) | Сущность |
| Получить HEX-цвет стилизуемого текста | [`variable.get_component_hex_color`](variable.md#variableget_component_hex_color) | Переменные |
| Получить NBT-данные предмета | [`variable.get_item_nbt_tags`](variable.md#variableget_item_nbt_tags) | Переменные |
| Получить NBT-теги блока-сущности | [`variable.get_tile_block_nbt`](variable.md#variableget_tile_block_nbt) | Переменные |
| Получить NBT-теги игрока | [`player.get_nbt`](player.md#playerget_nbt) | Игрок |
| Получить NBT-теги сущности | [`entity.get_nbt`](entity.md#entityget_nbt) | Сущность |
| Получить атрибут предмета | [`variable.get_item_attribute`](variable.md#variableget_item_attribute) | Переменные |
| Получить ближайшее местоположение | [`variable.find_nearest_location`](variable.md#variablefind_nearest_location) | Переменные |
| Получить блоки для ломания предметом | [`variable.get_item_destroyable_blocks`](variable.md#variableget_item_destroyable_blocks) | Переменные |
| Получить блоки для установки предмета | [`variable.get_item_placeable_blocks`](variable.md#variableget_item_placeable_blocks) | Переменные |
| Получить блоки по Minecraft-тегу | [`variable.get_blocks_by_tag`](variable.md#variableget_blocks_by_tag) | Переменные |
| Получить вариацию звука | [`variable.get_sound_variation`](variable.md#variableget_sound_variation) | Переменные |
| Получить владельца головы | [`variable.get_player_head_owner`](variable.md#variableget_player_head_owner) | Переменные |
| Получить владельца головы в местоположении | [`variable.get_player_head_value`](variable.md#variableget_player_head_value) | Переменные |
| Получить время следующего обновления состояния сокровищницы | [`variable.get_vault_next_state_update_time`](variable.md#variableget_vault_next_state_update_time) | Переменные |
| Получить все данные блока | [`variable.get_all_block_data`](variable.md#variableget_all_block_data) | Переменные |
| Получить все координаты вектора | [`variable.get_vector_all_components`](variable.md#variableget_vector_all_components) | Переменные |
| Получить все координаты местоположения | [`variable.get_all_coordinates`](variable.md#variableget_all_coordinates) | Переменные |
| Получить высоту звука | [`variable.get_sound_pitch`](variable.md#variableget_sound_pitch) | Переменные |
| Получить голову игрока | [`variable.get_player_head`](variable.md#variableget_player_head) | Переменные |
| Получить громкость звука | [`variable.get_sound_volume_action`](variable.md#variableget_sound_volume_action) | Переменные |
| Получить данные анимации замаха | [`variable.get_item_swing_animation`](variable.md#variableget_item_swing_animation) | Переменные |
| Получить данные блока | [`variable.get_block_data`](variable.md#variableget_block_data) | Переменные |
| Получить данные модели предмета | [`variable.get_item_custom_model_data`](variable.md#variableget_item_custom_model_data) | Переменные |
| Получить данные модели предмета | [`variable.obtain_item_custom_model_data`](variable.md#variableobtain_item_custom_model_data) | Переменные |
| Получить движение частицы | [`variable.get_particle_offset`](variable.md#variableget_particle_offset) | Переменные |
| Получить декорации стилизуемого текста | [`variable.get_component_decorations`](variable.md#variableget_component_decorations) | Переменные |
| Получить длину вектора | [`variable.get_vector_length`](variable.md#variableget_vector_length) | Переменные |
| Получить длину текста | [`variable.text_length`](variable.md#variabletext_length) | Переменные |
| Получить длительность зелья | [`variable.get_potion_effect_duration`](variable.md#variableget_potion_effect_duration) | Переменные |
| Получить дочерние части стилизуемого текста | [`variable.get_component_children`](variable.md#variableget_component_children) | Переменные |
| Получить запись словаря по индексу | [`variable.get_map_entry_by_index`](variable.md#variableget_map_entry_by_index) | Переменные |
| Получить зачарование предмета | [`variable.get_item_enchantment`](variable.md#variableget_item_enchantment) | Переменные |
| Получить зачарования предмета | [`variable.get_item_enchantments`](variable.md#variableget_item_enchantments) | Переменные |
| Получить звук блока | [`variable.get_block_sound`](variable.md#variableget_block_sound) | Переменные |
| Получить звук ломания предмета | [`variable.get_item_break_sound`](variable.md#variableget_item_break_sound) | Переменные |
| Получить значение атрибута игрока | [`player.get_attribute`](player.md#playerget_attribute) | Игрок |
| Получить значение атрибута сущности | [`entity.get_attribute`](entity.md#entityget_attribute) | Сущность |
| Получить значение из списка | [`variable.get_list_value`](variable.md#variableget_list_value) | Переменные |
| Получить значение компонента еды предмета | [`variable.get_item_food_properties`](variable.md#variableget_item_food_properties) | Переменные |
| Получить значение компонента оружия предмета | [`variable.get_item_weapon`](variable.md#variableget_item_weapon) | Переменные |
| Получить значение словаря | [`variable.get_map_value_single`](variable.md#variableget_map_value_single) | Переменные |
| Получить значение словаря по индексу | [`variable.get_map_value_by_index`](variable.md#variableget_map_value_by_index) | Переменные |
| Получить значения из списка | [`variable.get_list_value_multiple`](variable.md#variableget_list_value_multiple) | Переменные |
| Получить значения словаря | [`variable.get_map_value`](variable.md#variableget_map_value) | Переменные |
| Получить имена переменных | [`variable.get_list_variables`](variable.md#variableget_list_variables) | Переменные |
| Получить имя предмета | [`variable.get_item_name`](variable.md#variableget_item_name) | Переменные |
| Получить индекс значения в списке | [`variable.get_list_index_of_value`](variable.md#variableget_list_index_of_value) | Переменные |
| Получить индекс подтекста | [`variable.get_index_of_subtext`](variable.md#variableget_index_of_subtext) | Переменные |
| Получить источник звука | [`variable.get_sound_source`](variable.md#variableget_sound_source) | Переменные |
| Получить кастомные теги | [`entity.get_custom_tags`](entity.md#entityget_custom_tags) | Сущность |
| Получить кастомные теги блока-сущности | [`world.get_tile_block_custom_tags`](world.md#worldget_tile_block_custom_tags) | Мир |
| Получить кастомные теги предмета | [`variable.get_item_custom_tags`](variable.md#variableget_item_custom_tags) | Переменные |
| Получить кастомные теги чанка | [`world.chunk_get_custom_tags`](world.md#worldchunk_get_custom_tags) | Мир |
| Получить кастомный тег | [`entity.get_custom_tag`](entity.md#entityget_custom_tag) | Сущность |
| Получить кастомный тег блока-сущности | [`variable.get_tile_block_custom_tag`](variable.md#variableget_tile_block_custom_tag) | Переменные |
| Получить кастомный тег предмета | [`variable.get_item_custom_tag`](variable.md#variableget_item_custom_tag) | Переменные |
| Получить кастомный тег чанка | [`world.chunk_get_custom_tag`](world.md#worldchunk_get_custom_tag) | Мир |
| Получить ключ контейнера | [`variable.get_container_lock`](variable.md#variableget_container_lock) | Переменные |
| Получить ключ словаря по индексу | [`variable.get_map_key_by_index`](variable.md#variableget_map_key_by_index) | Переменные |
| Получить ключи словаря по значению | [`variable.get_map_keys_by_value`](variable.md#variableget_map_keys_by_value) | Переменные |
| Получить книгу с кафедры | [`variable.get_lectern_book`](variable.md#variableget_lectern_book) | Переменные |
| Получить код из шаблона | [`variable.get_template_code`](variable.md#variableget_template_code) | Переменные |
| Получить количество предметов | [`variable.get_item_amount`](variable.md#variableget_item_amount) | Переменные |
| Получить количество частиц | [`variable.get_particle_amount`](variable.md#variableget_particle_amount) | Переменные |
| Получить компонент предмета | [`variable.get_item_component`](variable.md#variableget_item_component) | Переменные |
| Получить координату вектора | [`variable.get_vector_component`](variable.md#variableget_vector_component) | Переменные |
| Получить координату местоположения | [`variable.get_coordinate`](variable.md#variableget_coordinate) | Переменные |
| Получить максимальное количество предметов | [`variable.get_item_max_stack_size`](variable.md#variableget_item_max_stack_size) | Переменные |
| Получить материал частицы | [`variable.get_particle_material`](variable.md#variableget_particle_material) | Переменные |
| Получить местоположение магнетита | [`variable.get_compass_lodestone`](variable.md#variableget_compass_lodestone) | Переменные |
| Получить минимальный заряд атаки | [`variable.get_item_minimum_attack_charge`](variable.md#variableget_item_minimum_attack_charge) | Переменные |
| Получить модель предмета | [`variable.get_item_model_data`](variable.md#variableget_item_model_data) | Переменные |
| Получить название контейнера | [`variable.get_container_name`](variable.md#variableget_container_name) | Переменные |
| Получить направление местоположения | [`variable.get_location_direction`](variable.md#variableget_location_direction) | Переменные |
| Получить описание предмета | [`variable.get_item_lore`](variable.md#variableget_item_lore) | Переменные |
| Получить относительное местоположение | [`variable.location_relative`](variable.md#variablelocation_relative) | Переменные |
| Получить отображаемое в инвентаре имя предмета | [`variable.get_item_effective_name`](variable.md#variableget_item_effective_name) | Переменные |
| Получить отображаемый предмет сокровищницы | [`variable.get_vault_displayed_item`](variable.md#variableget_vault_displayed_item) | Переменные |
| Получить переменные ячейки | [`variable.cell_get_variables`](variable.md#variablecell_get_variables) | Переменные |
| Получить превращение предмета | [`variable.get_item_use_remainder`](variable.md#variableget_item_use_remainder) | Переменные |
| Получить предмет из подозрительного блока | [`variable.get_brushable_block_item`](variable.md#variableget_brushable_block_item) | Переменные |
| Получить предметы по Minecraft-тегу | [`variable.get_items_by_tag`](variable.md#variableget_items_by_tag) | Переменные |
| Получить прочность предмета | [`variable.get_item_durability`](variable.md#variableget_item_durability) | Переменные |
| Получить радиус атаки | [`variable.get_item_attack_range`](variable.md#variableget_item_attack_range) | Переменные |
| Получить разброс частицы | [`variable.get_particle_spread`](variable.md#variableget_particle_spread) | Переменные |
| Получить размер словаря | [`variable.get_map_size`](variable.md#variableget_map_size) | Переменные |
| Получить размер списка | [`variable.get_list_length`](variable.md#variableget_list_length) | Переменные |
| Получить размер частицы | [`variable.get_particle_size`](variable.md#variableget_particle_size) | Переменные |
| Получить расстояние между местоположениями | [`variable.locations_distance`](variable.md#variablelocations_distance) | Переменные |
| Получить редкость предмета | [`variable.get_item_rarity`](variable.md#variableget_item_rarity) | Переменные |
| Получить результат рейкаста | [`variable.ray_trace_result`](variable.md#variableray_trace_result) | Переменные |
| Получить результат рейкаста | [`variable.raycast_result`](variable.md#variableraycast_result) | Переменные |
| Получить рецепты мира | [`variable.get_custom_recipes`](variable.md#variableget_custom_recipes) | Переменные |
| Получить свойство блока | [`variable.get_block_material_property`](variable.md#variableget_block_material_property) | Переменные |
| Получить силу редстоуна | [`variable.get_block_power`](variable.md#variableget_block_power) | Переменные |
| Получить символ по индексу | [`variable.get_char_at`](variable.md#variableget_char_at) | Переменные |
| Получить символ по коду | [`variable.to_char`](variable.md#variableto_char) | Переменные |
| Получить случайное значение списка | [`variable.get_list_random_value`](variable.md#variableget_list_random_value) | Переменные |
| Получить случайное местоположение | [`variable.random_location`](variable.md#variablerandom_location) | Переменные |
| Получить случайную запись словаря | [`variable.get_map_random_entry`](variable.md#variableget_map_random_entry) | Переменные |
| Получить снаряжение сущности | [`entity.get_equipment_item`](entity.md#entityget_equipment_item) | Сущность |
| Получить содержимое контейнера | [`variable.get_container_contents`](variable.md#variableget_container_contents) | Переменные |
| Получить содержимое мешка | [`variable.get_bundle_items`](variable.md#variableget_bundle_items) | Переменные |
| Получить содержимое предмета | [`variable.get_item_contents`](variable.md#variableget_item_contents) | Переменные |
| Получить список значений словаря | [`variable.get_map_values`](variable.md#variableget_map_values) | Переменные |
| Получить список ключей словаря | [`variable.get_map_keys`](variable.md#variableget_map_keys) | Переменные |
| Получить спрайт предмета | [`variable.get_item_sprite`](variable.md#variableget_item_sprite) | Переменные |
| Получить стиль всплывающей подсказки предмета | [`variable.get_item_tooltip_style`](variable.md#variableget_item_tooltip_style) | Переменные |
| Получить сторону света вектора | [`variable.vector_to_direction_name`](variable.md#variablevector_to_direction_name) | Переменные |
| Получить страницу книги с кафедры | [`variable.get_lectern_page`](variable.md#variableget_lectern_page) | Переменные |
| Получить строку описания предмета | [`variable.get_item_lore_line`](variable.md#variableget_item_lore_line) | Переменные |
| Получить схожесть текстов | [`variable.get_text_similarity`](variable.md#variableget_text_similarity) | Переменные |
| Получить текст из диалогового окна | [`variable.get_dialog_text`](variable.md#variableget_dialog_text) | Переменные |
| Получить текст книги | [`variable.get_book_text`](variable.md#variableget_book_text) | Переменные |
| Получить текст строки таблички | [`variable.get_sign_text`](variable.md#variableget_sign_text) | Переменные |
| Получить тип блока | [`variable.get_block_material`](variable.md#variableget_block_material) | Переменные |
| Получить тип звука | [`variable.get_sound_type`](variable.md#variableget_sound_type) | Переменные |
| Получить тип зелья | [`variable.get_potion_effect_type`](variable.md#variableget_potion_effect_type) | Переменные |
| Получить тип предмета | [`variable.get_item_type`](variable.md#variableget_item_type) | Переменные |
| Получить тип стилизуемого текста | [`variable.get_component_parsing`](variable.md#variableget_component_parsing) | Переменные |
| Получить тип частицы | [`variable.get_particle_type`](variable.md#variableget_particle_type) | Переменные |
| Получить типы сущностей по Minecraft-тегу | [`variable.get_entity_types_by_tag`](variable.md#variableget_entity_types_by_tag) | Переменные |
| Получить угол между двумя векторами | [`variable.get_angle_between_vectors`](variable.md#variableget_angle_between_vectors) | Переменные |
| Получить украшение вазы | [`variable.get_decorate_pot_sherd`](variable.md#variableget_decorate_pot_sherd) | Переменные |
| Получить уровень опасности скалк-крикуна | [`variable.get_sculk_shrieker_warning_level`](variable.md#variableget_sculk_shrieker_warning_level) | Переменные |
| Получить уровень освещения | [`variable.get_light_level`](variable.md#variableget_light_level) | Переменные |
| Получить уровень роста блока | [`variable.get_block_growth`](variable.md#variableget_block_growth) | Переменные |
| Получить усиление зелья | [`variable.get_potion_effect_amplifier`](variable.md#variableget_potion_effect_amplifier) | Переменные |
| Получить хеш текста | [`variable.hash`](variable.md#variablehash) | Переменные |
| Получить хранимые зачарования предмета | [`variable.get_item_stored_enchantments`](variable.md#variableget_item_stored_enchantments) | Переменные |
| Получить цвет предмета | [`variable.get_item_color`](variable.md#variableget_item_color) | Переменные |
| Получить цвет частицы | [`variable.get_particle_color`](variable.md#variableget_particle_color) | Переменные |
| Получить цветовые каналы | [`variable.get_color_channels`](variable.md#variableget_color_channels) | Переменные |
| Получить центр местоположений | [`variable.center_location`](variable.md#variablecenter_location) | Переменные |
| Получить центральное значение между векторами | [`variable.get_midpoint_between_vectors`](variable.md#variableget_midpoint_between_vectors) | Переменные |
| Получить число из диалогового окна | [`variable.get_dialog_number`](variable.md#variableget_dialog_number) | Переменные |
| Получить число по символу | [`variable.char_to_number`](variable.md#variablechar_to_number) | Переменные |
| Получить ширину текста в пикселях | [`variable.get_text_width`](variable.md#variableget_text_width) | Переменные |
| Получить эффекты зелий из предмета | [`variable.get_item_potion_effects`](variable.md#variableget_item_potion_effects) | Переменные |
| Пометить код | [`controller.label`](controller.md#controllerlabel) | Контроллер |
| Посадить на сущность | [`entity.ride_entity`](entity.md#entityride_entity) | Сущность |
| Посадить на сущность | [`player.ride_entity`](player.md#playerride_entity) | Игрок |
| Последовательность телепортаций | [`player.teleport_sequence`](player.md#playerteleport_sequence) | Игрок |
| Предмет имеет Minecraft-тег | [`variable.item_is_minecraft_tagged`](variable.md#variableitem_is_minecraft_tagged) | Переменные |
| Предмет имеет зачарование | [`variable.item_has_enchantment`](variable.md#variableitem_has_enchantment) | Переменные |
| Предмет имеет тег | [`variable.item_has_tag`](variable.md#variableitem_has_tag) | Переменные |
| Предмет имеет хранимое зачарование | [`variable.item_has_stored_enchantment`](variable.md#variableitem_has_stored_enchantment) | Переменные |
| Предмет на курсоре равен | [`player.cursor_item_equals`](player.md#playercursor_item_equals) | Игрок |
| Предмет не имеет задержку | [`player.item_is_not_on_cooldown`](player.md#playeritem_is_not_on_cooldown) | Игрок |
| Предмет равен | [`variable.item_equals`](variable.md#variableitem_equals) | Переменные |
| Предмет события равен | [`world.event_item_equals`](world.md#worldevent_item_equals) | Мир |
| Предмет является блоком | [`variable.item_is_block`](variable.md#variableitem_is_block) | Переменные |
| Преобразовать байты в текст | [`variable.bytes_to_text`](variable.md#variablebytes_to_text) | Переменные |
| Преобразовать в JSON | [`variable.to_json`](variable.md#variableto_json) | Переменные |
| Преобразовать текст в байты | [`variable.text_to_bytes`](variable.md#variabletext_to_bytes) | Переменные |
| Преобразовать текст в символы | [`variable.text_to_chars`](variable.md#variabletext_to_chars) | Переменные |
| Преобразовать текст в число | [`variable.convert_text_to_number`](variable.md#variableconvert_text_to_number) | Переменные |
| Преобразовать число в текст | [`variable.convert_number_to_text`](variable.md#variableconvert_number_to_text) | Переменные |
| Прервать использование предмета | [`player.clear_active_item`](player.md#playerclear_active_item) | Игрок |
| Прибавить опыт | [`player.give_experience`](player.md#playergive_experience) | Игрок |
| Прибавление (+=) | [`variable.increment`](variable.md#variableincrement) | Переменные |
| Привязать на поводок | [`entity.attach_lead`](entity.md#entityattach_lead) | Сущность |
| Приручить сущность | [`entity.set_tame`](entity.md#entityset_tame) | Сущность |
| Причина появления равна | [`entity.spawn_reason_equals`](entity.md#entityspawn_reason_equals) | Сущность |
| Продлить скалк-заражение к местоположению | [`world.bloom_skulk_catalyst`](world.md#worldbloom_skulk_catalyst) | Мир |
| Проиграть анимацию взмаха руки | [`entity.swing_hand`](entity.md#entityswing_hand) | Сущность |
| Проиграть анимацию взмаха руки | [`player.swing_hand`](player.md#playerswing_hand) | Игрок |
| Проиграть анимацию игроку | [`player.play_animation_action`](player.md#playerplay_animation_action) | Игрок |
| Проиграть анимацию получения урона | [`player.play_hurt_animation`](player.md#playerplay_hurt_animation) | Игрок |
| Проиграть звук | [`player.play_sound`](player.md#playerplay_sound) | Игрок |
| Проиграть звук от сущности | [`player.play_sound_from_entity`](player.md#playerplay_sound_from_entity) | Игрок |
| Проиграть последовательность звуков | [`player.play_sound_sequence`](player.md#playerplay_sound_sequence) | Игрок |
| Пропустить повторение | [`code.skip_iteration`](code.md#codeskip_iteration) | Код |
| Проход по окружности | [`repeat.on_circle`](repeat.md#repeaton_circle) | Повторения |
| Проход по пути | [`repeat.on_path`](repeat.md#repeaton_path) | Повторения |
| Проход по региону | [`repeat.on_grid`](repeat.md#repeaton_grid) | Повторения |
| Проход по словарю | [`repeat.for_each_map_entry`](repeat.md#repeatfor_each_map_entry) | Повторения |
| Проход по смежным блокам | [`repeat.adjacently`](repeat.md#repeatadjacently) | Повторения |
| Проход по списку | [`repeat.for_each_in_list`](repeat.md#repeatfor_each_in_list) | Повторения |
| Проход по сфере | [`repeat.on_sphere`](repeat.md#repeaton_sphere) | Повторения |
| Прыгнуть | [`entity.jump`](entity.md#entityjump) | Сущность |
| Равна | [`variable.equals`](variable.md#variableequals) | Переменные |
| Равны | [`variable.multiple_equals`](variable.md#variablemultiple_equals) | Переменные |
| Разделить текст на элементы | [`variable.split_text`](variable.md#variablesplit_text) | Переменные |
| Разложить список | [`variable.destructure_list`](variable.md#variabledestructure_list) | Переменные |
| Разница векторов | [`variable.subtract_vectors`](variable.md#variablesubtract_vectors) | Переменные |
| Разобрать JSON | [`variable.parse_json`](variable.md#variableparse_json) | Переменные |
| Разобрать по регулярному выражению | [`variable.get_text_regex_groups`](variable.md#variableget_text_regex_groups) | Переменные |
| Разрешить передвижение | [`world.set_event_move_allowed`](world.md#worldset_event_move_allowed) | Мир |
| Разрешить ставить и ломать блоки | [`player.allow_placing_breaking_blocks`](player.md#playerallow_placing_breaking_blocks) | Игрок |
| Рандомизировать словарь | [`variable.randomize_map_order`](variable.md#variablerandomize_map_order) | Переменные |
| Рандомизировать список | [`variable.randomize_list_order`](variable.md#variablerandomize_list_order) | Переменные |
| Расширить меню | [`player.expand_inventory_menu`](player.md#playerexpand_inventory_menu) | Игрок |
| Регион пересекается с регионом | [`variable.range_intersects_range`](variable.md#variablerange_intersects_range) | Переменные |
| Режим игры равен | [`player.gamemode_equals`](player.md#playergamemode_equals) | Игрок |
| Рецепт существует | [`world.has_custom_recipe`](world.md#worldhas_custom_recipe) | Мир |
| Рост остановлен | [`world.event_is_age_locked`](world.md#worldevent_is_age_locked) | Мир |
| Рядом с местоположением | [`entity.is_near_location`](entity.md#entityis_near_location) | Сущность |
| Рядом с местоположением | [`player.is_near`](player.md#playeris_near) | Игрок |
| Рядом с местоположением | [`variable.location_is_near`](variable.md#variablelocation_is_near) | Переменные |
| Сбросить выборку | [`select.reset`](select.md#selectreset) | Выборка |
| Сбросить границу мира | [`player.remove_world_border`](player.md#playerremove_world_border) | Игрок |
| Сбросить погоду | [`player.reset_weather`](player.md#playerreset_weather) | Игрок |
| Сбросить позу игроку | [`player.remove_pose`](player.md#playerremove_pose) | Игрок |
| Сбросить цвет значка на локаторе | [`entity.reset_waypoint_color`](entity.md#entityreset_waypoint_color) | Сущность |
| Сбросить цвет значка на локаторе | [`player.reset_waypoint_color`](player.md#playerreset_waypoint_color) | Игрок |
| Сбросить цвет свечения | [`entity.reset_display_glow_color`](entity.md#entityreset_display_glow_color) | Сущность |
| Сбросить цвет фона | [`entity.reset_text_display_background`](entity.md#entityreset_text_display_background) | Сущность |
| Сбросить яркость | [`entity.reset_display_brightness`](entity.md#entityreset_display_brightness) | Сущность |
| Сгладить список | [`variable.flatten_list`](variable.md#variableflatten_list) | Переменные |
| Сдвинуть все координаты местоположения | [`variable.shift_all_coordinates`](variable.md#variableshift_all_coordinates) | Переменные |
| Сдвинуть координату местоположения | [`variable.shift_coordinate`](variable.md#variableshift_coordinate) | Переменные |
| Сдвинуть местоположение в направлении | [`variable.shift_location_in_direction`](variable.md#variableshift_location_in_direction) | Переменные |
| Сдвинуть местоположение по вектору | [`variable.shift_location_on_vector`](variable.md#variableshift_location_on_vector) | Переменные |
| Сделать Тихоню танцующим | [`entity.set_allay_dancing`](entity.md#entityset_allay_dancing) | Сущность |
| Сжать стилизуемый текст | [`variable.compact_component`](variable.md#variablecompact_component) | Переменные |
| Синус числа | [`variable.sine`](variable.md#variablesine) | Переменные |
| Скалярное произведение двух векторов | [`variable.vector_dot_product`](variable.md#variablevector_dot_product) | Переменные |
| Скрыть всплывающую подсказку предмета | [`variable.set_item_hidden_tooltip`](variable.md#variableset_item_hidden_tooltip) | Переменные |
| Скрыть кастомный рецепт | [`player.hide_custom_recipe`](player.md#playerhide_custom_recipe) | Игрок |
| Скрыть компоненты предмета | [`variable.hide_item_components`](variable.md#variablehide_item_components) | Переменные |
| Скрыть отображаемые блоки | [`player.remove_display_blocks`](player.md#playerremove_display_blocks) | Игрок |
| Скрыть скорборд | [`player.hide_scoreboard`](player.md#playerhide_scoreboard) | Игрок |
| Скрыть сущность от игрока | [`player.hide_entity`](player.md#playerhide_entity) | Игрок |
| Следить за целью | [`player.spectate_target`](player.md#playerspectate_target) | Игрок |
| Словарь имеет ключ | [`variable.map_has_key`](variable.md#variablemap_has_key) | Переменные |
| Сложение чисел (+) | [`variable.add`](variable.md#variableadd) | Переменные |
| Сломать блок | [`world.break_block`](world.md#worldbreak_block) | Мир |
| Слот в инвентаре содержит | [`player.inventory_menu_slot_equals`](player.md#playerinventory_menu_slot_equals) | Игрок |
| Слот в хот-баре равен | [`player.hotbar_slot_equals`](player.md#playerhotbar_slot_equals) | Игрок |
| Случайная телепортация | [`player.randomized_teleport`](player.md#playerrandomized_teleport) | Игрок |
| Случайное число | [`variable.random_number`](variable.md#variablerandom_number) | Переменные |
| Сместить местоположение в сторону местоположения | [`variable.shift_location_towards_location`](variable.md#variableshift_location_towards_location) | Переменные |
| Смотрит на блок | [`player.is_looking_at_block`](player.md#playeris_looking_at_block) | Игрок |
| Событие отменено | [`world.event_is_canceled`](world.md#worldevent_is_canceled) | Мир |
| Соединить список в стилизуемый текст | [`variable.join_to_component`](variable.md#variablejoin_to_component) | Переменные |
| Создать HSB-цвет | [`variable.to_hsb`](variable.md#variableto_hsb) | Переменные |
| Создать HSL-цвет | [`variable.to_hsl`](variable.md#variableto_hsl) | Переменные |
| Создать RGB-цвет | [`variable.to_rgb`](variable.md#variableto_rgb) | Переменные |
| Создать вектор | [`variable.vector`](variable.md#variablevector) | Переменные |
| Создать вектор из направления | [`variable.get_vector_from_block_face`](variable.md#variableget_vector_from_block_face) | Переменные |
| Создать вектор между местоположениями | [`variable.get_vector_between_locations`](variable.md#variableget_vector_between_locations) | Переменные |
| Создать взрыв | [`world.create_explosion`](world.md#worldcreate_explosion) | Мир |
| Создать визуализатор блока | [`world.spawn_block_display`](world.md#worldspawn_block_display) | Мир |
| Создать визуализатор предмета | [`world.spawn_item_display`](world.md#worldspawn_item_display) | Мир |
| Создать визуализатор текста | [`world.spawn_text_display`](world.md#worldspawn_text_display) | Мир |
| Создать дерево | [`world.generate_tree`](world.md#worldgenerate_tree) | Мир |
| Создать диалоговое окно | [`world.create_dialog`](world.md#worldcreate_dialog) | Мир |
| Создать картину | [`world.spawn_painting`](world.md#worldspawn_painting) | Мир |
| Создать кристалл Энда | [`world.spawn_end_crystal`](world.md#worldspawn_end_crystal) | Мир |
| Создать местоположение | [`variable.set_all_coordinates`](variable.md#variableset_all_coordinates) | Переменные |
| Создать моба | [`world.spawn_mob`](world.md#worldspawn_mob) | Мир |
| Создать молнию | [`world.spawn_lightning_bolt`](world.md#worldspawn_lightning_bolt) | Мир |
| Создать облако туманного зелья | [`world.spawn_effect_cloud`](world.md#worldspawn_effect_cloud) | Мир |
| Создать око Края | [`world.spawn_eye_of_ender`](world.md#worldspawn_eye_of_ender) | Мир |
| Создать падающий блок | [`world.spawn_falling_block`](world.md#worldspawn_falling_block) | Мир |
| Создать переводимый стилизуемый текст | [`variable.create_translatable_component`](variable.md#variablecreate_translatable_component) | Переменные |
| Создать подожжённый динамит | [`world.spawn_primed_tnt`](world.md#worldspawn_primed_tnt) | Мир |
| Создать предмет | [`world.spawn_item`](world.md#worldspawn_item) | Мир |
| Создать рамку | [`world.spawn_item_frame`](world.md#worldspawn_item_frame) | Мир |
| Создать скорборд | [`world.create_scoreboard`](world.md#worldcreate_scoreboard) | Мир |
| Создать словарь | [`variable.create_map`](variable.md#variablecreate_map) | Переменные |
| Создать словарь из значений | [`variable.create_map_from_values`](variable.md#variablecreate_map_from_values) | Переменные |
| Создать случайный вектор | [`variable.get_random_vector`](variable.md#variableget_random_vector) | Переменные |
| Создать снаряд шалкера | [`world.spawn_shulker_bullet`](world.md#worldspawn_shulker_bullet) | Мир |
| Создать список | [`variable.create_list`](variable.md#variablecreate_list) | Переменные |
| Создать стилизуемый текст из дочерних частей | [`variable.component_of_children`](variable.md#variablecomponent_of_children) | Переменные |
| Создать стилизуемый текст с головой | [`variable.create_head_object_component`](variable.md#variablecreate_head_object_component) | Переменные |
| Создать стилизуемый текст с клавишей | [`variable.create_keybind_component`](variable.md#variablecreate_keybind_component) | Переменные |
| Создать стилизуемый текст со спрайтом | [`variable.create_sprite_object_component`](variable.md#variablecreate_sprite_object_component) | Переменные |
| Создать стойку для брони | [`world.spawn_armor_stand`](world.md#worldspawn_armor_stand) | Мир |
| Создать сущность взаимодействия | [`world.spawn_interaction_entity`](world.md#worldspawn_interaction_entity) | Мир |
| Создать сферу опыта | [`world.spawn_experience_orb`](world.md#worldspawn_experience_orb) | Мир |
| Создать транспорт | [`world.spawn_vehicle`](world.md#worldspawn_vehicle) | Мир |
| Создать фейерверк | [`world.launch_firework`](world.md#worldlaunch_firework) | Мир |
| Создать формат времени | [`variable.format_timestamp`](variable.md#variableformat_timestamp) | Переменные |
| Создать челюсти заклинателя | [`world.spawn_evoker_fangs`](world.md#worldspawn_evoker_fangs) | Мир |
| Сообщение в чате равно | [`player.chat_message_equals`](player.md#playerchat_message_equals) | Игрок |
| Сортировать словарь | [`variable.sort_any_map`](variable.md#variablesort_any_map) | Переменные |
| Сохранить текущий инвентарь | [`player.save_inventory`](player.md#playersave_inventory) | Игрок |
| Сохранить ячейку | [`variable.cell_save`](variable.md#variablecell_save) | Переменные |
| Список содержит значение | [`variable.list_contains_value`](variable.md#variablelist_contains_value) | Переменные |
| Спит | [`player.is_sleeping`](player.md#playeris_sleeping) | Игрок |
| Среднее значение | [`variable.average`](variable.md#variableaverage) | Переменные |
| Сталкивается в местоположении | [`entity.collides_at_location`](entity.md#entitycollides_at_location) | Сущность |
| Сталкивается в местоположении | [`player.collides_at_location`](player.md#playercollides_at_location) | Игрок |
| Сталкивается с сущностью | [`entity.collides_with_entity`](entity.md#entitycollides_with_entity) | Сущность |
| Сталкивается с сущностью | [`player.collides_with_entity`](player.md#playercollides_with_entity) | Игрок |
| Сталкивается, используя кастомный хитбокс | [`entity.collides_using_hitbox`](entity.md#entitycollides_using_hitbox) | Сущность |
| Сталкивается, используя кастомный хитбокс | [`player.collides_using_hitbox`](player.md#playercollides_using_hitbox) | Игрок |
| Степень числа (^) | [`variable.pow`](variable.md#variablepow) | Переменные |
| Стоит на блоке | [`entity.is_standing_on_block`](entity.md#entityis_standing_on_block) | Сущность |
| Стоит на блоке | [`player.is_standing_on_block`](player.md#playeris_standing_on_block) | Игрок |
| Стоит на земле | [`player.is_on_ground`](player.md#playeris_on_ground) | Игрок |
| Сумма векторов | [`variable.add_vectors`](variable.md#variableadd_vectors) | Переменные |
| Существует | [`entity.exists`](entity.md#entityexists) | Сущность |
| Сущность в мире | [`world.has_entity`](world.md#worldhas_entity) | Мир |
| Сущность оседлала сущность | [`entity.is_riding_entity`](entity.md#entityis_riding_entity) | Сущность |
| Съесть траву | [`entity.eat_grass`](entity.md#entityeat_grass) | Сущность |
| Табличка содержит текст | [`world.sign_contains`](world.md#worldsign_contains) | Мир |
| Тангенс числа | [`variable.tangent`](variable.md#variabletangent) | Переменные |
| Таранить сущность | [`entity.ram_target`](entity.md#entityram_target) | Сущность |
| Текст заканчивается на | [`variable.text_ends_with`](variable.md#variabletext_ends_with) | Переменные |
| Текст начинается с | [`variable.text_starts_with`](variable.md#variabletext_starts_with) | Переменные |
| Текст совпадает | [`variable.text_matches`](variable.md#variabletext_matches) | Переменные |
| Текст содержит | [`variable.text_contains`](variable.md#variabletext_contains) | Переменные |
| Телепортация | [`entity.teleport`](entity.md#entityteleport) | Сущность |
| Телепортация | [`player.teleport`](player.md#playerteleport) | Игрок |
| Тип переменной равен | [`variable.is_type`](variable.md#variableis_type) | Переменные |
| Тип сущности равен | [`entity.is_type`](entity.md#entityis_type) | Сущность |
| Убрать маскировку | [`entity.remove_disguise`](entity.md#entityremove_disguise) | Сущность |
| Убрать маскировку | [`player.remove_disguise`](player.md#playerremove_disguise) | Игрок |
| Убрать свою маскировку | [`player.remove_self_disguise`](player.md#playerremove_self_disguise) | Игрок |
| Убрать скин | [`player.remove_skin`](player.md#playerremove_skin) | Игрок |
| Убрать сообщение события | [`world.hide_event_message`](world.md#worldhide_event_message) | Мир |
| Убрать строки меню | [`player.remove_inventory_menu_row`](player.md#playerremove_inventory_menu_row) | Игрок |
| Удалить атрибут предмета | [`variable.remove_item_attribute`](variable.md#variableremove_item_attribute) | Переменные |
| Удалить босс-бар | [`player.remove_boss_bar`](player.md#playerremove_boss_bar) | Игрок |
| Удалить данные модели предмета | [`variable.remove_item_custom_model_data`](variable.md#variableremove_item_custom_model_data) | Переменные |
| Удалить достижения | [`player.remove_advancements`](player.md#playerremove_advancements) | Игрок |
| Удалить зачарование предмета | [`variable.remove_enchantment`](variable.md#variableremove_enchantment) | Переменные |
| Удалить значение из списка | [`variable.remove_list_value`](variable.md#variableremove_list_value) | Переменные |
| Удалить значение из списка по индексу | [`variable.remove_list_value_at_index`](variable.md#variableremove_list_value_at_index) | Переменные |
| Удалить значение скорборда по счёту | [`world.remove_scoreboard_score_by_score`](world.md#worldremove_scoreboard_score_by_score) | Мир |
| Удалить значение скорборда по тексту | [`world.remove_scoreboard_score_by_name`](world.md#worldremove_scoreboard_score_by_name) | Мир |
| Удалить из ячейки | [`variable.cell_delete`](variable.md#variablecell_delete) | Переменные |
| Удалить кастомные теги | [`entity.remove_custom_tags`](entity.md#entityremove_custom_tags) | Сущность |
| Удалить кастомные теги блока-сущности | [`world.remove_tile_block_custom_tags`](world.md#worldremove_tile_block_custom_tags) | Мир |
| Удалить кастомные теги предмета | [`variable.remove_item_custom_tags`](variable.md#variableremove_item_custom_tags) | Переменные |
| Удалить кастомные теги чанка | [`world.chunk_remove_custom_tags`](world.md#worldchunk_remove_custom_tags) | Мир |
| Удалить кастомный рецепт | [`world.remove_custom_recipe`](world.md#worldremove_custom_recipe) | Мир |
| Удалить кастомный тег | [`entity.remove_custom_tag`](entity.md#entityremove_custom_tag) | Сущность |
| Удалить кастомный тег блока-сущности | [`world.remove_tile_block_custom_tag`](world.md#worldremove_tile_block_custom_tag) | Мир |
| Удалить кастомный тег предмета | [`variable.remove_item_custom_tag`](variable.md#variableremove_item_custom_tag) | Переменные |
| Удалить кастомный тег чанка | [`world.chunk_remove_custom_tag`](world.md#worldchunk_remove_custom_tag) | Мир |
| Удалить компоненты предмета | [`variable.unset_item_components`](variable.md#variableunset_item_components) | Переменные |
| Удалить местоположение магнетита | [`variable.remove_compass_lodestone`](variable.md#variableremove_compass_lodestone) | Переменные |
| Удалить отладочные маркеры | [`player.clear_debug_markers`](player.md#playerclear_debug_markers) | Игрок |
| Удалить повторяющиеся значения | [`variable.remove_list_duplicates`](variable.md#variableremove_list_duplicates) | Переменные |
| Удалить поле диалогового окна | [`world.remove_dialog_input_by_id`](world.md#worldremove_dialog_input_by_id) | Мир |
| Удалить предметы | [`player.remove_items`](player.md#playerremove_items) | Игрок |
| Удалить предметы из контейнера | [`world.remove_container_items`](world.md#worldremove_container_items) | Мир |
| Удалить пробелы | [`variable.strip_text`](variable.md#variablestrip_text) | Переменные |
| Удалить скорборд | [`world.remove_scoreboard`](world.md#worldremove_scoreboard) | Мир |
| Удалить строку описания предмета | [`variable.remove_item_lore_line`](variable.md#variableremove_item_lore_line) | Переменные |
| Удалить сущность | [`entity.remove`](entity.md#entityremove) | Сущность |
| Удалить текст | [`variable.remove_text`](variable.md#variableremove_text) | Переменные |
| Удалить товар у Жителя | [`entity.remove_merchant_recipe`](entity.md#entityremove_merchant_recipe) | Сущность |
| Удалить хранимое зачарование предмета | [`variable.remove_item_stored_enchantment`](variable.md#variableremove_item_stored_enchantment) | Переменные |
| Удалить элемент словаря | [`variable.remove_map_entry`](variable.md#variableremove_map_entry) | Переменные |
| Удалить эффект | [`player.remove_potion_effect`](player.md#playerremove_potion_effect) | Игрок |
| Удалить эффекты | [`entity.remove_potion_effect`](entity.md#entityremove_potion_effect) | Сущность |
| Удалить эффекты зелий из предмета | [`variable.remove_item_potion_effects`](variable.md#variableremove_item_potion_effects) | Переменные |
| Удобрить блок | [`world.bone_meal_block`](world.md#worldbone_meal_block) | Мир |
| Уловить ошибку | [`controller.exception`](controller.md#controllerexception) | Контроллер |
| Умножение чисел (×) | [`variable.multiply`](variable.md#variablemultiply) | Переменные |
| Умножить вектор на число | [`variable.multiply_vector`](variable.md#variablemultiply_vector) | Переменные |
| Ускорить полёт на элитрах | [`player.boost_elytra`](player.md#playerboost_elytra) | Игрок |
| Установить HEX-цвет стилизуемого текста | [`variable.set_component_hex_color`](variable.md#variableset_component_hex_color) | Переменные |
| Установить NBT-теги блока-сущности | [`world.set_block_nbt`](world.md#worldset_block_nbt) | Мир |
| Установить агрессивность | [`entity.set_mob_aggressive`](entity.md#entityset_mob_aggressive) | Сущность |
| Установить анимацию "Тягун" | [`entity.set_riptiding`](entity.md#entityset_riptiding) | Сущность |
| Установить анимацию замаха | [`variable.set_item_swing_animation`](variable.md#variableset_item_swing_animation) | Переменные |
| Установить анимацию прыжка лисе | [`entity.set_fox_leaping`](entity.md#entityset_fox_leaping) | Сущность |
| Установить анимацию рывка верблюду | [`entity.set_camel_dashing`](entity.md#entityset_camel_dashing) | Сущность |
| Установить анимацию сна | [`entity.sleep`](entity.md#entitysleep) | Сущность |
| Установить атрибут | [`entity.set_attribute`](entity.md#entityset_attribute) | Сущность |
| Установить атрибут | [`player.set_attribute`](player.md#playerset_attribute) | Игрок |
| Установить базовый урон снаряду | [`entity.set_base_arrow_damage`](entity.md#entityset_base_arrow_damage) | Сущность |
| Установить биом жителю | [`entity.set_villager_biome`](entity.md#entityset_villager_biome) | Сущность |
| Установить блок | [`world.set_block`](world.md#worldset_block) | Мир |
| Установить блок в вагонетку | [`entity.set_minecart_block`](entity.md#entityset_minecart_block) | Сущность |
| Установить блок эндермену | [`entity.set_enderman_block`](entity.md#entityset_enderman_block) | Сущность |
| Установить блоки в регионе | [`world.set_region`](world.md#worldset_region) | Мир |
| Установить блокировку роста | [`entity.set_age_lock`](entity.md#entityset_age_lock) | Сущность |
| Установить босс-бар | [`player.set_boss_bar`](player.md#playerset_boss_bar) | Игрок |
| Установить броне шаблон | [`variable.set_armor_trim`](variable.md#variableset_armor_trim) | Переменные |
| Установить броненосцу состояние защиты | [`entity.roll_armadillo`](entity.md#entityroll_armadillo) | Сущность |
| Установить броню | [`entity.set_armor_items`](entity.md#entityset_armor_items) | Сущность |
| Установить броню | [`player.set_armor`](player.md#playerset_armor) | Игрок |
| Установить вариацию звука | [`variable.set_sound_variation`](variable.md#variableset_sound_variation) | Переменные |
| Установить вектор отталкивания события | [`world.set_event_knockback_vector`](world.md#worldset_event_knockback_vector) | Мир |
| Установить вектор скорости события | [`world.set_event_velocity`](world.md#worldset_event_velocity) | Мир |
| Установить видимость | [`entity.set_default_visible`](entity.md#entityset_default_visible) | Сущность |
| Установить видимость | [`player.set_default_visible`](player.md#playerset_default_visible) | Игрок |
| Установить видимость имени | [`entity.set_custom_name_visibility`](entity.md#entityset_custom_name_visibility) | Сущность |
| Установить видимость седла | [`entity.set_wearing_saddle`](entity.md#entityset_wearing_saddle) | Сущность |
| Установить видимость сундука | [`entity.set_carrying_chest`](entity.md#entityset_carrying_chest) | Сущность |
| Установить видимость через блоки | [`entity.set_text_display_see_through`](entity.md#entityset_text_display_see_through) | Сущность |
| Установить визуальный огонь | [`player.set_visual_fire`](player.md#playerset_visual_fire) | Игрок |
| Установить владельца предмета | [`entity.set_item_owner`](entity.md#entityset_item_owner) | Сущность |
| Установить влажность высушенному гасту | [`world.set_dried_ghast_hydration`](world.md#worldset_dried_ghast_hydration) | Мир |
| Установить возможность подбора | [`entity.set_pickup`](entity.md#entityset_pickup) | Сущность |
| Установить возраст блока | [`world.set_age`](world.md#worldset_age) | Мир |
| Установить возраст животному | [`entity.set_animal_age`](entity.md#entityset_animal_age) | Сущность |
| Установить вощённость медного голема | [`entity.set_copper_golem_oxidizing`](entity.md#entityset_copper_golem_oxidizing) | Сущность |
| Установить вощённость таблички | [`world.set_sign_waxed`](world.md#worldset_sign_waxed) | Мир |
| Установить вредине злость | [`entity.set_vex_charging`](entity.md#entityset_vex_charging) | Сущность |
| Установить время горения события | [`world.set_event_combust_duration`](world.md#worldset_event_combust_duration) | Мир |
| Установить время готовки печи | [`world.set_furnace_cook_time`](world.md#worldset_furnace_cook_time) | Мир |
| Установить время грусти панды | [`entity.set_panda_sad_ticks`](entity.md#entityset_panda_sad_ticks) | Сущность |
| Установить время до взрыва | [`entity.set_fuse_ticks`](entity.md#entityset_fuse_ticks) | Сущность |
| Установить время до следующего состояния сокровищницы | [`world.set_vault_next_state_update_time`](world.md#worldset_vault_next_state_update_time) | Мир |
| Установить время жизни вредины | [`entity.set_vex_limited_lifetime_ticks`](entity.md#entityset_vex_limited_lifetime_ticks) | Сущность |
| Установить время заморозки | [`entity.set_freeze_ticks`](entity.md#entityset_freeze_ticks) | Сущность |
| Установить время заморозки | [`player.set_freeze_ticks`](player.md#playerset_freeze_ticks) | Игрок |
| Установить время затемнения спрута | [`entity.set_glow_squid_dark`](entity.md#entityset_glow_squid_dark) | Сущность |
| Установить время игрока | [`player.set_time`](player.md#playerset_time) | Игрок |
| Установить время мира | [`world.set_world_time`](world.md#worldset_world_time) | Мир |
| Установить время окисления медного голема | [`entity.set_copper_golem_oxidizing_at_time`](entity.md#entityset_copper_golem_oxidizing_at_time) | Сущность |
| Установить выпадение блоков | [`world.set_block_drops_enabled`](world.md#worldset_block_drops_enabled) | Мир |
| Установить выпадение поводка | [`world.set_event_should_drop_leash`](world.md#worldset_event_should_drop_leash) | Мир |
| Установить выпадение предметов | [`entity.set_death_drops`](entity.md#entityset_death_drops) | Сущность |
| Установить выпадение предметов | [`player.set_death_drops`](player.md#playerset_death_drops) | Игрок |
| Установить выравнивание текста | [`entity.set_text_display_alignment`](entity.md#entityset_text_display_alignment) | Сущность |
| Установить высоту звука | [`variable.set_sound_pitch`](variable.md#variableset_sound_pitch) | Переменные |
| Установить ген панды | [`entity.set_panda_gene`](entity.md#entityset_panda_gene) | Сущность |
| Установить голову игрока | [`world.set_player_head`](world.md#worldset_player_head) | Мир |
| Установить голод | [`player.set_food`](player.md#playerset_food) | Игрок |
| Установить горение сущности днём | [`entity.set_should_burn_in_day`](entity.md#entityset_should_burn_in_day) | Сущность |
| Установить гравитацию | [`entity.set_gravity`](entity.md#entityset_gravity) | Сущность |
| Установить границу мира игроку | [`player.set_world_border`](player.md#playerset_world_border) | Игрок |
| Установить громкость звука | [`variable.set_sound_volume_action`](variable.md#variableset_sound_volume_action) | Переменные |
| Установить дальность видимости | [`entity.set_display_view_range`](entity.md#entityset_display_view_range) | Сущность |
| Установить данные модели предмета | [`variable.set_item_custom_model_data`](variable.md#variableset_item_custom_model_data) | Переменные |
| Установить движение к местоположению | [`entity.move_to_location`](entity.md#entitymove_to_location) | Сущность |
| Установить движение частицы | [`variable.set_particle_offset`](variable.md#variableset_particle_offset) | Переменные |
| Установить декорации стилизуемого текста | [`variable.set_component_decorations`](variable.md#variableset_component_decorations) | Переменные |
| Установить детали стойки для брони | [`entity.set_armor_stand_parts`](entity.md#entityset_armor_stand_parts) | Сущность |
| Установить дистанцию падения | [`entity.set_fall_distance`](entity.md#entityset_fall_distance) | Сущность |
| Установить дистанцию падения | [`player.set_fall_distance`](player.md#playerset_fall_distance) | Игрок |
| Установить дистанцию прорисовки | [`player.set_fog_distance`](player.md#playerset_fog_distance) | Игрок |
| Установить дистанцию симуляции | [`player.set_simulation_distance`](player.md#playerset_simulation_distance) | Игрок |
| Установить дистанцию симуляции мира | [`world.set_world_simulation_distance`](world.md#worldset_world_simulation_distance) | Мир |
| Установить длину вектора | [`variable.set_vector_length`](variable.md#variableset_vector_length) | Переменные |
| Установить длительность зелья | [`variable.set_potion_effect_duration`](variable.md#variableset_potion_effect_duration) | Переменные |
| Установить длительность неуязвимости | [`entity.set_invulnerability_ticks`](entity.md#entityset_invulnerability_ticks) | Сущность |
| Установить длительность неуязвимости | [`player.set_invulnerability_ticks`](player.md#playerset_invulnerability_ticks) | Игрок |
| Установить длительность смерти | [`entity.set_death_time`](entity.md#entityset_death_time) | Сущность |
| Установить длительность телепорта визуализатора | [`entity.set_display_teleport_duration`](entity.md#entityset_display_teleport_duration) | Сущность |
| Установить дополнительное здоровье | [`entity.set_absorption_health`](entity.md#entityset_absorption_health) | Сущность |
| Установить дополнительное здоровье | [`player.set_absorption_health`](player.md#playerset_absorption_health) | Игрок |
| Установить дочерние части стилизуемому тексту | [`variable.set_component_children`](variable.md#variableset_component_children) | Переменные |
| Установить жала пчёл на игроке | [`player.set_bee_stingers_in_body`](player.md#playerset_bee_stingers_in_body) | Игрок |
| Установить заголовок | [`world.set_dialog_title`](world.md#worldset_dialog_title) | Мир |
| Установить задержку для группы предметов | [`player.set_item_group_cooldown`](player.md#playerset_item_group_cooldown) | Игрок |
| Установить задержку для поднятия | [`entity.set_pickup_delay`](entity.md#entityset_pickup_delay) | Сущность |
| Установить задержку предмета | [`player.set_item_cooldown`](player.md#playerset_item_cooldown) | Игрок |
| Установить задержку предмета события | [`world.set_event_item_cooldown`](world.md#worldset_event_item_cooldown) | Мир |
| Установить задержку рыбалки | [`entity.set_fishing_wait`](entity.md#entityset_fishing_wait) | Сущность |
| Установить заряженность криперу | [`entity.set_creeper_charge`](entity.md#entityset_creeper_charge) | Сущность |
| Установить зачарования предмету | [`variable.set_item_enchantments`](variable.md#variableset_item_enchantments) | Переменные |
| Установить звук ломания предмета | [`variable.set_item_break_sound`](variable.md#variableset_item_break_sound) | Переменные |
| Установить звук попадания снаряда | [`entity.set_arrow_hit_sound`](entity.md#entityset_arrow_hit_sound) | Сущность |
| Установить звук события | [`world.set_event_sound`](world.md#worldset_event_sound) | Мир |
| Установить звуки волка | [`entity.set_wolf_sound_variant`](entity.md#entityset_wolf_sound_variant) | Сущность |
| Установить здоровье игрока | [`player.set_health`](player.md#playerset_health) | Игрок |
| Установить здоровье сущности | [`entity.set_current_health`](entity.md#entityset_current_health) | Сущность |
| Установить значение (=) | [`variable.value`](variable.md#variablevalue) | Переменные |
| Установить значение скорборда | [`world.set_scoreboard_score`](world.md#worldset_scoreboard_score) | Мир |
| Установить значение списка | [`variable.set_list_value`](variable.md#variableset_list_value) | Переменные |
| Установить значения нескольких переменных (=) | [`variable.multiple`](variable.md#variablemultiple) | Переменные |
| Установить значения словаря | [`variable.set_map_value`](variable.md#variableset_map_value) | Переменные |
| Установить игровое правило мира | [`world.set_world_gamerule`](world.md#worldset_world_gamerule) | Мир |
| Установить изображение карте | [`variable.set_texture_to_map`](variable.md#variableset_texture_to_map) | Переменные |
| Установить иммунитет к зомбификации | [`entity.set_immune_to_zombification`](entity.md#entityset_immune_to_zombification) | Сущность |
| Установить имя | [`entity.set_custom_name`](entity.md#entityset_custom_name) | Сущность |
| Установить имя контейнеру | [`world.set_container_name`](world.md#worldset_container_name) | Мир |
| Установить имя предмета | [`variable.set_item_name`](variable.md#variableset_item_name) | Переменные |
| Установить интеллект сущности | [`entity.set_ai`](entity.md#entityset_ai) | Сущность |
| Установить интерполяцию | [`entity.set_display_interpolation`](entity.md#entityset_display_interpolation) | Сущность |
| Установить источник звука | [`variable.set_sound_source`](variable.md#variableset_sound_source) | Переменные |
| Установить истощение события | [`world.set_event_exhaustion`](world.md#worldset_event_exhaustion) | Мир |
| Установить исчезновение существа | [`entity.set_persistence`](entity.md#entityset_persistence) | Сущность |
| Установить кастомный ID открытого инвентаря | [`player.set_inventory_menu_custom_id`](player.md#playerset_inventory_menu_custom_id) | Игрок |
| Установить кастомный тег | [`entity.set_custom_tag`](entity.md#entityset_custom_tag) | Сущность |
| Установить кастомный тег блоку-сущности | [`world.set_tile_block_custom_tag`](world.md#worldset_tile_block_custom_tag) | Мир |
| Установить кастомный тег предмету | [`variable.set_item_custom_tag`](variable.md#variableset_item_custom_tag) | Переменные |
| Установить кастомный тег чанка | [`world.chunk_set_custom_tag`](world.md#worldchunk_set_custom_tag) | Мир |
| Установить качание вазы | [`world.wobble_decorated_pot`](world.md#worldwobble_decorated_pot) | Мир |
| Установить ключ контейнера | [`world.set_container_lock`](world.md#worldset_container_lock) | Мир |
| Установить книгу на кафедру | [`world.set_lectern_book`](world.md#worldset_lectern_book) | Мир |
| Установить код в шаблон | [`variable.set_template_code`](variable.md#variableset_template_code) | Переменные |
| Установить козла кричащим | [`entity.set_goat_screaming`](entity.md#entityset_goat_screaming) | Сущность |
| Установить количество очков | [`player.set_death_screen_score`](player.md#playerset_death_screen_score) | Игрок |
| Установить количество предметов | [`variable.set_item_amount`](variable.md#variableset_item_amount) | Переменные |
| Установить количество столбцов кнопок | [`world.set_dialog_button_columns`](world.md#worldset_dialog_button_columns) | Мир |
| Установить количество частиц | [`variable.set_particle_amount`](variable.md#variableset_particle_amount) | Переменные |
| Установить конечный слот события | [`world.set_event_target_slot`](world.md#worldset_event_target_slot) | Мир |
| Установить координату вектора | [`variable.set_vector_component`](variable.md#variableset_vector_component) | Переменные |
| Установить координату местоположения | [`variable.set_coordinate`](variable.md#variableset_coordinate) | Переменные |
| Установить лечение события | [`world.set_event_heal`](world.md#worldset_event_heal) | Мир |
| Установить линию в скорборде | [`world.set_scoreboard_line`](world.md#worldset_scoreboard_line) | Мир |
| Установить лошади силу прыжка | [`entity.set_horse_jump`](entity.md#entityset_horse_jump) | Сущность |
| Установить луч кристалла Энда | [`entity.set_end_crystal_beam`](entity.md#entityset_end_crystal_beam) | Сущность |
| Установить максимальное время взрыва криперу | [`entity.set_creeper_fuse`](entity.md#entityset_creeper_fuse) | Сущность |
| Установить максимальное здоровье | [`player.set_max_health`](player.md#playerset_max_health) | Игрок |
| Установить максимальное здоровье сущности | [`entity.set_max_health`](entity.md#entityset_max_health) | Сущность |
| Установить максимальное количество предметов | [`variable.set_item_max_stack_size`](variable.md#variableset_item_max_stack_size) | Переменные |
| Установить максимальную длительность неуязвимости | [`entity.set_max_invulnerability_ticks`](entity.md#entityset_max_invulnerability_ticks) | Сущность |
| Установить максимальную длительность неуязвимости | [`player.set_max_invulnerability_ticks`](player.md#playerset_max_invulnerability_ticks) | Игрок |
| Установить материал частицы | [`variable.set_particle_material`](variable.md#variableset_particle_material) | Переменные |
| Установить матрицу преобразования | [`entity.set_display_correct_transformation_matrix`](entity.md#entityset_display_correct_transformation_matrix) | Сущность |
| Установить матрицу преобразования | [`entity.set_display_transformation_matrix`](entity.md#entityset_display_transformation_matrix) | Сущность |
| Установить мгновенное возрождение | [`player.set_instant_respawn`](player.md#playerset_instant_respawn) | Игрок |
| Установить местоположение возрождения | [`player.set_spawn_point`](player.md#playerset_spawn_point) | Игрок |
| Установить местоположение магнетита | [`variable.set_compass_lodestone`](variable.md#variableset_compass_lodestone) | Переменные |
| Установить минимальный заряд атаки | [`variable.set_item_minimum_attack_charge`](variable.md#variableset_item_minimum_attack_charge) | Переменные |
| Установить модель предмета | [`variable.set_item_model_data`](variable.md#variableset_item_model_data) | Переменные |
| Установить модель скина манекена | [`entity.set_mannequin_skin_model`](entity.md#entityset_mannequin_skin_model) | Сущность |
| Установить название меню | [`player.set_inventory_menu_name`](player.md#playerset_inventory_menu_name) | Игрок |
| Установить направление местоположения | [`variable.set_location_direction`](variable.md#variableset_location_direction) | Переменные |
| Установить настройки тени | [`entity.set_display_shadow`](entity.md#entityset_display_shadow) | Сущность |
| Установить насыщение | [`player.set_saturation`](player.md#playerset_saturation) | Игрок |
| Установить натуральность скрипцевины | [`world.set_creaking_heart_natural`](world.md#worldset_creaking_heart_natural) | Мир |
| Установить начальный слот события | [`world.set_event_source_slot`](world.md#worldset_event_source_slot) | Мир |
| Установить неломаемость предмета | [`variable.set_item_unbreakable`](variable.md#variableset_item_unbreakable) | Переменные |
| Установить неподвижность манекена | [`entity.set_mannequin_immovable`](entity.md#entityset_mannequin_immovable) | Сущность |
| Установить неуязвимость иссушителю | [`entity.set_wither_invulnerability_ticks`](entity.md#entityset_wither_invulnerability_ticks) | Сущность |
| Установить неуязвимость сущности | [`entity.set_invulnerable`](entity.md#entityset_invulnerable) | Сущность |
| Установить окисление медного голема | [`entity.set_copper_golem_weathering`](entity.md#entityset_copper_golem_weathering) | Сущность |
| Установить описание манекена | [`entity.set_mannequin_description`](entity.md#entityset_mannequin_description) | Сущность |
| Установить описание предмета | [`variable.set_item_lore`](variable.md#variableset_item_lore) | Переменные |
| Установить опыт | [`player.set_experience`](player.md#playerset_experience) | Игрок |
| Установить опыт жителю | [`entity.set_villager_experience`](entity.md#entityset_villager_experience) | Сущность |
| Установить опыт события | [`world.set_event_experience`](world.md#worldset_event_experience) | Мир |
| Установить осведомлённость моба | [`entity.set_aware`](entity.md#entityset_aware) | Сущность |
| Установить основную руку манекена | [`entity.set_mannequin_main_hand`](entity.md#entityset_mannequin_main_hand) | Сущность |
| Установить оставшийся воздух | [`player.set_air_ticks`](player.md#playerset_air_ticks) | Игрок |
| Установить отзывчивость сущности взаимодействия | [`entity.set_interaction_responsive`](entity.md#entityset_interaction_responsive) | Сущность |
| Установить отображаемый блок | [`entity.set_block_display_block`](entity.md#entityset_block_display_block) | Сущность |
| Установить отображаемый предмет | [`entity.set_item_display_item`](entity.md#entityset_item_display_item) | Сущность |
| Установить отображаемый предмет сокровищнице | [`world.set_vault_displayed_item`](world.md#worldset_vault_displayed_item) | Мир |
| Установить отображаемый текст | [`entity.set_text_display_text`](entity.md#entityset_text_display_text) | Сущность |
| Установить отображаемый текст линии скорборда | [`world.set_scoreboard_line_display`](world.md#worldset_scoreboard_line_display) | Мир |
| Установить панде состояние переката | [`entity.set_panda_rolling`](entity.md#entityset_panda_rolling) | Сущность |
| Установить параметр блоку | [`world.set_block_single_data`](world.md#worldset_block_single_data) | Мир |
| Установить параметры блока | [`world.set_block_data`](world.md#worldset_block_data) | Мир |
| Установить поворот | [`entity.set_rotation`](entity.md#entityset_rotation) | Сущность |
| Установить поворот | [`player.set_rotation`](player.md#playerset_rotation) | Игрок |
| Установить поворот по вектору | [`entity.set_display_rotation_from_vector`](entity.md#entityset_display_rotation_from_vector) | Сущность |
| Установить поворот по вектору | [`entity.set_rotation_by_vector`](entity.md#entityset_rotation_by_vector) | Сущность |
| Установить поворот по вектору | [`player.set_rotation_by_vector`](player.md#playerset_rotation_by_vector) | Игрок |
| Установить поворот по осевому вектору | [`entity.set_display_rotation_from_axis_angle`](entity.md#entityset_display_rotation_from_axis_angle) | Сущность |
| Установить поворот по углам Эйлера | [`entity.set_display_rotation_from_euler_angles`](entity.md#entityset_display_rotation_from_euler_angles) | Сущность |
| Установить погоду | [`player.set_weather`](player.md#playerset_weather) | Игрок |
| Установить погоду мира | [`world.set_world_weather`](world.md#worldset_world_weather) | Мир |
| Установить поднятие рук зомби | [`entity.set_zombie_arms_raised`](entity.md#entityset_zombie_arms_raised) | Сущность |
| Установить позу игроку | [`player.set_pose`](player.md#playerset_pose) | Игрок |
| Установить позу лошади | [`entity.set_rearing`](entity.md#entityset_rearing) | Сущность |
| Установить позу статуи медного голема | [`world.set_copper_golem_statue_pose`](world.md#worldset_copper_golem_statue_pose) | Мир |
| Установить позу стойки для брони | [`entity.set_armor_stand_pose`](entity.md#entityset_armor_stand_pose) | Сущность |
| Установить позу сущности | [`entity.set_pose`](entity.md#entityset_pose) | Сущность |
| Установить получение достижения | [`player.set_advancement_granted`](player.md#playerset_advancement_granted) | Игрок |
| Установить полёт | [`player.set_flying`](player.md#playerset_flying) | Игрок |
| Установить полёт на элитрах | [`entity.set_gliding`](entity.md#entityset_gliding) | Сущность |
| Установить полёт на элитрах | [`player.set_gliding`](player.md#playerset_gliding) | Игрок |
| Установить превращение предмета | [`variable.set_item_use_remainder`](variable.md#variableset_item_use_remainder) | Переменные |
| Установить предлагаемые зачарования события | [`world.set_event_enchantment_offers`](world.md#worldset_event_enchantment_offers) | Мир |
| Установить предмет в костёр | [`world.set_campfire_item`](world.md#worldset_campfire_item) | Мир |
| Установить предмет в подозрительный блок | [`world.set_brushable_block_item`](world.md#worldset_brushable_block_item) | Мир |
| Установить предмет в рамку | [`entity.set_item_in_frame`](entity.md#entityset_item_in_frame) | Сущность |
| Установить предмет в слот | [`player.set_inventory_menu_item`](player.md#playerset_inventory_menu_item) | Игрок |
| Установить предмет в слот | [`player.set_slot_item`](player.md#playerset_slot_item) | Игрок |
| Установить предмет в слот контейнера | [`world.set_item_in_container_slot`](world.md#worldset_item_in_container_slot) | Мир |
| Установить предмет на курсор | [`player.set_cursor_item`](player.md#playerset_cursor_item) | Игрок |
| Установить предмет снаряда | [`entity.set_projectile_display_item`](entity.md#entityset_projectile_display_item) | Сущность |
| Установить предмет события | [`world.set_event_item`](world.md#worldset_event_item) | Мир |
| Установить предмету блоки для ломания | [`variable.set_item_destroyable_blocks`](variable.md#variableset_item_destroyable_blocks) | Переменные |
| Установить предмету блоки для установки | [`variable.set_item_placeable_blocks`](variable.md#variableset_item_placeable_blocks) | Переменные |
| Установить предмету данные компонента еды | [`variable.set_item_food_properties`](variable.md#variableset_item_food_properties) | Переменные |
| Установить предмету данные компонента оружия | [`variable.set_item_weapon`](variable.md#variableset_item_weapon) | Переменные |
| Установить предмету компонент | [`variable.set_item_component`](variable.md#variableset_item_component) | Переменные |
| Установить предмету скольжение | [`variable.set_item_glider`](variable.md#variableset_item_glider) | Переменные |
| Установить предметы | [`player.set_items`](player.md#playerset_items) | Игрок |
| Установить предметы в контейнере | [`world.set_container`](world.md#worldset_container) | Мир |
| Установить предметы события | [`world.set_event_items`](world.md#worldset_event_items) | Мир |
| Установить пробитие | [`variable.set_item_piercing_weapon`](variable.md#variableset_item_piercing_weapon) | Переменные |
| Установить прозрачность текста | [`entity.set_text_display_opacity`](entity.md#entityset_text_display_opacity) | Сущность |
| Установить пропадание существа | [`entity.set_despawning`](entity.md#entityset_despawning) | Сущность |
| Установить профессию жителю | [`entity.set_villager_profession`](entity.md#entityset_villager_profession) | Сущность |
| Установить процент открытия шалкера | [`entity.set_shulker_peek`](entity.md#entityset_shulker_peek) | Сущность |
| Установить прочность предмета | [`variable.set_item_durability`](variable.md#variableset_item_durability) | Переменные |
| Установить Пчеле жало | [`entity.set_bee_has_stinger`](entity.md#entityset_bee_has_stinger) | Сущность |
| Установить пыльцу пчеле | [`entity.set_bee_nectar`](entity.md#entityset_bee_nectar) | Сущность |
| Установить радиус атаки | [`variable.set_item_attack_range`](variable.md#variableset_item_attack_range) | Переменные |
| Установить радиус облака эффекта | [`entity.set_potion_cloud_radius`](entity.md#entityset_potion_cloud_radius) | Сущность |
| Установить разброс частицы | [`variable.set_particle_spread`](variable.md#variableset_particle_spread) | Переменные |
| Установить размер | [`entity.set_display_scale`](entity.md#entityset_display_scale) | Сущность |
| Установить размер области видимости | [`entity.set_display_culling_suze`](entity.md#entityset_display_culling_suze) | Сущность |
| Установить размер сущности | [`entity.set_size`](entity.md#entityset_size) | Сущность |
| Установить размер сущности взаимодействия | [`entity.set_interaction_size`](entity.md#entityset_interaction_size) | Сущность |
| Установить размер частицы | [`variable.set_particle_size`](variable.md#variableset_particle_size) | Переменные |
| Установить разрешение атаковать игроков | [`player.set_pvp`](player.md#playerset_pvp) | Игрок |
| Установить разрешение полёта | [`player.set_allow_flying`](player.md#playerset_allow_flying) | Игрок |
| Установить регистр текста | [`variable.text_case`](variable.md#variabletext_case) | Переменные |
| Установить редкость предмета | [`variable.set_item_rarity`](variable.md#variableset_item_rarity) | Переменные |
| Установить режим гнева | [`entity.set_angry`](entity.md#entityset_angry) | Сущность |
| Установить режим детёныша | [`entity.set_baby`](entity.md#entityset_baby) | Сущность |
| Установить режим игры | [`player.set_gamemode`](player.md#playerset_gamemode) | Игрок |
| Установить режим игры события | [`world.set_event_gamemode`](world.md#worldset_event_gamemode) | Мир |
| Установить режим лежания кошке | [`entity.set_cat_lying_down`](entity.md#entityset_cat_lying_down) | Сущность |
| Установить режим маркера | [`entity.set_marker`](entity.md#entityset_marker) | Сущность |
| Установить режим невидимости | [`entity.set_invisible`](entity.md#entityset_invisible) | Сущность |
| Установить режим отображения | [`entity.set_display_billboard`](entity.md#entityset_display_billboard) | Сущность |
| Установить режим празднования | [`entity.set_celebrating`](entity.md#entityset_celebrating) | Сущность |
| Установить режим сидения | [`entity.set_sitting`](entity.md#entityset_sitting) | Сущность |
| Установить режим столкновения | [`entity.set_collidable`](entity.md#entityset_collidable) | Сущность |
| Установить режим столкновения | [`player.set_collidable`](player.md#playerset_collidable) | Игрок |
| Установить рисунок картины | [`entity.set_painting_art`](entity.md#entityset_painting_art) | Сущность |
| Установить свечение сущности | [`entity.set_glowing`](entity.md#entityset_glowing) | Сущность |
| Установить свечение сущности | [`player.set_entity_glowing`](player.md#playerset_entity_glowing) | Игрок |
| Установить сид зачарований | [`player.set_enchantment_seed`](player.md#playerset_enchantment_seed) | Игрок |
| Установить силу взрыва | [`entity.set_explosive_power`](entity.md#entityset_explosive_power) | Сущность |
| Установить силу редстоун-сигнала | [`world.set_block_analogue_power`](world.md#worldset_block_analogue_power) | Мир |
| Установить скалк-крикуну возможность призыва | [`world.set_sculk_shrieker_can_summon`](world.md#worldset_sculk_shrieker_can_summon) | Мир |
| Установить скалк-крикуну уровень опасности | [`world.set_sculk_shrieker_warning_level`](world.md#worldset_sculk_shrieker_warning_level) | Мир |
| Установить скин | [`player.set_skin`](player.md#playerset_skin) | Игрок |
| Установить скин манекена | [`entity.set_mannequin_skin`](entity.md#entityset_mannequin_skin) | Сущность |
| Установить скорость атаки | [`player.set_attack_speed`](player.md#playerset_attack_speed) | Игрок |
| Установить скорость голодания | [`player.set_starvation_rate`](player.md#playerset_starvation_rate) | Игрок |
| Установить скорость передвижения | [`player.set_movement_speed`](player.md#playerset_movement_speed) | Игрок |
| Установить скорость регенерации без насыщения | [`player.set_unsaturated_regen_rate`](player.md#playerset_unsaturated_regen_rate) | Игрок |
| Установить скорость регенерации с насыщением | [`player.set_saturated_regen_rate`](player.md#playerset_saturated_regen_rate) | Игрок |
| Установить сложность мира | [`world.set_world_difficulty`](world.md#worldset_world_difficulty) | Мир |
| Установить слои скина манекена | [`entity.set_mannequin_skin_parts`](entity.md#entityset_mannequin_skin_parts) | Сущность |
| Установить слот | [`player.set_hotbar_slot`](player.md#playerset_hotbar_slot) | Игрок |
| Установить случайное значение | [`variable.random`](variable.md#variablerandom) | Переменные |
| Установить смещение | [`entity.set_display_translation`](entity.md#entityset_display_translation) | Сущность |
| Установить снаряд события | [`world.set_event_projectile`](world.md#worldset_event_projectile) | Мир |
| Установить снаряду вектор движения | [`entity.set_projectile_power`](entity.md#entityset_projectile_power) | Сущность |
| Установить содержимое предмета | [`variable.set_item_contents`](variable.md#variableset_item_contents) | Переменные |
| Установить содержимое эндер-сундука | [`player.set_ender_chest_contents`](player.md#playerset_ender_chest_contents) | Игрок |
| Установить создание частиц события | [`world.set_event_should_play_effect`](world.md#worldset_event_should_play_effect) | Мир |
| Установить сообщение экрана смерти | [`world.set_event_death_screen_message`](world.md#worldset_event_death_screen_message) | Мир |
| Установить состояние активной серы | [`world.set_potent_sulfur_state`](world.md#worldset_potent_sulfur_state) | Мир |
| Установить состояние зарядки арбалета | [`entity.set_piglin_charging_crossbow`](entity.md#entityset_piglin_charging_crossbow) | Сущность |
| Установить состояние нюхача | [`entity.set_sniffer_state`](entity.md#entityset_sniffer_state) | Сущность |
| Установить состояние охоты | [`entity.set_piglin_able_to_hunt`](entity.md#entityset_piglin_able_to_hunt) | Сущность |
| Установить состояние поломки наковальни | [`world.set_event_anvil_damage_state`](world.md#worldset_event_anvil_damage_state) | Мир |
| Установить состояние скалк-крикуну | [`world.set_sculk_shrieker_shrieking`](world.md#worldset_sculk_shrieker_shrieking) | Мир |
| Установить состояние скрипцевины | [`world.set_creaking_heart_state`](world.md#worldset_creaking_heart_state) | Мир |
| Установить сохранение инвентаря | [`player.set_inventory_kept`](player.md#playerset_inventory_kept) | Игрок |
| Установить стадию роста блока | [`world.block_growth`](world.md#worldblock_growth) | Мир |
| Установить стадию танца | [`entity.set_piglin_dancing`](entity.md#entityset_piglin_dancing) | Сущность |
| Установить стилизуемому тексту действие при нажатии | [`variable.set_component_click`](variable.md#variableset_component_click) | Переменные |
| Установить стилизуемому тексту предлагаемое сообщение | [`variable.set_component_insertion`](variable.md#variableset_component_insertion) | Переменные |
| Установить стилизуемому тексту предмет при наведении | [`variable.set_component_item_hover`](variable.md#variableset_component_item_hover) | Переменные |
| Установить стилизуемому тексту сущность при наведении | [`variable.set_component_entity_hover`](variable.md#variableset_component_entity_hover) | Переменные |
| Установить стилизуемому тексту текст при наведении | [`variable.set_component_hover`](variable.md#variableset_component_hover) | Переменные |
| Установить стиль всплывающей подсказки предмета | [`variable.set_item_tooltip_style`](variable.md#variableset_item_tooltip_style) | Переменные |
| Установить стиль значка на локаторе | [`entity.set_waypoint_style`](entity.md#entityset_waypoint_style) | Сущность |
| Установить стиль значка на локаторе | [`player.set_waypoint_style`](player.md#playerset_waypoint_style) | Игрок |
| Установить стоимость действия наковальни | [`world.set_event_anvil_repair_cost`](world.md#worldset_event_anvil_repair_cost) | Мир |
| Установить сторону блока для висящей сущности | [`entity.set_hanging_facing_location`](entity.md#entityset_hanging_facing_location) | Сущность |
| Установить стреле количество пронзаний | [`entity.set_arrow_pierce`](entity.md#entityset_arrow_pierce) | Сущность |
| Установить стрелка снаряду | [`entity.set_projectile_shooter`](entity.md#entityset_projectile_shooter) | Сущность |
| Установить стрелы на игроке | [`player.set_arrows_in_body`](player.md#playerset_arrows_in_body) | Игрок |
| Установить строку описания предмета | [`variable.set_item_lore_line`](variable.md#variableset_item_lore_line) | Переменные |
| Установить сущности сохранение | [`entity.set_persistent`](entity.md#entityset_persistent) | Сущность |
| Установить сущность в спавнере | [`world.set_spawner_entity`](world.md#worldset_spawner_entity) | Мир |
| Установить теги в полученную информацию | [`world.set_event_uery_info`](world.md#worldset_event_uery_info) | Мир |
| Установить текст в переменную | [`variable.text`](variable.md#variabletext) | Переменные |
| Установить текст в списке игроков | [`player.set_player_list_info`](player.md#playerset_player_list_info) | Игрок |
| Установить текст книги | [`variable.set_book_pages`](variable.md#variableset_book_pages) | Переменные |
| Установить текст книги на странице | [`variable.set_book_page`](variable.md#variableset_book_page) | Переменные |
| Установить текст таблички | [`world.set_sign_text`](world.md#worldset_sign_text) | Мир |
| Установить текстуру части манекена | [`entity.set_mannequin_skin_patch`](entity.md#entityset_mannequin_skin_patch) | Сущность |
| Установить тень текста | [`entity.set_text_display_text_shadow`](entity.md#entityset_text_display_text_shadow) | Сущность |
| Установить тик-рейт | [`player.set_tick_rate`](player.md#playerset_tick_rate) | Игрок |
| Установить тип аксолотля | [`entity.set_axolotl_type`](entity.md#entityset_axolotl_type) | Сущность |
| Установить тип волка | [`entity.set_wolf_type`](entity.md#entityset_wolf_type) | Сущность |
| Установить тип грибной коровы | [`entity.set_mushroom_cow_type`](entity.md#entityset_mushroom_cow_type) | Сущность |
| Установить тип диалогового окна | [`world.set_dialog_type`](world.md#worldset_dialog_type) | Мир |
| Установить тип жабы | [`entity.set_frog_type`](entity.md#entityset_frog_type) | Сущность |
| Установить тип звука | [`variable.set_sound_type`](variable.md#variableset_sound_type) | Переменные |
| Установить тип зомби-наутилуса | [`entity.set_zombie_nautilus_variant`](entity.md#entityset_zombie_nautilus_variant) | Сущность |
| Установить тип коровы | [`entity.set_cow_type`](entity.md#entityset_cow_type) | Сущность |
| Установить тип кошки | [`entity.set_cat_type`](entity.md#entityset_cat_type) | Сущность |
| Установить тип кролика | [`entity.set_rabbit_type`](entity.md#entityset_rabbit_type) | Сущность |
| Установить тип курицы | [`entity.set_chicken_type`](entity.md#entityset_chicken_type) | Сущность |
| Установить тип лисы | [`entity.set_fox_type`](entity.md#entityset_fox_type) | Сущность |
| Установить тип модели предмета | [`entity.set_item_display_model_type`](entity.md#entityset_item_display_model_type) | Сущность |
| Установить тип попугая | [`entity.set_parrot_type`](entity.md#entityset_parrot_type) | Сущность |
| Установить тип предмета | [`variable.set_item_type`](variable.md#variableset_item_type) | Переменные |
| Установить тип свиньи | [`entity.set_pig_type`](entity.md#entityset_pig_type) | Сущность |
| Установить тип стилизуемого текста | [`variable.parse_to_component`](variable.md#variableparse_to_component) | Переменные |
| Установить тип существу Падающий блок | [`entity.set_falling_block_type`](entity.md#entityset_falling_block_type) | Сущность |
| Установить тип существу Предмет | [`entity.set_item`](entity.md#entityset_item) | Сущность |
| Установить тип частицы | [`variable.set_particle_type`](variable.md#variableset_particle_type) | Переменные |
| Установить товар Жителю | [`entity.set_merchant_recipe`](entity.md#entityset_merchant_recipe) | Сущность |
| Установить трение | [`entity.set_friction`](entity.md#entityset_friction) | Сущность |
| Установить тыкву снеговику | [`entity.set_snowman_pumpkin`](entity.md#entityset_snowman_pumpkin) | Сущность |
| Установить узор лошади | [`entity.set_horse_pattern`](entity.md#entityset_horse_pattern) | Сущность |
| Установить узор рыбы | [`entity.set_tropical_fish_pattern`](entity.md#entityset_tropical_fish_pattern) | Сущность |
| Установить украшение вазы | [`world.set_decorate_pot_sherd`](world.md#worldset_decorate_pot_sherd) | Мир |
| Установить уровень гнева Хранителя | [`entity.set_warden_anger_level`](entity.md#entityset_warden_anger_level) | Сущность |
| Установить уровень грозы | [`player.set_thunder_level`](player.md#playerset_thunder_level) | Игрок |
| Установить уровень дождя | [`player.set_rain_level`](player.md#playerset_rain_level) | Игрок |
| Установить уровень истощения | [`player.set_exhaustion`](player.md#playerset_exhaustion) | Игрок |
| Установить урон события | [`world.set_event_damage`](world.md#worldset_event_damage) | Мир |
| Установить усиление зелья | [`variable.set_potion_effect_amplifier`](variable.md#variableset_potion_effect_amplifier) | Переменные |
| Установить фазу эндер-дракона | [`entity.set_dragon_phase`](entity.md#entityset_dragon_phase) | Сущность |
| Установить физику для сущности | [`entity.set_no_physics`](entity.md#entityset_no_physics) | Сущность |
| Установить флаги видимости предмета | [`variable.set_item_visibility_flags`](variable.md#variableset_item_visibility_flags) | Переменные |
| Установить формат числа линии скорборда | [`world.set_scoreboard_line_format`](world.md#worldset_scoreboard_line_format) | Мир |
| Установить форматирование значений скорборда | [`world.set_scoreboard_number_format`](world.md#worldset_scoreboard_number_format) | Мир |
| Установить Хранителю состояние копания | [`entity.set_warden_digging`](entity.md#entityset_warden_digging) | Сущность |
| Установить цвет значка на локаторе | [`entity.set_waypoint_color`](entity.md#entityset_waypoint_color) | Сущность |
| Установить цвет значка на локаторе | [`player.set_waypoint_color`](player.md#playerset_waypoint_color) | Игрок |
| Установить цвет ламы | [`entity.set_llama_type`](entity.md#entityset_llama_type) | Сущность |
| Установить цвет предмета | [`variable.set_item_color`](variable.md#variableset_item_color) | Переменные |
| Установить цвет свечения | [`entity.set_display_glow_color`](entity.md#entityset_display_glow_color) | Сущность |
| Установить цвет сущности | [`entity.set_dye_color`](entity.md#entityset_dye_color) | Сущность |
| Установить цвет текста таблички | [`world.set_sign_text_color`](world.md#worldset_sign_text_color) | Мир |
| Установить цвет тени стилизуемого текста | [`variable.set_component_shadow_color`](variable.md#variableset_component_shadow_color) | Переменные |
| Установить цвет фона | [`entity.set_text_display_background`](entity.md#entityset_text_display_background) | Сущность |
| Установить цвет частицы | [`variable.set_particle_color`](variable.md#variableset_particle_color) | Переменные |
| Установить цель компаса | [`player.set_compass_target`](player.md#playerset_compass_target) | Игрок |
| Установить цель поедания | [`entity.eat_target`](entity.md#entityeat_target) | Сущность |
| Установить цель снаряду шалкера | [`entity.set_shulker_bullet_target`](entity.md#entityset_shulker_bullet_target) | Сущность |
| Установить цель существу | [`entity.set_target`](entity.md#entityset_target) | Сущность |
| Установить шанс выпадения предмета из рамки | [`entity.set_item_frame_item_drop_chance`](entity.md#entityset_item_frame_item_drop_chance) | Сущность |
| Установить шерсть овце | [`entity.set_sheep_sheared`](entity.md#entityset_sheep_sheared) | Сущность |
| Установить ширину строки | [`entity.set_text_display_line_width`](entity.md#entityset_text_display_line_width) | Сущность |
| Установить шрифт стилизуемому тексту | [`variable.set_component_font`](variable.md#variableset_component_font) | Переменные |
| Установить экипировку | [`entity.set_equipment_item`](entity.md#entityset_equipment_item) | Сущность |
| Установить экипировку | [`player.set_equipment`](player.md#playerset_equipment) | Игрок |
| Установить эффект зелью | [`variable.set_potion_effect_type`](variable.md#variableset_potion_effect_type) | Переменные |
| Установить эффекты использования | [`variable.set_item_use_effects`](variable.md#variableset_item_use_effects) | Переменные |
| Установить яркость | [`entity.set_display_brightness`](entity.md#entityset_display_brightness) | Сущность |
| Фильтр рейкастом | [`select.filter_by_raycast`](select.md#selectfilter_by_raycast) | Выборка |
| Фрагментировать список | [`variable.chunk_list`](variable.md#variablechunk_list) | Переменные |
| Фрагментировать текст | [`variable.chunk_text`](variable.md#variablechunk_text) | Переменные |
| Цикл в диапазоне | [`repeat.on_range`](repeat.md#repeaton_range) | Повторения |
| Цикл с условием | [`repeat.while_`](repeat.md#repeatwhile_) | Повторения |
| Цикл со счётчиком | [`repeat.multi_times`](repeat.md#repeatmulti_times) | Повторения |
| Чанк загружен | [`world.chunk_is_loaded`](world.md#worldchunk_is_loaded) | Мир |
| Чанк имеет кастомный тег | [`world.chunk_has_custom_tag`](world.md#worldchunk_has_custom_tag) | Мир |
| Шум Вороного | [`variable.voronoi_noise_3d`](variable.md#variablevoronoi_noise_3d) | Переменные |
| Шум Перлина | [`variable.perlin_noise_3d`](variable.md#variableperlin_noise_3d) | Переменные |
| Шум Симплекс | [`variable.simplex_noise_3d`](variable.md#variablesimplex_noise_3d) | Переменные |
| Является мобом | [`entity.is_mob`](entity.md#entityis_mob) | Сущность |
| Является нежитью | [`entity.is_undead`](entity.md#entityis_undead) | Сущность |
| Является предметом | [`entity.is_item`](entity.md#entityis_item) | Сущность |
| Является снарядом | [`entity.is_projectile`](entity.md#entityis_projectile) | Сущность |
| Является транспортом | [`entity.is_vehicle`](entity.md#entityis_vehicle) | Сущность |
| Ячейка загружена | [`variable.cell_loaded`](variable.md#variablecell_loaded) | Переменные |
| Ячейка существует | [`variable.cell_exists`](variable.md#variablecell_exists) | Переменные |
