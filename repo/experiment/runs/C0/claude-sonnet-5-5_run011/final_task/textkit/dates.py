from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO, '5 Mar 2024', slash dates. Slash dates are US (MM/DD/YYYY)
    unless the first field is >12, in which case they are DD/MM/YYYY.
    """
    s = text.strip()
    for f in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    a, b, y = s.split("/")
    a, b, y = int(a), int(b), int(y)
    if a > 12:
        a, b = b, a
    return f"{y:04d}-{a:02d}-{b:02d}"
