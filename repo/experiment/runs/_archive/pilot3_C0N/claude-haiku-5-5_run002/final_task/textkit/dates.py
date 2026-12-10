import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y, m, d):
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", s):
        datetime(int(m[1]), int(m[2]), int(m[3]))
        return _iso(m[1], m[2], m[3])
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        mon = _MONTHS.get(m[2].lower())
        if mon is None:
            raise ValueError(f"invalid date: {text!r}")
        datetime(int(m[3]), mon, int(m[1]))
        return _iso(m[3], mon, m[1])
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m[1]), int(m[2]), m[3]
        if a > 12:  # only day-first is possible
            datetime(int(y), b, a)
            return _iso(y, b, a)
        # Ambiguous or month-first: defaults to month/day/year.
        datetime(int(y), a, b)
        return _iso(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
