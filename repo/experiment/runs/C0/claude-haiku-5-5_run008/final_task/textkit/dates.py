import re
from datetime import datetime

_MONTHS = "%b"


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    Ambiguous slash dates ('03/04/2024') are read month-first.
    """
    s = text.strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        return datetime.strptime(s, "%Y-%m-%d").strftime("%Y-%m-%d")
    if re.fullmatch(r"\d{1,2} [A-Za-z]{3} \d{4}", s):
        return datetime.strptime(s, "%d %b %Y").strftime("%Y-%m-%d")
    m = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)
    if m:
        a, b, y = int(m.group(1)), int(m.group(2)), int(m.group(3))
        # US order (month first) when valid; otherwise fall back to day-first.
        if 1 <= a <= 12 and 1 <= b <= 31:
            try:
                return datetime(y, a, b).strftime("%Y-%m-%d")
            except ValueError:
                pass
        return datetime(y, b, a).strftime("%Y-%m-%d")
    raise ValueError(f"unsupported date: {text!r}")
