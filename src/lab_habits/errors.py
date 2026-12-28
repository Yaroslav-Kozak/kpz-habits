"""Винятки предметної області: порушення бізнес-правил трекера звичок."""


class HabitTrackerError(Exception):
    """Базовий виняток операцій трекера звичок."""


class DuplicateCheckError(HabitTrackerError):
    """Відмітка на звичку за цей день уже існує (повторна — конфлікт)."""


class InvalidCheckDayError(HabitTrackerError):
    """Дата відмітки припадає на майбутній день або до створення звички."""


class InvalidStreakError(HabitTrackerError):
    """Помилка підрахунку або стану серії відміток."""
