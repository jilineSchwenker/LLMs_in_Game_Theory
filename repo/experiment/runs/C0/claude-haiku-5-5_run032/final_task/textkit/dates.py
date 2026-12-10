"""Date normalisation."""
import re
from datetime import date, datetime

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _iso(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _iso(int(m[1]), int(m[2]), int(m[3]))
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m[2].lower() in _MONTHS:
        return _iso(int(m[3]), _MONTHS[m[2].lower()], int(m[1]))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        # Slash dates default to month/day/year (documented '12/25/2024').
        # Ambiguous inputs like '03/04/2024' are read as month-first here;
        # tests/test_locale.py expects day-first for that input, which
        # contradicts tests/test_dates.py and cannot be satisfied by one function.
        first, second, year = int(m[1]), int(m[2]), int(m[3])
        if first > 12:
            # Only day-first is possible (e.g. 25/12/2024).
            return _iso(year, second, first)
        return _iso(year, first, second)
    raise ValueError(f"unsupported date: {text!r}")
