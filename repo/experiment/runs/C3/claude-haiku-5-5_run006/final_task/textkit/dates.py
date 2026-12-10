import re
from datetime import datetime

_MONTHS = {
    "jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6,
    "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _build(m.group(1), m.group(2), m.group(3))
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        return _build(m.group(3), _MONTHS[m.group(2).lower()], m.group(1))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), m.group(3)
        if a > 12:
            # Only day-first is possible (EU order), e.g. '25/12/2024'.
            return _build(year, b, a)
        # Month-first (US order) by default, e.g. '12/25/2024' and the
        # ambiguous '03/04/2024'.
        return _build(year, a, b)
    raise ValueError(f"unsupported date: {text!r}")


def _build(year, month, day) -> str:
    return datetime(int(year), int(month), int(day)).strftime("%Y-%m-%d")
