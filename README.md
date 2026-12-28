# Трекер звичок

Навчальний вебзастосунок з дисципліни «Конструювання програмного забезпечення».
Варіант 13: Щоденні відмітки корисних звичок і підрахунок серій.

## Предметна область

- ""Звичка"" - назва звички
- ""Відмітка"" - дата відмітки 

## Бізнес-правила

1. Одна відмітка на звичку на день; повторна — конфлікт.
2. Не можна відмітити майбутній день або день до створення звички.
3. Серія — кількість днів поспіль із відмітками, що закінчується сьогодні або вчора; інакше серія 0.

## Запланований API

| Метод | Шлях                    | Призначення                 |
|-------|-------------------------|-----------------------------|
| GET   | /habits                 | список звичок               |
| POST  | /habits                 | додати звичку               |
| POST  | /habits/{id}/checks     | Додати відмітку про звичку  |
| DELETE| /habits/{id}/checks/{day}| Видалити звичку за днем    |

## Перевірка середовища

```bash
python scripts/check_env.py
```

## Технології

Python 3.12, FastAPI, SQLAlchemy, pytest, Ruff, GitHub Actions, Docker.

## Структура

| Шлях                          | Вміст                                      |
|-------------------------------|--------------------------------------------|
| `src/lab_habits/domain.py`    | сутності та операції предметної області    |
| `src/lab_habits/errors.py`    | винятки: порушення бізнес-правил           |
| `tests/`                      | модульні тести застосунку                  |
| `practice/`                   | вправи практичних робіт, не частина пакета |

## Приклад використання

```python
from datetime import date

from lab_habits.domain import Habit, get_active_streak, record_check

habit = Habit(name="Ранкова зарядка", created_on=date(2027, 3, 1), id=1)
first_check = record_check(habit, date(2027, 3, 8), history=[], today=date(2027, 3, 10))
second_check = record_check(
    habit,
    date(2027, 3, 9),
    history=[first_check],
    today=date(2027, 3, 10),
)
streak = get_active_streak(
    habit,
    [first_check, second_check],
    today=date(2027, 3, 10),
)
print(streak)  # 2 
```

## Стан проєкту

- [x] модель предметної області, бізнес-правила, винятки
- [ ] збереження в базі даних
- [ ] REST API

## Розроблення

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check
ruff format --check
mypy src tests
```

## Автор

Козак Ярослав, група 33-ІП