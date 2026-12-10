import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _build(y, m, d):
    return datetime(int(y), int(m), int(d)).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        return _build(*m.groups())
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", s)
    if m:
        mon = _MONTHS.get(m.group(2).lower())
        if mon is None:
            raise ValueError(f"unknown month: {text!r}")
        return _build(m.group(3), mon, m.group(1))
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = m.groups()
        if int(a) > 12:  # cannot be a month, so it must be DD/MM/YYYY
            return _build(y, b, a)
        return _build(y, a, b)  # ambiguous: default to US order MM/DD/YYYY
    raise ValueError(f"unsupported date: {text!r}")
