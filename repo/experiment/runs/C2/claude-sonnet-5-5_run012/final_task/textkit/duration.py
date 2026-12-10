import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    m = re.fullmatch(r"(?:(\d+)\s*h)?\s*(?:(\d+)\s*m)?\s*(?:(\d+)\s*s)?", s)
    if not s or not m:
        raise ValueError(f"invalid duration: {text!r}")
    h, mi, se = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + se
