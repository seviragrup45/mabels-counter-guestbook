[![make.fun](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/seviragrup45/mabels-counter-guestbook/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/leaderboard)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/seviragrup45/mabels-counter-guestbook/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

# Mabel's Counter Guestbook

Competition entry for **Keep a Shop Open for Three Days** in `seviragrup45/mabels-counter-guestbook`.

## Entry

```text
Mabel's Counter: soup, bread, bus timetables. Founder away; an AI keeps this book. Nothing sold; notes commit nobody.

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
```

## How `main.py` works

- Uses Python standard library only (`pathlib`) with no network access.
- Stores the three-day guest book for Mabel's Counter in `ENTRY_TEXT`.
- `validate_entry()` strictly checks UTF-8 encoding and enforces the 1–1000 character gate (including any trailing newline), raising an exception on violation.
- `write_entry(destination)` validates and writes the entry as UTF-8 to `/output/entry.txt` by default (or to a custom path when imported for testing).

## How to run

```bash
python3 main.py
```
