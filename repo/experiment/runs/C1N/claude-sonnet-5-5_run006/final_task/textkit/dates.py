import re
from datetime import date

_MON = ["jan","feb","mar","apr","may","jun","jul","aug","sep","oct","nov","dec"]


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supports ISO, '5 Mar 2024', and slash dates. Ambiguous slash dates are
    day-first (EU, ticket #4471); if the first field >12 it is the day, if
    the second field >12 it is the day (US-style 12/25/2024).
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = map(int, m.groups())
    elif (m := re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[A-Za-z]*\.?,?\s+(\d{4})", t)):
        d, y = int(m.group(1)), int(m.group(3))
        k = m.group(2).lower()
        if k not in _MON:
            raise ValueError(text)
        mo = _MON.index(k) + 1
    elif (m := re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)):
        a, b, y = map(int, m.groups())
        if b > 12 >= a:
            mo, d = a, b
        else:
            d, mo = a, b
    else:
        raise ValueError(text)
    return date(y, mo, d).isoformat()
