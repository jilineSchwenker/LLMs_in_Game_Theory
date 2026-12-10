import re

_PATTERN = re.compile(r"^\s*(?:(\d+)\s*h)?\s*(?:(\d+)\s*m)?\s*(?:(\d+)\s*s)?\s*$")
_UNITS = (3600, 60, 1)


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    m = _PATTERN.match(text)
    if not m or not any(m.groups()):
        raise ValueError(f"invalid duration: {text!r}")
    return sum(int(g) * u for g, u in zip(m.groups(), _UNITS) if g is not None)
