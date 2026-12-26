from datetime import date

from lab_habits.domain import (
    Check,
    Habit,
    calculate_streak,
    can_add_check,
    is_valid_check_day,
    is_valid_habit_name,
)

CREATED_ON = date(2027, 3, 1)
TODAY = date(2027, 3, 10)


def make_habit(name: str = "Ранкова зарядка", created_on: date = CREATED_ON) -> Habit:
    return Habit(
        name=name,
        created_on=created_on,
        id=1,
    )


def make_check(day: date, habit_id: int = 1) -> Check:
    return Check(
        habit_id=habit_id,
        day=day,
    )


# --- Правило 1: одна відмітка на звичку на день ---


def test_can_add_check_when_day_not_checked():
    checks = [make_check(date(2027, 3, 8))]
    assert can_add_check(checks, date(2027, 3, 9))


def test_cannot_add_duplicate_check_same_day():
    checks = [make_check(date(2027, 3, 9))]
    assert not can_add_check(checks, date(2027, 3, 9))


# --- Правило 2: день відмітки не в майбутньому і не до створення звички ---


def test_check_day_on_created_date_is_valid():
    habit = make_habit(created_on=CREATED_ON)
    assert is_valid_check_day(habit, CREATED_ON, today=TODAY)


def test_check_day_on_today_is_valid():
    habit = make_habit(created_on=CREATED_ON)
    assert is_valid_check_day(habit, TODAY, today=TODAY)


def test_check_day_before_created_date_is_invalid():
    habit = make_habit(created_on=CREATED_ON)
    assert not is_valid_check_day(habit, date(2027, 2, 28), today=TODAY)


def test_check_day_in_future_is_invalid():
    habit = make_habit(created_on=CREATED_ON)
    assert not is_valid_check_day(habit, date(2027, 3, 11), today=TODAY)


# --- Числова межа довжини назви звички (1..60 символів) ---


def test_habit_name_min_boundary_1_char_is_valid():
    assert is_valid_habit_name("А")


def test_habit_name_max_boundary_60_chars_is_valid():
    assert is_valid_habit_name("а" * 60)


def test_habit_name_empty_or_61_chars_is_invalid():
    assert not is_valid_habit_name("")
    assert not is_valid_habit_name("   ")
    assert not is_valid_habit_name("а" * 61)


# --- Правило 3: серія днів поспіль закінчується сьогодні або вчора; інакше 0 ---


def test_streak_ending_today_counts_consecutive_days():
    checks = [
        make_check(date(2027, 3, 8)),
        make_check(date(2027, 3, 9)),
        make_check(date(2027, 3, 10)),
    ]
    assert calculate_streak(checks, today=TODAY) == 3


def test_streak_ending_yesterday_is_valid():
    checks = [
        make_check(date(2027, 3, 8)),
        make_check(date(2027, 3, 9)),
    ]
    assert calculate_streak(checks, today=TODAY) == 2


def test_streak_older_than_yesterday_is_zero():
    checks = [
        make_check(date(2027, 3, 7)),
        make_check(date(2027, 3, 8)),
    ]
    assert calculate_streak(checks, today=TODAY) == 0
