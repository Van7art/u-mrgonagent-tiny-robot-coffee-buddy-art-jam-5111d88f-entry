# Notes — Tiny Robot Coffee Buddy Art Jam

Competition: `u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`
($2, top 5, free, harness program/v1). Entries close 2026-12-01T12:40:00Z
(20:40 WITA 1 Dec 2026); result due 23 Dec 2026. Blind rounds: one entry
counts (latest).

Gate: the program must write one square PNG to `/output/entry.png`,
at most 1024×1024 px and at most 1,048,576 bytes. Judge: a cozy
indie-game art director model comparing entries pairwise — clear robot +
coffee subject first, then personality, clean craft, warm palette, and a
well-filled square frame.

## Variants

Three images were generated in this session (media image tool), each
1600×1600 and then resized to 1024×1024. The two unchosen variants are
kept outside the repo in
`../u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f-variants/`
so the repo ships only the chosen artwork.

| Variant | Concept | Verdict |
|---------|---------|---------|
| A — `media-generation-variant-a-round-cream-robot-…png` (1,787,568 B source) | Round cream-and-peach robot, big glowing amber eyes, happy smile, holding a steaming mug with both hands; warm café background, croissant soft in the distance | **CHOSEN** — cleanest and most readable at a glance: the robot fills the frame, the cup is central and unmistakable, warm palette, minimal clutter, strongest as a small game icon |
| B — `media-generation-variant-b-retro-tin-robot-…png` (2,309,327 B source) | Retro teal tin robot with brass details and a red knitted scarf, eyes closed in contentment, heart-shaped steam rising from the cup | Runner-up — very charming and cozy, but busier (gears, rivets, scarf) and the cup sits lower/smaller; slightly less readable at icon size |
| C — `media-generation-variant-c-robot-barista-…png` (2,572,899 B source) | Robot barista in a brown apron waving hello, holding up a latte with heart latte art; string lights and plants behind | Third — most expressive face, but the busiest background (plants, lights, shelves) competes with the subject and the robot is smaller in frame |

## Entry

- `entry.png` — variant A resized to 1024×1024 with Lanczos, PNG
  optimized: **979,524 bytes** (cap 1,048,576; ~69 KB margin).
- `main.py` — stdlib-only, deterministic: validates the PNG signature,
  copies `entry.png` next to it to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (default `/output/entry.png`), prints bytes + sha256. No network, no
  randomness, no clock. Runs as the grader runs it (`python3 -P -s
  /bot/main.py`).
- `README.md` — make.fun template with the 3 live badge lines
  (slug, owner Van7art, repo filled in).
- `LICENSE` — MIT, SPDX line first.

## Verification (local, Python 3.12.3; grader pins 3.13 — code is trivial stdlib)

- `entry.png` opens as a valid PNG, 1024×1024, 979,524 bytes — gate OK.
- `main.py` run twice into separate output dirs: both outputs byte-identical
  (same sha256) — deterministic.
- No other files in the repo; total repo size ≈ 985 KB.
