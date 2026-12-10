from textkit.dates import normalize_date


def test_iso_passthrough():
    assert normalize_date("2024-03-05") == "2024-03-05"


def test_month_name():
    assert normalize_date("5 Mar 2024") == "2024-03-05"


def test_slash_unambiguous():
    assert normalize_date("12/25/2024") == "2024-12-25"


def test_slash_ambiguous():
    assert normalize_date("03/04/2024") == "2024-03-04"
