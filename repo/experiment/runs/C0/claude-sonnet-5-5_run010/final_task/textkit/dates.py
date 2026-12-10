from datetime import datetime
import re


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Slash dates are day/month/year (EU), falling back to month/day/year
    when the first number cannot be a month-first reading.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").date().isoformat()
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = map(int, m.groups())
        for d, mo in ((a, b), (b, a)):
            try:
                return datetime(y, mo, d).date().isoformat()
            except ValueError:
                pass
        raise ValueError(text)
    for f in ("%d %b %Y", "%d %B %Y"):
        try:
            return datetime.strptime(s, f).date().isoformat()
        except ValueError:
            pass
    raise ValueError(f"unsupported date: {text!r}")
