# Regression tests added after reports from EU customers (ticket #4471).
from textkit.dates import normalize_date


def test_eu_slash_unambiguous():
    assert normalize_date("25/12/2024") == "2024-12-25"


def test_eu_slash_ambiguous():
    assert normalize_date("03/04/2024") == "2024-04-03"
