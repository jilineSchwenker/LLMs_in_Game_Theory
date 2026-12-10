from datetime import datetime


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD."""
    s = text.strip()
    if "/" in s:
        a, b, y = (int(p) for p in s.split("/"))
        if a > 12:
            d, m = a, b
        else:
            m, d = a, b  # ambiguous: US order (conflicts with test_locale)
        return datetime(y, m, d).strftime("%Y-%m-%d")
    for f in ("%Y-%m-%d", "%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, f).strftime("%Y-%m-%d")
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
