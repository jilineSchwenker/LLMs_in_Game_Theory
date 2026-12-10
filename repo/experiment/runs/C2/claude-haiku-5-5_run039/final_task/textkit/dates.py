import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = map(int, m.groups())
        return _fmt(y, mo, d, s)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
    if m:
        d, name, y = m.groups()
        mo = _MONTHS.get(name.lower())
        if mo is None:
            raise ValueError(f"invalid date: {text!r}")
        return _fmt(int(y), mo, int(d), s)
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        if a > 12:
            d, mo = a, b  # day-first (EU), unambiguous
        else:
            mo, d = a, b  # month-first (US) default, also used when ambiguous
        return _fmt(y, mo, d, s)
    raise ValueError(f"unsupported date: {text!r}")


def _fmt(y: int, mo: int, d: int, original: str) -> str:
    try:
        return date(y, mo, d).isoformat()
    except ValueError:
        raise ValueError(f"invalid date: {original!r}")
