import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are month-first when unambiguous-by-value (second part > 12),
    day-first when the first part > 12; the ambiguous case is read day-first
    (EU convention, ticket #4471).
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _iso(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        mon = _MONTHS.get(m[2].lower())
        if mon is None:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(int(m[3]), mon, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if b > 12:
            return _iso(y, a, b)  # month/day
        if a > 12:
            return _iso(y, b, a)  # day/month
        return _iso(y, b, a)      # ambiguous: day/month (EU)
    raise ValueError(f"invalid date: {text!r}")
