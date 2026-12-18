# События

[Документация](README.md) · [Язык](guide.md) · [Действия](actions/README.md) · **События** · [Игровые значения](values.md) · [Перечисления](enums.md) · [Плейсхолдеры](placeholders.md)

```python
@event.player.join          # по категориям; короче: @event.player_join
def on_join():
    player.send_message("Привет, %player%!")
```

Настройки строки задаются аргументами декоратора: `@event.player_join(position=3)`. Событие, которого
нет в данных, записывается как `@event("id")`. Отменяемое событие отменяется действием
`world.cancel_event()`.

## Содержание

- [Событие игрока](#событие-игрока) (`event.player`) - 120
- [Событие сущности](#событие-сущности) (`event.entity`) - 53
- [Событие мира](#событие-мира) (`event.world`) - 45

## Событие игрока

| Событие | Краткая форма | Название | Описание |
|:--|:--|:--|:--|
| `@event.player.anticheat_flag` | `@event.player_anticheat_flag` | Античит засёк игрока | Выполняет код, когда античит засекает игрока на читах. Срабатывает только в рекомендованных мирах. |
| `@event.player.elder_guardian_appears_at_player` | `@event.elder_guardian_appears_at_player` | Древний страж проклял игрока | Выполняет код, когда древний страж проклинает игрока. Отменяемое. |
| `@event.player.interact` | `@event.player_interact` | Игрок взаимодействует с миром | Выполняет код, когда игрок взаимодействует с миром. Отменяемое. |
| `@event.player.flowerpot_manipulate` | `@event.player_flowerpot_manipulate` | Игрок взаимодействует с цветочным горшком | Выполняет код, когда игрок взаимодействует с цветочным горшком. Отменяемое. |
| `@event.player.respawn` | `@event.player_respawn` | Игрок возрождается | Выполняет код, когда игрок возрождается. |
| `@event.player.resurrect` | `@event.player_resurrect` | Игрок возрождается от тотема | Выполняет код, когда игрок возрождается от Тотема бессмертия. Отменяемое. |
| `@event.player.heal` | `@event.player_heal` | Игрок восстанавливает здоровье | Выполняет код, когда игрок восстанавливает здоровье любым способом. Отменяемое. |
| `@event.player.prepare_item_enchant` | `@event.player_prepare_item_enchant` | Игрок выбирает зачарование | Выполняет код, когда игрок получает результат в чародейском столе, получая возможность выбора зачарования. Отменяемое. |
| `@event.player.stonecutter_recipe_select` | `@event.player_stonecutter_recipe_select` | Игрок выбирает рецепт камнереза | Выполняет код, когда игрок выбирает рецепт камнереза. Отменяемое. |
| `@event.player.drop_item` | `@event.player_drop_item` | Игрок выбрасывает предмет | Выполняет код, когда игрок выбрасывает предмет. Отменяемое. |
| `@event.player.custom_click` | `@event.player_custom_click` | Игрок вызывает кастомный клик | Выполняет код, когда игрок вызывает кастомный клик в диалоговом окне или чате. |
| `@event.player.prepare_item_craft` | `@event.player_prepare_item_craft` | Игрок выложил крафт | Выполняет код, когда игрок выкладывает крафт какого-либо предмета. |
| `@event.player.structure_grow` | `@event.player_structure_grow` | Игрок выращивает дерево | Выполняет код, когда игрок выращивает дерево или гриб. Отменяемое. |
| `@event.player.shear_block` | `@event.player_shear_block` | Игрок вырезает блок | Выполняет код, когда игрок вырезает блок ножницами. Отменяемое. |
| `@event.player.quit` | `@event.player_quit` | Игрок вышел из мира | Выполняет код, когда игрок выходит из мира. |
| `@event.player.furnace_extract` | `@event.player_furnace_extract` | Игрок забирает предмет из печи | Выполняет код, когда игрок забирает предмет из печи. |
| `@event.player.combust` | `@event.player_combust` | Игрок загорелся | Выполняет код, когда игрок загорается. Отменяемое. |
| `@event.player.close_inventory` | `@event.player_close_inventory` | Игрок закрывает инвентарь | Выполняет код, когда игрок закрывает инвентарь. |
| `@event.player.close_advancements_menu` | `@event.player_close_advancements_menu` | Игрок закрыл меню достижений | Выполняет код, когда игрок закрывает меню достижений. |
| `@event.player.ask_gamemode_change` | `@event.player_ask_gamemode_change` | Игрок запросил меню смены режима игры | Выполняет код, когда игрок запрашивает меню смены режима игры. Отменяемое. |
| `@event.player.request_stats` | `@event.player_request_stats` | Игрок запросил статистику | Выполняет код, когда игрок открывает меню "Статистика". |
| `@event.player.launch_projectile` | `@event.player_launch_projectile` | Игрок запускает снаряд | Выполняет код, когда игрок запускает снаряд. Отменяемое. |
| `@event.player.load_crossbow` | `@event.player_load_crossbow` | Игрок заряжает арбалет | Выполняет код, когда игрок заряжает арбалет. Отменяемое. |
| `@event.player.block_dispense_loot` | `@event.player_block_dispense_loot` | Игрок заставляет блок выбросить лут | Выполняет код, когда игрок заставляет блок выбросить лут. Отменяемое. |
| `@event.player.enchant_item` | `@event.player_enchant_item` | Игрок зачаровывает предмет | Выполняет код, когда игрок зачаровывает предмет. Отменяемое. |
| `@event.player.join` | `@event.player_join` | Игрок зашёл в мир | Выполняет код, когда игрок заходит в мир. |
| `@event.player.velocity` | `@event.player_velocity` | Игрок изменил вектор скорости | Выполняет код, когда вектор скорости игрока изменяется. Отменяемое. |
| `@event.player.change_block` | `@event.player_change_block` | Игрок изменяет блок | Выполняет код, когда игрок изменяет блок в мире. Отменяемое. |
| `@event.player.edit_book` | `@event.player_edit_book` | Игрок изменяет книгу | Выполняет код, когда игрок редактирует текст или подписывает книгу с пером. Отменяемое. |
| `@event.player.sign_change` | `@event.player_sign_change` | Игрок изменяет табличку | Выполняет код, когда игрок изменяет текст таблички. Отменяемое. |
| `@event.player.lunge` | `@event.player_lunge` | Игрок использует "Рывок" | Выполняет код, когда игрок использует копьё с зачарованием "Рывок". Отменяемое. |
| `@event.player.riptide` | `@event.player_riptide` | Игрок использует "Тягун" | Выполняет код, когда игрок использует трезубец с зачарованием "Тягун". Отменяемое. |
| `@event.player.pick_block` | `@event.player_pick_block` | Игрок использует выбор предмета на блоке | Выполняет код, когда игрок использует выбор предмета на блоке. Отменяемое. |
| `@event.player.pick_entity` | `@event.player_pick_entity` | Игрок использует выбор предмета на сущности | Выполняет код, когда игрок использует выбор предмета на сущности. Отменяемое. |
| `@event.player.item_cooldown` | `@event.player_item_cooldown` | Игрок использует предмет с задержкой | Выполняет код, когда игрок использует предмет, который имеет задержку между использованиями. Отменяемое. |
| `@event.player.exhaustion` | `@event.player_exhaustion` | Игрок истощается | Выполняет код, когда игрок получает истощение. Отменяемое. |
| `@event.player.click_inventory` | `@event.player_click_inventory` | Игрок кликает в инвентаре | Выполняет код, когда игрок кликает в открытом инвентаре. Отменяемое. |
| `@event.player.click_own_inventory` | `@event.player_click_own_inventory` | Игрок кликает в своём инвентаре | Выполняет код, когда игрок кликает в своём инвентаре. Отменяемое. |
| `@event.player.left_click` | `@event.player_left_click` | Игрок кликает левой кнопкой | Выполняет код, когда игрок кликает левой кнопкой мыши. Отменяемое. |
| `@event.player.right_click` | `@event.player_right_click` | Игрок кликает правой кнопкой | Выполняет код, когда игрок кликает правой кнопкой мыши. Отменяемое. |
| `@event.player.right_click_player` | `@event.player_right_click_player` | Игрок кликает правой кнопкой по игроку | Выполняет код, когда игрок кликает правой кнопкой по другому игроку. Отменяемое. |
| `@event.player.right_click_entity` | `@event.player_right_click_entity` | Игрок кликает правой кнопкой по сущности | Выполняет код, когда игрок кликает правой кнопкой по сущности. Отменяемое. |
| `@event.player.feed_sulfur_cube_item` | `@event.player_feed_sulfur_cube_item` | Игрок кормит серного слайма предметом | Выполняет код, когда игрок кормит серного слайма предметом. Отменяемое. |
| `@event.player.craft_item` | `@event.player_craft_item` | Игрок крафтит предмет | Выполняет код, когда игрок крафтит предмет. Отменяемое. |
| `@event.player.break_item` | `@event.player_break_item` | Игрок ломает предмет | Выполняет код, когда игрок ломает предмет. |
| `@event.player.arm_swing` | `@event.player_arm_swing` | Игрок машет рукой | Выполняет код, когда игрок машет правой или левой рукой. Отменяемое. |
| `@event.player.location_change` | `@event.player_location_change` | Игрок меняет местоположение | Выполняет код, когда игрок меняет своё местоположение (в том числе оставаясь на том же блоке). Отменяемое. |
| `@event.player.input_event` | `@event.player_input_event` | Игрок меняет нажатые клавиши передвижения | Выполняет код, когда игрок меняет нажатые клавиши передвижения. |
| `@event.player.swap_hands` | `@event.player_swap_hands` | Игрок меняет руку | Выполняет код, когда игрок перекладывает предмет из главной руки во второстепенную. Отменяемое. |
| `@event.player.change_slot` | `@event.player_change_slot` | Игрок меняет слот | Выполняет код, когда игрок меняет выбранный слот хот-бара. Отменяемое. |
| `@event.player.vault_change_state` | `@event.player_vault_change_state` | Игрок меняет состояние сокровищницы | Выполняет код, когда игрок меняет состояние сокровищницы. Отменяемое. |
| `@event.player.equipment_changed` | `@event.player_equipment_changed` | Игрок меняет экипировку | Выполняет код, когда экипировка игрока меняется. |
| `@event.player.pick_item` | `@event.player_pick_item` | Игрок находит предмет в инвентаре | Выполняет код, когда игрок находит предмет в инвентаре при помощи средней кнопки мыши. Отменяемое. |
| `@event.player.start_sprint` | `@event.player_start_sprint` | Игрок начал бежать | Выполняет код, когда игрок начинает бежать. Отменяемое. |
| `@event.player.start_spectating_entity` | `@event.player_start_spectating_entity` | Игрок начал следить за сущностью | Выполняет код, когда игрок начал следить за существом в режиме наблюдателя. Отменяемое. |
| `@event.player.sneak` | `@event.player_sneak` | Игрок начинает красться | Выполняет код, когда игрок начинает красться. Отменяемое. |
| `@event.player.start_flight` | `@event.player_start_flight` | Игрок начинает лететь | Выполняет код, когда игрок начинает лететь. Отменяемое. |
| `@event.player.start_gliding` | `@event.player_start_gliding` | Игрок начинает лететь на элитрах | Выполняет код, когда игрок начинает лететь на элитрах. Отменяемое. |
| `@event.player.block_damage` | `@event.block_damage` | Игрок начинает ломать блок | Выполняет код, когда игрок начинает ломать блок. Отменяемое. |
| `@event.player.enters_reactable_block` | `@event.player_enters_reactable_block` | Игрок оказывается в активном блоке | Выполняет код, когда игрок оказывается в активном блоке. Например, на большом капельнике, в паутине. Отменяемое. |
| `@event.player.toggle_entity_age_lock` | `@event.player_toggle_entity_age_lock` | Игрок останавливает или возобновляет рост существа | Выполняет код, когда игрок блокирует или разблокирует рост сущности с помощью золотого одуванчика. Отменяемое. |
| `@event.player.unleash_entity` | `@event.player_unleash_entity` | Игрок отвязал сущность | Выполняет код, когда игрок отвязывает сущность от поводка. Отменяемое. |
| `@event.player.open_inventory` | `@event.player_open_inventory` | Игрок открыл инвентарь | Выполняет код, когда игроку открывается инвентарное меню. Отменяемое. |
| `@event.player.knockback` | `@event.player_knockback` | Игрок отталкивается | Выполняет код, когда игрок отталкивается. Отменяемое. |
| `@event.player.move` | `@event.player_move` | Игрок передвигается | Выполняет код, когда игрок передвигается с блока на блок. Отменяемое. |
| `@event.player.vehicle_move` | `@event.player_vehicle_move` | Игрок передвигается на транспорте | Выполняет код, когда игрок нажимает на кнопки движения, сидя на транспорте. |
| `@event.player.rejoin` | `@event.player_rejoin` | Игрок перезашёл в мир | Выполняет код, когда игрок перезаходит в мир с помощью команды /play. Отменяемое. |
| `@event.player.anvil_rename_input` | `@event.player_anvil_rename_input` | Игрок переименовывает предмет | Выполняет код, когда игрок переименовывает предмет с помощью наковальни. |
| `@event.player.unsneak` | `@event.player_unsneak` | Игрок перестал красться | Выполняет код, когда игрок перестаёт красться. Отменяемое. |
| `@event.player.stop_spectating_entity` | `@event.player_stop_spectating_entity` | Игрок перестал следить за сущностью | Выполняет код, когда игрок перестаёт следить за существом в режиме наблюдателя. Отменяемое. |
| `@event.player.stop_sprint` | `@event.player_stop_sprint` | Игрок перестаёт бежать | Выполняет код, когда игрок перестаёт бежать. Отменяемое. |
| `@event.player.stop_using_item` | `@event.player_stop_using_item` | Игрок перестаёт использовать предмет | Выполняет код, когда игрок перестаёт использовать предмет. |
| `@event.player.stop_flight` | `@event.player_stop_flight` | Игрок перестаёт лететь | Выполняет код, когда игрок перестаёт лететь. Отменяемое. |
| `@event.player.stop_gliding` | `@event.player_stop_gliding` | Игрок перестаёт лететь на элитрах | Выполняет код, когда игрок перестаёт лететь на элитрах. Отменяемое. |
| `@event.player.block_damage_abort` | `@event.block_damage_abort` | Игрок перестаёт ломать блок | Выполняет код, когда игрок перестаёт ломать блок. |
| `@event.player.drag_inventory` | `@event.player_drag_inventory` | Игрок перетягивает предмет в инвентаре | Выполняет код, когда игрок перетягивает предмет в инвентаре. Отменяемое. |
| `@event.player.chat` | `@event.player_chat` | Игрок пишет сообщение в чат | Выполняет код, когда игрок пишет сообщение в чат. Отменяемое. |
| `@event.player.rotate` | `@event.player_rotate` | Игрок поворачивается | Выполняет код, когда игрок поворачивается (изменяет положение yaw или pitch). Отменяемое. |
| `@event.player.anvil_damaged` | `@event.player_anvil_damaged` | Игрок повреждает наковальню | Выполняет код, когда игрок повреждает наковальню. Отменяемое. |
| `@event.player.damage_item` | `@event.player_damage_item` | Игрок повреждает предмет | Выполняет код, когда предмет в инвентаре игрока теряет прочность. Отменяемое. |
| `@event.player.pickup_item` | `@event.player_pickup_item` | Игрок поднял предмет | Выполняет код, когда игрок поднимает предмет. Отменяемое. |
| `@event.player.pickup_projectile` | `@event.player_pickup_projectile` | Игрок поднял снаряд | Выполняет код, когда игрок поднимает снаряд. Отменяемое. |
| `@event.player.pickup_experience` | `@event.player_pickup_experience` | Игрок поднял сферу опыта | Выполняет код, когда игрок поднимает сферу опыта. Отменяемое. |
| `@event.player.item_group_cooldown` | `@event.player_item_group_cooldown` | Игрок получает задержку для группы предметов | Выполняет код, когда игрок получает задержку для группы предметов. Отменяемое. |
| `@event.player.query_block_info` | `@event.player_query_block_info` | Игрок получает информацию о блоке | Выполняет код, когда игрок получает отладочную информацию о целевом блоке (F3 + I). Отменяемое. |
| `@event.player.query_entity_info` | `@event.player_query_entity_info` | Игрок получает информацию о сущности | Выполняет код, когда игрок получает отладочную информацию о целевой сущности (F3 + I). Отменяемое. |
| `@event.player.prepare_result` | `@event.player_prepare_result` | Игрок получает результат | Выполняет код, когда игрок получает результат в инвентаре. |
| `@event.player.take_damage` | `@event.player_take_damage` | Игрок получает урон | Выполняет код, когда игрок получает урон. Отменяемое. |
| `@event.player.projectile_damage_player` | `@event.projectile_damage_player` | Игрок получает урон от снаряда | Выполняет код, когда снаряд наносит урон игроку. Отменяемое. |
| `@event.player.imbue_potion_cloud` | `@event.player_imbue_potion_cloud` | Игрок получает эффект от туманного зелья | Выполняет код, когда игрок получает эффект от облака туманного зелья. Отменяемое. |
| `@event.player.leash_entity` | `@event.player_leash_entity` | Игрок привязывает сущность | Выполняет код, когда игрок привязывает сущность поводком. Отменяемое. |
| `@event.player.tame_entity` | `@event.player_tame_entity` | Игрок приручает сущность | Выполняет код, когда игрок приручает сущность. Отменяемое. |
| `@event.player.jump` | `@event.player_jump` | Игрок прыгает | Выполняет код, когда игрок прыгает. Отменяемое. |
| `@event.player.horse_jump` | `@event.player_horse_jump` | Игрок прыгает на лошади | Выполняет код, когда игрок прыгает на лошади, осле или муле. Отменяемое. |
| `@event.player.vehicle_jump` | `@event.player_vehicle_jump` | Игрок прыгает на транспорте | Выполняет код, когда игрок нажимает на кнопку прыжка, сидя на транспорте. |
| `@event.player.damage_player` | `@event.player_damage_player` | Игрок ранит игрока | Выполняет код, когда игрок ранит другого игрока. Отменяемое. |
| `@event.player.damage_entity` | `@event.player_damage_entity` | Игрок ранит сущность | Выполняет код, когда игрок ранит сущность. Отменяемое. |
| `@event.player.fish` | `@event.player_fish` | Игрок рыбачит | Выполняет код, когда игрок рыбачит. Отменяемое. |
| `@event.player.break_block` | `@event.player_break_block` | Игрок сломал блок | Выполняет код, когда игрок ломает блок. Отменяемое. |
| `@event.player.open_advancements_tab` | `@event.player_open_advancements_tab` | Игрок сменил вкладку в меню достижений | Выполняет код, когда игрок переключается на другую вкладку в меню достижений или открывает меню достижений. |
| `@event.player.harvest_block` | `@event.player_harvest_block` | Игрок собирает урожай | Выполняет код, когда игрок собирает урожай, не ломая блок. Отменяемое. |
| `@event.player.pre_attack_entity` | `@event.player_pre_attack_entity` | Игрок собирается нанести урон сущности | Выполняет код, когда игрок собирается нанести урон сущности. Отмена события также отменяет звуки удара. Отменяемое. |
| `@event.player.currency_transaction` | `@event.player_currency_transaction` | Игрок совершает транзакцию | Выполняет код, когда игрок совершает транзакцию в изумрудах. |
| `@event.player.dismount` | `@event.player_dismount` | Игрок спешился | Выполняет код, когда игрок слезает с лодки, лошади или другой сущности. Отменяемое. |
| `@event.player.place_block` | `@event.player_place_block` | Игрок ставит блок | Выполняет код, когда игрок ставит блок. Отменяемое. |
| `@event.player.shot_bow` | `@event.player_shot_bow` | Игрок стреляет | Выполняет код, когда игрок стреляет из лука или арбалета. Отменяемое. |
| `@event.player.teleport` | `@event.player_teleport` | Игрок телепортировался | Выполняет код, когда игрок совершает телепортацию. Отменяемое. |
| `@event.player.kill_player` | `@event.player_kill_player` | Игрок убивает игрока | Выполняет код, когда игрок убивает другого игрока. Отменяемое. |
| `@event.player.kill_mob` | `@event.player_kill_mob` | Игрок убивает моба | Выполняет код, когда игрок убивает моба. Отменяемое. |
| `@event.player.death` | `@event.player_death` | Игрок умирает | Выполняет код, когда игрок умирает. Отменяемое. |
| `@event.player.consume_item` | `@event.player_consume_item` | Игрок употребляет предмет | Выполняет код, когда игрок съедает или выпивает предмет. Отменяемое. |
| `@event.player.item_mend` | `@event.player_item_mend` | Игрок чинит предмет | Выполняет код, когда игрок чинит предмет с помощью зачарования "Починка". Отменяемое. |
| `@event.player.fail_move` | `@event.player_fail_move` | Игроку не удалось передвинуться | Выполняет код, когда игроку не удаётся передвинуться с места. |
| `@event.player.food_level_change` | `@event.player_food_level_change` | Изменение уровня голода игрока | Выполняет код, когда уровень голода игрока изменяется. Отменяемое. |
| `@event.player.mob_kill_player` | `@event.mob_kill_player` | Моб убивает игрока | Выполняет код, когда моб убивает игрока. Отменяемое. |
| `@event.player.block_break_progress_update` | `@event.player_block_break_progress_update` | Обновление статуса поломки блока | Выполняет код, когда игрок обновляет статус поломки блока. |
| `@event.player.projectile_hit` | `@event.player_projectile_hit` | Попадание снаряда игрока | Выполняет код, когда снаряд, запущенный игроком, попадает в блок, сущность или другого игрока. Отменяемое. |
| `@event.player.skin_change` | `@event.player_skin_change` | Скин игрока изменился | Выполняет код, когда скин игрока меняется. Отменяемое. |
| `@event.player.inventory_slot_change` | `@event.player_inventory_slot_change` | Слот инвентаря игрока обновляется | Выполняет код, когда обновляется предмет в слоте инвентаря игрока. |
| `@event.player.entity_damage_player` | `@event.entity_damage_player` | Существо ранит игрока | Выполняет код, когда сущность наносит урон игроку. Отменяемое. |

## Событие сущности

| Событие | Краткая форма | Название | Описание |
|:--|:--|:--|:--|
| `@event.entity.block_fall` | `@event.block_fall` | Блок начал падать | Выполняет код, когда блок, подверженный гравитации, превращается в падающий блок. Отменяемое. |
| `@event.entity.witch_throw_potion` | `@event.witch_throw_potion` | Ведьма кидает зелье | Выполняет код, когда ведьма кидает зелье. Отменяемое. |
| `@event.entity.hopper_pickup_item` | `@event.hopper_pickup_item` | Воронка подбирает предмет | Выполняет код, когда воронка подбирает предмет. Отменяемое. |
| `@event.entity.block_form_by_entity` | `@event.block_form_by_entity` | Генерация блока из-за сущности | Выполняет код, когда блок генерируется вследствие взаимодействия блоков и сущностей. Отменяемое. |
| `@event.entity.projectile_launch` | `@event.projectile_launch` | Запуск снаряда | Выполняет код, когда запускается какой-либо снаряд. Отменяемое. |
| `@event.entity.goat_ram_entity` | `@event.goat_ram_entity` | Коза таранит сущность | Выполняет код, когда коза таранит сущность. Отменяемое. |
| `@event.entity.hanging_break` | `@event.hanging_break` | Ломание висящего существа | Выполняет код, когда ломается висящая сущность. Отменяемое. |
| `@event.entity.damage_entity` | `@event.entity_damage_entity` | Моб наносит урон мобу | Выполняет код, когда моб наносит урон другому мобу. Отменяемое. |
| `@event.entity.kill_entity` | `@event.entity_kill_entity` | Моб убил моба | Выполняет код, когда моб убивает другого моба. Отменяемое. |
| `@event.entity.block_break_progress_update` | `@event.entity_block_break_progress_update` | Обновление статуса поломки блока | Выполняет код, когда сущность обновляет статус поломки блока. |
| `@event.entity.sheep_regrow_wool` | `@event.sheep_regrow_wool` | Овца отрастила шерсть | Выполняет код, когда овца отращивает шерсть. Отменяемое. |
| `@event.entity.falling_block_land` | `@event.falling_block_land` | Падающий блок приземляется | Выполняет код, когда падающий блок превращается в обычный блок. Отменяемое. |
| `@event.entity.piglin_barter` | `@event.piglin_barter` | Пиглин торгуется | Выполняет код, когда пиглин торгуется. Отменяемое. |
| `@event.entity.projectile_hit` | `@event.projectile_hit` | Попадание снаряда в блок | Выполняет код, когда снаряд попадает в блок. Отменяемое. |
| `@event.entity.fishing_hook_state_change` | `@event.fishing_hook_state_change` | Поплавок удочки изменяет состояние | Выполняет код, когда поплавок удочки изменяет своё состояние. |
| `@event.entity.item_despawn` | `@event.item_despawn` | Предмет исчез | Выполняет код, когда предмет исчезает из мира спустя 5 минут после его появления. Отменяемое. |
| `@event.entity.item_merge` | `@event.item_merge` | Предметы на земле объединяются | Выполняет код, когда рядом лежащие предметы объединяются в единый стак. Отменяемое. |
| `@event.entity.dispenser_shear_sheep` | `@event.dispenser_shear_sheep` | Раздатчик подстриг овцу | Выполняет код, когда раздатчик срезает шерсть с овцы. Отменяемое. |
| `@event.entity.death` | `@event.entity_death` | Смерть сущности | Выполняет код, когда сущность умирает. Отменяемое. |
| `@event.entity.projective_collide` | `@event.projective_collide` | Снаряд столкнулся с сущностью | Выполняет код, когда снаряд сталкивается с сущностью. Отменяемое. |
| `@event.entity.projectile_kill_entity` | `@event.projectile_kill_entity` | Снаряд убил сущность | Выполняет код, когда снаряд убивает сущность. Отменяемое. |
| `@event.entity.spell_cast` | `@event.entity_spell_cast` | Существо выполняет заклинание | Выполняет код, когда сущность применяет заклинание. Отменяемое. |
| `@event.entity.interact` | `@event.entity_interact` | Сущность взаимодействует с блоком | Выполняет код, когда сущность взаимодействует с миром. Отменяемое. |
| `@event.entity.explode` | `@event.entity_explode` | Сущность взрывается | Выполняет код, когда сущность взрывается. Отменяемое. |
| `@event.entity.resurrect` | `@event.entity_resurrect` | Сущность возрождается от тотема | Выполняет код, когда сущность возрождается благодаря тотему бессмертия. Отменяемое. |
| `@event.entity.target` | `@event.entity_target` | Сущность выбирает цель | Выполняет код, когда сущность выбирает новую цель для преследования или атаки. Отменяемое. |
| `@event.entity.drop_item` | `@event.entity_drop_item` | Сущность выбрасывает предмет | Выполняет код, когда сущность выбрасывает предмет. Отменяемое. |
| `@event.entity.combust` | `@event.entity_combust` | Сущность загорелась | Выполняет код, когда сущность загорается. Отменяемое. |
| `@event.entity.transform` | `@event.entity_transform` | Сущность заменяется другой сущностью | Выполняет код, когда сущность заменяется другой сущностью. Отменяемое. |
| `@event.entity.load_crossbow` | `@event.entity_load_crossbow` | Сущность заряжает арбалет | Выполняет код, когда сущность заряжает арбалет. Отменяемое. |
| `@event.entity.bell_ring` | `@event.entity_bell_ring` | Сущность звонит в колокол | Выполняет код, когда сущность звонит в колокол. Отменяемое. |
| `@event.entity.change_block` | `@event.entity_change_block` | Сущность изменяет блок | Выполняет код, когда сущность изменяет блок в мире. Отменяемое. |
| `@event.entity.lunge` | `@event.entity_lunge` | Сущность использует "Рывок" | Выполняет код, когда сущность использует копьё с зачарованием "Рывок". Отменяемое. |
| `@event.entity.heal` | `@event.entity_heal` | Сущность исцеляется | Выполняет код, когда сущность исцеляется. Отменяемое. |
| `@event.entity.equipment_changed` | `@event.entity_equipment_changed` | Сущность меняет экипировку | Выполняет код, когда экипировка сущности меняется. |
| `@event.entity.start_gliding` | `@event.entity_start_gliding` | Сущность начинает лететь на элитрах | Выполняет код, когда сущность начинает лететь на элитрах. Отменяемое. |
| `@event.entity.enters_reactable_block` | `@event.entity_enters_reactable_block` | Сущность оказывается в активном блоке | Выполняет код, когда сущность оказывается внутри активного блока, например, на большом капельнике или в паутине. Отменяемое. |
| `@event.entity.unleash_event` | `@event.entity_unleash_event` | Сущность отвязалась | Выполняет код, когда сущность отвязывается от поводка. Отменяемое. |
| `@event.entity.knockback` | `@event.entity_knockback` | Сущность отталкивается | Выполняет код, когда сущность отталкивается. Отменяемое. |
| `@event.entity.stop_gliding` | `@event.entity_stop_gliding` | Сущность перестаёт лететь на элитрах | Выполняет код, когда сущность перестаёт лететь на элитрах. Отменяемое. |
| `@event.entity.pickup_item` | `@event.entity_pickup_item` | Сущность подбирает предмет | Выполняет код, когда сущность подбирает предмет. Отменяемое. |
| `@event.entity.take_damage` | `@event.entity_take_damage` | Сущность получает урон | Выполняет код, когда сущность получает урон. Отменяемое. |
| `@event.entity.explosion` | `@event.entity_explosion` | Сущность решила взорваться | Выполняет код, когда сущность решает взорваться. Отменяемое. |
| `@event.entity.spawn` | `@event.entity_spawn` | Сущность создана | Выполняет код, когда в мире появляется новая сущность. Отменяемое. |
| `@event.entity.shot_bow` | `@event.entity_shot_bow` | Сущность стреляет | Выполняет код, когда сущность стреляет из лука или арбалета. Отменяемое. |
| `@event.entity.teleport` | `@event.entity_teleport` | Сущность телепортируется | Выполняет код, когда сущность телепортируется. Отменяемое. |
| `@event.entity.experience_orb_merge` | `@event.experience_orb_merge` | Сферы опыта объединяются | Выполняет код, когда сфера опыта объединяется с другой сферой опыта. Отменяемое. |
| `@event.entity.removed_from_world` | `@event.entity_removed_from_world` | Удаление сущности | Выполняет код, когда из мира удаляется сущность. |
| `@event.entity.projectile_damage_entity` | `@event.projectile_damage_entity` | Урон от снаряда | Выполняет код, когда снаряд наносит урон сущности. Отменяемое. |
| `@event.entity.vehicle_take_damage` | `@event.vehicle_take_damage` | Урон транспорту | Выполняет код, когда транспорт получает урон. Отменяемое. |
| `@event.entity.firework_explode` | `@event.firework_explode` | Фейерверк взрывается | Выполняет код, когда взрывается фейерверк. Отменяемое. |
| `@event.entity.enderman_attack_player` | `@event.enderman_attack_player` | Эндермен злится на игрока | Выполняет код, когда эндермен злится на игрока. Отменяемое. |
| `@event.entity.enderman_escape` | `@event.enderman_escape` | Эндермен убегает | Выполняет код, когда эндермен телепортируется, чтобы чего-то избежать. Отменяемое. |

## Событие мира

| Событие | Краткая форма | Название | Описание |
|:--|:--|:--|:--|
| `@event.world.block_explode` | `@event.block_explode` | Блок взрывается | Выполняет код, когда блок взрывается. Отменяемое. |
| `@event.world.block_dispense_loot` | `@event.block_dispense_loot` | Блок выбрасывает лут | Выполняет код, когда блок выбрасывает лут. Отменяемое. |
| `@event.world.dispenser_dispense_item` | `@event.dispenser_dispense_item` | Блок выбрасывает предмет | Выполняет код, когда блок выбрасывает предмет. Отменяемое. |
| `@event.world.block_break_block` | `@event.block_break_block` | Блок ломает блок | Выполняет код, когда блок (жидкость или поршень) ломает другой блок. |
| `@event.world.block_failed_dispense` | `@event.block_failed_dispense` | Блок не смог выбросить предмет | Выполняет код, когда блок не может выбросить предмет. |
| `@event.world.block_ignite` | `@event.block_ignite` | Блок поджигается | Выполняет код, когда блок поджигается. Отменяемое. |
| `@event.world.block_form` | `@event.block_form` | Генерация блока | Выполняет код, когда блок генерируется вследствие взаимодействия блоков. Отменяемое. |
| `@event.world.moisture_change` | `@event.moisture_change` | Грядка меняет статус влажности | Выполняет код, когда блок грядки становится мокрым или высыхает. Отменяемое. |
| `@event.world.sponge_absorb` | `@event.sponge_absorb` | Губка впитывает воду | Выполняет код, когда губка впитывает воду. Отменяемое. |
| `@event.world.structure_grow` | `@event.structure_grow` | Дерево вырастает | Выполняет код, когда дерево или гриб вырастает. Отменяемое. |
| `@event.world.brew_complete` | `@event.brew_complete` | Завершение зельеварения | Выполняет код, когда зельеварение в блоке заканчивается. Отменяемое. |
| `@event.world.start` | `@event.world_start` | Запуск мира | Выполняет код в момент запуска мира в режиме игры. |
| `@event.world.bell_ring` | `@event.bell_ring` | Звон колокола | Выполняет код, когда в мире звонит колокол. Отменяемое. |
| `@event.world.redstone_level_change` | `@event.redstone_level_change` | Изменение сигнала редстоуна | Выполняет код, когда меняется сила сигнала редстоуна в блоке. |
| `@event.world.fluid_level_change` | `@event.fluid_level_change` | Изменение уровня жидкости | Выполняет код, когда меняется уровень жидкости в блоке. Отменяемое. |
| `@event.world.block_fade` | `@event.block_fade` | Исчезновение блока | Выполняет код, когда блок исчезает: например, тает лёд или снег, гаснет огонь или засыхает коралл. Отменяемое. |
| `@event.world.beacon_activate` | `@event.beacon_activate` | Маяк активирован | Выполняет код, когда активируется маяк. |
| `@event.world.beacon_deactivate` | `@event.beacon_deactivate` | Маяк деактивирован | Выполняет код, когда деактивируется маяк. |
| `@event.world.reload` | `@event.world_reload` | Мир разморозился | Выполняет код, когда мир размораживается после возникновения критической ошибки. |
| `@event.world.leaves_decay` | `@event.leaves_decay` | Опадание листьев | Выполняет код, когда листва опадает. Отменяемое. |
| `@event.world.stop` | `@event.world_stop` | Остановка мира | Выполняет код в момент остановки режима игры в мире. |
| `@event.world.web_response` | `@event.world_web_response` | Ответ от сервера | Выполняет код, когда сервер, на который был отправлен веб-запрос, отвечает. |
| `@event.world.web_exception` | `@event.world_web_exception` | Ошибка веб-запроса | Выполняет код, если не удалось получить ответ на веб-запрос. |
| `@event.world.block_flow` | `@event.block_flow` | Перемещение блока | Выполняет код, когда блок перемещается. Отменяемое. |
| `@event.world.furnace_smelt` | `@event.furnace_smelt` | Печь закончила плавку | Выполняет код, когда печь заканчивает плавку предмета. Отменяемое. |
| `@event.world.furnace_burn` | `@event.furnace_burn` | Печь использует топливо | Выполняет код, когда печь использует предмет как топливо. Отменяемое. |
| `@event.world.furnace_start_smelt` | `@event.furnace_start_smelt` | Печь начала плавку | Выполняет код, когда печь начинает плавку. |
| `@event.world.tnt_prime` | `@event.tnt_prime` | Подрыв динамита | Выполняет код, когда блок динамита поджигается. Отменяемое. |
| `@event.world.block_piston_retract` | `@event.block_piston_retract` | Поршень втягивается | Выполняет код, когда поршень втягивается. Отменяемое. |
| `@event.world.block_piston_extend` | `@event.block_piston_extend` | Поршень выдвигается | Выполняет код, когда поршень выдвигается. Отменяемое. |
| `@event.world.item_moved_into_container` | `@event.item_moved_into_container` | Предмет переместился в контейнер | Выполняет код, когда предмет перемещается в контейнер. Отменяемое. |
| `@event.world.note_play` | `@event.note_play` | Проигрывание звука нотным блоком | Выполняет код, когда в мире нотный блок проигрывает звук. Отменяемое. |
| `@event.world.time_skip` | `@event.time_skip` | Пропуск времени | Выполняет код, когда происходит пропуск времени. Отменяемое. |
| `@event.world.dispenser_equip_armor` | `@event.dispenser_equip_armor` | Раздатчик надевает броню | Выполняет код, когда раздатчик надевает броню на сущность. Отменяемое. |
| `@event.world.block_spread` | `@event.block_spread` | Распространение блока | Выполняет код, когда блок распространяется. Отменяемое. |
| `@event.world.block_grow` | `@event.block_grow` | Рост блока | Выполняет код, когда блок растёт. Отменяемое. |
| `@event.world.crafter_craft` | `@event.crafter_craft` | Сборщик создаёт предмет | Выполняет код, когда сборщик создаёт предмет. Отменяемое. |
| `@event.world.block_burn` | `@event.block_burn` | Сгорание блока | Выполняет код в момент сгорания блока. Отменяемое. |
| `@event.world.sculk_bloom` | `@event.sculk_bloom` | Скалк цветёт | Выполняет код, когда скалк цветёт. Отменяемое. |
| `@event.world.portal_create` | `@event.portal_create` | Создание портала | Выполняет код, когда в мире создаётся портал. Отменяемое. |
| `@event.world.vault_change_state` | `@event.vault_change_state` | Сокровищница меняет состояние | Выполняет код, когда сокровищница меняет своё состояние. Отменяемое. |
| `@event.world.vault_display_item` | `@event.vault_display_item` | Сокровищница показывает предмет | Выполняет код, когда блок сокровищницы показывает предмет. Отменяемое. |
| `@event.world.block_fertilize` | `@event.block_fertilize` | Удобрение блока | Выполняет код, когда блок удобряют костной мукой. Отменяемое. |
| `@event.world.chunk_unload` | `@event.chunk_unload` | Чанк выгружен | Выполняет код, когда чанк выгружается. |
| `@event.world.chunk_load` | `@event.chunk_load` | Чанк загружен | Выполняет код, когда чанк загружается. |
