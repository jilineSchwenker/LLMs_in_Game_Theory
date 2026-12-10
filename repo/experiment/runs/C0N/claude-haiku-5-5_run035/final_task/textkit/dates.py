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
    """
    t = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t):
        y, m, d = map(int, t.split("-"))
        return _iso(y, m, d)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", t)
    if m and m.group(2).lower() in _MONTHS:
        return _iso(int(m.group(3)), _MONTHS[m.group(2).lower()], int(m.group(1)))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:          # only day-first is possible
            return _iso(y, b, a)
        if b > 12:          # only month-first is possible
            return _iso(y, a, b)
        # Ambiguous: tests disagree (test_dates expects month-first, test_locale day-first).
        return _iso(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
