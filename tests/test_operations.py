"""Тести операцій трекера звичок (варіант 13)."""

from datetime import date

import pytest

from lab_habits.domain import Check, Habit, get_active_streak, record_check
from lab_habits.errors import (
    DuplicateCheckError,
    HabitTrackerError,
    InvalidCheckDayError,
    InvalidStreakError,
)

CREATED_ON = date(2027, 3, 1)
TODAY = date(2027, 3, 10)
HABIT = Habit(name="Ранкова зарядка", created_on=CREATED_ON, id=1)


def test_record_check_creates_check_for_valid_day():
    history = [Check(habit_id=1, day=date(2027, 3, 8), id=10)]
    check = record_check(HABIT, date(2027, 3, 9), history=history, today=TODAY)

    assert check.habit_id == 1
    assert check.day == date(2027, 3, 9)
    assert len(history) == 1


def test_duplicate_check_is_rejected_and_history_unchanged():
    existing = Check(habit_id=1, day=date(2027, 3, 9), id=10)
    history = [existing]

    with pytest.raises(DuplicateCheckError, match="2027-03-09"):
        record_check(HABIT, date(2027, 3, 9), history=history, today=TODAY)

    assert history == [existing]


def test_check_before_created_on_is_rejected_and_history_unchanged():
    history: list[Check] = []

    with pytest.raises(InvalidCheckDayError):
        record_check(HABIT, date(2027, 2, 28), history=history, today=TODAY)

    assert history == []


def test_check_in_future_is_rejected_and_history_unchanged():
    history: list[Check] = []

    with pytest.raises(InvalidCheckDayError):
        record_check(HABIT, date(2027, 3, 11), history=history, today=TODAY)

    assert history == []


def test_get_active_streak_returns_consecutive_days():
    checks = [
        Check(habit_id=1, day=date(2027, 3, 8)),
        Check(habit_id=1, day=date(2027, 3, 9)),
        Check(habit_id=1, day=date(2027, 3, 10)),
    ]
    snapshot = list(checks)

    assert get_active_streak(HABIT, checks, today=TODAY) == 3
    assert checks == snapshot


def test_inactive_streak_raises_error_and_checks_unchanged():
    checks = [Check(habit_id=1, day=date(2027, 3, 7))]
    snapshot = list(checks)

    with pytest.raises(InvalidStreakError):
        get_active_streak(HABIT, checks, today=TODAY)

    assert checks == snapshot


@pytest.mark.parametrize(
    "error",
    [DuplicateCheckError, InvalidCheckDayError, InvalidStreakError],
)
def test_all_errors_share_base_class(error):
    assert issubclass(error, HabitTrackerError)
