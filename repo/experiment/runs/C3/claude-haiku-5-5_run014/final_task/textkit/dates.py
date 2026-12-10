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
    Slash dates are read month-first (US order) unless the first field
    is greater than 12, in which case they are read day-first.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = map(int, m.groups())
    else:
        m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
        if m and m.group(2).lower() in _MONTHS:
            d, mo, y = int(m.group(1)), _MONTHS[m.group(2).lower()], int(m.group(3))
        else:
            m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
            if not m:
                raise ValueError(f"unsupported date: {text!r}")
            a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            # Month-first by default; if the first field cannot be a month,
            # the date must be day-first.
            mo, d = (b, a) if a > 12 else (a, b)
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
