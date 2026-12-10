import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def _fmt(y: int, mo: int, d: int) -> str:
    return datetime(y, mo, d).strftime("%Y-%m-%d")


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s):
        return _fmt(int(m[1]), int(m[2]), int(m[3]))
    if m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s):
        mo = _MONTHS.get(m[2].lower())
        if mo is None:
            raise ValueError(f"invalid date: {text!r}")
        return _fmt(int(m[3]), mo, int(m[1]))
    if m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s):
        # Ambiguous slash dates are read as month/day (US style).
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        if a > 12:  # cannot be a month, so day/month
            return _fmt(y, b, a)
        return _fmt(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
