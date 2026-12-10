from datetime import datetime


def _iso(d: datetime) -> str:
    return d.strftime("%Y-%m-%d")


def normalize_date(text: str, dayfirst: bool = False) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024'). Ambiguous slash dates
    are read month-first unless dayfirst=True.
    """
    s = text.strip()
    if "/" in s:
        a, b, year = s.split("/")
        first, second = (int(b), int(a)) if dayfirst else (int(a), int(b))
        # month-first unless the first field cannot be a month
        if not dayfirst and first > 12:
            first, second = second, first
        return f"{int(year):04d}-{first:02d}-{second:02d}"
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return _iso(datetime.strptime(s, fmt))
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
