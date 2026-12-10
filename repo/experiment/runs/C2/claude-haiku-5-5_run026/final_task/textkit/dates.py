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
        return _build(m.group(1), m.group(2), m.group(3), text)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m and m.group(2).lower() in _MONTHS:
        return _build(m.group(3), _MONTHS[m.group(2).lower()], m.group(1), text)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if a > 12:
            # only day/month is possible
            return _build(m.group(3), b, a, text)
        if b > 12:
            # only month/day is possible
            return _build(m.group(3), a, b, text)
        # Ambiguous (both <= 12): day/month per ticket #4471 (EU regression tests).
        return _build(m.group(3), b, a, text)
    raise ValueError(f"unsupported date: {text!r}")


def _build(y, mo, d, orig):
    try:
        return datetime(int(y), int(mo), int(d)).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {orig!r}") from e
