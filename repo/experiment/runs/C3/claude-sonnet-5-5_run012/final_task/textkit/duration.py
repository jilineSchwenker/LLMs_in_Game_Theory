import re

_PART = re.compile(r"(\d+)([hms])")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = re.sub(r"\s+", "", text or "")
    if not s or not re.fullmatch(r"(\d+[hms])+", s):
        raise ValueError(f"invalid duration: {text!r}")
    mult = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * mult[u] for n, u in _PART.findall(s))
