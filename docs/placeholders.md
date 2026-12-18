# Плейсхолдеры

[Документация](README.md) · [Язык](guide.md) · [Действия](actions/README.md) · [События](events.md) · [Игровые значения](values.md) · [Перечисления](enums.md) · **Плейсхолдеры**

Плейсхолдеры подставляют значения в текст и в имена переменных. Они бывают двух видов: простые (`%player%`)
и функции (`%var(имя)`). После скобки функции знак `%` не ставится: запись `%var(x)%` означает значение
переменной и следующий за ним символ `%`.

```python
player.send_message("Привет, %player%! Монет: %var_save(coins)")
```

Обычно плейсхолдеры не требуется писать вручную: компилятор строит их из f-строк, а декомпилятор выводит
f-строки.

```python
coins: save

@event.player_join
def on_join():
    l = [1, 2]
    player.send_message(f"Монет: {coins}, первый: {l[0]}, всего: {len(l)}, онлайн: {value.player_count()}")
```

## Простые

| Запись | В формуле | Что значит |
|:--|:--|:--|
| `%player%` | `placeholder.player` | Ник игрока, который вызвал событие (или цель процесса "Каждая цель в выборке") |
| `%player_uuid%` | `placeholder.player_uuid` | UUID игрока события |
| `%entity%` | `placeholder.entity` | Имя существа, которое вызвало событие или участвовало в нём (может быть и игроком) |
| `%entity_uuid%`, `%uuid%` | `placeholder.entity_uuid` | UUID сущности события |
| `%victim%`, `%victim_uuid%` | `placeholder.victim` | Жертва события |
| `%damager%`, `%damager_uuid%` | `placeholder.damager` | Атакующий |
| `%shooter%`, `%shooter_uuid%` | `placeholder.shooter` | Стрелок |
| `%killer%`, `%killer_uuid%` | `placeholder.killer` | Убийца |
| `%selected%`, `%selected_uuid%` | `placeholder.selected` | Первая цель текущей выборки |
| `%display_name%` | `placeholder.display_name` | Как `%entity%`, но у игрока - ник с префиксом и суффиксом |
| `%player_amount%` | `placeholder.player_amount` | Игроков в мире |
| `%global_online%`, `%online%` | `placeholder.global_online` | Игроков на сервере |
| `%entity_count%`, `%entity_amount%` | `placeholder.entity_count` | Существ в мире (без игроков) |
| `%worlds%` | `placeholder.worlds` | Миров игроков, которые сейчас запущены |
| `%time%` | `placeholder.time` | Время сервера в формате ISO-8601 |
| `%damage%` | `placeholder.damage` | Нанесённый в событии урон |
| `%random%` | `placeholder.random` | Случайное дробное число от 0 (включительно) до 1 |
| `%random_uuid%` | `placeholder.random_uuid` | Случайный UUID |
| `%space%`, `%empty%`, `\n` | `placeholder.space` | Пробел, пустая строка, перевод строки |

В тексте простые плейсхолдеры записываются как есть: `"Привет, %player%"`. Запись `placeholder.*` нужна
внутри формулы: `floor(placeholder.random * 10)`.

## Функции

| Запись | В Python | Что значит |
|:--|:--|:--|
| `%var(имя)` | `{x}` у `x: game`, `{game["имя"]}` | Значение игровой переменной |
| `%var_local(имя)`, `%var_save(имя)`, `%var_line(имя)` | `{x}`, `{local["имя"]}`, ... | То же для local, save, line |
| `%length(имя)` и `_local`, `_save`, `_line` | `{len(l)}` | Длина списка или словаря |
| `%index(имя,номер)` и с областями | `{l[0]}` | Элемент списка (номера с 0) |
| `%entry(имя,ключ)` и с областями | `{m["ключ"]}` | Значение словаря по ключу |
| `%val(id)`, `%val(id,цель)` | `{value.current_health()}` | Игровое значение |
| `%math(формула)` | `{a * 2 + 1}`, `x = a * 2 + 1` | Формула |

- Аргумент функции продолжается до первой `)`. Вложенные плейсхолдеры раскрываются раньше, поэтому имя
  может их содержать: `%var(%player%_kills)` соответствует `game["%player%_kills"]`.
- Если имя содержит `)`, а у `%index` и `%entry` - запятую, компилятор получает значение действием
  во временную переменную.

## Формула `%math`

```python
a = 5
b = a * 2 + 1
player.send_message(f"{floor(b / 3)} {max(a, b)} {sqrt(b) * PI}")
```

- Внутри скобок записывается формула, вложенные скобки учитываются.
- Имя без скобок обозначает переменную. Она ищется в областях по порядку: line, local, game, save
  (объявленная область не учитывается). Имя, которое нельзя записать напрямую, компилятор передаёт
  вложенным `%var(...)`.
- Функции: `abs sqrt cbrt root ceil floor sin cos sinr cosr asin acos atan2 sign round pow min max log ln clamp
  wrap`. Постоянные: `PI`, `E`. Недостающий аргумент функции считается 0.
- Операторы сервера: `^` (степень), `* / // % + - << >> >>> < <= > >= == != & ~` (исключающее или),
  `| && || ! ?:`. В Python степень записывается как `**`, исключающее или - как `^`; компилятор переводит
  их автоматически.
- Формулу можно записать и строкой: `num("%math(a+b*2)")`.
