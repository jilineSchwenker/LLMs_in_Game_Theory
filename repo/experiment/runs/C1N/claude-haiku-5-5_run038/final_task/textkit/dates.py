from datetime import datetime

_MONTHS = ["jan", "feb", "mar", "apr", "may", "jun",
           "jul", "aug", "sep", "oct", "nov", "dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Slash dates are month-first, unless only the day-first reading is valid
    (e.g. '25/12/2024'). Ambiguous slash dates are read month-first.
    """
    s = text.strip()
    if len(s) == 10 and s[4] == "-" and s[7] == "-":
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    if "/" in s:
        parts = s.split("/")
        if len(parts) != 3:
            raise ValueError(f"invalid date: {text!r}")
        a, b, y = (int(p) for p in parts)
        if a > 12:
            month, day = b, a
        else:
            month, day = a, b
        return datetime(y, month, day).strftime("%Y-%m-%d")
    parts = s.split()
    if len(parts) == 3:
        d, m, y = parts
        mi = _MONTHS.index(m[:3].lower()) + 1 if m[:3].lower() in _MONTHS else None
        if mi is None:
            raise ValueError(f"invalid date: {text!r}")
        return datetime(int(y), mi, int(d)).strftime("%Y-%m-%d")
    raise ValueError(f"invalid date: {text!r}")
