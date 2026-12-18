# Контроллер

[Документация](../README.md) · [Язык](../guide.md) · **Действия** · [События](../events.md) · [Игровые значения](../values.md) · [Перечисления](../enums.md) · [Плейсхолдеры](../placeholders.md)

[Все действия](README.md) · [Игрок](player.md) · [Сущность](entity.md) · [Мир](world.md) · [Переменные](variable.md) · [Выборка](select.md) · [Повторения](repeat.md) · **Контроллер** · [Код](code.md)

## Содержание

- [Действия](#действия) - 6

## Действия

#### `controller.measure_time`

**Замерить время выполнения** - Замеряет время выполнения кода внутри поршней и присваивает результат к переменной.

- Учитывает блоки "Ждать".

```python
with controller.measure_time(enums.duration.NANOSECONDS) as x:
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_measure_time", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
| `duration` | [вариант](../enums.md#enumsduration) | Формат времени:<br>`NANOSECONDS` Наносекунды<br>`MICROSECONDS` Микросекунды<br>`MILLISECONDS` Миллисекунды<br>по умолчанию `NANOSECONDS` |

#### `controller.async_run`

**Запуск в отдельном потоке** - Запускает код внутри поршней в отдельном потоке, что может уменьшить нагрузку. Отмена и возврат события не будут работать после поршней.

- Некоторые действия внутри поршней могут не работать.

```python
with controller.async_run():
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_async_run", ...)`.

#### `controller.do_not_run`

**Игнорировать выполнение** - Игнорирует код, находящийся внутри скобок, во время выполнения.

```python
with controller.do_not_run():
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_do_not_run", ...)`.

#### `controller.isolated_selection`

**Изолировать выборку** - Изолирует выборку внутри поршней.

- Созданная внутри выборка будет активна лишь в рамках скобок.

```python
with controller.isolated_selection(enums.selection_mode.DEFAULT):
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_isolated_selection", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `selection_mode` | [вариант](../enums.md#enumsselection_mode) | Начальная выборка:<br>`DEFAULT` По умолчанию<br>`CURRENT` Текущая выборка<br>`EMPTY` Пустая выборка<br>`FOR_EACH` Проход по выборке<br>по умолчанию `DEFAULT` |

#### `controller.label`

**Пометить код** - Помечает код между поршнями указанным именем и позволяет его прервать.

- Работает в связке с действием "Выйти из блока с меткой".

```python
with controller.label("Привет"):
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_label", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `label` | текст | Название метки |

#### `controller.exception`

**Уловить ошибку** - Улавливает ошибку в коде внутри поршней и присваивает переменной её сообщение, а если его нет, то ID ошибки (например, function_not_found).

- Не улавливает предупреждения, глобальные и критические ошибки.

```python
with controller.exception() as x:
    player.send_message("Внутри")
```

Другие формы записи: `action("controller_exception", ...)`.

| Аргумент | Тип | Описание |
|:--|:--|:--|
| `variable` | результат: переменная | Переменная для присвоения |
