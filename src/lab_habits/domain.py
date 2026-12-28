"""Модель предметної області: трекер звичок, відмітки та підрахунок серій."""

from dataclasses import dataclass
from datetime import date, timedelta

from lab_habits.errors import (
    DuplicateCheckError,
    InvalidCheckDayError,
    InvalidStreakError,
)

MIN_NAME_LENGTH = 1
MAX_NAME_LENGTH = 60
DAY_STEP = timedelta(days=1)


@dataclass
class Habit:
    """Корисна звичка, яку відстежує користувач."""

    name: str
    created_on: date
    id: int | None = None


@dataclass
class Check:
    """Щоденна відмітка про виконання звички."""

    habit_id: int
    day: date
    id: int | None = None


def _resolve_today(today: date | None) -> date:
    """Повертає задану поточну дату або сьогоднішню дату системи."""
    return today if today is not None else date.today()


def is_valid_habit_name(name: str) -> bool:
    """Перевіряє, що назва звички має довжину від 1 до 60 символів.

    Args:
        name: Назва звички.

    Returns:
        True, якщо очищена від крайніх пробілів назва відповідає обмеженню довжини.
    """
    return MIN_NAME_LENGTH <= len(name.strip()) <= MAX_NAME_LENGTH


def is_valid_check_day(habit: Habit, day: date, today: date | None = None) -> bool:
    """Перевіряє, чи день відмітки не в майбутньому і не до створення звички.

    Бізнес-правило 2: дата відмітки має бути в межах від дати створення
    звички до поточної дати включно.

    Args:
        habit: Звичка, для якої ставиться відмітка.
        day: Дата відмітки.
        today: Поточна дата (за замовчуванням date.today()).

    Returns:
        True, якщо дата не раніша за created_on і не пізніша за сьогодні.
    """
    current_day = _resolve_today(today)
    return habit.created_on <= day <= current_day


def can_add_check(checks: list[Check], day: date) -> bool:
    """Перевіряє бізнес-правило 1: одна відмітка на звичку на день.

    Args:
        checks: Усі існуючі відмітки для цієї звички.
        day: Дата, на яку планується додати відмітку.

    Returns:
        True, якщо на вказану дату ще немає відмітки.
    """
    return not any(check.day == day for check in checks)


def calculate_streak(checks: list[Check], today: date | None = None) -> int:
    """Обчислює поточну серію (бізнес-правило 3).

    Серія — кількість днів поспіль із відмітками, що закінчується сьогодні
    або вчора; інакше серія дорівнює 0.

    Args:
        checks: Усі відмітки для конкретної звички.
        today: Поточна дата (за замовчуванням date.today()).

    Returns:
        Кількість днів поспіль у поточній серії.
    """
    if not checks:
        return 0

    current_day = _resolve_today(today)
    yesterday = current_day - DAY_STEP
    checked_days = {check.day for check in checks}

    if current_day in checked_days:
        end_day = current_day
    elif yesterday in checked_days:
        end_day = yesterday
    else:
        return 0

    streak_days = 0
    current_check_day = end_day
    while current_check_day in checked_days:
        streak_days += 1
        current_check_day -= DAY_STEP

    return streak_days


def record_check(
    habit: Habit,
    day: date,
    history: list[Check],
    today: date | None = None,
) -> Check:
    """Додає щоденну відмітку про виконання звички.

    Args:
        habit: Звичка, збережена в системі (має id).
        day: Дата відмітки.
        history: Усі попередні відмітки цієї звички.
        today: Поточна дата (за замовчуванням date.today()).

    Returns:
        Нова відмітка за вказаний день.

    Raises:
        InvalidCheckDayError: Дата припадає на майбутній день або до створення звички.
        DuplicateCheckError: Відмітка за цей день уже існує.
    """
    assert habit.id is not None, "звичка має бути збережена"
    assert is_valid_habit_name(habit.name), "назва звички має містити 1–60 символів"
    if not is_valid_check_day(habit, day, today=today):
        raise InvalidCheckDayError(
            f"дата {day} має бути між {habit.created_on} і поточною датою"
        )
    if not can_add_check(history, day):
        raise DuplicateCheckError(f"відмітка для звички {habit.id} за {day} уже існує")
    return Check(habit_id=habit.id, day=day)


def get_active_streak(
    habit: Habit,
    checks: list[Check],
    today: date | None = None,
) -> int:
    """Повертає поточну ненульову серію відміток для звички.

    Args:
        habit: Звичка, для якої обчислюється серія.
        checks: Усі відмітки цієї звички.
        today: Поточна дата (за замовчуванням date.today()).

    Returns:
        Кількість днів поспіль у поточній серії (більше 0).

    Raises:
        InvalidStreakError: Якщо серія дорівнює 0 (не закінчується сьогодні або вчора).
    """
    assert habit.id is not None, "звичка має бути збережена"
    streak = calculate_streak(checks, today=today)
    if streak == 0:
        raise InvalidStreakError(
            f"для звички {habit.name!r} немає активної серії на {_resolve_today(today)}"
        )
    return streak
