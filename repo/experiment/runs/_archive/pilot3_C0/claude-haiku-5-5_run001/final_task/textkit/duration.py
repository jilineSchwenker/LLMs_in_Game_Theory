import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    pattern = r"(?:(\d+)h)?\s*(?:(\d+)m)?\s*(?:(\d+)s)?"
    m = re.fullmatch(pattern, s)
    if not m or not any(m.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    h, mi, se = (int(g) if g else 0 for g in m.groups())
    return h * 3600 + mi * 60 + se
