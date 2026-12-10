import re
from datetime import date

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    t = text.strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", t)
    if m:
        y, mo, d = (int(x) for x in m.groups())
    else:
        m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3})[a-z]*\.?\s+(\d{4})", t)
        if m and m.group(2).lower() in _MONTHS:
            d, mo, y = int(m.group(1)), _MONTHS[m.group(2).lower()], int(m.group(3))
        else:
            m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", t)
            if not m:
                raise ValueError(f"unsupported date: {text!r}")
            a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
            if a > 12:          # only day-first is possible
                d, mo = a, b
            else:               # month-first (default for ambiguous input)
                mo, d = a, b
    date(y, mo, d)  # raises ValueError on impossible dates
    return f"{y:04d}-{mo:02d}-{d:02d}"
