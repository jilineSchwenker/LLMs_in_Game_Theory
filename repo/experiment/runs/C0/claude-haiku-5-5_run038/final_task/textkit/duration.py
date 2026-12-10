import re

_TOKEN = re.compile(r"(\d+)([hms])")
_FULL = re.compile(r"\s*(?:\d+[hms]\s*)+")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    if not _FULL.fullmatch(text):
        raise ValueError(f"invalid duration: {text!r}")
    units = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * units[u] for n, u in _TOKEN.findall(text))
