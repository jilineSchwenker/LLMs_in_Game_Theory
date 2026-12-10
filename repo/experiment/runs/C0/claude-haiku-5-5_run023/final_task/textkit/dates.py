import re
from datetime import datetime

_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_NAMED = re.compile(r"^(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})$")
_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def _iso(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = _ISO.match(s)
    if m:
        return _iso(int(m[1]), int(m[2]), int(m[3]))
    m = _NAMED.match(s)
    if m:
        for fmt in ("%b", "%B"):
            try:
                mon = datetime.strptime(m[2].title(), fmt).month
                return _iso(int(m[3]), mon, int(m[1]))
            except ValueError:
                pass
        raise ValueError(f"invalid date: {text!r}")
    m = _SLASH.match(s)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:  # cannot be a month, so day-first
            return _iso(y, b, a)
        return _iso(y, a, b)  # month-first default (as documented)
    raise ValueError(f"unsupported date: {text!r}")
