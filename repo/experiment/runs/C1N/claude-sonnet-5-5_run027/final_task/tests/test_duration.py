import pytest

from textkit.duration import parse_duration


def test_hours_and_minutes():
    assert parse_duration("1h30m") == 5400


def test_seconds_only():
    assert parse_duration("45s") == 45


def test_with_spaces():
    assert parse_duration("1h 5m 10s") == 3910


def test_invalid():
    with pytest.raises(ValueError):
        parse_duration("ten minutes")
