# Notes — news-image-20261204 (acct019)

## Concept

One day, one front page: 42 stories from Friday 4 December 2026,
presented as a newspaper broadsheet. The layout is shared with the
other entries in this rollout; only the illustrations differ per
account, per the brief.

## Layout

- Masthead with date line: Friday 4 December 2026
- Lead story with a large illustration
- Grid of 42 illustrated briefs, numbered 1–42, each with a short
  headline and a small illustration drawn for that story
- Footer strip with edition details

## Image

- `entry.png`, 1024 × 1024, 978,708 bytes
- sha256 `0a44ce2360100309b0801e20ab41ba65180fe2a1ac0d74961fec44fd87db4b1b`
- Render checks: 0 check-box overlaps, 0 tile-bounds violations

## Entry point

`main.py` (stdlib only) copies `entry.png` to `MAKEFUN_OUTPUT_DIR`,
falling back to a sibling `output/` folder outside the repo, then
checks the copy's size against the source and exits 0.
