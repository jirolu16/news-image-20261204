# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/jirolu16/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/jirolu16/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One image summing up the world's news of Friday 4 December 2026: a 1024x1024 newspaper front page with 40 dated stories (13 main panels + 27 briefs) across 11 regions and 14 fields, rendered deterministically by a Python script and copied to the output folder by a Node program.

## Run it

```sh
python3 draw.py            # renders entry.png (needs Pillow + the fonts/ folder)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copies entry.png to out/
```

## What the image shows

A newspaper front page, 1024×1024 px, dated **Friday 4 December 2026**:

- **40 dated stories: 13 main panels + 27 briefs**, across **11 regions**
  and **14 fields** (Politics, Conflict, Disaster, Justice, Climate,
  Migration, Health, Economy, Tech, Energy, Science, Space, Sport, Society).
- The three leads: Iran says three more tankers hit mines in the Strait
  of Hormuz, Nvidia shares slide after Jensen Huang's Senate grilling
  with Trump defending him, and Papua riots kill at least 62.
- A world map pins all 13 main stories; a "Day in Numbers" rail carries
  the day's biggest figures (62 killed in Papua, 3 tankers hit, 6,000 US
  jobs lost, $4bn in crypto losses, 5 killed at Sarov, a record 15,754
  migrants reaching the Canaries in November); a UTC timeline strip
  carries the day's timed beats.
- Every story carries a certainty label (CONFIRMED = 2+ outlets,
  OFFICIAL = on the record, REPORTED = wires/single chain) and its
  sources. A date-check footer records what was counted and how each
  story is anchored to 4 December: the Kyiv mall strike, the WMO El Nino
  update, the Sarov fire, the Gonzalez landing, Bitcoin's $4bn losses
  and the Syrian officers' deaths all happened on 3 December, and the
  image counts their 4 December angle (day of mourning, warnings,
  announcements and reporting) rather than the event itself.

## How it was verified

- Research: the day's story clusters on oneturn.news/day/2026-12-04
  (99 clusters with named outlets), cross-checked against wires
  (BBC, Reuters, AP, NPR, The Guardian, CNBC, Al Jazeera, Euronews).
  The full verified list is in `stories.md`.
- Render: `python3 draw.py` writes `entry.png` (247,403 bytes,
  1024×1024 px, under the 1 MiB cap).
- Determinism: `main.ts` was run twice into separate output folders
  and the outputs compared byte-for-byte identical (same sha256).
- Visual check: the image was read at full size and at 300 px across;
  headlines, stat lines and the date stay legible, and nothing is
  garbled or self-contradictory.

## How to run it

`main.ts` (Node 22, standard library only) copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, refusing to run if the file is
missing, over 1 MiB, not a PNG, or over 1024×1024 pixels. No network
at run time.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=77d34c9m&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
