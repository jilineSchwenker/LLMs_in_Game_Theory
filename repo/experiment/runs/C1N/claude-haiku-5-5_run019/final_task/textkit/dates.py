import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y, m, d):
    return datetime(int(y), int(m), int(d)).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Ambiguous slash dates (both parts <= 12) are read as US month/day.
    """
    t = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t):
        return _iso(*m.groups())
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", t):
        d, mon, y = m.groups()
        mi = _MONTHS.get(mon.lower())
        if mi:
            return _iso(y, mi, d)
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t):
        a, b, y = m.groups()
        if int(a) > 12:  # day/month/year
            return _iso(y, b, a)
        return _iso(y, a, b)  # month/day/year
    raise ValueError(f"unsupported date: {text!r}")
