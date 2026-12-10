import re

_PATTERN = re.compile(
    r"\s*(?:(\d+)\s*h)?\s*(?:(\d+)\s*m)?\s*(?:(\d+)\s*s)?\s*", re.IGNORECASE
)


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    m = _PATTERN.fullmatch(text)
    if not text.strip() or m is None or not any(m.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    hours, minutes, seconds = (int(g) if g else 0 for g in m.groups())
    return hours * 3600 + minutes * 60 + seconds
