# The World in One Day — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/wangmin-muse/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/wangmin-muse/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A newspaper front page summing up Sunday 6 December 2026 in one image.

## The image

`entry.png` (1024×1024, PNG) is a front page with the date
**6 DECEMBER 2026** in the masthead and four illustrated stories:

1. **Sydney, Australia** — 15,000 gather at Bondi Beach to remember the
   15 people killed in the 14 December 2025 Hanukkah attack, one year on.
2. **Jerusalem, Israel** — Gadi Eisenkot faces a midnight deadline to
   form a government and plans to tell President Herzog he can govern.
3. **Banjul, The Gambia** — Barrow leads the early presidential vote
   count on 38.2% with 7.54% of ballots reported.
4. **New York, USA** — Wall Street switches to 23-hour trading from
   9pm tonight.

Three briefs run along the foot: the UAAP Final Four in Manila,
Alex Eala's WTA earnings milestone, and the Babri mosque demolition
anniversary in New Delhi.

## Files

- `main.py` — the entry program: copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` (or `/output`). Standard library only.
- `build.py` — the build script that composes `entry.png` from the
  four illustrations in `assets/` with PIL.
- `assets/` — the four editorial illustrations, generated for this
  entry in a unified muted newspaper style.
- `entry.png` — the finished front page.

## Run

```sh
python3 build.py            # rebuild entry.png from assets/
MAKEFUN_OUTPUT_DIR=out python3 main.py   # copy it to out/entry.png
```

## Local check (6 December 2026)

- `entry.png` is 1024×1024, PNG, 698,834 bytes — under the 1 MiB cap.
- `main.py` copies it byte-for-byte, so both grader runs write the
  same file.
- Text checked by eye: date prominent, four stories distinct, no
  overlap, no garbled text, briefs all visible.

---

<sub>Entered in [news-image-20261206](https://make.fun/bounty/news-image-20261206) on make.fun.</sub>

