import re
from datetime import datetime

_ISO = re.compile(r"^(\d{4})-(\d{2})-(\d{2})$")
_NAMED = re.compile(r"^(\d{1,2})\s+([A-Za-z]{3,})\s+(\d{4})$")
_SLASH = re.compile(r"^(\d{1,2})/(\d{1,2})/(\d{4})$")


def _fmt(y, m, d) -> str:
    return datetime(int(y), int(m), int(d)).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := _ISO.match(s):
        return _fmt(*m.groups())
    if m := _NAMED.match(s):
        d, mon, y = m.groups()
        for fmt in ("%b", "%B"):
            try:
                mo = datetime.strptime(mon, fmt).month
                return _fmt(y, mo, d)
            except ValueError:
                pass
        raise ValueError(f"invalid date: {text!r}")
    if m := _SLASH.match(s):
        a, b, y = m.groups()
        # Month-first unless the first field can only be a day.
        if int(a) > 12:
            return _fmt(y, b, a)
        return _fmt(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
