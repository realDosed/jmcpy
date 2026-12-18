# Переменные

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · [Игрок](player.md) · [Сущность](entity.md) · [Мир](world.md) · **Переменные** · [Выборка](select.md) · [Повторения](repeat.md) · [Контроллер](controller.md) · [Код](code.md)

## Содержание

- [Действия](#действия) - 345
  - [Действия над векторами](#действия-над-векторами) - 23
  - [Действия над миром](#действия-над-миром) - 20
  - [Действия над словарями](#действия-над-словарями) - 17
  - [Действия над списками](#действия-над-списками) - 20
  - [Действия над частицами](#действия-над-частицами) - 14
  - [Действия над ячейками](#действия-над-ячейками) - 7
  - [Операции над местоположениями](#операции-над-местоположениями) - 19
  - [Операции над предметами](#операции-над-предметами) - 90
  - [Операции над стилизуемым текстом](#операции-над-стилизуемым-текстом) - 24
  - [Операции над текстом](#операции-над-текстом) - 30
  - [Присвоение значений](#присвоение-значений) - 6
  - [Числовые операции](#числовые-операции) - 35
  - [Прочее](#прочее) - 14
  - [Прочие действия](#прочие-действия) - 26
- [Условия](#условия) - 34

## Действия

### Действия над векторами

Различные операции над векторами.

#### `variable.hadamard_vector_product`

**Адамарово произведение векторов** - Присваивает к переменной адамарово произведение двух векторов.

```python
x = variable.vector_group.hadamard_vector_product(vector(0, 1, 0))
```

Другие формы записи: `variable.hadamard_vector_product` (краткая) · `action("set_variable_hadamard_vector_product", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Первый вектор |
| `vector_2` | вектор | Второй вектор |

#### `variable.vector_cross_product`

**Векторное произведение двух векторов** - Присваивает к переменной векторное произведение двух векторов.

```python
x = variable.vector_group.vector_cross_product(vector(0, 1, 0))
```

Другие формы записи: `variable.vector_cross_product` (краткая) · `action("set_variable_vector_cross_product", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Первый вектор |
| `vector_2` | вектор | Второй вектор |

#### `variable.align_to_axis_vector`

**Выровнять вектор** - Выравнивает вектор по ближайшей оси и присваивает результат к переменной.

```python
x = variable.vector_group.align_to_axis_vector(vector(0, 1, 0))
```

Другие формы записи: `variable.align_to_axis_vector` (краткая) · `action("set_variable_align_to_axis_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для выравнивания |
| `normalize` | [вариант](../enums.md#enumsnormalize) | Тип выдаваемого вектора:<br>`TRUE` Нормализованный<br>`FALSE` Исходной длины<br>по умолчанию `FALSE` |

#### `variable.divide_vector`

**Деление векторов** - Присваивает к переменной результат деления двух векторов.

```python
x = variable.vector_group.divide_vector(vector(0, 1, 0))
```

Другие формы записи: `variable.divide_vector` (краткая) · `action("set_variable_divide_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для изменения |
| `divider` | вектор | Вектор-делитель |

#### `variable.reflect_vector_product`

**Отразить вектор относительно второго вектора** - Отражает вектор относительно поверхности, заданной вторым вектором, и присваивает результат к переменной.

```python
x = variable.vector_group.reflect_vector_product(vector(0, 1, 0))
```

Другие формы записи: `variable.reflect_vector_product` (краткая) · `action("set_variable_reflect_vector_product", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Исходный вектор |
| `vector_2` | вектор | Вектор поверхности отражения |
| `bounce` | число | Домножение итогового вектора на это число (по умолчанию 1.0) |

#### `variable.rotate_vector_around_vector`

**Повернуть вектор вокруг другого вектора** - Поворачивает вектор вокруг осевого вектора на указанный угол и присваивает результат к переменной.

```python
x = variable.vector_group.rotate_vector_around_vector(vector(0, 1, 0))
```

Другие формы записи: `variable.rotate_vector_around_vector` (краткая) · `action("set_variable_rotate_vector_around_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `rotating_vector` | вектор | Вектор для изменения |
| `axis_vector` | вектор | Осевой вектор |
| `angle` | число | Угол поворота |
| `angle_units` | [вариант](../enums.md#enumsangle_units) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.rotate_vector_around_axis`

**Повернуть вектор вокруг оси** - Поворачивает вектор вокруг оси на определённое значение и присваивает результат к переменной.

```python
x = variable.vector_group.rotate_vector_around_axis(vector(0, 1, 0))
```

Другие формы записи: `variable.rotate_vector_around_axis` (краткая) · `action("set_variable_rotate_vector_around_axis", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для изменения |
| `angle` | число | Угол поворота |
| `axis` | [вариант](../enums.md#enumsaxis) | Тип координаты:<br>`X` Координата X<br>`Y` Координата Y<br>`Z` Координата Z<br>по умолчанию `X` |
| `angle_units` | [вариант](../enums.md#enumsangle_units) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.get_vector_all_components`

**Получить все координаты вектора** - Получает все координаты вектора и присваивает их к переменным.

```python
x, y, z = variable.vector_group.get_vector_all_components(vector(0, 1, 0))
```

Другие формы записи: `variable.get_vector_all_components` (краткая) · `action("set_variable_get_vector_all_components", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `vector` | вектор | Вектор для получения значений |
| `x` | результат: переменная | Координата X |
| `y` | результат: переменная | Координата Y |
| `z` | результат: переменная | Координата Z |

#### `variable.get_vector_length`

**Получить длину вектора** - Присваивает к переменной значение длины вектора.

```python
x = variable.vector_group.get_vector_length(vector(0, 1, 0))
```

Другие формы записи: `variable.get_vector_length` (краткая) · `action("set_variable_get_vector_length", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для получения длины |
| `length_type` | [вариант](../enums.md#enumslength_type) | Тип значения:<br>`LENGTH` Реальная длина<br>`LENGTH_SQUARED` Длина в квадрате<br>по умолчанию `LENGTH` |

#### `variable.get_vector_component`

**Получить координату вектора** - Получает указанную координату вектора и присваивает результат к переменной.

```python
x = variable.vector_group.get_vector_component(vector(0, 1, 0))
```

Другие формы записи: `variable.get_vector_component` (краткая) · `action("set_variable_get_vector_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для получения значения |
| `vector_component` | [вариант](../enums.md#enumsvector_component) | Тип координаты:<br>`X` Координата X<br>`Y` Координата Y<br>`Z` Координата Z<br>по умолчанию `X` |

#### `variable.vector_to_direction_name`

**Получить сторону света вектора** - Устанавливает в переменную сторону света, в которую направлен вектор.

```python
x = variable.vector_group.vector_to_direction_name(vector(0, 1, 0))
```

Другие формы записи: `variable.vector_to_direction_name` (краткая) · `action("set_variable_vector_to_direction_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для получения |

#### `variable.get_angle_between_vectors`

**Получить угол между двумя векторами** - Присваивает к переменной значение угла между двумя векторами.

```python
x = variable.vector_group.get_angle_between_vectors(vector(0, 1, 0))
```

Другие формы записи: `variable.get_angle_between_vectors` (краткая) · `action("set_variable_get_angle_between_vectors", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Первый вектор |
| `vector_2` | вектор | Второй вектор |
| `angle_units` | [вариант](../enums.md#enumsangle_units) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.get_midpoint_between_vectors`

**Получить центральное значение между векторами** - Присваивает к переменной центральное значение между двумя векторами.

```python
x = variable.vector_group.get_midpoint_between_vectors(vector(0, 1, 0))
```

Другие формы записи: `variable.get_midpoint_between_vectors` (краткая) · `action("set_variable_get_midpoint_between_vectors", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Первый вектор |
| `vector_2` | вектор | Второй вектор |

#### `variable.subtract_vectors`

**Разница векторов** - Присваивает к переменной значение разницы векторов.

```python
x = variable.vector_group.subtract_vectors(vector(0, 1, 0), vector(0, 1, 0))
```

Другие формы записи: `variable.subtract_vectors` (краткая) · `action("set_variable_subtract_vectors", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vectors` | вектор, до 21 | Векторы для получения разницы |

#### `variable.vector_dot_product`

**Скалярное произведение двух векторов** - Присваивает к переменной скалярное произведение двух векторов (число).

```python
x = variable.vector_group.vector_dot_product(vector(0, 1, 0))
```

Другие формы записи: `variable.vector_dot_product` (краткая) · `action("set_variable_vector_dot_product", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector_1` | вектор | Первый вектор |
| `vector_2` | вектор | Второй вектор |

#### `variable.vector`

**Создать вектор** - Создаёт вектор из указанных координат и присваивает результат к переменной.

```python
x = variable.vector_group.vector(1)
```

Другие формы записи: `variable.vector` (краткая) · `action("set_variable_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `x` | число | Координата X |
| `y` | число | Координата Y |
| `z` | число | Координата Z |

#### `variable.get_vector_from_block_face`

**Создать вектор из направления** - Создаёт нормализованный вектор в зависимости от указанного кардинального направления ("south", "north", "east", "west", "up", "down").

```python
x = variable.vector_group.get_vector_from_block_face("Привет")
```

Другие формы записи: `variable.get_vector_from_block_face` (краткая) · `action("set_variable_get_vector_from_block_face", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `block_face` | текст | Кардинальное направление |

#### `variable.get_vector_between_locations`

**Создать вектор между местоположениями** - Создаёт вектор от начального местоположения к конечному и присваивает результат к переменной.

```python
x = variable.vector_group.get_vector_between_locations(location(0, 64, 0))
```

Другие формы записи: `variable.get_vector_between_locations` (краткая) · `action("set_variable_get_vector_between_locations", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `start_location` | местоположение | Конечное местоположение |
| `end_location` | местоположение | Начальное местоположение |

#### `variable.get_random_vector`

**Создать случайный вектор** - Создаёт случайный вектор и присваивает результат к переменной.

```python
x = variable.vector_group.get_random_vector(enums.normalize.TRUE)
```

Другие формы записи: `variable.get_random_vector` (краткая) · `action("set_variable_get_random_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `normalize` | [вариант](../enums.md#enumsnormalize) | Нормализация:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `TRUE` |

#### `variable.add_vectors`

**Сумма векторов** - Присваивает к переменной значение суммы векторов.

```python
x = variable.vector_group.add_vectors(vector(0, 1, 0), vector(0, 1, 0))
```

Другие формы записи: `variable.add_vectors` (краткая) · `action("set_variable_add_vectors", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vectors` | вектор, до 21 | Векторы для суммирования |

#### `variable.multiply_vector`

**Умножить вектор на число** - Присваивает к переменной результат умножения вектора на число.

```python
x = variable.vector_group.multiply_vector(vector(0, 1, 0))
```

Другие формы записи: `variable.multiply_vector` (краткая) · `action("set_variable_multiply_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для изменения |
| `multiplier` | число | Число для умножения |

#### `variable.set_vector_length`

**Установить длину вектора** - Устанавливает длину вектора и присваивает результат к переменной.

```python
x = variable.vector_group.set_vector_length(vector(0, 1, 0))
```

Другие формы записи: `variable.set_vector_length` (краткая) · `action("set_variable_set_vector_length", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для изменения |
| `length` | число | Новая длина |

#### `variable.set_vector_component`

**Установить координату вектора** - Устанавливает указанную координату вектора и присваивает результат к переменной.

```python
x = variable.vector_group.set_vector_component(vector(0, 1, 0))
```

Другие формы записи: `variable.set_vector_component` (краткая) · `action("set_variable_set_vector_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `vector` | вектор | Вектор для изменения |
| `value` | число | Новое значение |
| `vector_component` | [вариант](../enums.md#enumsvector_component) | Тип координаты:<br>`X` Координата X<br>`Y` Координата Y<br>`Z` Координата Z<br>по умолчанию `X` |

### Действия над миром

Различные действия над миром.

#### `variable.get_player_head_value`

**Получить владельца головы в местоположении** - Получает имя, UUID владельца или значение текстуры головы игрока в указанном местоположении и присваивает результат к переменной.

```python
x = variable.world.get_player_head_value(location(0, 64, 0))
```

Другие формы записи: `variable.get_player_head_value` (краткая) · `action("set_variable_get_player_head_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение головы |
| `return_value` | [вариант](../enums.md#enumsreturn_value) | Возвращаемое значение:<br>`NAME` Имя владельца<br>`UUID` UUID владельца<br>`VALUE` Параметр value скина<br>по умолчанию `NAME` |

#### `variable.get_vault_next_state_update_time`

**Получить время следующего обновления состояния сокровищницы** - Получает время следующего обновления состояния сокровищницы и присваивает его к переменной.

- Работает с: Сокровищницами

```python
x = variable.world.get_vault_next_state_update_time(location(0, 64, 0))
```

Другие формы записи: `variable.get_vault_next_state_update_time` (краткая) · `action("set_variable_get_vault_next_state_update_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение сокровищницы |

#### `variable.get_all_block_data`

**Получить все данные блока** - Присваивает к переменной все данные блока на выбранном местоположении.

```python
x = variable.world.get_all_block_data(location(0, 64, 0))
```

Другие формы записи: `variable.get_all_block_data` (краткая) · `action("set_variable_get_all_block_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |
| `hide_unspecified` | [вариант](../enums.md#enumshide_unspecified) | Скрытие неустановленных значений:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `variable.get_block_data`

**Получить данные блока** - Получает данные блока и присваивает их в переменную.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
x = variable.world.get_block_data(location(0, 64, 0))
```

Другие формы записи: `variable.get_block_data` (краткая) · `action("set_variable_get_block_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |
| `tag_name` | текст | Название тега |

#### `variable.get_container_lock`

**Получить ключ контейнера** - Присваивает к переменной название ключа контейнера на указанном местоположении.

```python
x = variable.world.get_container_lock(location(0, 64, 0))
```

Другие формы записи: `variable.get_container_lock` (краткая) · `action("set_variable_get_container_lock", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |

#### `variable.get_lectern_book`

**Получить книгу с кафедры** - Присваивает к переменной книгу с кафедры на указанном местоположении.

```python
x = variable.world.get_lectern_book(location(0, 64, 0))
```

Другие формы записи: `variable.get_lectern_book` (краткая) · `action("set_variable_get_lectern_book", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение кафедры |

#### `variable.get_container_name`

**Получить название контейнера** - Присваивает к переменной имя контейнера на выбранном местоположении.

```python
x = variable.world.get_container_name(location(0, 64, 0))
```

Другие формы записи: `variable.get_container_name` (краткая) · `action("set_variable_get_container_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение контейнера |

#### `variable.get_vault_displayed_item`

**Получить отображаемый предмет сокровищницы** - Получает отображаемый предмет сокровищницы и присваивает его к переменной.

- Работает с: Сокровищницами

```python
x = variable.world.get_vault_displayed_item(location(0, 64, 0))
```

Другие формы записи: `variable.get_vault_displayed_item` (краткая) · `action("set_variable_get_vault_displayed_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение сокровищницы |

#### `variable.get_brushable_block_item`

**Получить предмет из подозрительного блока** - Получает предмет из подозрительного блока (песка или гравия) и присваивает результат к переменной.

```python
x = variable.world.get_brushable_block_item(location(0, 64, 0))
```

Другие формы записи: `variable.get_brushable_block_item` (краткая) · `action("set_variable_get_brushable_block_item", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |

#### `variable.raycast_result`

**Получить результат рейкаста** - Запускает луч с заданными параметрами. При столкновении луча с указанными объектами можно получить местоположение падения луча, местоположение и сторону блока, UUID сущности и сторону хитбокса.

```python
hit_location, hit_block_location, hit_block_face, hit_entity_uuid = variable.world.raycast_result(location(0, 64, 0))
```

Другие формы записи: `variable.raycast_result` (краткая) · `action("set_variable_raycast_result", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `start` | местоположение | Начало луча |
| `distance` | число | Длина луча |
| `size` | число | Ширина луча (увеличивает или уменьшает хитбоксы сущностей) |
| `block_filter` | блок, до 8 | Блоки для столкновения |
| `entity_filter` | текст, до 8 | Имена или UUID сущностей для столкновения |
| `hit_location` | результат: переменная | Точка попадания луча |
| `hit_block_location` | результат: переменная | Местоположение блока |
| `hit_block_face` | результат: переменная | Сторона блока или хитбокса |
| `hit_entity_uuid` | результат: переменная | UUID сущности |
| `collision_mode` | [вариант](../enums.md#enumscollision_mode) | Столкновение с объектами:<br>`ONLY_BLOCKS` Только с блоками<br>`BLOCKS_AND_ENTITIES` С блоками и сущностями<br>`ONLY_ENTITIES` Только с сущностями<br>по умолчанию `ONLY_BLOCKS` |
| `ignore_passable_blocks` | [вариант](../enums.md#enumsignore_passable_blocks) | Игнорировать проходимые блоки:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `fluid_collision_mode` | [вариант](../enums.md#enumsfluid_collision_mode) | Столкновение с жидкостями:<br>`NEVER` Полностью игнорировать<br>`SOURCE_ONLY` Учитывать только источник жидкости<br>`ALWAYS` Не игнорировать<br>по умолчанию `NEVER` |
| `invert_block_filter` | [вариант](../enums.md#enumsinvert_block_filter) | Инвертировать фильтр блоков:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `invert_entity_filter` | [вариант](../enums.md#enumsinvert_entity_filter) | Инвертировать фильтр сущностей:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.get_custom_recipes`

**Получить рецепты мира** - Получает список ID кастомных или ванильных рецептов мира и присваивает результат к переменной.

```python
x = variable.world.get_custom_recipes(enums.is_vanilla_recipes.TRUE)
```

Другие формы записи: `variable.get_custom_recipes` (краткая) · `action("set_variable_get_custom_recipes", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `is_vanilla_recipes` | [вариант](../enums.md#enumsis_vanilla_recipes) | Тип рецептов:<br>`TRUE` Ванильные<br>`FALSE` Кастомные<br>по умолчанию `FALSE` |

#### `variable.get_block_power`

**Получить силу редстоуна** - Присваивает к переменной значение силы сигнала редстоуна на указанном местоположении.

```python
x = variable.world.get_block_power(location(0, 64, 0))
```

Другие формы записи: `variable.get_block_power` (краткая) · `action("set_variable_get_block_power", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |

#### `variable.get_container_contents`

**Получить содержимое контейнера** - Присваивает к переменной список содержимого контейнера на выбранном местоположении.

```python
x = variable.world.get_container_contents(location(0, 64, 0))
```

Другие формы записи: `variable.get_container_contents` (краткая) · `action("set_variable_get_container_contents", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение контейнера |
| `ignore_empty_slots` | [вариант](../enums.md#enumsignore_empty_slots) | Игнорировать пустые слоты:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |

#### `variable.get_lectern_page`

**Получить страницу книги с кафедры** - Присваивает к переменной номер текущей страницы книги с кафедры на указанном местоположении.

```python
x = variable.world.get_lectern_page(location(0, 64, 0))
```

Другие формы записи: `variable.get_lectern_page` (краткая) · `action("set_variable_get_lectern_page", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение кафедры |

#### `variable.get_sign_text`

**Получить текст строки таблички** - Присваивает к переменной значение текста строки таблички на выбранном местоположении.

```python
x = variable.world.get_sign_text(location(0, 64, 0))
```

Другие формы записи: `variable.get_sign_text` (краткая) · `action("set_variable_get_sign_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение таблички |
| `check_side` | [вариант](../enums.md#enumscheck_side) | Сторона таблички:<br>`FRONT` Передняя<br>`BACK` Задняя<br>`ALL` Все<br>по умолчанию `FRONT` |
| `sign_line` | [вариант](../enums.md#enumssign_line) | Номер строки:<br>`FIRST` Первая строка<br>`SECOND` Вторая строка<br>`THIRD` Третья строка<br>`FOURTH` Четвёртая строка<br>`ALL` Все строки<br>по умолчанию `FIRST` |

#### `variable.get_block_material`

**Получить тип блока** - Присваивает к переменной тип блока на выбранном местоположении.

```python
x = variable.world.get_block_material(location(0, 64, 0))
```

Другие формы записи: `variable.get_block_material` (краткая) · `action("set_variable_get_block_material", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип значения:<br>`ID` ID блока<br>`ID_WITH_DATA` ID и данные блока<br>`NAME` Имя блока<br>`ITEM` Как предмет<br>по умолчанию `ID` |

#### `variable.get_decorate_pot_sherd`

**Получить украшение вазы** - Присваивает к переменной материал черепка выбранной стороны вазы на указанном местоположении.

```python
x = variable.world.get_decorate_pot_sherd(location(0, 64, 0))
```

Другие формы записи: `variable.get_decorate_pot_sherd` (краткая) · `action("set_variable_get_decorate_pot_sherd", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение вазы |
| `side` | [вариант](../enums.md#enumsside) | Сторона вазы:<br>`BACK` Задняя сторона<br>`LEFT` Левая сторона<br>`RIGHT` Правая сторона<br>`FRONT` Передняя сторона<br>по умолчанию `BACK` |

#### `variable.get_sculk_shrieker_warning_level`

**Получить уровень опасности скалк-крикуна** - Присваивает к переменной уровень опасности скалк-крикуна на указанном местоположении.

```python
x = variable.world.get_sculk_shrieker_warning_level(location(0, 64, 0))
```

Другие формы записи: `variable.get_sculk_shrieker_warning_level` (краткая) · `action("set_variable_get_sculk_shrieker_warning_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение скалк-крикуна |

#### `variable.get_light_level`

**Получить уровень освещения** - Присваивает к переменной значение уровня освещения на указанном местоположении.

```python
x = variable.world.get_light_level(location(0, 64, 0))
```

Другие формы записи: `variable.get_light_level` (краткая) · `action("set_variable_get_light_level", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения значения |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип освещения:<br>`TOTAL` Полное освещение<br>`SKY` Свет от неба<br>`BLOCKS` Свет от блоков<br>по умолчанию `TOTAL` |

#### `variable.get_block_growth`

**Получить уровень роста блока** - Присваивает к переменной значение уровня роста блока на указанном местоположении.

```python
x = variable.world.get_block_growth(location(0, 64, 0))
```

Другие формы записи: `variable.get_block_growth` (краткая) · `action("set_variable_get_block_growth", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока |
| `growth_unit` | [вариант](../enums.md#enumsgrowth_unit) | Единица измерения:<br>`GROWTH_STAGE` Стадия роста<br>`GROWTH_PERCENTAGE` Процент роста<br>по умолчанию `GROWTH_STAGE` |

### Действия над словарями

Различные действия для работы со словарями.

#### `variable.put_map_value`

**Заменить значение в словаре** - Заменяет значение в словаре по ключу и присваивает результат к переменной.

```python
replaced_value, x2 = variable.map.put_map_value({"a": 1})
```

Другие формы записи: `variable.put_map_value` (краткая) · `action("set_variable_put_map_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `replaced_value` | результат: переменная | Переменная для присвоения прошлого значения |
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для изменения |
| `key` | любое | Ключ |
| `value` | любое | Новое значение |

#### `variable.append_maps`

**Объединить словари** - Объединяет указанные словари в один и присваивает результат к переменной.

```python
x = variable.map.append_maps({"a": 1})
```

Другие формы записи: `variable.append_maps` (краткая) · `action("set_variable_append_maps", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `maps` | словарь | Словари |

#### `variable.reverse_map`

**Перевернуть словарь** - Переворачивает словарь и присваивает результат к переменной.

```python
x = variable.map.reverse_map({"a": 1})
```

Другие формы записи: `variable.reverse_map` (краткая) · `action("set_variable_reverse_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь |

#### `variable.get_map_entry_by_index`

**Получить запись словаря по индексу** - Получает ключ и значение записи словаря по индексу и присваивает их к переменным.

```python
variable_key, variable_value = variable.map.get_map_entry_by_index({"a": 1})
```

Другие формы записи: `variable.get_map_entry_by_index` (краткая) · `action("set_variable_get_map_entry_by_index", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable_key` | результат: переменная | Переменная для присвоения ключа |
| `variable_value` | результат: переменная | Переменная для присвоения значения |
| `map` | словарь | Словарь |
| `index` | число | Индекс |
| `default_key` | любое | Ключ по умолчанию |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_map_value_single`

**Получить значение словаря** - Получает значение словаря по ключу и присваивает результат к переменной.

```python
x = variable.map.get_map_value_single({"a": 1})
```

Другие формы записи: `variable.get_map_value_single` (краткая) · `action("set_variable_get_map_value_single", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь |
| `key` | любое | Ключ |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_map_value`

**Получить значения словаря** - Получает значения словаря по ключам и присваивает их к переменным по порядку.

```python
x = variable.map.get_map_value({"a": 1})
```

Другие формы записи: `variable.get_map_value` (краткая) · `action("set_variable_get_map_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `map` | словарь | Словарь |
| `variable` | результат: переменная, до 15 | Переменные для присвоения |
| `key` | любое, до 15 | Ключи |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_map_keys_by_value`

**Получить ключи словаря по значению** - Получает ключ или список ключей словаря с указанным значением и присваивает результат к переменной.

```python
x = variable.map.get_map_keys_by_value({"a": 1})
```

Другие формы записи: `variable.get_map_keys_by_value` (краткая) · `action("set_variable_get_map_keys_by_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь |
| `value` | любое | Значение для получения |
| `default_value` | любое | Значение по умолчанию |
| `find_mode` | [вариант](../enums.md#enumsfind_mode) | Режим поиска:<br>`FIRST` С начала (получает первый ключ)<br>`LAST` С конца (получает последний ключ)<br>`ALL` Все (получает список всех ключей)<br>по умолчанию `FIRST` |

#### `variable.get_map_size`

**Получить размер словаря** - Присваивает к переменной значение размера словаря.

```python
x = variable.map.get_map_size({"a": 1})
```

Другие формы записи: `variable.get_map_size` (краткая) · `action("set_variable_get_map_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь |

#### `variable.get_map_random_entry`

**Получить случайную запись словаря** - Получает случайный ключ и значение из словаря и присваивает результаты к переменным.

```python
variable_key, variable_value = variable.map.get_map_random_entry({"a": 1})
```

Другие формы записи: `variable.get_map_random_entry` (краткая) · `action("set_variable_get_map_random_entry", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable_key` | результат: переменная | Переменная для присвоения ключа |
| `variable_value` | результат: переменная | Переменная для присвоения значения |
| `map` | словарь | Словарь |

#### `variable.get_map_values`

**Получить список значений словаря** - Присваивает к переменной список значений словаря.

```python
x = variable.map.get_map_values({"a": 1})
```

Другие формы записи: `variable.get_map_values` (краткая) · `action("set_variable_get_map_values", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для получения значения |

#### `variable.get_map_keys`

**Получить список ключей словаря** - Присваивает к переменной список ключей словаря.

```python
x = variable.map.get_map_keys({"a": 1})
```

Другие формы записи: `variable.get_map_keys` (краткая) · `action("set_variable_get_map_keys", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для получения значения |

#### `variable.randomize_map_order`

**Рандомизировать словарь** - Рандомизирует словарь и присваивает результат к переменной.

```python
x = variable.map.randomize_map_order({"a": 1})
```

Другие формы записи: `variable.randomize_map_order` (краткая) · `action("set_variable_randomize_map_order", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь |

#### `variable.create_map`

**Создать словарь** - Создаёт словарь из списка ключей и списка значений и присваивает результат к переменной.

- Очищает словарь, если он уже существует.

```python
x = variable.map.create_map([1, 2])
```

Другие формы записи: `variable.create_map` (краткая) · `action("set_variable_create_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `keys` | список | Список ключей |
| `values` | список | Список значений |

#### `variable.create_map_from_values`

**Создать словарь из значений** - Создаёт словарь из указанных ключей и значений и присваивает результат к переменной.

- Очищает словарь, если он уже существует.

```python
x = variable.map.create_map_from_values("Привет", "Привет")
```

Другие формы записи: `variable.create_map_from_values` (краткая) · `action("set_variable_create_map_from_values", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `keys` | любое, до 15 | Ключи |
| `values` | любое, до 15 | Значения |

#### `variable.sort_any_map`

**Сортировать словарь** - Сортирует словарь по ключам или значениям и присваивает результат к переменной.

```python
x = variable.map.sort_any_map({"a": 1})
```

Другие формы записи: `variable.sort_any_map` (краткая) · `action("set_variable_sort_any_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для сортировки |
| `sort_order` | [вариант](../enums.md#enumssort_order) | Порядок сортировки:<br>`ASCENDING` По возрастанию<br>`DESCENDING` По убыванию<br>по умолчанию `ASCENDING` |
| `sort_type` | [вариант](../enums.md#enumssort_type) | Тип сортировки:<br>`KEYS` По ключам<br>`VALUES` По значениям<br>по умолчанию `KEYS` |

#### `variable.remove_map_entry`

**Удалить элемент словаря** - Удаляет элемент словаря и присваивает результат к переменной.

```python
removed_value, x2 = variable.map.remove_map_entry({"a": 1})
```

Другие формы записи: `variable.remove_map_entry` (краткая) · `action("set_variable_remove_map_entry", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `removed_value` | результат: переменная | Удалённое значение |
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для изменения |
| `key` | любое | Ключ |
| `values` | любое, до 18 | Значения |

#### `variable.set_map_value`

**Установить значения словаря** - Устанавливает определённое значение словаря по ключу и присваивает результат к переменной.

```python
x = variable.map.set_map_value({"a": 1})
```

Другие формы записи: `variable.set_map_value` (краткая) · `action("set_variable_set_map_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для изменения |
| `key` | любое, до 15 | Ключи |
| `value` | любое, до 15 | Новые значения |

### Действия над списками

Различные действия для работы со списками.

#### `variable.insert_list_value`

**Вставить значение в список** - Вставляет значение в список по указанному индексу, сдвигая все значения в нём после него вправо.

```python
x = variable.list.insert_list_value([1, 2])
```

Другие формы записи: `variable.insert_list_value` (краткая) · `action("set_variable_insert_list_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `number` | число | Индекс |
| `value` | любое | Значение |

#### `variable.append_value`

**Добавить значение** - Добавляет указанные значения в конец списка.

```python
variable.list.append_value(x)
```

Другие формы записи: `variable.append_value` (краткая) · `action("set_variable_append_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | переменная | Список |
| `values` | любое, до 21 | Значения |

#### `variable.trim_list`

**Обрезать список** - Возвращает список, содержащий элементы указанного списка, которые находятся начиная и заканчивая на указанных индексах.

```python
x = variable.list.trim_list([1, 2])
```

Другие формы записи: `variable.trim_list` (краткая) · `action("set_variable_trim_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `start` | число | Индекс начала |
| `end` | число | Индекс конца |

#### `variable.append_lists`

**Объединить списки** - Объединяет указанные списки в один и присваивает результат к переменной.

```python
x = variable.list.append_lists([1, 2])
```

Другие формы записи: `variable.append_lists` (краткая) · `action("set_variable_append_lists", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `lists` | список | Списки |

#### `variable.sort_any_list`

**Отсортировать список** - Сортирует элементы списка.

- Работает с: Списками, Числами, Текстами

```python
x = variable.list.sort_any_list([1, 2])
```

Другие формы записи: `variable.sort_any_list` (краткая) · `action("set_variable_sort_any_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `sort_mode` | [вариант](../enums.md#enumssort_mode) | Способ сортировки:<br>`ASCENDING` По возрастанию<br>`DESCENDING` По убыванию<br>по умолчанию `ASCENDING` |

#### `variable.reverse_list`

**Перевернуть список** - Меняет порядок следования элементов на обратный.

```python
x = variable.list.reverse_list([1, 2])
```

Другие формы записи: `variable.reverse_list` (краткая) · `action("set_variable_reverse_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |

#### `variable.get_list_value`

**Получить значение из списка** - Получает значение из списка по указанному индексу.

```python
x = variable.list.get_list_value([1, 2])
```

Другие формы записи: `variable.get_list_value` (краткая) · `action("set_variable_get_list_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `number` | число | Индекс |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_list_value_multiple`

**Получить значения из списка** - Получает значения из списка по указанным индексам.

```python
x = variable.list.get_list_value_multiple([1, 2])
```

Другие формы записи: `variable.get_list_value_multiple` (краткая) · `action("set_variable_get_list_value_multiple", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `list` | список | Список |
| `variable` | результат: переменная, до 15 | Переменные для присвоения |
| `number` | число, до 15 | Индексы |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_list_index_of_value`

**Получить индекс значения в списке** - Выполняет поиск значения в списке и получает его индекс, если он найден. В случае неудачи возвращает -1.

```python
x = variable.list.get_list_index_of_value([1, 2])
```

Другие формы записи: `variable.get_list_index_of_value` (краткая) · `action("set_variable_get_list_index_of_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `value` | любое | Значение |
| `search_mode` | [вариант](../enums.md#enumssearch_mode) | Режим поиска:<br>`FIRST` С начала (первый индекс)<br>`LAST` С конца (последний индекс)<br>по умолчанию `FIRST` |

#### `variable.get_list_length`

**Получить размер списка** - Получает количество элементов, содержащихся в указанном списке.

```python
x = variable.list.get_list_length([1, 2])
```

Другие формы записи: `variable.get_list_length` (краткая) · `action("set_variable_get_list_length", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |

#### `variable.get_list_random_value`

**Получить случайное значение списка** - Получает случайное значение из списка.

```python
x = variable.list.get_list_random_value([1, 2])
```

Другие формы записи: `variable.get_list_random_value` (краткая) · `action("set_variable_get_list_random_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |

#### `variable.destructure_list`

**Разложить список** - Раскладывает значения списка по отдельным переменным.

```python
x = variable.list.destructure_list([1, 2])
```

Другие формы записи: `variable.destructure_list` (краткая) · `action("set_variable_destructure_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variables` | результат: переменная, до 21 | Переменные для присвоения |
| `list` | список | Список для распаковки |

#### `variable.randomize_list_order`

**Рандомизировать список** - Устанавливает порядок элементов случайным образом.

```python
x = variable.list.randomize_list_order([1, 2])
```

Другие формы записи: `variable.randomize_list_order` (краткая) · `action("set_variable_randomize_list_order", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |

#### `variable.flatten_list`

**Сгладить список** - Разделяет подсписки указанного списка на отдельные элементы.

```python
x = variable.list.flatten_list([1, 2])
```

Другие формы записи: `variable.flatten_list` (краткая) · `action("set_variable_flatten_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `deep` | [вариант](../enums.md#enumsdeep) | Глубокое сглаживание:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `variable.create_list`

**Создать список** - Создаёт список, содержащий указанные значения.

- Очищает список, если он уже существует.

```python
x = variable.list.create_list("Привет", "Привет")
```

Другие формы записи: `variable.create_list` (краткая) · `action("set_variable_create_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `values` | любое, до 21 | Значения |

#### `variable.remove_list_value`

**Удалить значение из списка** - Удаляет указанное значение из списка.

```python
x = variable.list.remove_list_value([1, 2])
```

Другие формы записи: `variable.remove_list_value` (краткая) · `action("set_variable_remove_list_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `value` | любое | Значение |
| `remove_mode` | [вариант](../enums.md#enumsremove_mode) | Режим удаления:<br>`FIRST` Первое совпадение<br>`LAST` Последнее совпадение<br>`ALL` Все совпадения<br>по умолчанию `FIRST` |

#### `variable.remove_list_value_at_index`

**Удалить значение из списка по индексу** - Удаляет значение из списка, которое находится по указанному индексу.

```python
removed_value, x2 = variable.list.remove_list_value_at_index([1, 2])
```

Другие формы записи: `variable.remove_list_value_at_index` (краткая) · `action("set_variable_remove_list_value_at_index", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `removed_value` | результат: переменная | Удалённое значение |
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `index` | число | Индекс |

#### `variable.remove_list_duplicates`

**Удалить повторяющиеся значения** - Удаляет все значения, которые попадаются в списке больше одного раза.

```python
x = variable.list.remove_list_duplicates([1, 2])
```

Другие формы записи: `variable.remove_list_duplicates` (краткая) · `action("set_variable_remove_list_duplicates", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |

#### `variable.set_list_value`

**Установить значение списка** - Устанавливает значение списка по указанному индексу.

```python
x = variable.list.set_list_value([1, 2])
```

Другие формы записи: `variable.set_list_value` (краткая) · `action("set_variable_set_list_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `number` | число | Индекс |
| `value` | любое | Значение |

#### `variable.chunk_list`

**Фрагментировать список** - Разделяет список на подсписки по указанному числу элементов.

```python
x = variable.list.chunk_list([1, 2])
```

Другие формы записи: `variable.chunk_list` (краткая) · `action("set_variable_chunk_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Фрагментируемый список |
| `size` | число | Размер фрагмента |

### Действия над частицами

Различные действия над частицами.

#### `variable.get_particle_offset`

**Получить движение частицы** - Присваивает к переменной значение движения частицы.

```python
x = variable.particle.get_particle_offset(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_offset` (краткая) · `action("set_variable_get_particle_offset", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |

#### `variable.get_particle_amount`

**Получить количество частиц** - Присваивает к переменной значение количества частиц.

```python
x = variable.particle.get_particle_amount(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_amount` (краткая) · `action("set_variable_get_particle_amount", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |

#### `variable.get_particle_material`

**Получить материал частицы** - Присваивает к переменной значение материала частицы.

```python
x = variable.particle.get_particle_material(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_material` (краткая) · `action("set_variable_get_particle_material", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |

#### `variable.get_particle_spread`

**Получить разброс частицы** - Присваивает к переменной значение разброса частицы.

```python
x = variable.particle.get_particle_spread(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_spread` (краткая) · `action("set_variable_get_particle_spread", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |
| `type` | [вариант](../enums.md#enumstype) | Плоскость разброса:<br>`VERTICAL` Вертикальная<br>`HORIZONTAL` Горизонтальная<br>по умолчанию `VERTICAL` |

#### `variable.get_particle_size`

**Получить размер частицы** - Присваивает к переменной значение размера частицы.

```python
x = variable.particle.get_particle_size(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_size` (краткая) · `action("set_variable_get_particle_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |

#### `variable.get_particle_type`

**Получить тип частицы** - Присваивает к переменной значение типа частицы.

```python
x = variable.particle.get_particle_type(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_type` (краткая) · `action("set_variable_get_particle_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |

#### `variable.get_particle_color`

**Получить цвет частицы** - Присваивает к переменной значение цвета частицы.

```python
x = variable.particle.get_particle_color(particle("FLAME"))
```

Другие формы записи: `variable.get_particle_color` (краткая) · `action("set_variable_get_particle_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для получения значения |
| `color_type` | [вариант](../enums.md#enumscolor_type) | Тип цвета:<br>`COLOR` Обычный цвет<br>`TO_COLOR` Цвет перехода<br>по умолчанию `COLOR` |

#### `variable.set_particle_offset`

**Установить движение частицы** - Устанавливает движение частицы и присваивает результат к переменной.

```python
x = variable.particle.set_particle_offset(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_offset` (краткая) · `action("set_variable_set_particle_offset", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `offset` | вектор | Новое движение |

#### `variable.set_particle_amount`

**Установить количество частиц** - Устанавливает количество частиц эффекта частиц (от 0 до 1000) и присваивает результат к переменной.

```python
x = variable.particle.set_particle_amount(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_amount` (краткая) · `action("set_variable_set_particle_amount", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `amount` | число | Новое количество |

#### `variable.set_particle_material`

**Установить материал частицы** - Устанавливает материал частицы и присваивает результат к переменной.

```python
x = variable.particle.set_particle_material(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_material` (краткая) · `action("set_variable_set_particle_material", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `material` | предмет | Новый материал |

#### `variable.set_particle_spread`

**Установить разброс частицы** - Присваивает к переменной значение разброса частицы.

```python
x = variable.particle.set_particle_spread(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_spread` (краткая) · `action("set_variable_set_particle_spread", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `horizontal` | число | Горизонтальная плоскость |
| `vertical` | число | Вертикальная плоскость |

#### `variable.set_particle_size`

**Установить размер частицы** - Устанавливает размер частицы и присваивает результат к переменной.

```python
x = variable.particle.set_particle_size(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_size` (краткая) · `action("set_variable_set_particle_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `size` | число | Новый размер |

#### `variable.set_particle_type`

**Установить тип частицы** - Устанавливает тип частицы и присваивает результат к переменной.

```python
x = variable.particle.set_particle_type(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_type` (краткая) · `action("set_variable_set_particle_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `type` | текст | Новый тип частицы |

#### `variable.set_particle_color`

**Установить цвет частицы** - Устанавливает цвет частицы и присваивает результат к переменной.

```python
x = variable.particle.set_particle_color(particle("FLAME"))
```

Другие формы записи: `variable.set_particle_color` (краткая) · `action("set_variable_set_particle_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `particle` | частица | Частица для изменения |
| `hex_color` | текст | HEX-цвет |
| `color_type` | [вариант](../enums.md#enumscolor_type) | Тип цвета:<br>`COLOR` Обычный цвет<br>`TO_COLOR` Цвет перехода<br>по умолчанию `COLOR` |

### Действия над ячейками

Загрузка, сохранение и выгрузка ячеек хранилищ.

#### `variable.cell_unload_all`

**Выгрузить все ячейки** - Сохраняет все загруженные ячейки этого мира и выгружает их, снимая блокировки.

- Если часть ячеек выгрузить не удалось, в статус записывается первая ошибка, а эти ячейки остаются загруженными.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
x = variable.cell.cell_unload_all()
```

Другие формы записи: `variable.cell_unload_all` (краткая) · `action("set_variable_cell_unload_all", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |

#### `variable.cell_unload`

**Выгрузить ячейку** - Сохраняет переменные в ячейку и выгружает её, снимая блокировку.

- Ячейка должна быть загружена этим миром.
- Если переменные не указаны, сохраняются переменные, загруженные в ячейку.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
x = variable.cell.cell_unload(cell("ячейка"))
```

Другие формы записи: `variable.cell_unload` (краткая) · `action("set_variable_cell_unload", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `cell` | ячейка | Ячейка |
| `variables` | переменная, до 35 | Переменные для сохранения |
| `mode` | [вариант](../enums.md#enumsmode) | Режим:<br>`APPEND` Заменить только указанные<br>`REPLACE` Очистить и заменить<br>по умолчанию `APPEND` |

#### `variable.cell_load_all`

**Загрузить все переменные ячейки** - Загружает все переменные ячейки в переменные выбранного типа.

- Ячейка запоминает загруженные игровые и сохранённые переменные, чтобы потом сохранить их.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
x = variable.cell.cell_load_all(cell("ячейка"))
```

Другие формы записи: `variable.cell_load_all` (краткая) · `action("set_variable_cell_load_all", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `cell` | ячейка | Ячейка |
| `scope` | [вариант](../enums.md#enumsscope) | Тип переменных:<br>`GAME` Игровые<br>`SAVE` Сохранённые<br>`LOCAL` Локальные<br>`LINE` Строчные<br>по умолчанию `GAME` |
| `lock` | [вариант](../enums.md#enumslock) | Заблокировать ячейку:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.cell_load`

**Загрузить ячейку** - Загружает указанные переменные из ячейки.

- Ячейка запоминает загруженные игровые и сохранённые переменные, чтобы потом сохранить их.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
status, variables = variable.cell.cell_load(cell("ячейка"))
```

Другие формы записи: `variable.cell_load` (краткая) · `action("set_variable_cell_load", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `cell` | ячейка | Ячейка |
| `variables` | результат: переменная, до 35 | Переменные для загрузки |
| `lock` | [вариант](../enums.md#enumslock) | Заблокировать ячейку:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.cell_get_variables`

**Получить переменные ячейки** - Получает все переменные ячейки в виде словаря, где ключ - имя переменной, а значение - её значение.

- Ячейка не загружается и не блокируется.
- Коды статуса: success - успешно; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
status, x2 = variable.cell.cell_get_variables(cell("ячейка"))
```

Другие формы записи: `variable.cell_get_variables` (краткая) · `action("set_variable_cell_get_variables", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `variable` | результат: переменная | Переменная для присвоения |
| `cell` | ячейка | Ячейка |

#### `variable.cell_save`

**Сохранить ячейку** - Сохраняет переменные в ячейку.

- Не снимает блокировку, для этого используйте "Выгрузить ячейку".
- Ячейка должна быть загружена этим миром.
- Если переменные не указаны, сохраняются переменные, загруженные в ячейку.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
x = variable.cell.cell_save(cell("ячейка"))
```

Другие формы записи: `variable.cell_save` (краткая) · `action("set_variable_cell_save", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `cell` | ячейка | Ячейка |
| `variables` | переменная, до 35 | Переменные для сохранения |
| `mode` | [вариант](../enums.md#enumsmode) | Режим:<br>`APPEND` Заменить только указанные<br>`REPLACE` Очистить и заменить<br>по умолчанию `APPEND` |

#### `variable.cell_delete`

**Удалить из ячейки** - Удаляет указанные переменные из ячейки.

- Если переменные не указаны, ячейка удаляется целиком.
- Коды статуса: success - успешно; active_lock - ячейка заблокирована другим миром; throttled - слишком частые запросы; internal - внутренняя ошибка.

```python
x = variable.cell.cell_delete(cell("ячейка"))
```

Другие формы записи: `variable.cell_delete` (краткая) · `action("set_variable_cell_delete", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `status` | результат: переменная | Статус выполнения |
| `cell` | ячейка | Ячейка |
| `variables` | переменная, до 35 | Переменные для удаления |

### Операции над местоположениями

Различные операции над местоположениями.

#### `variable.face_location`

**Направить местоположение** - Поворачивает местоположение в сторону другого местоположения и присваивает результат к переменной.

```python
x = variable.location.face_location(location(0, 64, 0))
```

Другие формы записи: `variable.face_location` (краткая) · `action("set_variable_face_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположения для установки |
| `target` | местоположение | Целевое местоположение |

#### `variable.clamp_location`

**Ограничить местоположение** - Проверяет, находится ли местоположение внутри региона, и если нет, устанавливает ближайшее к нему местоположение в регионе.

```python
x = variable.location.clamp_location(location(0, 64, 0))
```

Другие формы записи: `variable.clamp_location` (краткая) · `action("set_variable_clamp_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение |
| `corner_1` | местоположение | Первый угол региона |
| `corner_2` | местоположение | Второй угол региона |
| `coordinates_mode` | [вариант](../enums.md#enumscoordinates_mode) | Тип координат:<br>`XYZ` Все координаты<br>`XZ` Координаты X и Z<br>`Y` Координата Y<br>по умолчанию `XYZ` |

#### `variable.align_location`

**Округлить местоположение** - Округляет местоположение к центру или углу блока и присваивает результат к переменной.

```python
x = variable.location.align_location(location(0, 64, 0))
```

Другие формы записи: `variable.align_location` (краткая) · `action("set_variable_align_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение |
| `rotation_mode` | [вариант](../enums.md#enumsrotation_mode) | Сохранение поворота:<br>`KEEP` Включить<br>`REMOVE` Выключить<br>по умолчанию `KEEP` |
| `coordinates_mode` | [вариант](../enums.md#enumscoordinates_mode) | Тип координаты:<br>`ALL` Все координаты<br>`X_Z` Координаты X и Z<br>`Y` Координата Y<br>по умолчанию `ALL` |
| `align_mode` | [вариант](../enums.md#enumsalign_mode) | Режим округления:<br>`BLOCK_CENTER` К центру блока<br>`CORNER` К углу блока<br>по умолчанию `BLOCK_CENTER` |

#### `variable.find_nearest_location`

**Получить ближайшее местоположение** - Ищет среди перечисленных местоположений ближайшее или самое дальнее от указанного и присваивает результат к переменной.

```python
x = variable.location.find_nearest_location(location(0, 64, 0))
```

Другие формы записи: `variable.find_nearest_location` (краткая) · `action("set_variable_find_nearest_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение |
| `locations` | местоположение, до 21 | Местоположения для поиска |
| `distance_type` | [вариант](../enums.md#enumsdistance_type) | Тип расстояния:<br>`XYZ` В объёме<br>`XZ` В плоскости<br>`Y` По высоте (Y)<br>по умолчанию `XYZ` |
| `compare_mode` | [вариант](../enums.md#enumscompare_mode) | Тип сравнения:<br>`NEAREST` По близости<br>`FARTHEST` По дальности<br>по умолчанию `NEAREST` |

#### `variable.get_all_coordinates`

**Получить все координаты местоположения** - Получает значение всех координат с местоположения и присваивает их в переменные.

```python
x, y, z, yaw, pitch = variable.location.get_all_coordinates(location(0, 64, 0))
```

Другие формы записи: `variable.get_all_coordinates` (краткая) · `action("set_variable_get_all_coordinates", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение для получения |
| `x` | результат: переменная | Координата X |
| `y` | результат: переменная | Координата Y |
| `z` | результат: переменная | Координата Z |
| `yaw` | результат: переменная | Горизонтальный поворот |
| `pitch` | результат: переменная | Вертикальный поворот |

#### `variable.get_coordinate`

**Получить координату местоположения** - Получает значение выбранной координаты или угла поворота местоположения и присваивает результат к переменной.

```python
x = variable.location.get_coordinate(location(0, 64, 0))
```

Другие формы записи: `variable.get_coordinate` (краткая) · `action("set_variable_get_coordinate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения значения |
| `type` | [вариант](../enums.md#enumstype) | Тип координаты:<br>`X` Ось X<br>`Y` Ось Y<br>`Z` Ось Z<br>`YAW` Горизонтальный поворот<br>`PITCH` Вертикальный поворот<br>по умолчанию `X` |

#### `variable.get_location_direction`

**Получить направление местоположения** - Присваивает к переменной направление местоположения.

```python
x = variable.location.get_location_direction(location(0, 64, 0))
```

Другие формы записи: `variable.get_location_direction` (краткая) · `action("set_variable_get_location_direction", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения |

#### `variable.location_relative`

**Получить относительное местоположение** - Устанавливает местоположение относительно стороны блока на определённом расстоянии и присваивает результат к переменной.

```python
x = variable.location.location_relative(location(0, 64, 0))
```

Другие формы записи: `variable.location_relative` (краткая) · `action("set_variable_location_relative", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Относительное местоположение |
| `distance` | число | Расстояние |
| `block_face` | [вариант](../enums.md#enumsblock_face) | Сторона блока:<br>`NORTH` Север<br>`EAST` Восток<br>`SOUTH` Юг<br>`WEST` Запад<br>`UP` Верх<br>`DOWN` Низ<br>`NORTH_EAST` Северо-восток<br>`NORTH_WEST` Северо-запад<br>`SOUTH_EAST` Юго-восток<br>`SOUTH_WEST` Юго-запад<br>по умолчанию `NORTH` |

#### `variable.locations_distance`

**Получить расстояние между местоположениями** - Получает расстояние между двумя местоположениями в блоках и присваивает результат к переменной.

```python
x = variable.location.locations_distance(location(0, 64, 0))
```

Другие формы записи: `variable.locations_distance` (краткая) · `action("set_variable_locations_distance", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location_1` | местоположение | Первое местоположение |
| `location_2` | местоположение | Второе местоположение |
| `type` | [вариант](../enums.md#enumstype) | Тип расстояния:<br>`THREE_D` В объёме<br>`TWO_D` В плоскости<br>`ALTITUDE` По высоте (Y)<br>`SQUARED_3D` Квадрат расстояния в объёме (x²+y²+z²)<br>`SQUARED_2D` Квадрат расстояния в плоскости (x²+z²)<br>по умолчанию `THREE_D` |

#### `variable.random_location`

**Получить случайное местоположение** - Получает случайное местоположение в регионе между двумя углами и присваивает результат к переменной. Поворот берётся из первого угла.

```python
x = variable.location.random_location(location(0, 64, 0))
```

Другие формы записи: `variable.random_location` (краткая) · `action("set_variable_random_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location_1` | местоположение | Первый угол региона |
| `location_2` | местоположение | Второй угол региона |
| `integer` | [вариант](../enums.md#enumsinteger) | Округление до целых координат:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `variable.center_location`

**Получить центр местоположений** - Находит местоположение, равное центру между несколькими местоположениями, и присваивает результат к переменной.

```python
x = variable.location.center_location(location(0, 64, 0), location(0, 64, 0))
```

Другие формы записи: `variable.center_location` (краткая) · `action("set_variable_center_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `locations` | местоположение, до 21 | Местоположения для установки |

#### `variable.shift_all_coordinates`

**Сдвинуть все координаты местоположения** - Сдвигает все координаты местоположения на определённые значения.

```python
x = variable.location.shift_all_coordinates(location(0, 64, 0))
```

Другие формы записи: `variable.shift_all_coordinates` (краткая) · `action("set_variable_shift_all_coordinates", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для сдвига |
| `x` | число | Сдвиг по оси X |
| `y` | число | Сдвиг по оси Y |
| `z` | число | Сдвиг по оси Z |
| `yaw` | число | Сдвиг горизонтального поворота |
| `pitch` | число | Сдвиг вертикального поворота |

#### `variable.shift_coordinate`

**Сдвинуть координату местоположения** - Сдвигает координату местоположения на определённое значение.

```python
x = variable.location.shift_coordinate(location(0, 64, 0))
```

Другие формы записи: `variable.shift_coordinate` (краткая) · `action("set_variable_shift_coordinate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для сдвига |
| `distance` | число | Значение сдвига |
| `type` | [вариант](../enums.md#enumstype) | Тип координаты:<br>`X` X<br>`Y` Y<br>`Z` Z<br>`PITCH` Горизонтальный поворот<br>`YAW` Вертикальный поворот<br>по умолчанию `X` |

#### `variable.shift_location_in_direction`

**Сдвинуть местоположение в направлении** - Сдвигает местоположение в определённом направлении на определённое значение.

```python
x = variable.location.shift_location_in_direction(location(0, 64, 0))
```

Другие формы записи: `variable.shift_location_in_direction` (краткая) · `action("set_variable_shift_location_in_direction", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для сдвига |
| `shift` | число | Значение сдвига |
| `direction` | [вариант](../enums.md#enumsdirection) | Направление:<br>`FORWARD` Вперёд/Назад<br>`UPWARD` Вверх/Вниз<br>`SIDEWAYS` Вправо/Влево<br>по умолчанию `FORWARD` |

#### `variable.shift_location_on_vector`

**Сдвинуть местоположение по вектору** - Сдвигает указанное местоположение по вектору и присваивает результат к переменной.

```python
x = variable.location.shift_location_on_vector(location(0, 64, 0))
```

Другие формы записи: `variable.shift_location_on_vector` (краткая) · `action("set_variable_shift_location_on_vector", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для сдвига |
| `vector` | вектор | Вектор сдвига |
| `length` | число | Расстояние сдвига |

#### `variable.shift_location_towards_location`

**Сместить местоположение в сторону местоположения** - Сдвигает местоположение в сторону другого местоположения на указанное расстояние и присваивает результат к переменной.

```python
x = variable.location.shift_location_towards_location(location(0, 64, 0))
```

Другие формы записи: `variable.shift_location_towards_location` (краткая) · `action("set_variable_shift_location_towards_location", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location_from` | местоположение | Местоположение для сдвига |
| `location_to` | местоположение | К какому местоположению смещать |
| `distance` | число | На сколько смещать местоположение |

#### `variable.set_all_coordinates`

**Создать местоположение** - Создаёт местоположение из указанных координат.

```python
x = variable.location.set_all_coordinates(1)
```

Другие формы записи: `variable.set_all_coordinates` (краткая) · `action("set_variable_set_all_coordinates", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `x` | число | Координата X |
| `y` | число | Координата Y |
| `z` | число | Координата Z |
| `yaw` | число | Горизонтальный поворот |
| `pitch` | число | Вертикальный поворот |

#### `variable.set_coordinate`

**Установить координату местоположения** - Устанавливает значение выбранной координаты или угла поворота местоположения и присваивает результат к переменной.

```python
x = variable.location.set_coordinate(location(0, 64, 0))
```

Другие формы записи: `variable.set_coordinate` (краткая) · `action("set_variable_set_coordinate", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для установки |
| `coordinate` | число | Значение координаты |
| `type` | [вариант](../enums.md#enumstype) | Тип координаты:<br>`X` Ось X<br>`Y` Ось Y<br>`Z` Ось Z<br>`YAW` Горизонтальный поворот<br>`PITCH` Вертикальный поворот<br>по умолчанию `X` |

#### `variable.set_location_direction`

**Установить направление местоположения** - Устанавливает направление местоположения и присваивает результат к переменной.

```python
x = variable.location.set_location_direction(location(0, 64, 0))
```

Другие формы записи: `variable.set_location_direction` (краткая) · `action("set_variable_set_location_direction", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для установки |
| `vector` | вектор | Вектор направления |

### Операции над предметами

Различные операции над предметами.

#### `variable.set_item_attribute`

**Добавить атрибут предмету** - Добавляет определённый атрибут предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_attribute(item("stone"))
```

Другие формы записи: `variable.set_item_attribute` (краткая) · `action("set_variable_set_item_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `amount` | число | Значение атрибута |
| `name` | текст | Имя атрибута |
| `attribute` | [вариант](../enums.md#enumsattribute) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби (zombie.spawn_reinforcements)<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние улавливания локатором<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |
| `slot` | [вариант](../enums.md#enumsslot) | Слот атрибута:<br>`ALL` Все<br>`MAIN_HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>`HAND` Любая рука<br>`BOOTS` Ботинки<br>`LEGGINGS` Поножи<br>`CHEST` Нагрудник<br>`HEAD` Шлем<br>`ARMOR` Любая броня<br>`BODY` Тело (работает не со всеми сущностями)<br>по умолчанию `ALL` |
| `operation` | [вариант](../enums.md#enumsoperation) | Операция атрибута:<br>`ADD_NUMBER` Количество (amount)<br>`ADD_SCALAR` Процент (percentage)<br>`MULTIPLY_SCALAR_1` Произведение (multiplicative)<br>по умолчанию `ADD_NUMBER` |

#### `variable.add_item_enchantment`

**Добавить зачарование предмету** - Добавляет зачарование предмету и присваивает результат к переменной.

```python
x = variable.item.add_item_enchantment(item("stone"))
```

Другие формы записи: `variable.add_item_enchantment` (краткая) · `action("set_variable_add_item_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment` | текст | ID зачарования |
| `level` | число | Уровень зачарования |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарования:<br>`NORMAL` Нормальный<br>`STORED` Хранящийся<br>`BOTH` Оба типа<br>по умолчанию `NORMAL` |

#### `variable.add_item_potion_effects`

**Добавить эффекты зелий предмету** - Устанавливает эффекты зелий предмету и присваивает результат к переменной.

```python
x = variable.item.add_item_potion_effects(item("stone"))
```

Другие формы записи: `variable.add_item_potion_effects` (краткая) · `action("set_variable_add_item_potion_effects", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `potions` | зелье, до 18 | Эффекты зелий |
| `overwrite` | [вариант](../enums.md#enumsoverwrite) | Перезаписывать существующие эффекты:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `show_icon` | [вариант](../enums.md#enumsshow_icon) | Показывать иконку эффекта:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `particle_mode` | [вариант](../enums.md#enumsparticle_mode) | Показывать частицы:<br>`REGULAR` Да<br>`AMBIENT` Прозрачными<br>`NONE` Нет<br>по умолчанию `REGULAR` |

#### `variable.edit_item_custom_model_data`

**Изменить данные модели предмета** - Изменяет список данных модели предмета (CustomModelData) выбранного типа и присваивает результат к переменной.

```python
x = variable.item.edit_item_custom_model_data(item("stone"))
```

Другие формы записи: `variable.edit_item_custom_model_data` (краткая) · `action("set_variable_edit_item_custom_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `data` | любое, до 21 | Данные |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип данных:<br>`FLOATS` Плавающие значения (floats)<br>`BOOLEANS` Булевые значения (booleans)<br>`STRINGS` Строковые значения (strings)<br>`COLORS` Список цветов (colors)<br>по умолчанию `FLOATS` |
| `setup_mode` | [вариант](../enums.md#enumssetup_mode) | Действие:<br>`SET` Установка<br>`ADD` Добавление<br>`REMOVE_ALL` Удалить все<br>`REMOVE_FIRST` Удалить первую запись<br>`REMOVE_LAST` Удалить последнюю запись<br>по умолчанию `SET` |

#### `variable.set_bundle_items`

**Изменить содержимое мешка** - Изменяет содержимое мешка и присваивает результат к переменной.

```python
x = variable.item.set_bundle_items(item("stone"))
```

Другие формы записи: `variable.set_bundle_items` (краткая) · `action("set_variable_set_bundle_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `bundle` | предмет | Мешок |
| `items` | предмет, до 21 | Предметы для изменения |
| `setting_mode` | [вариант](../enums.md#enumssetting_mode) | Тип изменения:<br>`ADD` Добавить<br>`SET` Установить<br>`REMOVE` Удалить<br>по умолчанию `ADD` |

#### `variable.set_item_glint_override`

**Переопределить свечение предмета** - Переопределяет свечение предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_glint_override(item("stone"))
```

Другие формы записи: `variable.set_item_glint_override` (краткая) · `action("set_variable_set_item_glint_override", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `glowing` | [вариант](../enums.md#enumsglowing) | Свечение:<br>`NOT_SET` По умолчанию<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `TRUE` |

#### `variable.get_item_nbt_tags`

**Получить NBT-данные предмета** - Присваивает к переменной данные об указанном предмете.

```python
x = variable.item.get_item_nbt_tags(item("stone"))
```

Другие формы записи: `variable.get_item_nbt_tags` (краткая) · `action("set_variable_get_item_nbt_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `fetch_mode` | [вариант](../enums.md#enumsfetch_mode) | Тип данных:<br>`ALL` Все<br>`CUSTOM_DATA` Кастомные теги<br>по умолчанию `CUSTOM_DATA` |

#### `variable.get_item_attribute`

**Получить атрибут предмета** - Получает модификаторы указанного атрибута предмета в виде словаря "ID модификатора - значение" и присваивает результат к переменной.

```python
x = variable.item.get_item_attribute(item("stone"))
```

Другие формы записи: `variable.get_item_attribute` (краткая) · `action("set_variable_get_item_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `name` | текст | ID модификатора |
| `attribute` | [вариант](../enums.md#enumsattribute) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби (zombie.spawn_reinforcements)<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние передачи сигнала локатором<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |
| `slot` | [вариант](../enums.md#enumsslot) | Слот атрибута:<br>`ALL` Все<br>`MAIN_HAND` Основная рука<br>`OFF_HAND` Второстепенная рука<br>`HAND` Любая рука<br>`BOOTS` Ботинки<br>`LEGGINGS` Поножи<br>`CHEST` Нагрудник<br>`HEAD` Шлем<br>`ARMOR` Любая броня<br>`BODY` Тело (работает не со всеми сущностями)<br>по умолчанию `ALL` |

#### `variable.get_item_destroyable_blocks`

**Получить блоки для ломания предметом** - Получает блоки, которые может ломать предмет, и присваивает результат к переменной.

```python
x = variable.item.get_item_destroyable_blocks(item("stone"))
```

Другие формы записи: `variable.get_item_destroyable_blocks` (краткая) · `action("set_variable_get_item_destroyable_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_placeable_blocks`

**Получить блоки для установки предмета** - Получает блоки, на которые может быть установлен предмет, и присваивает результат к переменной.

```python
x = variable.item.get_item_placeable_blocks(item("stone"))
```

Другие формы записи: `variable.get_item_placeable_blocks` (краткая) · `action("set_variable_get_item_placeable_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_blocks_by_tag`

**Получить блоки по Minecraft-тегу** - Получает блоки по Minecraft-тегу (например, "mineable/shovel") и присваивает результат к переменной.

```python
x = variable.item.get_blocks_by_tag("Привет")
```

Другие формы записи: `variable.get_blocks_by_tag` (краткая) · `action("set_variable_get_blocks_by_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `namespace` | текст | Minecraft-тег |
| `result_type` | [вариант](../enums.md#enumsresult_type) | Тип результата:<br>`ID` ID блока<br>`TRANSLATION_KEY` Переводимое название блока<br>`ITEM` Предмет блока<br>по умолчанию `ITEM` |

#### `variable.get_player_head_owner`

**Получить владельца головы** - Получает имя, UUID или значение текстуры скина владельца головы и присваивает результат к переменной.

```python
x = variable.item.get_player_head_owner(item("stone"))
```

Другие формы записи: `variable.get_player_head_owner` (краткая) · `action("set_variable_get_player_head_owner", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `head` | предмет | Голова игрока |
| `return_value` | [вариант](../enums.md#enumsreturn_value) | Возвращаемое значение:<br>`NAME` Имя владельца<br>`UUID` UUID владельца<br>`VALUE` Параметр value скина<br>по умолчанию `NAME` |

#### `variable.get_player_head`

**Получить голову игрока** - Получает голову игрока в виде предмета и присваивает результат к переменной.

```python
x = variable.item.get_player_head("Привет")
```

Другие формы записи: `variable.get_player_head` (краткая) · `action("set_variable_get_player_head", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `name_or_uuid` | текст | Значение |
| `receive_type` | [вариант](../enums.md#enumsreceive_type) | Тип значения:<br>`NAME_OR_UUID` Имя или UUID игрока<br>`VALUE` Параметр value скина<br>по умолчанию `NAME_OR_UUID` |

#### `variable.get_item_swing_animation`

**Получить данные анимации замаха** - Получает данные анимации замаха указанного предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_swing_animation(item("stone"))
```

Другие формы записи: `variable.get_item_swing_animation` (краткая) · `action("set_variable_get_item_swing_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `property` | [вариант](../enums.md#enumsproperty) | Вид данных:<br>`DURATION` Длительность анимации<br>`ANIMATION` Анимация<br>по умолчанию `DURATION` |

#### `variable.obtain_item_custom_model_data`

**Получить данные модели предмета** - Получает список данных модели предмета (CustomModelData) выбранного типа и присваивает результат к переменной.

```python
x = variable.item.obtain_item_custom_model_data(item("stone"))
```

Другие формы записи: `variable.obtain_item_custom_model_data` (краткая) · `action("set_variable_obtain_item_custom_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип данных:<br>`FLOATS` Плавающие значения (floats)<br>`BOOLEANS` Булевые значения (booleans)<br>`STRINGS` Строковые значения (strings)<br>`COLORS` Список цветов (colors)<br>по умолчанию `FLOATS` |

#### `variable.get_item_enchantment`

**Получить зачарование предмета** - Получает уровень указанного зачарования предмета и присваивает результат к переменной. Если такого зачарования нет, присваивает 0.

```python
x = variable.item.get_item_enchantment(item("stone"))
```

Другие формы записи: `variable.get_item_enchantment` (краткая) · `action("set_variable_get_item_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment` | текст | ID зачарования |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарования:<br>`NORMAL` Нормальный<br>`STORED` Хранящийся<br>`BOTH` Любое<br>по умолчанию `NORMAL` |

#### `variable.get_item_enchantments`

**Получить зачарования предмета** - Присваивает к переменной словарь зачарований и их уровней предмета.

```python
x = variable.item.get_item_enchantments(item("stone"))
```

Другие формы записи: `variable.get_item_enchantments` (краткая) · `action("set_variable_get_item_enchantments", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарований:<br>`NORMAL` Нормальные<br>`STORED` Хранящиеся<br>`BOTH` Все типы<br>по умолчанию `NORMAL` |

#### `variable.get_item_break_sound`

**Получить звук ломания предмета** - Получает звук, воспроизводимый при поломке указанного предмета, и присваивает результат к переменной.

```python
x = variable.item.get_item_break_sound(item("stone"))
```

Другие формы записи: `variable.get_item_break_sound` (краткая) · `action("set_variable_get_item_break_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_food_properties`

**Получить значение компонента еды предмета** - Получает значение компонента еды предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_food_properties(item("stone"))
```

Другие формы записи: `variable.get_item_food_properties` (краткая) · `action("set_variable_get_item_food_properties", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `property` | [вариант](../enums.md#enumsproperty) | Значение:<br>`NUTRITION` Питательность<br>`SATURATION` Насыщение<br>по умолчанию `NUTRITION` |

#### `variable.get_item_weapon`

**Получить значение компонента оружия предмета** - Получает значение компонента оружия предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_weapon(item("stone"))
```

Другие формы записи: `variable.get_item_weapon` (краткая) · `action("set_variable_get_item_weapon", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `property` | [вариант](../enums.md#enumsproperty) | Значение:<br>`ITEM_DAMAGE_PER_ATTACK` Потеря прочности за атаку<br>`DISABLE_BLOCKING` Задержка щита после удара<br>по умолчанию `ITEM_DAMAGE_PER_ATTACK` |

#### `variable.get_item_name`

**Получить имя предмета** - Присваивает к переменной отображаемое имя предмета.

```python
x = variable.item.get_item_name(item("stone"))
```

Другие формы записи: `variable.get_item_name` (краткая) · `action("set_variable_get_item_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_custom_tags`

**Получить кастомные теги предмета** - Присваивает к переменной словарь кастомных тегов предмета.

```python
x = variable.item.get_item_custom_tags(item("stone"))
```

Другие формы записи: `variable.get_item_custom_tags` (краткая) · `action("set_variable_get_item_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_custom_tag`

**Получить кастомный тег предмета** - Присваивает к переменной значение кастомного тега предмета.

```python
x = variable.item.get_item_custom_tag(item("stone"))
```

Другие формы записи: `variable.get_item_custom_tag` (краткая) · `action("set_variable_get_item_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `tag_name` | текст | Имя тега |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_item_amount`

**Получить количество предметов** - Присваивает к переменной количество предметов в стаке.

```python
x = variable.item.get_item_amount(item("stone"))
```

Другие формы записи: `variable.get_item_amount` (краткая) · `action("set_variable_get_item_amount", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_component`

**Получить компонент предмета** - Получает значение компонента предмета в виде текста (SNBT) и присваивает результат к переменной.

```python
x = variable.item.get_item_component(item("stone"))
```

Другие формы записи: `variable.get_item_component` (краткая) · `action("set_variable_get_item_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `component` | текст | Ключ компонента |

#### `variable.get_item_max_stack_size`

**Получить максимальное количество предметов** - Присваивает к переменной максимально возможное количество предметов в стаке.

```python
x = variable.item.get_item_max_stack_size(item("stone"))
```

Другие формы записи: `variable.get_item_max_stack_size` (краткая) · `action("set_variable_get_item_max_stack_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_compass_lodestone`

**Получить местоположение магнетита** - Получает с намагниченного компаса местоположение магнетита и присваивает результат к переменной.

```python
x = variable.item.get_compass_lodestone(item("stone"))
```

Другие формы записи: `variable.get_compass_lodestone` (краткая) · `action("set_variable_get_compass_lodestone", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Намагниченный компас |

#### `variable.get_item_minimum_attack_charge`

**Получить минимальный заряд атаки** - Получает минимальный заряд предмета, необходимый для атаки, и присваивает результат к переменной.

```python
x = variable.item.get_item_minimum_attack_charge(item("stone"))
```

Другие формы записи: `variable.get_item_minimum_attack_charge` (краткая) · `action("set_variable_get_item_minimum_attack_charge", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_model_data`

**Получить модель предмета** - Получает модель указанного предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_model_data(item("stone"))
```

Другие формы записи: `variable.get_item_model_data` (краткая) · `action("set_variable_get_item_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_lore`

**Получить описание предмета** - Присваивает к переменной текст описания предмета.

```python
x = variable.item.get_item_lore(item("stone"))
```

Другие формы записи: `variable.get_item_lore` (краткая) · `action("set_variable_get_item_lore", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_effective_name`

**Получить отображаемое в инвентаре имя предмета** - Получает имя предмета в том виде, в котором оно отображается в инвентаре, и присваивает результат к переменной.

- Возвращаемый текст создаётся из нескольких частей, которые влияют на отображаемое имя, в том числе из редкости и переводимого имени предмета.

```python
x = variable.item.get_item_effective_name(item("stone"))
```

Другие формы записи: `variable.get_item_effective_name` (краткая) · `action("set_variable_get_item_effective_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_use_remainder`

**Получить превращение предмета** - Получает предмет, в который превратится указанный предмет после использования и присваивает результат к переменной.

```python
x = variable.item.get_item_use_remainder(item("stone"))
```

Другие формы записи: `variable.get_item_use_remainder` (краткая) · `action("set_variable_get_item_use_remainder", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_items_by_tag`

**Получить предметы по Minecraft-тегу** - Получает предметы по Minecraft-тегу (например, "swords") и присваивает результат к переменной.

```python
x = variable.item.get_items_by_tag("Привет")
```

Другие формы записи: `variable.get_items_by_tag` (краткая) · `action("set_variable_get_items_by_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `namespace` | текст | Minecraft-тег |
| `result_type` | [вариант](../enums.md#enumsresult_type) | Тип результата:<br>`ID` ID предмета<br>`TRANSLATION_KEY` Переводимое название предмета<br>`ITEM` Предмет<br>по умолчанию `ITEM` |

#### `variable.get_item_durability`

**Получить прочность предмета** - Присваивает к переменной прочность указанного предмета.

```python
x = variable.item.get_item_durability(item("stone"))
```

Другие формы записи: `variable.get_item_durability` (краткая) · `action("set_variable_get_item_durability", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `durability_type` | [вариант](../enums.md#enumsdurability_type) | Тип прочности:<br>`DAMAGE` Потраченная прочность<br>`DAMAGE_PERCENTAGE` Процент потраченной прочности<br>`REMAINING` Оставшаяся прочность<br>`REMAINING_PERCENTAGE` Остаточный процент прочности<br>`MAXIMUM` Максимальная прочность<br>по умолчанию `DAMAGE` |

#### `variable.get_item_attack_range`

**Получить радиус атаки** - Получает выбранный параметр радиуса атаки предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_attack_range(item("stone"))
```

Другие формы записи: `variable.get_item_attack_range` (краткая) · `action("set_variable_get_item_attack_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `property` | [вариант](../enums.md#enumsproperty) | Вид данных:<br>`MIN_RANGE` Минимальный радиус<br>`MAX_RANGE` Максимальный радиус<br>`MIN_CREATIVE_RANGE` Минимальный радиус в творческом режиме<br>`MAX_CREATIVE_RANGE` Максимальный радиус в творческом режиме<br>`HITBOX_MARGIN` Смещение хитбокса<br>`MOB_FACTORY` Множитель радиуса для мобов<br>по умолчанию `MIN_RANGE` |

#### `variable.get_item_rarity`

**Получить редкость предмета** - Получает редкость предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_rarity(item("stone"))
```

Другие формы записи: `variable.get_item_rarity` (краткая) · `action("set_variable_get_item_rarity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_block_material_property`

**Получить свойство блока** - Получает определённое свойство блока и присваивает результат к переменной.

```python
x = variable.item.get_block_material_property(block("minecraft:stone"))
```

Другие формы записи: `variable.get_block_material_property` (краткая) · `action("set_variable_get_block_material_property", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `block` | блок | Блок для получения |
| `property` | [вариант](../enums.md#enumsproperty) | Свойство:<br>`HARDNESS` Прочность<br>`BLAST_RESISTANCE` Устойчивость к взрыву<br>`SLIPPERINESS` Скользкость<br>по умолчанию `HARDNESS` |

#### `variable.get_bundle_items`

**Получить содержимое мешка** - Получает список предметов в мешке и присваивает результат к переменной.

```python
x = variable.item.get_bundle_items(item("stone"))
```

Другие формы записи: `variable.get_bundle_items` (краткая) · `action("set_variable_get_bundle_items", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `bundle` | предмет | Мешок |

#### `variable.get_item_contents`

**Получить содержимое предмета** - Получает содержимое указанного предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_contents(item("stone"))
```

Другие формы записи: `variable.get_item_contents` (краткая) · `action("set_variable_get_item_contents", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_sprite`

**Получить спрайт предмета** - Получает спрайт указанного предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_sprite(item("stone"))
```

Другие формы записи: `variable.get_item_sprite` (краткая) · `action("set_variable_get_item_sprite", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_tooltip_style`

**Получить стиль всплывающей подсказки предмета** - Получает стиль всплывающей подсказки предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_tooltip_style(item("stone"))
```

Другие формы записи: `variable.get_item_tooltip_style` (краткая) · `action("set_variable_get_item_tooltip_style", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_lore_line`

**Получить строку описания предмета** - Присваивает к переменной строку описания предмета.

```python
x = variable.item.get_item_lore_line(item("stone"))
```

Другие формы записи: `variable.get_item_lore_line` (краткая) · `action("set_variable_get_item_lore_line", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `line` | число | Номер строки |

#### `variable.get_book_text`

**Получить текст книги** - Присваивает к переменной значение текста книги на определённой странице.

```python
x = variable.item.get_book_text(item("stone"))
```

Другие формы записи: `variable.get_book_text` (краткая) · `action("set_variable_get_book_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `book` | предмет | Книга для получения значения |
| `page` | число | Номер страницы |

#### `variable.get_item_type`

**Получить тип предмета** - Присваивает к переменной тип предмета в выбранном виде (ID, название или предмет).

```python
x = variable.item.get_item_type(item("stone"))
```

Другие формы записи: `variable.get_item_type` (краткая) · `action("set_variable_get_item_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `type` | предмет | Предмет |
| `value` | [вариант](../enums.md#enumsvalue) | Вид результата:<br>`ID` ID предмета<br>`NAME` Имя предмета<br>`ITEM` Предмет<br>по умолчанию `ID` |

#### `variable.get_item_color`

**Получить цвет предмета** - Присваивает к переменной значение цвета предмета.

- Работает с: Заполненными картами, Кожаной бронёй, Зельями, Стрелами с эффектом

```python
x = variable.item.get_item_color(item("stone"))
```

Другие формы записи: `variable.get_item_color` (краткая) · `action("set_variable_get_item_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_item_potion_effects`

**Получить эффекты зелий из предмета** - Получает эффекты зелий из предмета и присваивает результат к переменной.

```python
x = variable.item.get_item_potion_effects(item("stone"))
```

Другие формы записи: `variable.get_item_potion_effects` (краткая) · `action("set_variable_get_item_potion_effects", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.set_item_hidden_tooltip`

**Скрыть всплывающую подсказку предмета** - Скрывает или снова показывает всплывающую подсказку предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_hidden_tooltip(item("stone"))
```

Другие формы записи: `variable.set_item_hidden_tooltip` (краткая) · `action("set_variable_set_item_hidden_tooltip", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `tooltip_hidden` | [вариант](../enums.md#enumstooltip_hidden) | Скрытие всплывающей подсказки:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `variable.hide_item_components`

**Скрыть компоненты предмета** - Скрывает указанные компоненты из подсказки предмета и присваивает результат к переменной.

```python
x = variable.item.hide_item_components(item("stone"))
```

Другие формы записи: `variable.hide_item_components` (краткая) · `action("set_variable_hide_item_components", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `components` | текст, до 21 | Ключи компонентов |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`SET` Установка<br>`ADD` Добавление<br>`REMOVE` Удаление<br>по умолчанию `SET` |

#### `variable.remove_item_attribute`

**Удалить атрибут предмета** - Удаляет атрибут у предмета и присваивает результат к переменной.

```python
x = variable.item.remove_item_attribute(item("stone"))
```

Другие формы записи: `variable.remove_item_attribute` (краткая) · `action("set_variable_remove_item_attribute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `name_or_uuid` | текст | Имя атрибута |
| `attribute` | [вариант](../enums.md#enumsattribute) | Тип атрибута:<br>`GENERIC_MAX_HEALTH` Максимальное здоровье (generic.max_health)<br>`GENERIC_MAX_ABSORPTION` Максимальное поглощение (generic.max_absorption)<br>`GENERIC_FOLLOW_RANGE` Расстояние следования (generic.follow_range)<br>`GENERIC_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию (generic.knockback_resistance)<br>`GENERIC_MOVEMENT_SPEED` Скорость передвижения (generic.movement_speed)<br>`GENERIC_FLYING_SPEED` Скорость полёта (generic.flying_speed)<br>`GENERIC_ATTACK_DAMAGE` Урон атаки (generic.attack_damage)<br>`GENERIC_ATTACK_KNOCKBACK` Отталкивание атаки (generic.attack_knockback)<br>`GENERIC_ATTACK_SPEED` Скорость атаки (generic.attack_speed)<br>`GENERIC_ARMOR` Очки защиты (generic.armor)<br>`GENERIC_ARMOR_TOUGHNESS` Очки плотности защиты (generic.armor_toughness)<br>`GENERIC_LUCK` Удача (generic.luck)<br>`GENERIC_JUMP_STRENGTH` Сила прыжка<br>`ZOMBIE_SPAWN_REINFORCEMENTS` Шанс подкрепления зомби (zombie.spawn_reinforcements)<br>`GENERIC_FALL_DAMAGE_MULTIPLIER` Множитель урона от падения<br>`GENERIC_SAFE_FALL_DISTANCE` Безопасная высота падения<br>`GENERIC_SCALE` Масштаб<br>`GENERIC_STEP_HEIGHT` Высота шага<br>`GENERIC_GRAVITY` Гравитация<br>`PLAYER_BLOCK_INTERACTION_RANGE` Расстояние взаимодействия с блоками<br>`PLAYER_ENTITY_INTERACTION_RANGE` Расстояние взаимодействия с сущностями<br>`PLAYER_BLOCK_BREAK_SPEED` Скорость ломания блоков<br>`GENERIC_BURNING_TIME` Время горения<br>`GENERIC_EXPLOSION_KNOCKBACK_RESISTANCE` Сопротивление отталкиванию от взрывов<br>`GENERIC_MOVEMENT_EFFICIENCY` Скорость передвижения по замедляющим блокам<br>`GENERIC_OXYGEN_BONUS` Воздух под водой<br>`GENERIC_WATER_MOVEMENT_EFFICIENCY` Скорость передвижения под водой<br>`PLAYER_MINING_EFFICIENCY` Скорость копания<br>`PLAYER_SNEAKING_SPEED` Скорость передвижения крадучись<br>`PLAYER_SUBMERGED_MINING_SPEED` Скорость копания под водой<br>`PLAYER_SWEEPING_DAMAGE_RATIO` Коэффициент урона разящего удара<br>`TEMP_RANGE` Расстояние приманивания<br>`WAYPOINT_TRANSMIT_RANGE` Расстояние улавливания локатором<br>`WAYPOINT_RECEIVE_RANGE` Расстояние улавливания локатора<br>`CAMERA_DISTANCE` Расстояние камеры при виде от третьего лица<br>`BOUNCINESS` Упругость<br>`FRICTION_MODIFIER` Трение<br>`AIR_DRAG_MODIFIER` Сопротивление воздуха<br>`NAME_TAG_DISTANCE` Дальность видимости ника<br>`BELOW_NAME_DISTANCE` Дальность видимости строки под ником<br>по умолчанию `GENERIC_MAX_HEALTH` |

#### `variable.remove_enchantment`

**Удалить зачарование предмета** - Удаляет зачарование с предмета и присваивает результат к переменной.

```python
x = variable.item.remove_enchantment(item("stone"))
```

Другие формы записи: `variable.remove_enchantment` (краткая) · `action("set_variable_remove_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment` | текст | ID зачарования |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарования:<br>`NORMAL` Нормальный<br>`STORED` Хранящийся<br>`BOTH` Оба типа<br>по умолчанию `NORMAL` |

#### `variable.remove_item_custom_tags`

**Удалить кастомные теги предмета** - Удаляет все кастомные теги предмета и присваивает результат к переменной.

```python
x = variable.item.remove_item_custom_tags(item("stone"))
```

Другие формы записи: `variable.remove_item_custom_tags` (краткая) · `action("set_variable_remove_item_custom_tags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.remove_item_custom_tag`

**Удалить кастомный тег предмета** - Удаляет указанные кастомные теги предмета и присваивает результат к переменной.

```python
x = variable.item.remove_item_custom_tag(item("stone"))
```

Другие формы записи: `variable.remove_item_custom_tag` (краткая) · `action("set_variable_remove_item_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `tag_name` | текст, до 21 | Имя тега |

#### `variable.unset_item_components`

**Удалить компоненты предмета** - Удаляет указанные компоненты предмета и присваивает результат к переменной.

```python
x = variable.item.unset_item_components(item("stone"))
```

Другие формы записи: `variable.unset_item_components` (краткая) · `action("set_variable_unset_item_components", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `components` | текст, до 21 | Ключи удаляемых компонентов |

#### `variable.remove_compass_lodestone`

**Удалить местоположение магнетита** - Удаляет с намагниченного компаса местоположение магнетита и присваивает результат к переменной.

```python
x = variable.item.remove_compass_lodestone(item("stone"))
```

Другие формы записи: `variable.remove_compass_lodestone` (краткая) · `action("set_variable_remove_compass_lodestone", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Намагниченный компас |

#### `variable.remove_item_lore_line`

**Удалить строку описания предмета** - Удаляет строку описания предмета и присваивает результат к переменной.

```python
x = variable.item.remove_item_lore_line(item("stone"))
```

Другие формы записи: `variable.remove_item_lore_line` (краткая) · `action("set_variable_remove_item_lore_line", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `line` | число | Номер строки |

#### `variable.remove_item_potion_effects`

**Удалить эффекты зелий из предмета** - Удаляет указанные эффекты зелий из предмета и присваивает результат к переменной.

```python
x = variable.item.remove_item_potion_effects(item("stone"))
```

Другие формы записи: `variable.remove_item_potion_effects` (краткая) · `action("set_variable_remove_item_potion_effects", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `effects` | зелье, до 18 | Эффекты зелий |

#### `variable.set_item_swing_animation`

**Установить анимацию замаха** - Устанавливает анимацию замаха указанного предмета и её длительность и присваивает результат к переменной.

```python
x = variable.item.set_item_swing_animation(item("stone"))
```

Другие формы записи: `variable.set_item_swing_animation` (краткая) · `action("set_variable_set_item_swing_animation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `duration` | число | Длительность анимации в тиках |
| `animation` | [вариант](../enums.md#enumsanimation) | Анимация:<br>`NONE` Нет<br>`WHACK` Выбивание (whack)<br>`STAB` Укол (stab)<br>по умолчанию `NONE` |

#### `variable.set_armor_trim`

**Установить броне шаблон** - Устанавливает броне указанный шаблон и присваивает результат к переменной.

```python
x = variable.item.set_armor_trim(item("stone"))
```

Другие формы записи: `variable.set_armor_trim` (краткая) · `action("set_variable_set_armor_trim", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `armor` | предмет | Броня |
| `material` | предмет | Материал шаблона |
| `pattern` | предмет | Шаблон |

#### `variable.set_item_enchantments`

**Установить зачарования предмету** - Устанавливает зачарования предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_enchantments(item("stone"))
```

Другие формы записи: `variable.set_item_enchantments` (краткая) · `action("set_variable_set_item_enchantments", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantments` | словарь | Зачарования и их уровни |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарований:<br>`NORMAL` Нормальные<br>`STORED` Хранящиеся<br>`BOTH` Все типы<br>по умолчанию `NORMAL` |

#### `variable.set_item_break_sound`

**Установить звук ломания предмета** - Устанавливает звук, который проигрывается при поломке указанного предмета, и присваивает результат к переменной.

```python
x = variable.item.set_item_break_sound(item("stone"))
```

Другие формы записи: `variable.set_item_break_sound` (краткая) · `action("set_variable_set_item_break_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `break_sound` | звук | Звук поломки |

#### `variable.set_texture_to_map`

**Установить изображение карте** - Устанавливает карте изображение по указанной ссылке и присваивает результат к переменной. После перезагрузки сервера изображения могут пропасть, поэтому рекомендуется заново устанавливать их тем же картам при запуске мира.

```python
x = variable.item.set_texture_to_map(item("stone"))
```

Другие формы записи: `variable.set_texture_to_map` (краткая) · `action("set_variable_set_texture_to_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | предмет | Карта для установки |
| `url` | текст | Ссылка на изображение |

#### `variable.set_item_name`

**Установить имя предмета** - Устанавливает отображаемое имя предмета.

```python
x = variable.item.set_item_name(item("stone"))
```

Другие формы записи: `variable.set_item_name` (краткая) · `action("set_variable_set_item_name", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `text` | текст | Имя |

#### `variable.set_item_custom_tag`

**Установить кастомный тег предмету** - Устанавливает кастомный тег предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_custom_tag(item("stone"))
```

Другие формы записи: `variable.set_item_custom_tag` (краткая) · `action("set_variable_set_item_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `tag_name` | текст, до 15 | Имя тега |
| `tag_value` | текст, до 15 | Значения тегов |

#### `variable.set_item_amount`

**Установить количество предметов** - Устанавливает количество предметов в стаке.

```python
x = variable.item.set_item_amount(item("stone"))
```

Другие формы записи: `variable.set_item_amount` (краткая) · `action("set_variable_set_item_amount", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `amount` | число | Количество |

#### `variable.set_item_max_stack_size`

**Установить максимальное количество предметов** - Устанавливает максимальное количество предметов в стаке для указанного предмета и присваивает результат к переменной.

- Количество предметов в стаке может быть лишь от 1 до 99.
- Значение 0 вернёт максимальное количество к значению по умолчанию.

```python
x = variable.item.set_item_max_stack_size(item("stone"))
```

Другие формы записи: `variable.set_item_max_stack_size` (краткая) · `action("set_variable_set_item_max_stack_size", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная |
| `item` | предмет | Предмет |
| `size` | число | Количество предметов в стаке |

#### `variable.set_compass_lodestone`

**Установить местоположение магнетита** - Устанавливает компасу местоположение магнетита и присваивает результат к переменной.

```python
x = variable.item.set_compass_lodestone(item("stone"))
```

Другие формы записи: `variable.set_compass_lodestone` (краткая) · `action("set_variable_set_compass_lodestone", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Компас |
| `location` | местоположение | Местоположение магнетита |
| `tracked` | [вариант](../enums.md#enumstracked) | Наличие магнетита на местоположении:<br>`TRUE` Проверять<br>`FALSE` Не проверять<br>по умолчанию `TRUE` |

#### `variable.set_item_minimum_attack_charge`

**Установить минимальный заряд атаки** - Устанавливает минимальный заряд атаки (от 0 до 1), необходимый для удара этим предметом, и присваивает результат к переменной.

```python
x = variable.item.set_item_minimum_attack_charge(item("stone"))
```

Другие формы записи: `variable.set_item_minimum_attack_charge` (краткая) · `action("set_variable_set_item_minimum_attack_charge", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `minimum_attack_charge` | число | Минимальный заряд (0-1) |

#### `variable.set_item_model_data`

**Установить модель предмета** - Устанавливает модель указанному предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_model_data(item("stone"))
```

Другие формы записи: `variable.set_item_model_data` (краткая) · `action("set_variable_set_item_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `model` | текст | Модель предмета (пример: "minecraft:diamond_sword") |

#### `variable.set_item_unbreakable`

**Установить неломаемость предмета** - Устанавливает предмету неломаемость и присваивает результат к переменной.

```python
x = variable.item.set_item_unbreakable(item("stone"))
```

Другие формы записи: `variable.set_item_unbreakable` (краткая) · `action("set_variable_set_item_unbreakable", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `unbreakable` | [вариант](../enums.md#enumsunbreakable) | Неломаемость:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `TRUE` |

#### `variable.set_item_lore`

**Установить описание предмета** - Устанавливает описание предмета.

- Очищает описание, если новое не указано.

```python
x = variable.item.set_item_lore("Привет", "Привет")
```

Другие формы записи: `variable.set_item_lore` (краткая) · `action("set_variable_set_item_lore", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `lore` | текст, до 21 | Новое описание |
| `item` | предмет | Предмет |

#### `variable.set_item_use_remainder`

**Установить превращение предмета** - Устанавливает предмет, в который превратится указанный предмет после использования, и присваивает результат к переменной.

```python
x = variable.item.set_item_use_remainder(item("stone"))
```

Другие формы записи: `variable.set_item_use_remainder` (краткая) · `action("set_variable_set_item_use_remainder", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `remainder` | предмет | Предмет, в который превратится |

#### `variable.set_item_destroyable_blocks`

**Установить предмету блоки для ломания** - Устанавливает предмету блоки, которые можно им ломать, и присваивает результат к переменной.

```python
x = variable.item.set_item_destroyable_blocks(item("stone"))
```

Другие формы записи: `variable.set_item_destroyable_blocks` (краткая) · `action("set_variable_set_item_destroyable_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `destroyable` | предмет, до 18 | Блоки, которые можно ломать предметом |

#### `variable.set_item_placeable_blocks`

**Установить предмету блоки для установки** - Устанавливает предмету блоки, на которые его можно поставить, и присваивает результат к переменной.

```python
x = variable.item.set_item_placeable_blocks(item("stone"))
```

Другие формы записи: `variable.set_item_placeable_blocks` (краткая) · `action("set_variable_set_item_placeable_blocks", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `placeable` | предмет, до 18 | Блоки, на которые можно поставить предмет |

#### `variable.set_item_food_properties`

**Установить предмету данные компонента еды** - Устанавливает предмету данные компонента еды и присваивает результат к переменной.

```python
x = variable.item.set_item_food_properties(item("stone"))
```

Другие формы записи: `variable.set_item_food_properties` (краткая) · `action("set_variable_set_item_food_properties", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `nutrition` | число | Питательность |
| `saturation` | число | Насыщение |
| `can_always_eat` | [вариант](../enums.md#enumscan_always_eat) | Можно съесть без голода:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `variable.set_item_weapon`

**Установить предмету данные компонента оружия** - Устанавливает предмету данные компонента оружия и присваивает результат к переменной.

```python
x = variable.item.set_item_weapon(item("stone"))
```

Другие формы записи: `variable.set_item_weapon` (краткая) · `action("set_variable_set_item_weapon", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `item_damage_per_attack` | число | Урон предмету от атаки |
| `disable_blocking` | число | Задержка щита после удара |

#### `variable.set_item_component`

**Установить предмету компонент** - Устанавливает предмету компонент с указанным значением и присваивает результат к переменной.

```python
x = variable.item.set_item_component(item("stone"))
```

Другие формы записи: `variable.set_item_component` (краткая) · `action("set_variable_set_item_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная |
| `item` | предмет | Предмет |
| `component` | текст | Ключ компонента |
| `value` | текст | Значение |

#### `variable.set_item_glider`

**Установить предмету скольжение** - Устанавливает предмету скольжение и присваивает результат к переменной.

- Экипировав предмет, имеющий скольжение, игрок сможет скользить и летать, как если бы на нём были надеты элитры.

```python
x = variable.item.set_item_glider(item("stone"))
```

Другие формы записи: `variable.set_item_glider` (краткая) · `action("set_variable_set_item_glider", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `glider` | [вариант](../enums.md#enumsglider) | Скольжение:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |

#### `variable.set_item_piercing_weapon`

**Установить пробитие** - Устанавливает пробитие предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_piercing_weapon(item("stone"))
```

Другие формы записи: `variable.set_item_piercing_weapon` (краткая) · `action("set_variable_set_item_piercing_weapon", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `deals_knockback` | [вариант](../enums.md#enumsdeals_knockback) | Отталкивание:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `dismounts` | [вариант](../enums.md#enumsdismounts) | Спешивание:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `sound` | звук | Звук пробития |
| `hit_sound` | звук | Звук удара |

#### `variable.set_item_durability`

**Установить прочность предмета** - Устанавливает прочность предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_durability(item("stone"))
```

Другие формы записи: `variable.set_item_durability` (краткая) · `action("set_variable_set_item_durability", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `durability` | число | Новая прочность |
| `durability_type` | [вариант](../enums.md#enumsdurability_type) | Тип прочности:<br>`DAMAGE` Потраченная прочность<br>`DAMAGE_PERCENTAGE` Процент потраченной прочности<br>`REMAINING` Оставшаяся прочность<br>`REMAINING_PERCENTAGE` Остаточный процент прочности<br>`MAX_DAMAGE` Максимальная прочность<br>по умолчанию `DAMAGE` |

#### `variable.set_item_attack_range`

**Установить радиус атаки** - Устанавливает радиус атаки указанного предмета в блоках и присваивает результат к переменной.

```python
x = variable.item.set_item_attack_range(item("stone"))
```

Другие формы записи: `variable.set_item_attack_range` (краткая) · `action("set_variable_set_item_attack_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `min_reach` | число | Минимальный радиус |
| `min_max` | число | Максимальный радиус |
| `min_creative_reach` | число | Минимальный радиус в творческом режиме |
| `max_creative_reach` | число | Максимальный радиус в творческом режиме |
| `hitbox_margin` | число | Смещение хитбокса |
| `mob_factor` | число | Множитель радиуса для мобов |

#### `variable.set_item_rarity`

**Установить редкость предмета** - Устанавливает редкость предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_rarity(item("stone"))
```

Другие формы записи: `variable.set_item_rarity` (краткая) · `action("set_variable_set_item_rarity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `rarity` | [вариант](../enums.md#enumsrarity) | Редкость:<br>`NONE` Никакая (none)<br>`COMMON` Обычная (common)<br>`UNCOMMON` Необычная (uncommon)<br>`RARE` Редкая (rare)<br>`EPIC` Эпическая (epic)<br>по умолчанию `NONE` |

#### `variable.set_item_contents`

**Установить содержимое предмета** - Устанавливает содержимое указанного предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_contents(item("stone"))
```

Другие формы записи: `variable.set_item_contents` (краткая) · `action("set_variable_set_item_contents", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `items` | предмет, до 21 | Содержимое предмета |
| `setting_mode` | [вариант](../enums.md#enumssetting_mode) | Тип обновления:<br>`ADD` Добавить<br>`SET` Установить<br>`REMOVE` Удалить<br>по умолчанию `ADD` |

#### `variable.set_item_tooltip_style`

**Установить стиль всплывающей подсказки предмета** - Устанавливает стиль всплывающей подсказки предмета и присваивает результат к переменной.

```python
x = variable.item.set_item_tooltip_style(item("stone"))
```

Другие формы записи: `variable.set_item_tooltip_style` (краткая) · `action("set_variable_set_item_tooltip_style", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `style` | текст | Ключ стиля подсказки |

#### `variable.set_item_lore_line`

**Установить строку описания предмета** - Устанавливает строку описания предмета.

```python
x = variable.item.set_item_lore_line(item("stone"))
```

Другие формы записи: `variable.set_item_lore_line` (краткая) · `action("set_variable_set_item_lore_line", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `text` | текст | Новое описание |
| `line` | число | Номер строки |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`MERGE` Замена<br>`APPEND` Добавление<br>по умолчанию `MERGE` |

#### `variable.set_book_pages`

**Установить текст книги** - Устанавливает текст книги и присваивает результат к переменной.

```python
x = variable.item.set_book_pages(item("stone"))
```

Другие формы записи: `variable.set_book_pages` (краткая) · `action("set_variable_set_book_pages", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `book` | предмет | Книга для изменения |
| `text` | текст, до 21 | Новый текст |

#### `variable.set_book_page`

**Установить текст книги на странице** - Устанавливает текст книги на определённой странице и присваивает результат к переменной.

```python
x = variable.item.set_book_page(item("stone"))
```

Другие формы записи: `variable.set_book_page` (краткая) · `action("set_variable_set_book_page", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `book` | предмет | Книга для изменения |
| `text` | текст | Новый текст |
| `page` | число | Номер страницы |
| `mode` | [вариант](../enums.md#enumsmode) | Режим установки:<br>`MERGE` Замена<br>`APPEND` Добавление<br>по умолчанию `MERGE` |

#### `variable.set_item_type`

**Установить тип предмета** - Меняет тип предмета, не изменяя другие данные предмета.

```python
x = variable.item.set_item_type(item("stone"))
```

Другие формы записи: `variable.set_item_type` (краткая) · `action("set_variable_set_item_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `type` | текст | Тип предмета |

#### `variable.set_item_visibility_flags`

**Установить флаги видимости предмета** - Устанавливает определённые флаги видимости предмету и присваивает результат к переменной.

```python
x = variable.item.set_item_visibility_flags(item("stone"))
```

Другие формы записи: `variable.set_item_visibility_flags` (краткая) · `action("set_variable_set_item_visibility_flags", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `hide_dye` | [вариант](../enums.md#enumshide_dye) | Скрытие цвета:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_enchantments` | [вариант](../enums.md#enumshide_enchantments) | Скрытие зачарований:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_attributes` | [вариант](../enums.md#enumshide_attributes) | Скрытие атрибутов:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_unbreakable` | [вариант](../enums.md#enumshide_unbreakable) | Скрытие неразрушимости:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_place_on` | [вариант](../enums.md#enumshide_place_on) | Скрытие "Можно ставить на":<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_destroys` | [вариант](../enums.md#enumshide_destroys) | Скрытие "Может ломать":<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_potion_effects` | [вариант](../enums.md#enumshide_potion_effects) | Скрытие характеристик:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |
| `hide_armor_trim` | [вариант](../enums.md#enumshide_armor_trim) | Скрытие отделки брони:<br>`ON` Включено<br>`NO_CHANGE` Без изменений<br>`OFF` Выключено<br>по умолчанию `ON` |

#### `variable.set_item_color`

**Установить цвет предмета** - Устанавливает предмету указанный цвет в формате HEX и присваивает результат к переменной.

- Работает с: Заполненными картами, Звёздочками фейерверков, Кожаной бронёй, Зельями, Стрелами с эффектом

```python
x = variable.item.set_item_color(item("stone"))
```

Другие формы записи: `variable.set_item_color` (краткая) · `action("set_variable_set_item_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `color` | текст | Цвет |

#### `variable.set_item_use_effects`

**Установить эффекты использования** - Устанавливает предмету эффекты, появляющиеся при использовании, и присваивает результат к переменной.

```python
x = variable.item.set_item_use_effects(item("stone"))
```

Другие формы записи: `variable.set_item_use_effects` (краткая) · `action("set_variable_set_item_use_effects", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `can_sprint` | [вариант](../enums.md#enumscan_sprint) | Возможность бегать:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `interact_vibrations` | [вариант](../enums.md#enumsinteract_vibrations) | Вызов вибраций:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `TRUE` |
| `speed_multiplier` | число | Множитель скорости |

### Операции над стилизуемым текстом

Различные операции над стилизуемым текстом.

#### `variable.change_component_parsing`

**Изменить тип стилизуемого текста** - Изменяет тип стилизуемого текста, преобразуя его стили из одного формата в другой, и присваивает результат к переменной.

```python
x = variable.component.change_component_parsing("Привет")
```

Другие формы записи: `variable.change_component_parsing` (краткая) · `action("set_variable_change_component_parsing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `parsing` | [вариант](../enums.md#enumsparsing) | Тип стилизуемого текста:<br>`PLAIN` Обычный<br>`LEGACY` Цветной (&)<br>`MINIMESSAGE` Стилизуемый<br>`JSON` JSON<br>по умолчанию `PLAIN` |

#### `variable.append_component`

**Объединить стилизуемые тексты** - Объединяет указанные стилизуемые тексты в единый стилизуемый текст и присваивает результат к переменной.

```python
x = variable.component.append_component("Привет", "Привет")
```

Другие формы записи: `variable.append_component` (краткая) · `action("set_variable_append_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `components` | текст, до 21 | Стилизуемые тексты для объединения |
| `merging` | [вариант](../enums.md#enumsmerging) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |

#### `variable.get_component_hex_color`

**Получить HEX-цвет стилизуемого текста** - Присваивает к переменной HEX-цвет указанного стилизуемого текста.

```python
x = variable.component.get_component_hex_color("Привет")
```

Другие формы записи: `variable.get_component_hex_color` (краткая) · `action("set_variable_get_component_hex_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |

#### `variable.get_component_decorations`

**Получить декорации стилизуемого текста** - Присваивает к переменной все декорации (стилизацию) стилизуемого текста.

```python
x = variable.component.get_component_decorations("Привет")
```

Другие формы записи: `variable.get_component_decorations` (краткая) · `action("set_variable_get_component_decorations", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |

#### `variable.get_component_children`

**Получить дочерние части стилизуемого текста** - Присваивает к переменной список дочерних частей указанного стилизуемого текста.

```python
x = variable.component.get_component_children("Привет")
```

Другие формы записи: `variable.get_component_children` (краткая) · `action("set_variable_get_component_children", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |

#### `variable.get_component_parsing`

**Получить тип стилизуемого текста** - Присваивает к переменной значение типа преобразования указанного стилизуемого текста.

```python
x = variable.component.get_component_parsing("Привет")
```

Другие формы записи: `variable.get_component_parsing` (краткая) · `action("set_variable_get_component_parsing", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Исходный стилизуемый текст |

#### `variable.compact_component`

**Сжать стилизуемый текст** - Оптимизирует структуру стилизуемого текста, объединяя части с одинаковым стилем и убирая лишние стили без изменения внешнего вида, и присваивает результат к переменной.

```python
x = variable.component.compact_component("Привет")
```

Другие формы записи: `variable.compact_component` (краткая) · `action("set_variable_compact_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Сжимаемый стилизуемый текст |

#### `variable.join_to_component`

**Соединить список в стилизуемый текст** - Присваивает к переменной стилизуемый текст, соединённый из элементов списка.

```python
x = variable.component.join_to_component([1, 2])
```

Другие формы записи: `variable.join_to_component` (краткая) · `action("set_variable_join_to_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список |
| `separator` | текст | Разделитель |
| `prefix` | текст | Префикс |
| `suffix` | текст | Суффикс |

#### `variable.create_translatable_component`

**Создать переводимый стилизуемый текст** - Присваивает к переменной переводимый стилизуемый текст с указанными аргументами.

- Если запасное сообщение не задано и указанный ключ не имеет перевода, конечное сообщение будет равно указанному ключу.

```python
x = variable.component.create_translatable_component("Привет")
```

Другие формы записи: `variable.create_translatable_component` (краткая) · `action("set_variable_create_translatable_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `key` | текст | Ключ |
| `fallback` | текст | Запасное сообщение |
| `args` | текст, до 35 | Аргументы для вставки |

#### `variable.component_of_children`

**Создать стилизуемый текст из дочерних частей** - Создаёт стилизуемый текст из указанных дочерних стилизуемых текстов и присваивает результат к переменной.

```python
variable.component.component_of_children(x)
```

Другие формы записи: `variable.component_of_children` (краткая) · `action("set_variable_component_of_children", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | переменная | Переменная для присвоения |
| `components` | текст, до 21 | Стилизуемые тексты |

#### `variable.create_head_object_component`

**Создать стилизуемый текст с головой** - Присваивает к переменной стилизуемый текст с головой указанного скина.

```python
x = variable.component.create_head_object_component("Привет")
```

Другие формы записи: `variable.create_head_object_component` (краткая) · `action("set_variable_create_head_object_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `name_or_uuid` | текст | Имя или UUID скина |
| `hat` | [вариант](../enums.md#enumshat) | Видимость второго слоя скина:<br>`TRUE` Видно<br>`FALSE` Не видно<br>по умолчанию `TRUE` |

#### `variable.create_keybind_component`

**Создать стилизуемый текст с клавишей** - Присваивает к переменной стилизуемый текст, привязанный к клавише клиента.

```python
x = variable.component.create_keybind_component("Привет")
```

Другие формы записи: `variable.create_keybind_component` (краткая) · `action("set_variable_create_keybind_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `key` | текст | Ключ клавиши |

#### `variable.create_sprite_object_component`

**Создать стилизуемый текст со спрайтом** - Присваивает к переменной стилизуемый текст, содержащий указанный спрайт.

- Если не указать аргумент "Атлас спрайта", для спрайта будет выбран атлас "block".

```python
x = variable.component.create_sprite_object_component("Привет")
```

Другие формы записи: `variable.create_sprite_object_component` (краткая) · `action("set_variable_create_sprite_object_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sprite` | текст | Имя спрайта |
| `atlas` | текст | Атлас спрайта |

#### `variable.set_component_hex_color`

**Установить HEX-цвет стилизуемого текста** - Устанавливает HEX-цвет указанному стилизуемому тексту и присваивает результат к переменной. Цвет указывается в формате #RRGGBB.

```python
x = variable.component.set_component_hex_color("Привет")
```

Другие формы записи: `variable.set_component_hex_color` (краткая) · `action("set_variable_set_component_hex_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `color` | текст | HEX-цвет |

#### `variable.set_component_decorations`

**Установить декорации стилизуемого текста** - Устанавливает декорации указанному стилизуемому тексту и присваивает результат к переменной.

```python
x = variable.component.set_component_decorations("Привет")
```

Другие формы записи: `variable.set_component_decorations` (краткая) · `action("set_variable_set_component_decorations", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `bold` | [вариант](../enums.md#enumsbold) | Жирный текст:<br>`NOT_SET` Не установлено<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `italic` | [вариант](../enums.md#enumsitalic) | Наклонённый текст:<br>`NOT_SET` Не установлено<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `underlined` | [вариант](../enums.md#enumsunderlined) | Подчёркнутый текст:<br>`NOT_SET` Не установлено<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `strikethrough` | [вариант](../enums.md#enumsstrikethrough) | Перечёркнутый текст:<br>`NOT_SET` Не установлено<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |
| `obfuscated` | [вариант](../enums.md#enumsobfuscated) | Зашифрованный текст:<br>`NOT_SET` Не установлено<br>`FALSE` Нет<br>`TRUE` Да<br>по умолчанию `NOT_SET` |

#### `variable.set_component_children`

**Установить дочерние части стилизуемому тексту** - Присваивает к переменной стилизуемый текст с указанными дочерними частями.

```python
variable.component.set_component_children(x)
```

Другие формы записи: `variable.set_component_children` (краткая) · `action("set_variable_set_component_children", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | переменная | Переменная для присвоения |
| `component` | текст | Основной стилизуемый текст |
| `children` | текст, до 21 | Дочерние стилизуемые тексты |

#### `variable.set_component_click`

**Установить стилизуемому тексту действие при нажатии** - Устанавливает указанному стилизуемому тексту действие при нажатии и присваивает результат к переменной.

```python
x = variable.component.set_component_click("Привет")
```

Другие формы записи: `variable.set_component_click` (краткая) · `action("set_variable_set_component_click", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `value` | текст | Значение действия |
| `click_action` | [вариант](../enums.md#enumsclick_action) | Действие при нажатии:<br>`COPY_TO_CLIPBOARD` Скопировать в буфер обмена<br>`SUGGEST_COMMAND` Предложить сообщение<br>`OPEN_URL` Открыть ссылку<br>`CHANGE_PAGE` Изменить страницу книги<br>по умолчанию `COPY_TO_CLIPBOARD` |

#### `variable.set_component_insertion`

**Установить стилизуемому тексту предлагаемое сообщение** - Устанавливает указанному стилизуемому тексту сообщение, которое вставляется в строку чата при нажатии с Shift, и присваивает результат к переменной.

```python
x = variable.component.set_component_insertion("Привет")
```

Другие формы записи: `variable.set_component_insertion` (краткая) · `action("set_variable_set_component_insertion", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `insertion` | текст | Предлагаемое сообщение |

#### `variable.set_component_item_hover`

**Установить стилизуемому тексту предмет при наведении** - Устанавливает указанному стилизуемому тексту предмет, отображаемый при наведении, и присваивает результат к переменной.

```python
x = variable.component.set_component_item_hover("Привет")
```

Другие формы записи: `variable.set_component_item_hover` (краткая) · `action("set_variable_set_component_item_hover", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `hover` | предмет | Предмет, отображаемый при наведении |

#### `variable.set_component_entity_hover`

**Установить стилизуемому тексту сущность при наведении** - Устанавливает указанному стилизуемому тексту сущность, отображаемую при наведении, и присваивает результат к переменной. Сущность должна находиться в мире.

```python
x = variable.component.set_component_entity_hover("Привет")
```

Другие формы записи: `variable.set_component_entity_hover` (краткая) · `action("set_variable_set_component_entity_hover", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `name_or_uuid` | текст | Имя или UUID сущности |

#### `variable.set_component_hover`

**Установить стилизуемому тексту текст при наведении** - Устанавливает указанному стилизуемому тексту текст, отображаемый при наведении, и присваивает результат к переменной.

```python
x = variable.component.set_component_hover("Привет")
```

Другие формы записи: `variable.set_component_hover` (краткая) · `action("set_variable_set_component_hover", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `hover` | текст | Стилизуемый текст, отображаемый при наведении |

#### `variable.parse_to_component`

**Установить тип стилизуемого текста** - Устанавливает тип стилизуемого текста, не меняя его содержимое, и присваивает результат к переменной.

```python
x = variable.component.parse_to_component("Привет")
```

Другие формы записи: `variable.parse_to_component` (краткая) · `action("set_variable_parse_to_component", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для установки |
| `parsing` | [вариант](../enums.md#enumsparsing) | Тип стилизуемого текста:<br>`PLAIN` Обычный<br>`LEGACY` Цветной (&)<br>`MINIMESSAGE` Стилизуемый<br>`JSON` JSON<br>по умолчанию `PLAIN` |

#### `variable.set_component_shadow_color`

**Установить цвет тени стилизуемого текста** - Устанавливает цвет тени указанному стилизуемому тексту и присваивает результат к переменной.

```python
x = variable.component.set_component_shadow_color("Привет")
```

Другие формы записи: `variable.set_component_shadow_color` (краткая) · `action("set_variable_set_component_shadow_color", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `color` | текст | HEX-цвет |

#### `variable.set_component_font`

**Установить шрифт стилизуемому тексту** - Устанавливает шрифт указанному стилизуемому тексту и присваивает результат к переменной.

```python
x = variable.component.set_component_font("Привет")
```

Другие формы записи: `variable.set_component_font` (краткая) · `action("set_variable_set_component_font", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `component` | текст | Стилизуемый текст |
| `namespace` | текст | Пространство имён (minecraft и т.п.) |
| `value` | текст | ID шрифта |

### Операции над текстом

Различные операции над текстом.

#### `variable.code_bytes`

**Закодировать байты** - Кодирует или декодирует байты выбранным методом и присваивает результат к переменной.

```python
x = variable.text_group.code_bytes([1, 2])
```

Другие формы записи: `variable.code_bytes` (краткая) · `action("set_variable_code_bytes", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `input` | список | Входящие байты |
| `codec` | [вариант](../enums.md#enumscodec) | Метод:<br>`BASE64_ENCODE` Кодирование в Base64<br>`BASE64_DECODE` Раскодирование из Base64<br>`ZLIB_COMPRESS` Сжатие в zlib<br>`ZLIB_DECOMPRESS` Разжатие из zlib<br>по умолчанию `BASE64_ENCODE` |

#### `variable.regex_replace_text`

**Заменить совпадение с регулярным выражением** - Заменяет части текста, соответствующие регулярному выражению, и присваивает результат к переменной. Аргумент "Замена" может содержать $1 или $<название группы> для ссылки на группу. Включайте только нужные флаги.

```python
x = variable.text_group.regex_replace_text("Привет")
```

Другие формы записи: `variable.regex_replace_text` (краткая) · `action("set_variable_regex_replace_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Исходный текст |
| `regex` | текст | Регулярное выражение |
| `replacement` | текст | Замена |
| `first` | [вариант](../enums.md#enumsfirst) | Количество замен:<br>`ANY` Заменить все совпадения<br>`FIRST` Заменить только первое совпадение<br>по умолчанию `ANY` |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр (флаг ignore_case):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `multiline` | [вариант](../enums.md#enumsmultiline) | Многострочный режим (флаг multiline):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `literal` | [вариант](../enums.md#enumsliteral) | Воспринимать шаблон дословно (флаг literal):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `unix_lines` | [вариант](../enums.md#enumsunix_lines) | Режим UNIX строк (флаг unix_lines):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `comments` | [вариант](../enums.md#enumscomments) | Разрешить комментарии и игнорирование пробелов (флаг comments):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `dot_matches_all` | [вариант](../enums.md#enumsdot_matches_all) | Режим dotall (флаг dotall):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `cannon_eq` | [вариант](../enums.md#enumscannon_eq) | Каноническая эквивалентность (флаг cannon_eq):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |

#### `variable.replace_text`

**Заменить текст** - Заменяет весь текст или его часть и присваивает результат к переменной.

```python
x = variable.text_group.replace_text("Привет")
```

Другие формы записи: `variable.replace_text` (краткая) · `action("set_variable_replace_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Исходный текст |
| `replace` | текст | Текст для замены |
| `replacement` | текст | Замена |
| `first` | [вариант](../enums.md#enumsfirst) | Количество замен:<br>`ANY` Заменить все совпадения<br>`FIRST` Заменить только первое совпадение<br>по умолчанию `ANY` |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `FALSE` |

#### `variable.trim_text`

**Обрезать текст** - Обрезает текст и присваивает результат к переменной.

```python
x = variable.text_group.trim_text("Привет")
```

Другие формы записи: `variable.trim_text` (краткая) · `action("set_variable_trim_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для обрезки |
| `start` | число | Начальная позиция |
| `end` | число | Конечная позиция |

#### `variable.join_text`

**Объединить список в текст** - Объединяет элементы списка в единый текст и присваивает результат к переменной.

```python
x = variable.text_group.join_text([1, 2])
```

Другие формы записи: `variable.join_text` (краткая) · `action("set_variable_join_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list` | список | Список для объединения |
| `separator` | текст | Разделитель |
| `prefix` | текст | Префикс |
| `postfix` | текст | Постфикс |
| `limit` | число | Лимит элементов (если пусто, то все элементы) |
| `truncated` | текст | Текст после лимита (по умолчанию "...") |

#### `variable.clear_color_codes`

**Очистить цвета текста** - Очищает текст от цветовых кодов и присваивает результат к переменной.

```python
x = variable.text_group.clear_color_codes("Привет")
```

Другие формы записи: `variable.clear_color_codes` (краткая) · `action("set_variable_clear_color_codes", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для изменения |

#### `variable.split_text_by_length`

**Перенос по словам** - Разделяет текст по словам на список строк и присваивает результат к переменной.

```python
x = variable.text_group.split_text_by_length("Привет")
```

Другие формы записи: `variable.split_text_by_length` (краткая) · `action("set_variable_split_text_by_length", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для разделения |
| `max_length` | число | Длина строки |

#### `variable.repeat_text`

**Повторить текст** - Присваивает к переменной текст, повторённый определённое количество раз.

```python
x = variable.text_group.repeat_text("Привет")
```

Другие формы записи: `variable.repeat_text` (краткая) · `action("set_variable_repeat_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для повторения |
| `repeat` | число | Количество повторений |

#### `variable.text_length`

**Получить длину текста** - Присваивает к переменной значение количества символов в тексте.

```python
x = variable.text_group.text_length("Привет")
```

Другие формы записи: `variable.text_length` (краткая) · `action("set_variable_text_length", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для получения длины |

#### `variable.get_index_of_subtext`

**Получить индекс подтекста** - Получает индекс подтекста из текста и присваивает результат к переменной.

```python
x = variable.text_group.get_index_of_subtext("Привет")
```

Другие формы записи: `variable.get_index_of_subtext` (краткая) · `action("set_variable_get_index_of_subtext", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для получения индекса |
| `subtext` | текст | Подтекст |
| `start_index` | число | Начальный индекс |
| `search_mode` | [вариант](../enums.md#enumssearch_mode) | Режим поиска:<br>`FIRST` С начала (получить первый индекс)<br>`LAST` С конца (получить последний индекс)<br>по умолчанию `FIRST` |

#### `variable.get_char_at`

**Получить символ по индексу** - Получает символ из текста по указанному индексу и присваивает результат к переменной.

```python
x = variable.text_group.get_char_at("Привет")
```

Другие формы записи: `variable.get_char_at` (краткая) · `action("set_variable_get_char_at", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для получения символа |
| `index` | число | Индекс |

#### `variable.to_char`

**Получить символ по коду** - Получает символ по его числовому коду и присваивает результат к переменной.

```python
x = variable.text_group.to_char(1)
```

Другие формы записи: `variable.to_char` (краткая) · `action("set_variable_to_char", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для получения символа |

#### `variable.get_text_similarity`

**Получить схожесть текстов** - Получает коэффициент схожести текстов и присваивает результат к переменной.

```python
x = variable.text_group.get_text_similarity("Привет")
```

Другие формы записи: `variable.get_text_similarity` (краткая) · `action("set_variable_get_text_similarity", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text_1` | текст | Первый текст |
| `text_2` | текст | Второй текст |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип значения:<br>`SIMILARITY` Коэффициент схожести<br>`LEVENSHTEIN_DISTANCE` Расстояние Левенштейна<br>по умолчанию `SIMILARITY` |

#### `variable.hash`

**Получить хеш текста** - Присваивает к переменной значение хеша текста.

```python
x = variable.text_group.hash("Привет")
```

Другие формы записи: `variable.hash` (краткая) · `action("set_variable_hash", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Исходный текст |
| `algorithm` | [вариант](../enums.md#enumsalgorithm) | Алгоритм:<br>`MD5` MD5<br>`SHA1` SHA-1<br>`SHA256` SHA-256<br>по умолчанию `MD5` |

#### `variable.char_to_number`

**Получить число по символу** - Получает определённое число из символа и присваивает результат к переменной.

```python
x = variable.text_group.char_to_number("Привет")
```

Другие формы записи: `variable.char_to_number` (краткая) · `action("set_variable_char_to_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `char` | текст | Символ для получения кода |

#### `variable.get_text_width`

**Получить ширину текста в пикселях** - Получает размер каждого символа в тексте, суммирует их и присваивает результат к переменной.

- Значения могут быть неточными, если используется ресурспак со своими шрифтами.

```python
x = variable.text_group.get_text_width("Привет")
```

Другие формы записи: `variable.get_text_width` (краткая) · `action("set_variable_get_text_width", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Исходный текст |

#### `variable.bytes_to_text`

**Преобразовать байты в текст** - Преобразовывает байты в текст и присваивает результат в переменную.

```python
x = variable.text_group.bytes_to_text([1, 2])
```

Другие формы записи: `variable.bytes_to_text` (краткая) · `action("set_variable_bytes_to_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `bytes` | список | Байты для преобразования |
| `charset` | [вариант](../enums.md#enumscharset) | Кодировка:<br>`UTF_16` UTF-16<br>`UTF_8` UTF-8<br>`ASCII` ASCII<br>по умолчанию `UTF_16` |

#### `variable.to_json`

**Преобразовать в JSON** - Преобразует словари и списки в JSON-текст.

```python
x = variable.text_group.to_json("Привет")
```

Другие формы записи: `variable.to_json` (краткая) · `action("set_variable_to_json", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Для записи результата |
| `value` | любое | Список/Словарь со значениями |
| `pretty_print` | [вариант](../enums.md#enumspretty_print) | Форматирование Pretty Print:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `variable.text_to_bytes`

**Преобразовать текст в байты** - Преобразовывает текст в байты и присваивает результат в переменную.

```python
x = variable.text_group.text_to_bytes("Привет")
```

Другие формы записи: `variable.text_to_bytes` (краткая) · `action("set_variable_text_to_bytes", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для преобразования |
| `charset` | [вариант](../enums.md#enumscharset) | Кодировка:<br>`UTF_16` UTF-16<br>`UTF_8` UTF-8<br>`ASCII` ASCII<br>по умолчанию `UTF_16` |

#### `variable.text_to_chars`

**Преобразовать текст в символы** - Преобразовывает текст в символы выбранного типа и присваивает результат к переменной.

```python
x = variable.text_group.text_to_chars("Привет")
```

Другие формы записи: `variable.text_to_chars` (краткая) · `action("set_variable_text_to_chars", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Преобразовываемый текст |
| `chars_type` | [вариант](../enums.md#enumschars_type) | Тип символов:<br>`CHARS` Символы (UTF-16)<br>`CODES` Коды символов (UTF-16)<br>`CODEPOINTS_CHARS` Символы (Unicode)<br>`CODEPOINTS` Кодовые точки (Unicode)<br>по умолчанию `CHARS` |

#### `variable.convert_number_to_text`

**Преобразовать число в текст** - Присваивает к переменной результат преобразования числа в текст.

- Основание системы счисления должно находиться в диапазоне от 2 до 36 включительно.
- Работает только с целыми числами.

```python
x = variable.text_group.convert_number_to_text(1)
```

Другие формы записи: `variable.convert_number_to_text` (краткая) · `action("set_variable_convert_number_to_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для преобразования |
| `radix` | число | Основание системы счисления |

#### `variable.split_text`

**Разделить текст на элементы** - Разделяет текст на элементы списка по указанному разделителю и присваивает результат к переменной.

```python
x = variable.text_group.split_text("Привет")
```

Другие формы записи: `variable.split_text` (краткая) · `action("set_variable_split_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для разделения |
| `delimiter` | текст | Разделитель |

#### `variable.parse_json`

**Разобрать JSON** - Разбирает текст JSON на элементы: словари (если текст заключен в фигурные скобки) и списки (если текст заключен в квадратные скобки), с которыми можно работать, чтобы получить нужные значения.

```python
x = variable.text_group.parse_json("Привет")
```

Другие формы записи: `variable.parse_json` (краткая) · `action("set_variable_parse_json", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Для записи результата |
| `json` | текст | JSON-текст |

#### `variable.get_text_regex_groups`

**Разобрать по регулярному выражению** - Разбирает текст по регулярному выражению и присваивает к переменной найденные совпадения: содержимое всех групп захвата или только указанной группы.

```python
x = variable.text_group.get_text_regex_groups("Привет")
```

Другие формы записи: `variable.get_text_regex_groups` (краткая) · `action("set_variable_get_text_regex_groups", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст |
| `regex` | текст | Регулярное выражение |
| `group` | текст | Группа |
| `match_mode` | [вариант](../enums.md#enumsmatch_mode) | Количество совпадений:<br>`ALL` Все совпадения<br>`FIRST` Только первое совпадение<br>по умолчанию `ALL` |
| `get_group_by` | [вариант](../enums.md#enumsget_group_by) | Получить группу по:<br>`INDEX` Номеру<br>`NAME` Имени<br>по умолчанию `INDEX` |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр (флаг ignore_case):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `multiline` | [вариант](../enums.md#enumsmultiline) | Многострочный режим (флаг multiline):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `literal` | [вариант](../enums.md#enumsliteral) | Воспринимать шаблон дословно (флаг literal):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `unix_lines` | [вариант](../enums.md#enumsunix_lines) | Режим UNIX строк (флаг unix_lines):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `comments` | [вариант](../enums.md#enumscomments) | Разрешить комментарии и игнорирование пробелов (флаг comments):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `dot_matches_all` | [вариант](../enums.md#enumsdot_matches_all) | Режим dotall (флаг dotall):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |
| `cannon_eq` | [вариант](../enums.md#enumscannon_eq) | Каноническая эквивалентность (флаг cannon_eq):<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |

#### `variable.format_timestamp`

**Создать формат времени** - Преобразовывает число (миллисекунды) в указанный формат времени и присваивает результат к переменной.

```python
x = variable.text_group.format_timestamp(1)
```

Другие формы записи: `variable.format_timestamp` (краткая) · `action("set_variable_format_timestamp", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `time` | число | Число для преобразования |
| `pattern` | текст | Шаблон времени (например, mm:ss) |
| `zone_id` | текст | Часовой пояс (GMT±1..13) |
| `locale` | текст | Язык (ru_RU, en_US...) |
| `format` | [вариант](../enums.md#enumsformat) | Формат времени:<br>`CUSTOM` Настраиваемое<br>`DD_MM_YYYY_HH_MM_S` 01/01/1970 00:00:00 (dd_mm_yyyy_hh_mm_s)<br>`DD_MM_YYYY` 01/01/1970 (dd_mm_yyyy)<br>`YYYY_MM_DD_HH_MM_S` 1970/01/01 00:00:00 (yyyy_mm_dd_hh_mm_s)<br>`YYYY_MM_DD` 1970/01/01 (yyyy_mm_dd)<br>`EEE_D_MMMM` Thu, 01 January (eee_d_mmmm)<br>`EEE_MMMM_D` Thu, January 01 (eee_mmmm_d)<br>`EEEE` Thursday (eeee)<br>`HH_MM_SS` 00:00:00 (hh_mm_ss)<br>`H_MM_A` 00:00 AM (h_mm_a)<br>`H_H_M_M_S_S` 00h00m00s (h_h_m_m_s_s)<br>`S_S` 00.00 (s_s)<br>по умолчанию `DD_MM_YYYY_HH_MM_S` |

#### `variable.strip_text`

**Удалить пробелы** - Удаляет пробелы в тексте и присваивает результат к переменной.

```python
x = variable.text_group.strip_text("Привет")
```

Другие формы записи: `variable.strip_text` (краткая) · `action("set_variable_strip_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для изменения |
| `strip_type` | [вариант](../enums.md#enumsstrip_type) | Тип удаления:<br>`ALL` В начале и в конце<br>`START` В начале<br>`END` В конце<br>`INDENT` Отступы<br>по умолчанию `ALL` |

#### `variable.remove_text`

**Удалить текст** - Удаляет весь текст или его часть и присваивает результат к переменной.

```python
x = variable.text_group.remove_text("Привет")
```

Другие формы записи: `variable.remove_text` (краткая) · `action("set_variable_remove_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Исходный текст |
| `remove` | текст, до 18 | Текст для удаления |
| `regex` | [вариант](../enums.md#enumsregex) | Регулярные выражения:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `variable.text_case`

**Установить регистр текста** - Изменяет регистр букв текста и присваивает результат к переменной.

```python
x = variable.text_group.text_case("Привет")
```

Другие формы записи: `variable.text_case` (краткая) · `action("set_variable_text_case", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для установки |
| `case_type` | [вариант](../enums.md#enumscase_type) | Тип регистра:<br>`UPPER` Верхний<br>`LOWER` Нижний<br>`PROPER` Первый символ каждого слова<br>`INVERT` Инвертировать<br>`RANDOM` Случайный<br>по умолчанию `UPPER` |

#### `variable.text`

**Установить текст в переменную** - Объединяет и присваивает к переменной одно или несколько значений текста.

```python
x = variable.text_group.text("Привет", "Привет")
```

Другие формы записи: `variable.text` (краткая) · `action("set_variable_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст, до 21 | Текст для установки |
| `merging` | [вариант](../enums.md#enumsmerging) | Объединение текста:<br>`SPACES` Разделение пробелом<br>`CONCATENATION` Объединение<br>`SEPARATE_LINES` Разделение на строки<br>по умолчанию `SPACES` |

#### `variable.chunk_text`

**Фрагментировать текст** - Фрагментирует текст по указанному числу символов на список строк и присваивает результат к переменной.

```python
x = variable.text_group.chunk_text("Привет")
```

Другие формы записи: `variable.chunk_text` (краткая) · `action("set_variable_chunk_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Фрагментируемый текст |
| `size` | число | Размер фрагмента |

### Присвоение значений

Различные операции присвоения.

#### `variable.remove`

**Очистить переменные** - Очищает значения, которые находятся в переменных.

```python
variable.setting.remove(x, x)
```

Другие формы записи: `variable.remove` (краткая) · `action("set_variable_remove", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variables` | переменная, до 18 | Переменные для удаления значения |

#### `variable.purge`

**Очистить переменные по имени** - Очищает все переменные, подходящие под выбранные имена.

```python
variable.setting.purge("Привет", "Привет")
```

Другие формы записи: `variable.purge` (краткая) · `action("set_variable_purge", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `names` | текст, до 16 | Имена для сравнения |
| `scope` | [вариант](../enums.md#enumsscope) | Тип переменной:<br>`GAME` Игровая<br>`SAVE` Сохранённая<br>`LOCAL` Локальная<br>`LINE` Строчная<br>по умолчанию `GAME` |
| `match` | [вариант](../enums.md#enumsmatch) | Режим сравнения:<br>`EQUALS` Точное соответствие<br>`NAME_CONTAINS` Имя содержит текст<br>`PART_CONTAINS` Текст содержит имя<br>`STARTS_WITH` Имя начинается на<br>`ENDS_WITH` Имя заканчивается на<br>по умолчанию `EQUALS` |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Включено<br>`FALSE` Выключено<br>по умолчанию `FALSE` |

#### `variable.get_list_variables`

**Получить имена переменных** - Получает список имён всех переменных и присваивает результат к переменной.

```python
x = variable.setting.get_list_variables("Привет", "Привет")
```

Другие формы записи: `variable.get_list_variables` (краткая) · `action("set_variable_get_list_variables", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `names` | текст, до 12 | Имена переменных |
| `scope` | [вариант](../enums.md#enumsscope) | Тип переменных:<br>`GAME` Игровые<br>`SAVE` Сохранённые<br>`LOCAL` Локальные<br>`LINE` Строчные<br>по умолчанию `GAME` |
| `match` | [вариант](../enums.md#enumsmatch) | Вид сравнения:<br>`EQUALS` Точное соответствие<br>`NAME_CONTAINS` Содержит<br>`PART_CONTAINS` Содержит часть<br>`STARTS_WITH` Имя начинается на<br>`ENDS_WITH` Имя заканчивается на<br>по умолчанию `EQUALS` |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.value`

**Установить значение (=)** - Присваивает значение к переменной.

```python
x = variable.setting.value("Привет")
```

Другие формы записи: `variable.value` (краткая) · `action("set_variable_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | любое | Значение для присвоения |

#### `variable.multiple`

**Установить значения нескольких переменных (=)** - Присваивает указанные значения к указанным переменным.

```python
x = variable.setting.multiple("Привет", "Привет")
```

Другие формы записи: `variable.multiple` (краткая) · `action("set_variable_multiple", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variables` | результат: переменная, до 20 | Переменные для присвоения |
| `values` | любое, до 20 | Значения для присвоения |

#### `variable.random`

**Установить случайное значение** - Присваивает случайное значение к переменной.

```python
x = variable.setting.random("Привет", "Привет")
```

Другие формы записи: `variable.random` (краткая) · `action("set_variable_random", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `values` | любое, до 21 | Значения для выбора |

### Числовые операции

Различные числовые операции.

#### `variable.atan2`

**Арктангенс значений (atan2)** - Возвращает арктангенс от двух указанных чисел.

```python
x = variable.numerical.atan2(1)
```

Другие формы записи: `variable.atan2` (краткая) · `action("set_variable_atan2", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `y` | число | Первое число (y) |
| `x` | число | Второе число (x) |

#### `variable.find_nearest_number`

**Ближайшее число** - Находит среди указанных чисел ближайшее к заданному числу и присваивает результат к переменной.

```python
x = variable.numerical.find_nearest_number(1)
```

Другие формы записи: `variable.find_nearest_number` (краткая) · `action("set_variable_find_nearest_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число |
| `numbers` | число, до 21 | Числа для поиска |

#### `variable.subtract`

**Вычитание чисел (-)** - Присваивает к переменной разницу чисел.

```python
x = variable.numerical.subtract(1, 2)
```

Другие формы записи: `variable.subtract` (краткая) · `action("set_variable_subtract", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для вычитания |

#### `variable.gamma_function`

**Гамма-функция** - Возвращает гамма-функцию числа и присваивает к переменной.

- Гамма-функция может быть представлена как (n-1)!, где n - заданное число.
- Является обобщением факториала.

```python
x = variable.numerical.gamma_function(1)
```

Другие формы записи: `variable.gamma_function` (краткая) · `action("set_variable_gamma_function", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число |

#### `variable.divide`

**Деление чисел (÷)** - Присваивает к переменной частное чисел.

```python
x = variable.numerical.divide(1, 2)
```

Другие формы записи: `variable.divide` (краткая) · `action("set_variable_divide", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для деления |
| `division_mode` | [вариант](../enums.md#enumsdivision_mode) | Режим деления:<br>`DEFAULT` Без округления<br>`ROUND_TO_INT` Обычное округление<br>`FLOOR` Округлить до меньшего<br>`CEIL` Округлить до большего<br>по умолчанию `DEFAULT` |

#### `variable.lerp_number`

**Интерполировать число** - Вычисляет число между двумя числами с определённым коэффициентом и присваивает результат к переменной. При коэффициенте 0 будет возвращено первое число, при 1 - второе, при 0.5 - среднее значение.

```python
x = variable.numerical.lerp_number(1)
```

Другие формы записи: `variable.lerp_number` (краткая) · `action("set_variable_lerp_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `start` | число | Первое число |
| `stop` | число | Второе число |
| `amount` | число | Коэффициент (от 0 до 1) |
| `easing` | [вариант](../enums.md#enumseasing) | Тип плавности:<br>`NONE` Без плавности<br>`EASE_IN_SINE` Синусоидальное ускорение<br>`EASE_OUT_SINE` Синусоидальное замедление<br>`EASE_IN_OUT_SINE` Синусоидальное ускорение и замедление<br>`EASE_IN_QUAD` Квадратичное ускорение<br>`EASE_OUT_QUAD` Квадратичное замедление<br>`EASE_IN_OUT_QUAD` Квадратичное ускорение и замедление<br>`EASE_IN_CUBIC` Кубическое ускорение<br>`EASE_OUT_CUBIC` Кубическое замедление<br>`EASE_IN_OUT_CUBIC` Кубическое ускорение и замедление<br>`EASE_IN_EXPO` Экспоненциальное ускорение<br>`EASE_OUT_EXPO` Экспоненциальное замедление<br>`EASE_IN_OUT_EXPO` Экспоненциальное ускорение и замедление<br>`EASE_IN_CIRC` Круговое ускорение<br>`EASE_OUT_CIRC` Круговое замедление<br>`EASE_IN_OUT_CIRC` Круговое ускорение и замедление<br>`EASE_IN_BACK` Ускорение с отскоком назад<br>`EASE_OUT_BACK` Замедление с перелётом<br>`EASE_IN_OUT_BACK` Ускорение и замедление с отскоком<br>`EASE_IN_ELASTIC` Ускорение с упругостью<br>`EASE_OUT_ELASTIC` Замедление с упругостью<br>`EASE_IN_OUT_ELASTIC` Ускорение и замедление с упругостью<br>`EASE_IN_BOUNCE` Ускорение с отскоками<br>`EASE_OUT_BOUNCE` Замедление с отскоками<br>`EASE_IN_OUT_BOUNCE` Ускорение и замедление с отскоками<br>по умолчанию `NONE` |

#### `variable.root`

**Корень числа (√)** - Присваивает к переменной значение корня с выбранным подкоренным числом и показателем.

```python
x = variable.numerical.root(1)
```

Другие формы записи: `variable.root` (краткая) · `action("set_variable_root", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `base` | число | Подкоренное число |
| `root` | число | Показатель корня |

#### `variable.cosine`

**Косинус числа** - Возвращает косинус от числа.

```python
x = variable.numerical.cosine(1)
```

Другие формы записи: `variable.cosine` (краткая) · `action("set_variable_cosine", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для получения косинуса |
| `variant` | [вариант](../enums.md#enumsvariant) | Тип операции:<br>`COSINE` Косинус<br>`ARCCOSINE` Арккосинус<br>`HYPERBOLIC_COSINE` Гиперболический косинус<br>`HYPERBOLIC_ARCCOSINE` Гиперболический арккосинус<br>по умолчанию `COSINE` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.cotangent`

**Котангенс числа** - Возвращает котангенс от числа.

```python
x = variable.numerical.cotangent(1)
```

Другие формы записи: `variable.cotangent` (краткая) · `action("set_variable_cotangent", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для получения котангенса |
| `variant` | [вариант](../enums.md#enumsvariant) | Тип операции:<br>`COTANGENT` Котангенс<br>`ARCCOTANGENT` Арккотангенс<br>`HYPERBOLIC_COTANGENT` Гиперболический котангенс<br>`HYPERBOLIC_ARCCOTANGENT` Гиперболический арккотангенс<br>по умолчанию `COTANGENT` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.log`

**Логарифм числа (log)** - Присваивает к переменной значение логарифма с выбранным аргументом и основанием.

```python
x = variable.numerical.log(1)
```

Другие формы записи: `variable.log` (краткая) · `action("set_variable_log", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Аргумент логарифма |
| `base` | число | Основание логарифма |

#### `variable.max`

**Максимальное значение** - Присваивает к переменной наибольшее из указанных чисел.

```python
x = variable.numerical.max(1, 2)
```

Другие формы записи: `variable.max` (краткая) · `action("set_variable_max", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для выбора |

#### `variable.mathematical_expectation`

**Математическое ожидание** - Вычисляет математическое ожидание, то есть средневзвешенное значение всех возможных исходов случайной величины, и присваивает результат к переменной. Вычисляется как Σ nᵢ * pᵢ, где n - исход, p - его вероятность.

```python
x = variable.numerical.mathematical_expectation(1, 2)
```

Другие формы записи: `variable.mathematical_expectation` (краткая) · `action("set_variable_mathematical_expectation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `values` | число, до 15 | Исходы |
| `probabilities` | число, до 15 | Вероятности |

#### `variable.median`

**Медианное значение** - Присваивает к переменной медианное (серединное) значение чисел.

```python
x = variable.numerical.median(1, 2)
```

Другие формы записи: `variable.median` (краткая) · `action("set_variable_median", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для получения значения |

#### `variable.min`

**Минимальное значение** - Присваивает к переменной наименьшее из указанных чисел.

```python
x = variable.numerical.min(1, 2)
```

Другие формы записи: `variable.min` (краткая) · `action("set_variable_min", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для выбора |

#### `variable.absolute`

**Модуль числа** - Присваивает к переменной значение модуля выбранного числа.

```python
x = variable.numerical.absolute(1)
```

Другие формы записи: `variable.absolute` (краткая) · `action("set_variable_absolute", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число в модуле |

#### `variable.gaussian_distribution`

**Нормально распределённое случайное число** - Выдаёт случайное число, близкое к среднему значению μ, со стандартным отклонением σ с шансом, заданным графиком нормального распределения.

```python
x = variable.numerical.gaussian_distribution(1)
```

Другие формы записи: `variable.gaussian_distribution` (краткая) · `action("set_variable_gaussian_distribution", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `deviant` | число | Отклонение σ от среднего значения μ |
| `mean` | число | Среднее значение μ |
| `distribution` | [вариант](../enums.md#enumsdistribution) | Тип σ отклонения:<br>`NORMAL` Полное отклонение<br>`FOLDER_NORMAL` Отклонение только в сторону >= μ<br>по умолчанию `NORMAL` |

#### `variable.warp`

**Обернуть число** - Проверяет, находится ли число между двумя границами, и если нет, оборачивает его вокруг этой границы.

```python
x = variable.numerical.warp(1)
```

Другие формы записи: `variable.warp` (краткая) · `action("set_variable_warp", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для оборачивания |
| `min` | число | Минимальное значение |
| `max` | число | Максимальное значение |

#### `variable.clamp`

**Ограничить число** - Проверяет, находится ли число между минимальным и максимальным значением, и если нет, устанавливает его на ближайшее.

```python
x = variable.numerical.clamp(1)
```

Другие формы записи: `variable.clamp` (краткая) · `action("set_variable_clamp", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для ограничения |
| `min` | число | Минимальное значение |
| `max` | число | Максимальное значение |

#### `variable.round`

**Округлить число** - Присваивает к переменной округлённое выбранным способом число.

```python
x = variable.numerical.round(1)
```

Другие формы записи: `variable.round` (краткая) · `action("set_variable_round", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для округления |
| `precision` | число | Количество цифр после целой части |
| `round_type` | [вариант](../enums.md#enumsround_type) | Способ округления:<br>`ROUND` Обычное округление<br>`FLOOR` Округление до меньшего<br>`CEIL` Округление до большего<br>по умолчанию `ROUND` |

#### `variable.remainder`

**Остаток от деления (%)** - Присваивает к переменной остаток от деления двух чисел.

```python
x = variable.numerical.remainder(1)
```

Другие формы записи: `variable.remainder` (краткая) · `action("set_variable_remainder", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `dividend` | число | Делимое |
| `divisor` | число | Делитель |
| `remainder_mode` | [вариант](../enums.md#enumsremainder_mode) | Режим работы:<br>`REMAINDER` Остаток от деления (оставляет знак делимого)<br>`MODULO` Остаток по модулю (оставляет знак делителя)<br>по умолчанию `REMAINDER` |

#### `variable.decrement`

**Отнимание (-=)** - Отнимает от переменной выбранное число.

```python
x = variable.numerical.decrement(1)
```

Другие формы записи: `variable.decrement` (краткая) · `action("set_variable_decrement", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для изменения |
| `number` | число | Число для отнимания |

#### `variable.map_range`

**Перевести число в другой диапазон** - Переводит число из одного диапазона в другой с сохранением пропорции и присваивает результат к переменной.

```python
x = variable.numerical.map_range(1)
```

Другие формы записи: `variable.map_range` (краткая) · `action("set_variable_map_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для изменения |
| `from_start` | число | Нижний предел изначального диапазона |
| `from_stop` | число | Верхний предел изначального диапазона |
| `to_start` | число | Нижний предел нового диапазона |
| `to_stop` | число | Верхний предел нового диапазона |

#### `variable.bitwise_operation`

**Побитовая операция над числами** - Присваивает к переменной результат побитовой операции над числами.

```python
x = variable.numerical.bitwise_operation(1)
```

Другие формы записи: `variable.bitwise_operation` (краткая) · `action("set_variable_bitwise_operation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `operand1` | число | Первый операнд |
| `operand2` | число | Второй операнд |
| `operator` | [вариант](../enums.md#enumsoperator) | Тип операции:<br>`OR` ИЛИ (or)<br>`AND` И (and)<br>`NOT` НЕ (not)<br>`XOR` Исключающее ИЛИ (xor)<br>`LEFT_SHIFT` Сдвиг влево (left_shift)<br>`RIGHT_SHIFT` Сдвиг вправо (right_shift)<br>`UNSIGNED_RIGHT_SHIFT` Беззнаковый сдвиг вправо (unsigned_right_shift)<br>`LEFT_ROTATE` Левое вращение (left_rotate)<br>`RIGHT_ROTATE` Правое вращение (right_rotate)<br>по умолчанию `OR` |

#### `variable.convert_text_to_number`

**Преобразовать текст в число** - Преобразует текст в число и присваивает результат к переменной. Если указано основание системы счисления, отличное от 10, текст считается целым числом в этой системе и переводится в десятичную.

```python
x = variable.numerical.convert_text_to_number("Привет")
```

Другие формы записи: `variable.convert_text_to_number` (краткая) · `action("set_variable_convert_text_to_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `text` | текст | Текст для преобразования |
| `radix` | число | Основание системы счисления (2 - 36) |

#### `variable.increment`

**Прибавление (+=)** - Прибавляет к переменной выбранное число.

```python
x = variable.numerical.increment(1)
```

Другие формы записи: `variable.increment` (краткая) · `action("set_variable_increment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для изменения |
| `number` | число | Число для прибавления |

#### `variable.sine`

**Синус числа** - Возвращает синус от числа.

```python
x = variable.numerical.sine(1)
```

Другие формы записи: `variable.sine` (краткая) · `action("set_variable_sine", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для получения синуса |
| `variant` | [вариант](../enums.md#enumsvariant) | Тип операции:<br>`SINE` Синус<br>`ARCSINE` Арксинус<br>`HYPERBOLIC_SINE` Гиперболический синус<br>`HYPERBOLIC_ARCSINE` Гиперболический арксинус<br>по умолчанию `SINE` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.add`

**Сложение чисел (+)** - Присваивает к переменной сумму чисел.

```python
x = variable.numerical.add(1, 2)
```

Другие формы записи: `variable.add` (краткая) · `action("set_variable_add", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для суммирования |

#### `variable.random_number`

**Случайное число** - Присваивает к переменной случайное целое или дробное число в указанном диапазоне.

```python
x = variable.numerical.random_number(1)
```

Другие формы записи: `variable.random_number` (краткая) · `action("set_variable_random_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `min` | число | Минимальное значение |
| `max` | число | Максимальное значение |
| `integer` | [вариант](../enums.md#enumsinteger) | Тип числа:<br>`TRUE` Целое<br>`FALSE` Дробное<br>по умолчанию `TRUE` |

#### `variable.average`

**Среднее значение** - Присваивает к переменной среднее значение чисел.

```python
x = variable.numerical.average(1, 2)
```

Другие формы записи: `variable.average` (краткая) · `action("set_variable_average", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для получения значения |
| `type` | [вариант](../enums.md#enumstype) | Тип значения:<br>`ARITHMETIC` Среднее арифметическое<br>`GEOMETRIC` Среднее геометрическое<br>`HARMONIC` Среднее гармоническое<br>`QUADRATIC` Среднее квадратическое<br>по умолчанию `ARITHMETIC` |

#### `variable.pow`

**Степень числа (^)** - Присваивает к переменной значение степени с выбранным основанием и показателем.

```python
x = variable.numerical.pow(1)
```

Другие формы записи: `variable.pow` (краткая) · `action("set_variable_pow", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `base` | число | Основание степени |
| `power` | число | Показатель степени |

#### `variable.tangent`

**Тангенс числа** - Возвращает тангенс от числа.

```python
x = variable.numerical.tangent(1)
```

Другие формы записи: `variable.tangent` (краткая) · `action("set_variable_tangent", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `number` | число | Число для получения тангенса |
| `variant` | [вариант](../enums.md#enumsvariant) | Тип операции:<br>`TANGENT` Тангенс<br>`ARCTANGENT` Арктангенс<br>`HYPERBOLIC_TANGENT` Гиперболический тангенс<br>`HYPERBOLIC_ARCTANGENT` Гиперболический арктангенс<br>по умолчанию `TANGENT` |
| `input` | [вариант](../enums.md#enumsinput) | Тип угла:<br>`DEGREES` Градусы<br>`RADIANS` Радианы<br>по умолчанию `DEGREES` |

#### `variable.multiply`

**Умножение чисел (×)** - Присваивает к переменной произведение чисел.

```python
x = variable.numerical.multiply(1, 2)
```

Другие формы записи: `variable.multiply` (краткая) · `action("set_variable_multiply", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `value` | число, до 21 | Числа для умножения |

#### `variable.voronoi_noise_3d`

**Шум Вороного** - Присваивает к переменной значение шума Вороного в определённом местоположении. Возвращает число от 0 до 1 или от -1 до 1 в зависимости от параметра "Диапазон значений".

```python
x = variable.numerical.voronoi_noise_3d(location(0, 64, 0))
```

Другие формы записи: `variable.voronoi_noise_3d` (краткая) · `action("set_variable_voronoi_noise_3d", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения шума |
| `seed` | число | Ключ шума |
| `frequency` | число | Частота шума |
| `displacement` | число | Смещение шума |
| `range_mode` | [вариант](../enums.md#enumsrange_mode) | Диапазон значений:<br>`ZERO_TO_ONE` От 0 до 1<br>`FULL_RANGE` От -1 до 1<br>по умолчанию `ZERO_TO_ONE` |
| `enable_distance` | [вариант](../enums.md#enumsenable_distance) | Режим расстояния:<br>`TRUE` Включить<br>`FALSE` Выключить<br>по умолчанию `FALSE` |

#### `variable.perlin_noise_3d`

**Шум Перлина** - Присваивает к переменной значение шума Перлина в указанном местоположении. Диапазон результата зависит от параметра "Диапазон значений".

```python
x = variable.numerical.perlin_noise_3d(location(0, 64, 0))
```

Другие формы записи: `variable.perlin_noise_3d` (краткая) · `action("set_variable_perlin_noise_3d", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения шума |
| `seed` | число | Ключ шума |
| `loc_frequency` | число | Частота шума |
| `octaves` | число | Количество октав шума (1-8) |
| `frequency` | число | Частота октав шума |
| `amplitude` | число | Амплитуда октав шума |
| `range_mode` | [вариант](../enums.md#enumsrange_mode) | Диапазон значений:<br>`ZERO_TO_ONE` От 0 до 1<br>`FULL_RANGE` Полный диапазон (от -1 до 1 или больше)<br>по умолчанию `FULL_RANGE` |
| `normalized` | [вариант](../enums.md#enumsnormalized) | Нормализация значений:<br>`TRUE` Нормализовать<br>`FALSE` Не нормализовать<br>по умолчанию `TRUE` |

#### `variable.simplex_noise_3d`

**Шум Симплекс** - Присваивает к переменной значение шума Симплекс в определённом местоположении. Возвращает число от -1 до 1 или от 0 до 1 в зависимости от параметра "Диапазон значений".

```python
x = variable.numerical.simplex_noise_3d(location(0, 64, 0))
```

Другие формы записи: `variable.simplex_noise_3d` (краткая) · `action("set_variable_simplex_noise_3d", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение для получения шума |
| `seed` | число | Ключ шума |
| `loc_frequency` | число | Частота шума |
| `octaves` | число | Количество октав шума (1-8) |
| `frequency` | число | Частота октав шума |
| `amplitude` | число | Амплитуда октав шума |
| `range_mode` | [вариант](../enums.md#enumsrange_mode) | Диапазон значений:<br>`ZERO_TO_ONE` От 0 до 1<br>`FULL_RANGE` Полный диапазон (от -1 до 1 или больше)<br>по умолчанию `FULL_RANGE` |
| `normalized` | [вариант](../enums.md#enumsnormalized) | Нормализация значений:<br>`TRUE` Нормализовать<br>`FALSE` Не нормализовать<br>по умолчанию `TRUE` |

### Прочее

#### `variable.add_item_stored_enchantment`

**Добавить хранимое зачарование предмету** - Добавляет хранимое зачарование предмету и присваивает результат к переменной.

```python
x = variable.other.add_item_stored_enchantment(item("stone"))
```

Другие формы записи: `variable.add_item_stored_enchantment` (краткая) · `action("set_variable_add_item_stored_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment` | текст | Хранимое зачарование |
| `level` | число | Уровень зачарования |

#### `variable.append_list`

**Объединить два списка** - Объединяет два указанных списка в один.

```python
x = variable.other.append_list([1, 2])
```

Другие формы записи: `variable.append_list` (краткая) · `action("set_variable_append_list", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `list_1` | список | Первый список |
| `list_2` | список | Второй список |

#### `variable.append_map`

**Объединить словари** - Объединяет два словаря и присваивает результат к переменной.

```python
x = variable.other.append_map({"a": 1})
```

Другие формы записи: `variable.append_map` (краткая) · `action("set_variable_append_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Первый словарь |
| `other_map` | словарь | Второй словарь |

#### `variable.clear_map`

**Очистить словарь** - Очищает словарь.

```python
x = variable.other.clear_map()
```

Другие формы записи: `variable.clear_map` (краткая) · `action("set_variable_clear_map", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `map` | результат: переменная | Словарь для очистки |

#### `variable.get_tile_block_nbt`

**Получить NBT-теги блока-сущности** - Получает значение NBT-тега блока-сущности по указанному пути и присваивает результат к переменной.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
x = variable.block.get_tile_block_nbt(location(0, 64, 0))
```

Другие формы записи: `variable.get_tile_block_nbt` (краткая) · `action("set_variable_get_tile_block_nbt", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока-сущности |
| `path` | текст, до 21 | Путь |
| `value_type` | [вариант](../enums.md#enumsvalue_type) | Тип данных:<br>`ANY_VALUE` Любое значение<br>`NBT_STRING` NBT-строка<br>по умолчанию `ANY_VALUE` |

#### `variable.get_item_custom_model_data`

**Получить данные модели предмета** - Получает данные модели предмета (CustomModelData) и присваивает результат к переменной. Если данных нет, присваивается 0.

```python
x = variable.other.get_item_custom_model_data(item("stone"))
```

Другие формы записи: `variable.get_item_custom_model_data` (краткая) · `action("set_variable_get_item_custom_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.get_map_value_by_index`

**Получить значение словаря по индексу** - Получает значение по индексу и присваивает результат к переменной.

```python
x = variable.other.get_map_value_by_index({"a": 1})
```

Другие формы записи: `variable.get_map_value_by_index` (краткая) · `action("set_variable_get_map_value_by_index", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для получения значения |
| `index` | число | Индекс значения |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_tile_block_custom_tag`

**Получить кастомный тег блока-сущности** - Получает значение кастомного тега блока-сущности и присваивает результат к переменной.

- Работает с: Блоками-сущностями (сундуки, таблички, бочки и т.д.)

```python
x = variable.block.get_tile_block_custom_tag(location(0, 64, 0))
```

Другие формы записи: `variable.get_tile_block_custom_tag` (краткая) · `action("set_variable_get_tile_block_custom_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `location` | местоположение | Местоположение блока-сущности |
| `tag_name` | текст | Имя кастомного тега |
| `default_value` | любое | Значение по умолчанию |

#### `variable.get_map_key_by_index`

**Получить ключ словаря по индексу** - Получает ключ по индексу и присваивает результат к переменной.

```python
x = variable.other.get_map_key_by_index({"a": 1})
```

Другие формы записи: `variable.get_map_key_by_index` (краткая) · `action("set_variable_get_map_key_by_index", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `map` | словарь | Словарь для получения ключа |
| `index` | число | Индекс ключа |
| `default_value` | любое | Значение по умолчанию |

#### `variable.ray_trace_result`

**Получить результат рейкаста** - Запускает луч с заданными параметрами. При столкновении луча с указанными объектами (с сущностью или блоком) можно получить местоположение падения луча, местоположение и сторону блока, UUID сущности и сторону хитбокса. Ширина луча работает только на сущности (увеличивает или уменьшает хитбоксы существ).

```python
variable_for_hit_location, variable_for_hit_block_location, variable_for_hit_block_face, variable_for_hit_entity_uuid = variable.other.ray_trace_result(location(0, 64, 0))
```

Другие формы записи: `variable.ray_trace_result` (краткая) · `action("set_variable_ray_trace_result", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `start` | местоположение | Начало луча |
| `ray_size` | число | Ширина луча |
| `max_distance` | число | Длина луча |
| `ray_collision_mode` | [вариант](../enums.md#enumsray_collision_mode) | Столкновение с объектами:<br>`ONLY_BLOCKS` Только с блоками<br>`BLOCKS_AND_ENTITIES` С блоками и сущностями<br>`ONLY_ENTITIES` Только с сущностями<br>по умолчанию `ONLY_BLOCKS` |
| `ignore_passable_blocks` | [вариант](../enums.md#enumsignore_passable_blocks) | Игнорировать проходимые блоки:<br>`TRUE` Игнорировать<br>`FALSE` Не игнорировать<br>по умолчанию `TRUE` |
| `fluid_collision_mode` | [вариант](../enums.md#enumsfluid_collision_mode) | Столкновение с жидкостью:<br>`NEVER` Полностью игнорировать<br>`SOURCE_ONLY` Учитывать только источник жидкости<br>`ALWAYS` Не игнорировать<br>по умолчанию `NEVER` |
| `variable_for_hit_location` | результат: переменная | Точка попадания луча |
| `variable_for_hit_block_location` | результат: переменная | Местоположение блока |
| `variable_for_hit_block_face` | результат: переменная | Сторона блока/хитбокса |
| `variable_for_hit_entity_uuid` | результат: переменная | UUID сущности |
| `entities` | список | Имена или UUID сущностей для столкновения (по умолчанию - все игроки и сущности) |
| `blocks` | блок, до 14 | Фильтруемые блоки |

#### `variable.get_item_stored_enchantments`

**Получить хранимые зачарования предмета** - Получает хранимые зачарования предмета и присваивает результат к переменной.

```python
x = variable.other.get_item_stored_enchantments(item("stone"))
```

Другие формы записи: `variable.get_item_stored_enchantments` (краткая) · `action("set_variable_get_item_stored_enchantments", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.remove_item_custom_model_data`

**Удалить данные модели предмета** - Удаляет данные модели предмета (CustomModelData) и присваивает результат к переменной.

```python
x = variable.other.remove_item_custom_model_data(item("stone"))
```

Другие формы записи: `variable.remove_item_custom_model_data` (краткая) · `action("set_variable_remove_item_custom_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |

#### `variable.remove_item_stored_enchantment`

**Удалить хранимое зачарование предмета** - Удаляет указанное хранимое зачарование предмета и присваивает результат к переменной.

```python
x = variable.other.remove_item_stored_enchantment(item("stone"))
```

Другие формы записи: `variable.remove_item_stored_enchantment` (краткая) · `action("set_variable_remove_item_stored_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `enchantment` | текст | Зачарование |

#### `variable.set_item_custom_model_data`

**Установить данные модели предмета** - Устанавливает данные модели предмета (CustomModelData) и присваивает результат к переменной.

```python
x = variable.other.set_item_custom_model_data(item("stone"))
```

Другие формы записи: `variable.set_item_custom_model_data` (краткая) · `action("set_variable_set_item_custom_model_data", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `item` | предмет | Предмет |
| `model` | число | Номер модели |

### Прочие действия

Действия, не относящиеся к другим категориям.

#### `variable.get_sound_variation`

**Получить вариацию звука** - Получает вариацию звука и присваивает результат к переменной.

- Возвращает пустой текст, если используется случайный сид.

```python
x = variable.misc.get_sound_variation(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.get_sound_variation` (краткая) · `action("set_variable_get_sound_variation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для получения значения |

#### `variable.get_sound_pitch`

**Получить высоту звука** - Присваивает к переменной значение высоты звука.

```python
x = variable.misc.get_sound_pitch(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.get_sound_pitch` (краткая) · `action("set_variable_get_sound_pitch", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для получения значения |

#### `variable.get_sound_volume_action`

**Получить громкость звука** - Присваивает к переменной значение громкости звука.

```python
x = variable.misc.get_sound_volume_action(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.get_sound_volume_action` (краткая) · `action("set_variable_get_sound_volume_action", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для получения значения |

#### `variable.get_potion_effect_duration`

**Получить длительность зелья** - Присваивает к переменной значение длительности зелья.

```python
x = variable.misc.get_potion_effect_duration(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.get_potion_effect_duration` (краткая) · `action("set_variable_get_potion_effect_duration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |

#### `variable.get_block_sound`

**Получить звук блока** - Получает звук указанного блока и присваивает его к переменной.

```python
x = variable.misc.get_block_sound(block("minecraft:stone"))
```

Другие формы записи: `variable.get_block_sound` (краткая) · `action("set_variable_get_block_sound", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `block` | блок | Блок |
| `source` | [вариант](../enums.md#enumssource) | Источник звука:<br>`BREAK` Ломание<br>`PLACE` Установка<br>`HIT` Процесс ломания<br>`FALL` Падение на блок<br>`STEP` Передвижение по блоку<br>по умолчанию `BREAK` |

#### `variable.get_sound_source`

**Получить источник звука** - Получает источник звука и присваивает результат к переменной.

```python
x = variable.misc.get_sound_source(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.get_sound_source` (краткая) · `action("set_variable_get_sound_source", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для получения значения |

#### `variable.get_template_code`

**Получить код из шаблона** - Присваивает к переменной код из шаблона.

```python
x = variable.misc.get_template_code(item("stone"))
```

Другие формы записи: `variable.get_template_code` (краткая) · `action("set_variable_get_template_code", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `template` | предмет | Шаблон |
| `return_type` | [вариант](../enums.md#enumsreturn_type) | Возвращаемое значение:<br>`TEXT` Текст JSON<br>`MAP` Словарь<br>по умолчанию `TEXT` |

#### `variable.get_dialog_text`

**Получить текст из диалогового окна** - Получает текст, введённый игроком в поле с указанным ID, и присваивает результат к переменной. Для переключателя возвращает true или false, для выбора варианта - ID выбранного варианта.

```python
x = variable.misc.get_dialog_text("Привет")
```

Другие формы записи: `variable.get_dialog_text` (краткая) · `action("set_variable_get_dialog_text", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `input_id` | текст | ID поля |

#### `variable.get_sound_type`

**Получить тип звука** - Присваивает к переменной значение типа звука.

```python
x = variable.misc.get_sound_type(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.get_sound_type` (краткая) · `action("set_variable_get_sound_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для получения значения |

#### `variable.get_potion_effect_type`

**Получить тип зелья** - Присваивает к переменной значение типа зелья.

```python
x = variable.misc.get_potion_effect_type(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.get_potion_effect_type` (краткая) · `action("set_variable_get_potion_effect_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |

#### `variable.get_entity_types_by_tag`

**Получить типы сущностей по Minecraft-тегу** - Получает список типов сущностей с указанным Minecraft-тегом (например, "aquatic") и присваивает результат к переменной.

```python
x = variable.misc.get_entity_types_by_tag("Привет")
```

Другие формы записи: `variable.get_entity_types_by_tag` (краткая) · `action("set_variable_get_entity_types_by_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `namespace` | текст | Minecraft-тег |
| `result_type` | [вариант](../enums.md#enumsresult_type) | Тип результата:<br>`ID` ID типа сущности<br>`TRANSLATION_KEY` Переводимое название сущности<br>по умолчанию `ID` |

#### `variable.get_potion_effect_amplifier`

**Получить усиление зелья** - Присваивает к переменной значение силы зелья.

```python
x = variable.misc.get_potion_effect_amplifier(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.get_potion_effect_amplifier` (краткая) · `action("set_variable_get_potion_effect_amplifier", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |

#### `variable.get_color_channels`

**Получить цветовые каналы** - Получает числовые значения RGB/HSB/HSL цвета в виде списка.

```python
x = variable.misc.get_color_channels("Привет")
```

Другие формы записи: `variable.get_color_channels` (краткая) · `action("set_variable_get_color_channels", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `color` | текст | Цвет для получения значения |
| `color_channels` | [вариант](../enums.md#enumscolor_channels) | Цветовой канал:<br>`RGB` RGB<br>`HSB` HSB<br>`HSL` HSL<br>по умолчанию `RGB` |

#### `variable.get_dialog_number`

**Получить число из диалогового окна** - Присваивает к переменной число, выбранное игроком на ползунке с указанным ID.

```python
x = variable.misc.get_dialog_number("Привет")
```

Другие формы записи: `variable.get_dialog_number` (краткая) · `action("set_variable_get_dialog_number", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `input_id` | текст | ID поля |

#### `variable.to_hsb`

**Создать HSB-цвет** - Создаёт HEX-цвет на основе оттенка, насыщенности и яркости.

```python
x = variable.misc.to_hsb(1)
```

Другие формы записи: `variable.to_hsb` (краткая) · `action("set_variable_to_hsb", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `hue` | число | Оттенок (0 - 360) |
| `saturation` | число | Насыщенность (0 - 100) |
| `brightness` | число | Яркость (0 - 100) |

#### `variable.to_hsl`

**Создать HSL-цвет** - Создаёт HEX-цвет на основе оттенка, насыщенности и светлоты.

```python
x = variable.misc.to_hsl(1)
```

Другие формы записи: `variable.to_hsl` (краткая) · `action("set_variable_to_hsl", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `hue` | число | Оттенок (0 - 360) |
| `saturation` | число | Насыщенность (0 - 100) |
| `lightness` | число | Светлота (0 - 100) |

#### `variable.to_rgb`

**Создать RGB-цвет** - Создаёт HEX-цвет в зависимости от красного, зелёного и синего каналов.

```python
x = variable.misc.to_rgb(1)
```

Другие формы записи: `variable.to_rgb` (краткая) · `action("set_variable_to_rgb", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `red` | число | Красный канал (0 - 255) |
| `green` | число | Зелёный канал (0 - 255) |
| `blue` | число | Синий канал (0 - 255) |

#### `variable.set_sound_variation`

**Установить вариацию звука** - Устанавливает вариацию звука и присваивает результат к переменной.

- Случайный сид, если не удалось установить.
- Можно указать как текстовую вариацию, так и числовой сид.

```python
x = variable.misc.set_sound_variation(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.set_sound_variation` (краткая) · `action("set_variable_set_sound_variation", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для изменения |
| `variation` | текст | Вариация |

#### `variable.set_sound_pitch`

**Установить высоту звука** - Устанавливает высоту звука (от 0.5 до 2) и присваивает результат к переменной.

```python
x = variable.misc.set_sound_pitch(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.set_sound_pitch` (краткая) · `action("set_variable_set_sound_pitch", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для изменения |
| `pitch` | число | Новое значение высоты |

#### `variable.set_sound_volume_action`

**Установить громкость звука** - Устанавливает громкость звука (не меньше 0) и присваивает результат к переменной.

```python
x = variable.misc.set_sound_volume_action(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.set_sound_volume_action` (краткая) · `action("set_variable_set_sound_volume_action", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для изменения |
| `volume` | число | Новое значение громкости |

#### `variable.set_potion_effect_duration`

**Установить длительность зелья** - Устанавливает зелью длительность эффекта в тиках и присваивает результат к переменной.

```python
x = variable.misc.set_potion_effect_duration(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.set_potion_effect_duration` (краткая) · `action("set_variable_set_potion_effect_duration", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |
| `duration` | число | Длительность |

#### `variable.set_sound_source`

**Установить источник звука** - Устанавливает источник звука и присваивает результат к переменной.

```python
x = variable.misc.set_sound_source(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.set_sound_source` (краткая) · `action("set_variable_set_sound_source", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для изменения |
| `source` | [вариант](../enums.md#enumssource) | Источник звука:<br>`MASTER` Общий (master)<br>`MUSIC` Музыка (music)<br>`RECORD` Музыкальные блоки (record)<br>`WEATHER` Погода (weather)<br>`BLOCK` Блоки (block)<br>`HOSTILE` Враждебные существа (hostile)<br>`NEUTRAL` Дружелюбные существа (neutral)<br>`PLAYER` Игроки (player)<br>`AMBIENT` Окружение (ambient)<br>`VOICE` Голос/Речь (voice)<br>`UI` Интерфейс (ui)<br>по умолчанию `MASTER` |

#### `variable.set_template_code`

**Установить код в шаблон** - Устанавливает код в шаблон и присваивает результат к переменной.

```python
x = variable.misc.set_template_code(item("stone"))
```

Другие формы записи: `variable.set_template_code` (краткая) · `action("set_variable_set_template_code", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `template` | предмет | Шаблон |
| `code` | любое | Словарь/текст JSON |

#### `variable.set_sound_type`

**Установить тип звука** - Устанавливает тип звуку и присваивает результат к переменной.

```python
x = variable.misc.set_sound_type(sound("minecraft:entity.experience_orb.pickup"))
```

Другие формы записи: `variable.set_sound_type` (краткая) · `action("set_variable_set_sound_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `sound` | звук | Звук для установки |
| `namespace` | текст | Пространство имён (minecraft и т.д.) |
| `value` | текст | ID звука |

#### `variable.set_potion_effect_amplifier`

**Установить усиление зелья** - Устанавливает силу зелью и присваивает результат к переменной.

```python
x = variable.misc.set_potion_effect_amplifier(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.set_potion_effect_amplifier` (краткая) · `action("set_variable_set_potion_effect_amplifier", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |
| `amplifier` | число | Сила зелья |

#### `variable.set_potion_effect_type`

**Установить эффект зелью** - Устанавливает зелью эффект по ID и присваивает результат к переменной.

```python
x = variable.misc.set_potion_effect_type(potion("minecraft:speed", duration=100))
```

Другие формы записи: `variable.set_potion_effect_type` (краткая) · `action("set_variable_set_potion_effect_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `potion` | зелье | Зелье |
| `effect_type` | текст | ID эффекта |

## Условия

#### `variable.block_is_minecraft_tagged`

**Блок имеет Minecraft-тег** - Проверяет, имеет ли блок указанный Minecraft-тег (например, "mineable/shovel").

- Minecraft-тег можно указать как с префиксом "#minecraft:", так и без него.

```python
if variable.conditions.block_is_minecraft_tagged(block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.block_is_minecraft_tagged` (краткая) · `action("if_variable_block_is_minecraft_tagged", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для проверки |
| `namespace` | текст | Minecraft-тег |

#### `variable.block_equals`

**Блок равен** - Проверяет, равен ли блок хотя бы одному значению из указанных.

```python
if variable.conditions.block_equals(block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.block_equals` (краткая) · `action("if_variable_block_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | блок | Блок для сравнения |
| `compare` | блок, до 21 | Сравниваемые значения |

#### `variable.block_is_solid`

**Блок является твёрдым** - Проверяет, является ли указанный блок твёрдым.

```python
if variable.conditions.block_is_solid(block("minecraft:stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.block_is_solid` (краткая) · `action("if_variable_block_is_solid", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `block` | блок | Блок для проверки |

#### `variable.greater`

**Больше** - Проверяет, больше ли числовая переменная указанного значения.

```python
if variable.conditions.greater(1):
    player.send_message("Да")
```

Другие формы записи: `variable.greater` (краткая) · `action("if_variable_greater", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Сравниваемая переменная |
| `compare` | число | Сравниваемое значение |

#### `variable.greater_or_equals`

**Больше или равна** - Проверяет, больше или равна ли числовая переменная указанного значения.

```python
if variable.conditions.greater_or_equals(1):
    player.send_message("Да")
```

Другие формы записи: `variable.greater_or_equals` (краткая) · `action("if_variable_greater_or_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Сравниваемая переменная |
| `compare` | число | Сравниваемое значение |

#### `variable.in_range`

**В диапазоне** - Проверяет, находится ли переменная в указанном диапазоне.

```python
if variable.conditions.in_range("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.in_range` (краткая) · `action("if_variable_in_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | любое | Сравниваемая переменная |
| `min` | любое | Минимальное значение |
| `max` | любое | Максимальное значение |

#### `variable.number_in_range`

**В диапазоне** - Проверяет, в указанном диапазоне ли числовая переменная указанного значения.

```python
if variable.conditions.number_in_range(1):
    player.send_message("Да")
```

Другие формы записи: `variable.number_in_range` (краткая) · `action("if_variable_number_in_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Значение |
| `min` | число | От |
| `max` | число | До |
| `including` | [вариант](../enums.md#enumsincluding) | Тип границ диапазона:<br>`NOT_INCLUDE` Не учитывать "от" и "до"<br>`INCLUDE_FIRST` Учитывать "от"<br>`INCLUDE_LAST` Учитывать "до"<br>`INCLUDE_ALL` Учитывать "от" и "до"<br>по умолчанию `INCLUDE_ALL` |

#### `variable.list_is_empty`

**Значение пустое** - Проверяет, равен ли размер значения нулю.

- Работает с: Пустыми значениями, Предметами, Списками, Словарями, Несуществующими переменными, Текстами

```python
if variable.conditions.list_is_empty("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.list_is_empty` (краткая) · `action("if_variable_list_is_empty", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `list` | любое, до 27 | Значения для проверки |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип проверки:<br>`ANY` Любая переменная<br>`ALL` Все переменные<br>по умолчанию `ANY` |

#### `variable.map_value_equals`

**Значение элемента словаря равно** - Проверяет, равно ли значение элемента словаря по ключу хотя бы одному из сравниваемых значений.

```python
if variable.conditions.map_value_equals({"a": 1}):
    player.send_message("Да")
```

Другие формы записи: `variable.map_value_equals` (краткая) · `action("if_variable_map_value_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `map` | словарь | Словарь для проверки |
| `key` | любое | Ключ |
| `values` | любое, до 21 | Сравниваемые значения |

#### `variable.list_value_equals`

**Значение элемента списка равно** - Проверяет, равно ли значение элемента списка по индексу хотя бы одному из сравниваемых значений.

```python
if variable.conditions.list_value_equals([1, 2]):
    player.send_message("Да")
```

Другие формы записи: `variable.list_value_equals` (краткая) · `action("if_variable_list_value_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `list` | список | Список для проверки |
| `index` | число | Индекс значения |
| `values` | любое, до 21 | Сравниваемые значения |

#### `variable.less`

**Меньше** - Проверяет, меньше ли числовая переменная указанного значения.

```python
if variable.conditions.less(1):
    player.send_message("Да")
```

Другие формы записи: `variable.less` (краткая) · `action("if_variable_less", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Сравниваемая переменная |
| `compare` | число | Сравниваемое значение |

#### `variable.less_or_equals`

**Меньше или равна** - Проверяет, меньше или равна ли числовая переменная указанного значения.

```python
if variable.conditions.less_or_equals(1):
    player.send_message("Да")
```

Другие формы записи: `variable.less_or_equals` (краткая) · `action("if_variable_less_or_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | число | Сравниваемая переменная |
| `compare` | число | Сравниваемое значение |

#### `variable.location_in_range`

**Местоположение в диапазоне** - Проверяет, находится ли местоположение в указанном диапазоне.

```python
if variable.conditions.location_in_range(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `variable.location_in_range` (краткая) · `action("if_variable_location_in_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | местоположение | Местоположение для проверки |
| `min` | местоположение | Первый угол региона |
| `max` | местоположение | Второй угол региона |
| `border_handling` | [вариант](../enums.md#enumsborder_handling) | Режим проверки:<br>`EXACT` Точные координаты<br>`BLOCK` Округление до координат блока<br>`FULL_BLOCK_RANGE` Округление до мин. и макс. угла блоков<br>по умолчанию `EXACT` |

#### `variable.not_equals`

**Не равна** - Проверяет, не равна ли переменная всем сравниваемым значениям.

```python
if variable.conditions.not_equals("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.not_equals` (краткая) · `action("if_variable_not_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | любое | Сравниваемая переменная |
| `compare` | любое, до 21 | Сравниваемые значения |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Режим проверки:<br>`ANY` Любое значение<br>`ALL` Все значения<br>по умолчанию `ALL` |

#### `variable.exists`

**Переменная существует** - Проверяет, существует ли выбранная переменная.

```python
if variable.conditions.exists(x, x):
    player.send_message("Да")
```

Другие формы записи: `variable.exists` (краткая) · `action("if_variable_exists", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | переменная, до 27 | Переменные для проверки |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип проверки:<br>`ANY` Любая переменная<br>`ALL` Все переменные<br>по умолчанию `ANY` |

#### `variable.item_is_minecraft_tagged`

**Предмет имеет Minecraft-тег** - Проверяет, имеет ли предмет указанный Minecraft-тег (например, "swords").

- Minecraft-тег можно указать как с префиксом "#minecraft:", так и без него.

```python
if variable.conditions.item_is_minecraft_tagged(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_is_minecraft_tagged` (краткая) · `action("if_variable_item_is_minecraft_tagged", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для проверки |
| `namespace` | текст | Minecraft-тег |

#### `variable.item_has_enchantment`

**Предмет имеет зачарование** - Проверяет, имеет ли предметная переменная указанное зачарование определённого уровня.

```python
if variable.conditions.item_has_enchantment(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_has_enchantment` (краткая) · `action("if_variable_item_has_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предметная переменная |
| `enchant` | текст | ID зачарования |
| `level` | число | Уровень |
| `enchantment_type` | [вариант](../enums.md#enumsenchantment_type) | Тип зачарования:<br>`NORMAL` Нормальное<br>`STORED` Хранящийся<br>`BOTH` Любой тип<br>по умолчанию `NORMAL` |

#### `variable.item_has_tag`

**Предмет имеет тег** - Проверяет, имеет ли предметная переменная указанный тег с выбранным значением.

```python
if variable.conditions.item_has_tag(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_has_tag` (краткая) · `action("if_variable_item_has_tag", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предметная переменная |
| `tag` | текст | Имя тега |
| `value` | текст, до 21 | Значения тега |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип сравнения:<br>`EQUALS` Точное соответствие<br>`CONTAINS` Содержит<br>`STARTS_WITH` Начинается на<br>`ENDS_WITH` Заканчивается на<br>по умолчанию `EQUALS` |

#### `variable.item_has_stored_enchantment`

**Предмет имеет хранимое зачарование** - Проверяет, имеет ли предмет указанное хранимое зачарование указанного уровня.

```python
if variable.conditions.item_has_stored_enchantment(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_has_stored_enchantment` (краткая) · `action("if_variable_item_has_stored_enchantment", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для проверки |
| `enchant` | текст | Хранимое зачарование |
| `level` | число | Уровень зачарования |

#### `variable.item_equals`

**Предмет равен** - Проверяет, равна ли предметная переменная хотя бы одной из указанных.

```python
if variable.conditions.item_equals(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_equals` (краткая) · `action("if_variable_item_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | предмет | Сравниваемая переменная предмета |
| `compare` | предмет, до 21 | Сравниваемые значения |
| `comparison_mode` | [вариант](../enums.md#enumscomparison_mode) | Режим сравнения:<br>`EXACTLY` Полное сравнение<br>`IGNORE_STACK_SIZE` Игнорировать количество<br>`IGNORE_DURABILITY_AND_STACK_SIZE` Игнорировать количество и прочность<br>`TYPE_ONLY` Только тип предмета<br>по умолчанию `EXACTLY` |

#### `variable.item_is_block`

**Предмет является блоком** - Проверяет, является ли указанный предмет блоком.

```python
if variable.conditions.item_is_block(item("stone")):
    player.send_message("Да")
```

Другие формы записи: `variable.item_is_block` (краткая) · `action("if_variable_item_is_block", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `item` | предмет | Предмет для проверки |

#### `variable.equals`

**Равна** - Проверяет, равна ли переменная хотя бы одному из сравниваемых значений.

```python
if variable.conditions.equals("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.equals` (краткая) · `action("if_variable_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | любое | Переменная для сравнения |
| `compare` | любое, до 21 | Сравниваемые значения |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Режим проверки:<br>`ANY` Любое значение<br>`ALL` Все значения<br>по умолчанию `ANY` |

#### `variable.multiple_equals`

**Равны** - Проверяет, равны ли переменные сравниваемым значениям.

```python
if variable.conditions.multiple_equals("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.multiple_equals` (краткая) · `action("if_variable_multiple_equals", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `values` | любое, до 20 | Переменные для сравнения |
| `compares` | любое, до 20 | Сравниваемые значения |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Режим проверки:<br>`ANY` Любая переменная<br>`ALL` Все переменные<br>по умолчанию `ANY` |

#### `variable.range_intersects_range`

**Регион пересекается с регионом** - Проверяет, пересекается ли один регион с другим.

```python
if variable.conditions.range_intersects_range(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `variable.range_intersects_range` (краткая) · `action("if_variable_range_intersects_range", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `min1` | местоположение | Первый угол первого региона |
| `max1` | местоположение | Второй угол первого региона |
| `min2` | местоположение | Первый угол второго региона |
| `max2` | местоположение | Второй угол второго региона |
| `check_type` | [вариант](../enums.md#enumscheck_type) | Тип проверки:<br>`OVERLAPS` Пересекается<br>`CONTAINS` Содержит<br>по умолчанию `OVERLAPS` |

#### `variable.location_is_near`

**Рядом с местоположением** - Проверяет, находится ли переменная местоположения рядом с указанным местоположением.

```python
if variable.conditions.location_is_near(location(0, 64, 0)):
    player.send_message("Да")
```

Другие формы записи: `variable.location_is_near` (краткая) · `action("if_variable_location_is_near", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `location` | местоположение | Местоположение для проверки |
| `radius` | число | Радиус проверки |
| `check` | местоположение, до 18 | Местоположения центра фигуры |
| `shape` | [вариант](../enums.md#enumsshape) | Фигура:<br>`SPHERE` Сфера<br>`CIRCLE` Круг<br>`CUBE` Куб<br>`SQUARE` Квадрат<br>по умолчанию `SPHERE` |

#### `variable.map_has_key`

**Словарь имеет ключ** - Проверяет, имеет ли словарь определённый ключ.

```python
if variable.conditions.map_has_key({"a": 1}):
    player.send_message("Да")
```

Другие формы записи: `variable.map_has_key` (краткая) · `action("if_variable_map_has_key", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `map` | словарь | Словарь для проверки |
| `key` | любое, до 21 | Ключи |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Тип проверки:<br>`ANY` Любой из указанных ключей<br>`ALL` Все указанные ключи<br>по умолчанию `ANY` |

#### `variable.list_contains_value`

**Список содержит значение** - Проверяет, содержит ли список определённое значение.

```python
if variable.conditions.list_contains_value([1, 2]):
    player.send_message("Да")
```

Другие формы записи: `variable.list_contains_value` (краткая) · `action("if_variable_list_contains_value", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `list` | список | Список для проверки |
| `values` | любое, до 21 | Значения для проверки |
| `check_mode` | [вариант](../enums.md#enumscheck_mode) | Режим проверки:<br>`ANY` Любое значение<br>`ALL` Все значения<br>по умолчанию `ANY` |

#### `variable.text_ends_with`

**Текст заканчивается на** - Проверяет, заканчивается ли текстовая переменная хотя бы на один из указанных текстов.

```python
if variable.conditions.text_ends_with("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.text_ends_with` (краткая) · `action("if_variable_text_ends_with", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | текст | Текстовая переменная для проверки |
| `compare` | текст, до 21 | Тексты для сравнения |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.text_starts_with`

**Текст начинается с** - Проверяет, начинается ли текстовая переменная хотя бы с одного из указанных текстов.

```python
if variable.conditions.text_starts_with("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.text_starts_with` (краткая) · `action("if_variable_text_starts_with", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | текст | Текстовая переменная для проверки |
| `compare` | текст, до 21 | Тексты для сравнения |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.text_matches`

**Текст совпадает** - Проверяет, совпадает ли хотя бы одна из текстовых переменных с указанным текстом или регулярным выражением (RegEx).

```python
if variable.conditions.text_matches("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.text_matches` (краткая) · `action("if_variable_text_matches", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `match` | текст | Текст или регулярное выражение |
| `values` | текст, до 21 | Текстовые переменные для проверки |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |
| `regular_expressions` | [вариант](../enums.md#enumsregular_expressions) | Способ проверки:<br>`TRUE` Регулярное выражение<br>`FALSE` Текст<br>по умолчанию `FALSE` |

#### `variable.text_contains`

**Текст содержит** - Проверяет, содержит ли текстовая переменная хотя бы один из указанных текстов.

```python
if variable.conditions.text_contains("Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.text_contains` (краткая) · `action("if_variable_text_contains", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | текст | Переменная для проверки |
| `compare` | текст, до 21 | Тексты для проверки |
| `ignore_case` | [вариант](../enums.md#enumsignore_case) | Игнорировать регистр:<br>`TRUE` Да<br>`FALSE` Нет<br>по умолчанию `FALSE` |

#### `variable.is_type`

**Тип переменной равен** - Проверяет, равен ли тип значения переменной указанному.

```python
if variable.conditions.is_type("Привет", "Привет"):
    player.send_message("Да")
```

Другие формы записи: `variable.is_type` (краткая) · `action("if_variable_is_type", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `value` | любое, до 27 | Переменные для проверки |
| `variable_type` | [вариант](../enums.md#enumsvariable_type) | Тип переменной:<br>`NUMBER` Число<br>`TEXT` Текст<br>`LOCATION` Местоположение<br>`ITEM` Предмет<br>`POTION` Зелье<br>`SOUND` Звук<br>`PARTICLE` Частица<br>`VECTOR` Вектор<br>`ARRAY` Список<br>`MAP` Словарь<br>по умолчанию `NUMBER` |
| `compare_type` | [вариант](../enums.md#enumscompare_type) | Тип проверки:<br>`ANY` Любая переменная<br>`ALL` Все переменные<br>по умолчанию `ANY` |

#### `variable.cell_loaded`

**Ячейка загружена** - Проверяет, загружена ли ячейка этим миром.

```python
if variable.conditions.cell_loaded(cell("ячейка")):
    player.send_message("Да")
```

Другие формы записи: `variable.cell_loaded` (краткая) · `action("if_variable_cell_loaded", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cell` | ячейка | Ячейка для проверки |

#### `variable.cell_exists`

**Ячейка существует** - Проверяет, есть ли в ячейке сохранённые переменные.

- Если запрос не удался, условие не выполняется.
- Не работает в фильтре выборки по условию.

```python
if variable.conditions.cell_exists(cell("ячейка")):
    player.send_message("Да")
```

Другие формы записи: `variable.cell_exists` (краткая) · `action("if_variable_cell_exists", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `cell` | ячейка | Ячейка для проверки |
