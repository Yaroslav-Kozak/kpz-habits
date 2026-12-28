"""Полювання на помилки типів: файл запускається, але mypy знаходить проблеми."""

from ratings_import import StudentRating

MAX_RATING = 50
PERCENT_SCALE = 100


def find_rating(ratings: list[StudentRating], name: str) -> StudentRating | None:
    """Шукає рейтинг студента за іменем."""
    for item in ratings:
        if item.name == name:
            return item
    return None


def describe(ratings: list[StudentRating], name: str) -> str:
    """Описує рейтинг студента одним рядком."""
    found = find_rating(ratings, name)
    if found is None:
        return f"{name}: немає в списку"
    return f"{name}: {found.rating} з {MAX_RATING}"


def to_percent(rating: int) -> int:
    """Переводить рейтинг у відсотки."""
    return rating * PERCENT_SCALE // MAX_RATING


def best(ratings: list[StudentRating], limit: int | None = None) -> list[StudentRating]:
    """Повертає найкращі рейтинги, за потреби — не більше ніж limit."""
    ordered = sorted(ratings, key=lambda item: item.rating, reverse=True)
    if limit is None:
        return ordered
    return ordered[:limit]


if __name__ == "__main__":
    group = [StudentRating("Олена", 48), StudentRating("Петро", 38)]
    print(describe(group, "Олена"))
    print(to_percent(48))
    print(best(group, 1))
