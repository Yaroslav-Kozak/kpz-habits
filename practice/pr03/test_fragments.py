"""Тести до фрагментів: імена функцій і порядок параметрів не змінюйте."""

import fragments
import pytest


def _reference_bonus(ratings, activity):
    """Еталонна реалізація вихідної логіки для порівняння поведінки."""
    total = 0
    failing_count = 0
    for rating in ratings:
        total += rating
        if rating < 30:
            failing_count += 1
    avg = total / len(ratings)
    if (avg >= 45 and failing_count == 0) or (
        avg >= 40 and failing_count == 0 and activity
    ):
        return 1000
    if avg >= 40 and failing_count == 0 and not activity:
        return 500
    return 0


@pytest.mark.parametrize(
    ("ratings", "activity", "expected"),
    [
        ([45, 45], False, 1000),
        ([40, 40], True, 1000),
        ([40, 40], False, 500),
        ([39, 40], True, 0),
        ([50, 29, 50, 50, 50], True, 0),
    ],
)
def test_bonus(ratings, activity, expected):
    assert fragments.bonus(ratings, activity) == expected


@pytest.mark.parametrize(
    ("ratings", "activity"),
    [
        ([45, 45], False),
        ([45, 45], True),
        ([40, 40], True),
        ([40, 40], False),
        ([39, 40], True),
        ([39, 40], False),
        ([30, 50], False),
        ([30, 50], True),
        ([29, 50], True),
        ([50, 29, 50, 50, 50], True),
        ([44, 46], False),
        ([40, 39], True),
    ],
)
def test_bonus_matches_original_behavior(ratings, activity):
    assert fragments.bonus(ratings, activity) == _reference_bonus(ratings, activity)
