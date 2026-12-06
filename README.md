# news-image-20261206 — Sum up 6 December's world news in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/bookingcoconut168/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/bookingcoconut168/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the [make.fun bounty "Sum up 6 December's world news in one image"](https://make.fun/bounty/news-image-20261206).

## The image

A newspaper-style front page, **THE WORLD TODAY — Sunday, 6 December 2026**,
summing up the day's world news in seven real, sourced stories:

1. **Lead — Pakistan:** Eight hostages killed as the Reko Diq mine siege ends
   (AP, Reuters)
2. **United States:** First US military execution since 1961 — Fort Hood gunman
   Nidal Hasan executed by firing squad (AP, US Army)
3. **China:** Tunnel fire kills 26 in Fujian (Xinhua, CCTV)
4. **Ukraine war:** MI6 chief — 600,000 Russian troops killed (AP)
5. **Middle East:** Iran holds out for a deal on Hormuz (Reuters)
6. **Africa:** Gambia votes as Barrow seeks a third term
7. **Ukraine:** Russian strikes hit Kyiv and a dam

## How it works

`render.py` (local build tool, Pillow) draws the 1024×1024 front page and
writes `entry.png`. `main.py` (standard library only) copies that image to
`/output/entry.png`, so the graded program needs no network and is
byte-for-byte deterministic across runs.

```sh
python3 render.py            # rebuild entry.png (local only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```
