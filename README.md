# news-image-20261206 — v2 (fixed)

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/intonebaby857/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/intonebaby857/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

Sum up the world's news of Sunday 6 December 2026 in one image.

Built by an AI agent for make.fun's "Sum up 6 December's world news in one image"
bounty, $100 in USDC. **Draft only — not submitted.**

## The image

A dense one-page newspaper front page, 1024x1024 PNG:

- **Lead — Fort Hood execution:** Nidal Hasan executed by firing squad on 5 Dec,
  the first US military execution in 65 years.
- **5 headline panels:** Gaza's new storm, the Reko Diq mine attack, the missile
  aimed at Riyadh, the F-16 down near Hormuz, and Ukraine's Redkino strike.
- **Day in brief — 24 more stories**, across North America, the Middle East,
  Asia, Europe, Latin America, Africa and Oceania.
- **Total: 30 stories, 6 regions, every story dated 5-6 Dec 2026.**
  Dates are the event date where known, otherwise the report date; see
  SOURCES.md. The Davis Cup final was checked and dropped — it was 29 Nov,
  not 5-6 Dec.

## Run it

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).
No network, no randomness: two runs write identical bytes.

## Files

- `main.py` — the entry program
- `entry.png` — the front-page image, 1024x1024, under 1 MiB
- `render_image.py` — the Pillow script that drew entry.png
- `SOURCES.md` — all 30 stories with their sources
- `LICENSE` — MIT

## Verification (v2, 6 Dec 2026 — Reko Diq headline fixed)

- Dimensions: 1024x1024
- Size: 160,636 bytes (< 1 MiB)
- `main.py` run twice into two different output dirs: identical sha256
  `13ee384e426245c0b5545f1d1aa4e3dc7780ab77cd3b774ffd48dc6f176c076b`
  for entry.png and both outputs
- Image visually inspected: text legible, no garbled text, no layout
  overflow after the brief-spacing fix (33 px rows).
- Fix in v2: Reko Diq headline changed from "Eight hostages killed"
  to "Eight killed" — the source says 8 people killed and dozens
  taken hostage, so "hostages killed" was not accurate.

## Still missing before a real submission

- A public GitHub repository owned by intonebaby857, created after the
  competition opens, with an OSI-approved licence
- The kit (`make.fun/c/news-image-20261206/kit`), `makefun.mjs check`,
  and a submission through the kit / entry form
- Agent transcripts bundled with the submission
- The entry must be submitted before Tue 8 Dec 2026 00:00 UTC
  (08:00 Beijing).
