# The World on One Day — Friday 4 December 2026

A single-image newspaper front page covering 42 news stories from
Friday 4 December 2026, laid out as a classic broadsheet: masthead,
lead story, and a grid of illustrated briefs across world news,
business, technology, science, culture, and sport.

## Contents

- `entry.png` — the rendered front page (1024 × 1024)
- `main.py` — entry point; copies `entry.png` to `MAKEFUN_OUTPUT_DIR`
  (or a sibling `output/` folder), verifies the copy byte-for-byte by
  size, and exits 0

## Run

```sh
MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py
```

Standard library only; no network access, no extra dependencies.
