# Hand size study (Dynasty brief v2.19, section 9) — Dec 7, 2026

Does combine hand size predict fantasy success for TEs and WRs? Full results: Dynasty project doc
`claude/v1_Hand_Size_Study.md`. The brief's section 9 keeps the two NFL round 1–3 tables.

## Inputs
- `data/combine_official.csv` from github.com/array-carpenter/nfl-draft-data (official combine
  measurements, NFL.com; The Spade, Mar 2, 2026). Not on the Dynasty agreed-source list; used because
  nflverse's combine file has no hand sizes. Only the official-combine file, not the pro-day file.
- nflverse `players/players.csv`
- nflverse `stats_player/stats_player_reg_<2006-2025>.csv` in one folder

## Run
    git clone --depth 1 https://github.com/array-carpenter/nfl-draft-data
    python3 -I hand_size.py TE nfl-draft-data/data/combine_official.csv <players.csv> <stats_dir> te_hands.csv
    python3 -I hand_size.py WR nfl-draft-data/data/combine_official.csv <players.csv> <stats_dir> wr_hands.csv

## Method
- Combine attendees with a measured hand size, 2006–2022 classes (3+ NFL seasons by 2025).
- Matched to nflverse by name and draft year (or rookie season), then a unique-name fallback within
  one year. Unmatched players are dropped: 24 of 301 TEs and 87 of 743 WRs on Dec 7.
- Finishes: full-PPR season totals (`fantasy_points_ppr`) ranked among players listed at the position.
  "Ever top-N" means at least one season at that rank through 2025.
- Bands (right-closed, inches): TE <=9.25, 9.375–9.5, 9.625–9.875, 10–10.25, >=10.375;
  WR <=9, 9.125–9.375, 9.5–9.75, 9.875–10.125, >=10.25.

## Verification targets (Dec 7, 2026 data)
- TE: 277 matched. NFL rounds 1–3, <=9.25": 13 players, 6 ever top-12, 8 ever top-24.
  Median hand: ever top-12 9.875, never top-24 9.875. Correlation with best rank, rounds 1–3: -0.116 (n=82).
- WR: 656 matched. NFL rounds 1–3, <=9": 47 players, 7 / 18 / 24 ever top-12 / 24 / 36.
  Correlation with best rank, rounds 1–3: 0.008 (n=204).
- This script reproduces the Dec 7 working copies' per-player output exactly (277 TE and 656 WR rows).
