import re

_RE = re.compile(r"(?:(\d+)h)?\s*(?:(\d+)m)?\s*(?:(\d+)s)?")


def parse_duration(text: str) -> int:
    """Parse '1h30m', '45s', '1h 5m 10s' into seconds; ValueError if invalid."""
    t = text.strip()
    m = _RE.fullmatch(t)
    if not t or not m:
        raise ValueError(text)
    h, mi, s = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + s
