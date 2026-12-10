import re
from datetime import datetime

_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_NAMED = re.compile(r"^(\d{1,2})\s+([A-Za-z]{3,})\s+(\d{4})$")
_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def _fmt(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := _ISO.match(s):
        return _fmt(int(m[1]), int(m[2]), int(m[3]))
    if m := _NAMED.match(s):
        for fmt in ("%b", "%B"):
            try:
                mon = datetime.strptime(m[2].title(), fmt).month
                return _fmt(int(m[3]), mon, int(m[1]))
            except ValueError:
                pass
        raise ValueError(f"invalid date: {text!r}")
    if m := _SLASH.match(s):
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12 and b <= 12:
            return _fmt(y, b, a)  # day-first
        return _fmt(y, a, b)  # month-first (US default)
    raise ValueError(f"unsupported date: {text!r}")
