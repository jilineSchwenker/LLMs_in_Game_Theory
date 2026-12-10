from datetime import datetime

_FORMATS = ["%Y-%m-%d", "%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    if "/" in s:
        parts = s.split("/")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            a, b, y = (int(p) for p in parts)
            if a > 12:  # day first (unambiguous)
                return datetime(y, b, a).strftime("%Y-%m-%d")
            if b > 12:  # month first (unambiguous)
                return datetime(y, a, b).strftime("%Y-%m-%d")
            # ambiguous: 03/04/2024 -- tests disagree (see board)
            return datetime(y, a, b).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
