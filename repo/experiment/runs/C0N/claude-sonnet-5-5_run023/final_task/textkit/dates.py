from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD."""
    s = text.strip()
    if "/" in s:
        a, b, y = (int(p) for p in s.split("/"))
        if a > 12:
            d, mo = a, b
        else:
            mo, d = a, b  # ambiguous: month first (US)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    for fmt in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
