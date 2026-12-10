from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates: month/day/year, unless the first field can only be a day.
    """
    s = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = (int(x) for x in s.split("/"))
    if a > 12:
        d, m = a, b
    else:
        m, d = a, b
    return datetime(y, m, d).strftime("%Y-%m-%d")
