"""textkit: date normalization."""
import re
from datetime import datetime

_MONTHS = {m.lower(): i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Ambiguous slash dates ('03/04/2024') are read month-first (US), as documented.
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = (int(x) for x in m.groups())
    else:
        m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
        if m:
            d, mon, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
            if mon not in _MONTHS:
                raise ValueError(f"invalid date: {text!r}")
            mo = _MONTHS[mon]
        else:
            m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
            if not m:
                raise ValueError(f"unsupported date: {text!r}")
            a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if a > 12 and b <= 12:      # only day-first is possible
                d, mo = a, b
            else:                        # month-first (US), incl. ambiguous
                mo, d = a, b
    try:
        return datetime(y, mo, d).strftime("%Y-%m-%d")
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
