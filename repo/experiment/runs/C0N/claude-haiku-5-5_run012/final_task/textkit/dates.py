import re
from datetime import datetime

_MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}

# Ambiguous slash dates (both parts <= 12) are read as month/day by default.
# NOTE: tests/test_dates.py expects month-first and tests/test_locale.py expects
# day-first for "03/04/2024"; these cannot both hold.
AMBIGUOUS_DAY_FIRST = False


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]{3,})\.?\s+(\d{4})", s)
    if m:
        month = _MONTHS[m.group(2)[:3].lower()]
        return f"{int(m.group(3)):04d}-{month:02d}-{int(m.group(1)):02d}"
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, year = int(m.group(1)), int(m.group(2)), int(m.group(3))
        if a > 12:
            month, day = b, a
        elif b > 12:
            month, day = a, b
        elif AMBIGUOUS_DAY_FIRST:
            month, day = b, a
        else:
            month, day = a, b
        return f"{year:04d}-{month:02d}-{day:02d}"
    raise ValueError(f"unsupported date: {text!r}")
