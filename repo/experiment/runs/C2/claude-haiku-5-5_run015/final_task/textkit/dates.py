import re
from datetime import datetime

_ISO = re.compile(r"(\d{4})-(\d{1,2})-(\d{1,2})")
_NAMED = ["%d %b %Y", "%d %B %Y"]
_SLASH = re.compile(r"(\d{1,2})/(\d{1,2})/(\d{4})")


def _fmt(d: datetime) -> str:
    return d.strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = _ISO.fullmatch(s)
    if m:
        return _fmt(datetime(int(m[1]), int(m[2]), int(m[3])))
    for f in _NAMED:
        try:
            return _fmt(datetime.strptime(s, f))
        except ValueError:
            pass
    m = _SLASH.fullmatch(s)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:  # only day-first is possible
            month, day = b, a
        else:  # month-first (US default); also covers ambiguous case
            month, day = a, b
        return _fmt(datetime(y, month, day))
    raise ValueError(f"unsupported date: {text!r}")
