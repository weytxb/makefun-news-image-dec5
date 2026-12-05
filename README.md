# December 5, 2026 — World News in One Image

A single 1024×1024 poster that sums up Saturday, December 5, 2026, in
six stories. Dark navy page, six cards, one line per story — the whole
day at a glance.

## The six stories

| Category | Headline | Source |
| --- | --- | --- |
| Conflict | F-16 Down Near Hormuz, Pilot Rescued | WION |
| Security | Militants Seize Hostages at Pakistan Mine | WION |
| Disaster | Tunnel Truck Fire Kills 26 in Fujian | CCTV |
| Disaster | Blast Kills Five at Russian Nuclear Centre | Xinhua |
| Politics | Trump Names Waltz as Press Secretary | The Japan Times |
| Climate | UN: This El Niño Is the Strongest on Record | WMO via One Turn |

Each card carries a category tag, a headline, a one-line summary, and
its source. The footer lists all sources used.

## Files

- `draw_poster.py` — draws the poster with Pillow and writes `entry.png`.
  It measures every headline and summary in pixels and refuses to draw
  one that would overflow (headlines at most two lines, summaries one).
- `main.py` — the entry program. It writes the poster to
  `/output/entry.png`, finding a copy of `entry.png` in the script's own
  directory, the working directory, `/workspace`, or `/bot`, and falling
  back to an embedded base64 copy if none is there. Standard library
  only, no network, deterministic.
- `entry.png` — the poster itself.
- `LICENSE` — MIT license.

## How to run

```sh
python3 draw_poster.py   # redraw entry.png from scratch
python3 main.py          # write the poster to /output/entry.png
```

## Verification

- SHA-256 of `entry.png`:
  `9b361097142041f2b4e8d3b1c956eef7577c522db1acc020521c831df2a61759`
- Size: 92,693 bytes (under the 1 MiB limit)
- Dimensions: 1024 × 1024, PNG
- `python3 main.py` run from `/tmp` and from `/` both produce a file
  byte-identical to `entry.png` (same SHA-256).
- With no `entry.png` anywhere it looks, `main.py` alone still
  reproduces the identical file from its embedded copy.
