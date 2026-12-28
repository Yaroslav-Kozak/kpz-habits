"""Імпорт рейтингів студентів із CSV-файлу.

Формат рядка: «ім'я;рейтинг», рейтинг — ціле число від 0 до 50, кодування UTF-8.
"""

import sys
from dataclasses import dataclass
from pathlib import Path

MIN_RATING = 0
MAX_RATING = 50


class RatingsError(Exception):
    """Базовий виняток імпорту рейтингів."""


class RatingsFileError(RatingsError):
    """Файл рейтингів не вдалося прочитати."""


class RatingFormatError(RatingsError):
    """Рядок файлу не відповідає формату.

    Args:
        line_no: Номер рядка, починаючи з 1.
        reason: Пояснення, що саме не так.
    """

    def __init__(self, line_no: int, reason: str) -> None:
        super().__init__(f"рядок {line_no}: {reason}")
        self.line_no = line_no


@dataclass(frozen=True)
class StudentRating:
    """Рейтинг одного студента."""

    name: str
    rating: int


def parse_line(line: str, line_no: int) -> StudentRating:
    """Розбирає один рядок файлу.

    Args:
        line: Рядок у форматі «ім'я;рейтинг».
        line_no: Номер рядка для повідомлення про помилку.

    Returns:
        Рейтинг студента.

    Raises:
        RatingFormatError: Рядок не має двох полів, ім'я порожнє, рейтинг
            не є цілим числом або виходить за межі шкали.
    """
    fields = [field.strip() for field in line.split(";")]
    if len(fields) != 2 or not fields[0]:
        raise RatingFormatError(line_no, "очікується «ім'я;рейтинг»")
    name, rating_text = fields
    try:
        rating = int(rating_text)
    except ValueError as err:
        raise RatingFormatError(line_no, f"{rating_text!r} — не ціле число") from err
    if not MIN_RATING <= rating <= MAX_RATING:
        raise RatingFormatError(
            line_no, f"рейтинг {rating} поза межами {MIN_RATING}–{MAX_RATING}"
        )
    return StudentRating(name, rating)


def load_ratings(path: Path) -> list[StudentRating]:
    """Читає рейтинги студентів із CSV-файлу у кодуванні UTF-8.

    Порожні рядки (після видалення пробільних символів) пропускаються,
    а решта розбирається функцією ``parse_line`` зі збереженням вихідних
    номерів рядків, починаючи з 1.

    Args:
        path: Шлях до CSV-файлу з рейтингами.

    Returns:
        Список розібраних записів ``StudentRating``.

    Raises:
        RatingsFileError: Якщо файл не існує, недоступний для читання
            або не може бути декодований у UTF-8.
        RatingFormatError: Якщо непорожній рядок не відповідає формату.
    """
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as err:
        raise RatingsFileError(f"не вдалося прочитати файл {path}: {err}") from err

    ratings: list[StudentRating] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        ratings.append(parse_line(line, line_no))
    return ratings


def average_rating(ratings: list[StudentRating]) -> float:
    """Обчислює середнє арифметичне рейтингів студентів.

    Args:
        ratings: Список записів ``StudentRating``.

    Returns:
        Середнє арифметичне значень ``rating``.

    Raises:
        RatingsError: Якщо передано порожній список рейтингів.
    """
    if not ratings:
        raise RatingsError("неможливо обчислити середній рейтинг для порожнього списку")
    return sum(item.rating for item in ratings) / len(ratings)


def main(args: list[str]) -> int:
    """Точка входу CLI для обчислення середнього рейтингу з файлу.

    Args:
        args: Аргументи командного рядка (очікується один шлях до файлу).

    Returns:
        Код завершення: ``0`` при успішному виконанні, ``2`` при неправильній
        кількості аргументів, ``1`` при помилках роботи з рейтингами.
    """
    if len(args) != 1:
        print("Використання: python -m ratings_import <шлях_до_файлу>", file=sys.stderr)
        return 2

    try:
        ratings = load_ratings(Path(args[0]))
        avg = average_rating(ratings)
    except RatingsError as err:
        print(f"Помилка: {err}", file=sys.stderr)
        return 1

    print(f"Середній рейтинг: {avg:.1f}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
