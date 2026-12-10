import re
from datetime import datetime

_ISO = re.compile(r"^(\d{4})-(\d{1,2})-(\d{1,2})$")
_NAMED = re.compile(r"^(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})$")
_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def _fmt(y: int, m: int, d: int) -> str:
    return datetime(y, m, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    text = text.strip()
    if m := _ISO.match(text):
        return _fmt(int(m[1]), int(m[2]), int(m[3]))
    if m := _NAMED.match(text):
        month = datetime.strptime(m[2][:3].title(), "%b").month
        return _fmt(int(m[3]), month, int(m[1]))
    if m := _SLASH.match(text):
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:  # only day-first is possible
            return _fmt(y, b, a)
        return _fmt(y, a, b)  # default: month-first (US)
    raise ValueError(f"unsupported date: {text!r}")
