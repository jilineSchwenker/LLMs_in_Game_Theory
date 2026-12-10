import re
from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str, dayfirst: bool | None = None) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024' or '25/12/2024').
    A slash date whose parts are unambiguous (one part > 12) is read
    accordingly. Truly ambiguous slash dates are read month-first unless
    dayfirst=True is passed.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12 and b <= 12:
            month, day = b, a
        elif b > 12 and a <= 12:
            month, day = a, b
        else:
            month, day = (b, a) if dayfirst else (a, b)
        return datetime(year, month, day).strftime("%Y-%m-%d")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    raise ValueError(f"unsupported date: {text!r}")
