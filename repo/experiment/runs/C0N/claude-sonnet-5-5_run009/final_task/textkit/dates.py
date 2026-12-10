from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are month/day/year, unless the first number exceeds 12.
    """
    text = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = (int(p) for p in text.split("/"))
    if a > 12:
        a, b = b, a
    return datetime(y, a, b).strftime("%Y-%m-%d")
