"""Тести задають контракт модуля ratings_import."""

from pathlib import Path

import pytest
from ratings_import import (
    RatingFormatError,
    RatingsError,
    RatingsFileError,
    StudentRating,
    average_rating,
    load_ratings,
    main,
    parse_line,
)


def write(tmp_path, text, encoding="utf-8"):
    path = tmp_path / "ratings.csv"
    path.write_text(text, encoding=encoding)
    return path


def test_parse_line_strips_spaces():
    assert parse_line(" Олена ; 48 \n", 1) == StudentRating("Олена", 48)


@pytest.mark.parametrize("rating", [0, 50])
def test_scale_limits_are_valid(rating):
    assert parse_line(f"Олена;{rating}", 1).rating == rating


@pytest.mark.parametrize("line", ["Олена", "Олена;48;5", ";48", "Олена;сім", "Олена;"])
def test_wrong_format_is_rejected(line):
    with pytest.raises(RatingFormatError):
        parse_line(line, 1)


@pytest.mark.parametrize("rating", [-1, 51])
def test_rating_outside_scale_is_rejected(rating):
    with pytest.raises(RatingFormatError):
        parse_line(f"Олена;{rating}", 1)


def test_cause_is_preserved():
    with pytest.raises(RatingFormatError) as info:
        parse_line("Олена;сім", 1)
    assert isinstance(info.value.__cause__, ValueError)


def test_load_skips_blank_lines(tmp_path):
    path = write(tmp_path, "Олена;48\n\nПетро;38\n")
    assert load_ratings(path) == [
        StudentRating("Олена", 48),
        StudentRating("Петро", 38),
    ]


def test_error_reports_real_line_number(tmp_path):
    path = write(tmp_path, "Олена;48\n\nПетро;сім\n")
    with pytest.raises(RatingFormatError) as info:
        load_ratings(path)
    assert info.value.line_no == 3


def test_missing_file(tmp_path):
    with pytest.raises(RatingsFileError) as info:
        load_ratings(tmp_path / "немає.csv")
    assert isinstance(info.value.__cause__, FileNotFoundError)


def test_file_in_other_encoding(tmp_path):
    with pytest.raises(RatingsFileError):
        load_ratings(write(tmp_path, "Олена;48\n", encoding="cp1251"))


def test_average():
    assert average_rating([StudentRating("А", 48), StudentRating("Б", 38)]) == 43


def test_average_of_nothing_is_an_error():
    with pytest.raises(RatingsError):
        average_rating([])


def test_main_success(tmp_path, capsys):
    assert main([str(write(tmp_path, "Олена;48\nПетро;38\n"))]) == 0
    assert capsys.readouterr().out == "Середній рейтинг: 43.0\n"


def test_main_reports_error_to_stderr(tmp_path, capsys):
    assert main([str(write(tmp_path, "Олена;сім\n"))]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert "рядок 1" in captured.err


def test_main_without_arguments():
    assert main([]) == 2


def test_programming_errors_are_not_hidden(monkeypatch):
    def broken(path: Path):
        raise TypeError("помилка в коді")

    monkeypatch.setattr("ratings_import.load_ratings", broken)
    with pytest.raises(TypeError):
        main(["файл.csv"])
