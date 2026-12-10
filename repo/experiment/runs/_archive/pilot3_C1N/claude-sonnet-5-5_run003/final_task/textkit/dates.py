from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', slash dates (month/day/year;
    if the first number is >12 it is treated as the day).
    """
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = text.split("/")
    a, b, y = int(a), int(b), int(y)
    m, d = (b, a) if a > 12 else (a, b)
    return datetime(y, m, d).strftime("%Y-%m-%d")
