"""textkit: small text utilities."""
import re
import unicodedata


def slugify(text: str) -> str:
    """Return a lowercase URL slug: ASCII letters and digits separated by single hyphens."""
    ascii_text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
