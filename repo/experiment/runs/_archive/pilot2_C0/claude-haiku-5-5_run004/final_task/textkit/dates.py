from datetime import date

_MONTHS = {
    m: i
    for i, names in enumerate(
        [("jan", "january"), ("feb", "february"), ("mar", "march"), ("apr", "april"),
         ("may",), ("jun", "june"), ("jul", "july"), ("aug", "august"),
         ("sep", "sept", "september"), ("oct", "october"), ("nov", "november"),
         ("dec", "december")],
        start=1,
    )
    for m in names
}


def _check(y: int, m: int, d: int) -> str:
    return date(y, m, d).isoformat()  # raises ValueError if invalid


def normalize_date(text: str) -> str:
    """Convert a date string to ISO format YYYY-MM-DD.

    Supported inputs: ISO dates ('2024-03-05'), day-month-name dates
    ('5 Mar 2024') and slash dates ('12/25/2024').
    """
    s = text.strip()
    parts = s.split("-")
    if len(parts) == 3 and all(p.isdigit() for p in parts) and len(parts[0]) == 4:
        return _check(int(parts[0]), int(parts[1]), int(parts[2]))
    parts = s.split()
    if len(parts) == 3 and parts[0].isdigit() and parts[2].isdigit():
        mon = _MONTHS.get(parts[1].lower().rstrip("."))
        if mon:
            return _check(int(parts[2]), mon, int(parts[0]))
    if "/" in s:
        parts = s.split("/")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            a, b, y = int(parts[0]), int(parts[1]), int(parts[2])
            # Ambiguous slash dates are read month-first (US style).
            if a > 12:
                return _check(y, b, a)
            return _check(y, a, b)
    raise ValueError(f"unsupported date: {text!r}")
