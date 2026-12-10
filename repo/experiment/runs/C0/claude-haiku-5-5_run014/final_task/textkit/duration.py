import re

_DURATION = re.compile(
    r"\s*(?:(?P<h>\d+)\s*h)?\s*(?:(?P<m>\d+)\s*m)?\s*(?:(?P<s>\d+)\s*s)?\s*"
)


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    match = _DURATION.fullmatch(text)
    if not match or not any(match.group(g) for g in ("h", "m", "s")):
        raise ValueError(f"invalid duration: {text!r}")
    return (
        int(match.group("h") or 0) * 3600
        + int(match.group("m") or 0) * 60
        + int(match.group("s") or 0)
    )
