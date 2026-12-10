import re
from datetime import datetime

_MONTHS = "%b"


def _build(y: int, mo: int, d: int) -> str:
    datetime(y, mo, d)  # validates the date, raises ValueError if impossible
    return f"{y:04d}-{mo:02d}-{d:02d}"


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are read as US (MM/DD/YYYY) by default; if the first
    field cannot be a month, they are read as DD/MM/YYYY.
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _build(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s):
        try:
            mo = datetime.strptime(m[2][:3].title(), "%b").month
        except ValueError:
            raise ValueError(f"invalid date: {text!r}") from None
        return _build(int(m[3]), mo, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:
            return _build(y, b, a)
        return _build(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
