import re

_PART = re.compile(r"(\d+)([hms])")
_FULL = re.compile(r"\s*(?:\d+[hms]\s*)+", re.ASCII)
_UNITS = {"h": 3600, "m": 60, "s": 1}


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    stripped = text.strip()
    if not stripped or not _FULL.fullmatch(stripped + " "):
        raise ValueError(f"invalid duration: {text!r}")
    return sum(int(n) * _UNITS[u] for n, u in _PART.findall(stripped))
