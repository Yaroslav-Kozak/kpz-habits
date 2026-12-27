"""Фрагменти для самостійного рефакторингу (рівень екзаменаційного завдання)."""

PASSING_THRESHOLD = 30
HIGH_AVERAGE_THRESHOLD = 45
BASE_AVERAGE_THRESHOLD = 40

HIGH_BONUS_AMOUNT = 1000
BASE_BONUS_AMOUNT = 500
NO_BONUS_AMOUNT = 0


def bonus(ratings, activity):
    """Обчислює премію студента за рейтингами модулів та активністю."""
    if not ratings:
        return NO_BONUS_AMOUNT

    has_failing_module = any(rating < PASSING_THRESHOLD for rating in ratings)
    if has_failing_module:
        return NO_BONUS_AMOUNT

    average_rating = sum(ratings) / len(ratings)

    if average_rating >= HIGH_AVERAGE_THRESHOLD or (
        average_rating >= BASE_AVERAGE_THRESHOLD and activity
    ):
        return HIGH_BONUS_AMOUNT

    if average_rating >= BASE_AVERAGE_THRESHOLD:
        return BASE_BONUS_AMOUNT

    return NO_BONUS_AMOUNT
