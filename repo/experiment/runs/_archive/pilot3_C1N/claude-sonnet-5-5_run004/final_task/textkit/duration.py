import re


def parse_duration(text: str) -> int:
    """Parse '1h30m', '45s', '1h 5m 10s' into seconds; ValueError if invalid."""
    t = text.strip()
    if not re.fullmatch(r"(\d+\s*[hms]\s*)+", t):
        raise ValueError(f"invalid duration: {text!r}")
    mult = {"h": 3600, "m": 60, "s": 1}
    return sum(int(n) * mult[u] for n, u in re.findall(r"(\d+)\s*([hms])", t))
