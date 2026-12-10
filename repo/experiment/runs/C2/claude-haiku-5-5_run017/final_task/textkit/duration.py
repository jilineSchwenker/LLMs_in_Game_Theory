import re

_DURATION_RE = re.compile(
    r"(?=.)(?:(\d+)\s*h)?\s*(?:(\d+)\s*m)?\s*(?:(\d+)\s*s)?",
    re.IGNORECASE,
)


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    m = _DURATION_RE.fullmatch(s)
    if not s or m is None or not any(m.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    h, mins, secs = (int(g) if g else 0 for g in m.groups())
    return h * 3600 + mins * 60 + secs
