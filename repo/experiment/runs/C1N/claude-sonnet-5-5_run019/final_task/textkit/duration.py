import re


def parse_duration(text: str) -> int:
    """Parse a duration such as '1h30m', '45s' or '1h 5m 10s' into seconds.

    Raises ValueError for strings that are not valid durations.
    """
    t = text.strip()
    if not re.fullmatch(r"(\d+h)?\s*(\d+m)?\s*(\d+s)?", t) or not t:
        raise ValueError(text)
    return sum(int(n) * {"h": 3600, "m": 60, "s": 1}[u]
               for n, u in re.findall(r"(\d+)([hms])", t))
