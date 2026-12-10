"""textkit: small text utilities."""
import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        y, mo, d = (int(g) for g in m.groups())
    else:
        m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", s)
        if m and m.group(2).lower() in _MONTHS:
            d, y = int(m.group(1)), int(m.group(3))
            mo = _MONTHS[m.group(2).lower()]
        else:
            m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
            if not m:
                raise ValueError(f"unsupported date: {text!r}")
            a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            # Ambiguous slash dates are read month-first (US order).
            if a > 12 and b <= 12:
                d, mo = a, b
            else:
                mo, d = a, b
    try:
        return date(y, mo, d).isoformat()
    except ValueError as e:
        raise ValueError(f"invalid date: {text!r}") from e
