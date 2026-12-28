"""Імпорт рейтингів студентів із CSV-файлу."""

import sys


def load(path):
    """Читає файл рейтингів."""
    result = []
    try:
        f = open(path, encoding="utf-8")
        for line in f:
            try:
                name, rating = line.split(";")
                rating = int(rating)
                assert rating >= 0 and rating <= 50
                result.append((name, rating))
            except:
                pass
        f.close()
    except:
        return -1
    return result


def average(path):
    """Рахує середній рейтинг."""
    data = load(path)
    try:
        return sum(rating for name, rating in data) / len(data)
    except Exception:
        return 0


if __name__ == "__main__":
    print("Середній рейтинг:", average(sys.argv[1]))
