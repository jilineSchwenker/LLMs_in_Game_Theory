"""Slug generation."""
import re
import unicodedata


def slugify(text: str) -> str:
    """Return a lowercase URL slug: ASCII letters and digits separated by single hyphens."""
    s = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^a-z0-9]+", "-", s.lower())
    return s.strip("-")
