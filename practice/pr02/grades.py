"""Функції оцінок."""


def grade_for(r):
    """Функція переводу оцінки."""
    if r >= 45:
        return 5
    elif r >= 38:
        return 4
    elif r >= 30:
        return 3
    else:
        return 2


def average_rating(ratings):
    """Функція визначення середньої оцінки."""
    total = 0
    for i in range(0, len(ratings)):
        total = total + ratings[i]
    return total / len(ratings)


class Student:
    """Представлення студента."""

    def __init__(self, name, ratings=None):
        self.name = name
        self.ratings = ratings

    def add(self, r):
        """Додавання оцінки."""
        self.ratings.append(r)

    def result(self):
        """Результат: готова виставлена оцінка в 50-ти бальній системі."""
        a = average_rating(self.ratings)
        return (round(a), grade_for(round(a)))


def report(students):
    """Вивід інформації по студенту."""
    lines = []
    for s in students:
        res = s.result()
        lines.append(s.name + ": рейтинг " + str(res[0]) + ", оцінка " + str(res[1]))
    return "\n".join(lines)
