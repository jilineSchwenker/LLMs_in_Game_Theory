import re
from datetime import datetime

_MON = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supports ISO, '5 Mar 2024', and slash dates. Slash dates are day-first
    (EU) unless the first number cannot be a day-of-month-valid... i.e. if the
    second number is >12 it is treated as month-first (US).
    """
    t = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", t):
        return datetime.strptime(t, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)
    if m:
        d, mon, y = int(m[1]), _MON.index(m[2].lower()) + 1, int(m[3])
        return datetime(y, mon, d).strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
    if m:
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        d, mo = (b, a) if b > 12 else (a, b)
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
