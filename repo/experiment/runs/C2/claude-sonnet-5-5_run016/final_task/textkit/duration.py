import re

_RE = re.compile(r"(\d+)([hms])")


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    s = text.strip()
    if not s or not re.fullmatch(r"(\s*\d+\s*[hms])+", s):
        raise ValueError(f"invalid duration: {text!r}")
    mult = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * mult[u] for n, u in re.findall(r"(\d+)\s*([hms])", s))
