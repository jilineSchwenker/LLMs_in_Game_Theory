from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', and slash dates. Slash dates are
    month/day/year unless the first field exceeds 12 (then day/month/year).
    """
    s = text.strip()
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = (int(x) for x in s.split("/"))
    if a > 12:
        a, b = b, a
    return datetime(y, a, b).strftime("%Y-%m-%d")
