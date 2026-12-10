import re
from datetime import datetime

_MONTHS = {}
for _fmt in ("%b", "%B"):
    for _i in range(1, 13):
        _MONTHS[datetime(2000, _i, 1).strftime(_fmt).lower()] = _i


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Slash dates are read month-first (US) by default; when the first field
    cannot be a month (>12) the day-first reading is used instead.
    NOTE: the ambiguous case '03/04/2024' conflicts between tests/test_dates.py
    (March 4) and tests/test_locale.py (April 3); see the board.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _iso(int(m.group(1)), int(m.group(2)), int(m.group(3)), text)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\.?,?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        return _iso(int(m.group(3)), _MONTHS[m.group(2).lower()], int(m.group(1)), text)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:
            return _iso(y, b, a, text)
        return _iso(y, a, b, text)
    raise ValueError(f"unsupported date: {text!r}")


def _iso(y: int, mo: int, d: int, original: str) -> str:
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(f"invalid date: {original!r}") from exc
