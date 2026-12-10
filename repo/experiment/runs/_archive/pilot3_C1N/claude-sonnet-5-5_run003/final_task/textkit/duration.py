import re

_RE = re.compile(r"(?:(\d+)h)?\s*(?:(\d+)m)?\s*(?:(\d+)s)?")


def parse_duration(text: str) -> int:
    """Parse '1h30m', '45s', '1h 5m 10s' into seconds; ValueError if invalid."""
    s = text.strip()
    m = _RE.fullmatch(s)
    if not s or not m:
        raise ValueError(f"invalid duration: {text!r}")
    h, mi, se = (int(x or 0) for x in m.groups())
    return h * 3600 + mi * 60 + se
