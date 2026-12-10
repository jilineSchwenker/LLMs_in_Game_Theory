"""Date normalization."""
import re
from datetime import datetime

_MONTHS = {}
for _fmt in ("%b", "%B"):
    for _m in range(1, 13):
        _MONTHS[datetime(2000, _m, 1).strftime(_fmt).lower()] = _m


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Ambiguous slash dates are read month-first (US order).
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        return _iso(int(m.group(3)), _MONTHS[m.group(2).lower()], int(m.group(1)))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:  # cannot be a month, so day-first
            return _iso(y, b, a)
        return _iso(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")


def _iso(year: int, month: int, day: int) -> str:
    return datetime(year, month, day).strftime("%Y-%m-%d")
