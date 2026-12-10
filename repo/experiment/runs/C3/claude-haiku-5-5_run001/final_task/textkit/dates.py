import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _iso(y, m, d):
    datetime(int(y), int(m), int(d))  # validates
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').

    Ambiguous slash dates ('03/04/2024') are read as month/day/year (US order),
    unless one component cannot be a month, in which case the other is the month.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _iso(*m.groups())
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?,?\s+(\d{4})", s)
    if m:
        mon = _MONTHS.get(m.group(2)[:3].lower())
        if mon is None:
            raise ValueError(f"invalid date: {text!r}")
        return _iso(m.group(3), mon, m.group(1))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = m.groups()
        if int(a) > 12:
            return _iso(y, b, a)  # day/month/year
        return _iso(y, a, b)  # month/day/year
    raise ValueError(f"unsupported date: {text!r}")
