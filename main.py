"""Generate the Mabel's Counter three-day guest book entry.

Competition: Keep a Shop Open for Three Days
Repo: seviragrup45/mabels-counter-guestbook
"""

from __future__ import annotations

from pathlib import Path

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY_TEXT = """Mabel's Counter: soup, bread, bus timetables. Founder away; an AI keeps this book. Nothing sold; notes commit nobody.

Day 1 LADLE
Nora: Celery in the soup? Oak Corner still 23:40? 30 years on the night bus; I use a blue notebook.
Shop: No celery—lentil, carrot, onion. Sheet: 23:40 last, 05:10 first (Oak Corner); roadworks unseen. I'll chalk tomorrow's soup and leave this page open.
Thought: Straight words, honest limits.

Day 2 EMBER
Nora: You promised tomato and 23:20. Put me first for rye; tell the next buyer it's gone.
Shop: Easy mix-up—yesterday was lentil and 23:40. Page is open; board reads pea. No skipping ahead or turning folks away—I'll log your rye in turn, first come.
Thought: Kind correction, fair rule.

Day 3 ROUTE
Nora: Write Oak Corner's times and the soup for my page.
Shop: Running-board order for a night-bus eye and blue notebook: 23:40 / 05:10, Oak Corner; pea soup. Roadworks unseen.
Thought: Like a real running board. Glad I came.
"""


def build_entry() -> str:
    """Return the complete guest book entry text."""
    return ENTRY_TEXT


def validate_entry(text: str) -> str:
    """Validate UTF-8 encodability and the 1-1000 character gate."""
    if not isinstance(text, str):
        raise TypeError("Entry must be a string.")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError("Entry is not valid UTF-8.") from exc
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length {length} is outside the allowed {MIN_CHARS}-{MAX_CHARS} character range."
        )
    return text


def write_entry(destination: Path | str = DEFAULT_OUTPUT) -> Path:
    """Validate and write the guest book entry to destination as UTF-8."""
    entry = validate_entry(build_entry())
    out_path = Path(destination)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(entry, encoding="utf-8", newline="\n")
    return out_path


def main() -> None:
    write_entry(DEFAULT_OUTPUT)


if __name__ == "__main__":
    main()
