import re


_PART = re.compile(r"(\d+)\s*([hms])")
_FULL = re.compile(r"\s*(\d+\s*[hms]\s*)+")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip().lower()
    if not s:
        raise ValueError(f"invalid duration: {text!r}")
    if not _FULL.fullmatch(s):
        raise ValueError(f"invalid duration: {text!r}")
    units = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * units[u] for n, u in _PART.findall(s))
