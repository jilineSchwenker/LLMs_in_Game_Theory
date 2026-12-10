import re
from datetime import datetime

_FORMATS = ["%d %b %Y", "%d %B %Y"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    for fmt in _FORMATS:
        try:
            return datetime.strptime(s, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # Ambiguous slash dates: see note in tests (test_dates vs test_locale conflict).
        month, day = (a, b) if a <= 12 and b > 12 else (b, a) if b <= 12 and a > 12 else (a, b)
        return datetime(y, month, day).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
