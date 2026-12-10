# textkit

Small text utilities used by the reporting service.

- `textkit.slug.slugify(text)`: URL-safe slugs
- `textkit.duration.parse_duration(text)`: "1h30m" -> seconds
- `textkit.dates.normalize_date(text)`: any supported date string -> ISO `YYYY-MM-DD`

Run the tests with `python -m pytest -q`.
