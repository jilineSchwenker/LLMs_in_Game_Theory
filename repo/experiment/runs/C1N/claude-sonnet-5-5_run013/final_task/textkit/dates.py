import re
from datetime import datetime

_MONTHS = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported: ISO ('2024-03-05'), '5 Mar 2024', and slash dates.
    Slash dates are day-first ('25/12/2024'); if the first field cannot be
    a day-first value (second field > 12), month-first is used ('12/25/2024').
    Ambiguous dates are treated as day-first (EU, ticket #4471).
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{4})", t)):
        d, mo, y = int(m[1]), _MONTHS.index(m[2].lower()) + 1, int(m[3])
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        d, mo = (a, b) if b <= 12 else (b, a)
    else:
        raise ValueError(f"unsupported date: {text!r}")
    return datetime(y, mo, d).strftime("%Y-%m-%d")
