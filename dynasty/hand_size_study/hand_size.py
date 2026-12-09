"""Hand size vs fantasy success, TE or WR (Dynasty hand-size study v1, Dec 7, 2026).

Behind Dynasty research brief v2.19 section 9 and the project doc claude/v1_Hand_Size_Study.md.
Same logic as the Dec 7 working copies (hands.py for TE, wr_hands.py for WR), merged into one script.

Usage:
  python3 -I hand_size.py POS COMBINE_CSV PLAYERS_CSV STATS_DIR [OUT_CSV]
    POS          TE or WR
    COMBINE_CSV  data/combine_official.csv from github.com/array-carpenter/nfl-draft-data
                 (official combine hand sizes; not on the Dynasty agreed-source list, used because
                 nflverse's combine file has no hand sizes)
    PLAYERS_CSV  nflverse players/players.csv
    STATS_DIR    folder holding nflverse stats_player/stats_player_reg_<2006-2025>.csv
    OUT_CSV      optional: one row per matched player with band, career finishes and hits
"""
import re
import sys

import pandas as pd

if len(sys.argv) < 5 or sys.argv[1] not in ("TE", "WR"):
    sys.exit(__doc__)
POS, COMBINE, PLAYERS, STATS = sys.argv[1:5]
OUT = sys.argv[5] if len(sys.argv) > 5 else None
CLASSES = (2006, 2022)          # every class has had 3+ NFL seasons by 2025
SEASONS = range(2006, 2026)
BANDS = {  # upper edges in inches; bands are right-closed
    "TE": ([0, 9.25, 9.5, 9.875, 10.25, 20], ["<=9.25", "9.375-9.5", "9.625-9.875", "10-10.25", ">=10.375"]),
    "WR": ([0, 9.0, 9.375, 9.75, 10.125, 20], ["<=9", "9.125-9.375", "9.5-9.75", "9.875-10.125", ">=10.25"]),
}[POS]


def norm(s):
    return re.sub(r"[^a-z]", "", re.sub(r"\b(jr|sr|ii|iii|iv)\b", "", str(s).lower()))


# Combine attendees at the position with a measured hand size
c = pd.read_csv(COMBINE, low_memory=False)
c = c[(c.position_group == POS) & c.hand_size.notna() & c.year.between(*CLASSES)].copy()
c["k"] = c.player.map(norm)
n_combine = len(c)

# Match to nflverse: name + draft year (or rookie season), then a unique-name fallback within one year.
# Players matched by neither are dropped (24 TEs, 87 WRs on Dec 7).
p = pd.read_csv(PLAYERS, low_memory=False)
p = p[p.position.isin([POS]) | p.position_group.isin([POS])].copy()
p["k"] = p.display_name.map(norm)
p["yr"] = p.draft_year.fillna(p.rookie_season)
cols = ["k", "yr", "gsis_id", "display_name", "draft_round", "draft_pick"]
m = c.merge(p[cols], left_on=["k", "year"], right_on=["k", "yr"], how="left")
miss = m.gsis_id.isna()
pu = p.drop_duplicates("k", keep=False)
fb = c[c.k.isin(m[miss].k)].merge(pu[cols], on="k", how="left")
fb = fb[(fb.yr - fb.year).abs() <= 1]
m = pd.concat([m[~miss], fb]).drop_duplicates(["player", "year"])

# Career finishes: full-PPR season totals ranked among players listed at the position
s = pd.concat([pd.read_csv(f"{STATS}/stats_player_reg_{y}.csv", low_memory=False) for y in SEASONS])
s = s[s.position == POS].copy()
s["rk"] = s.groupby("season").fantasy_points_ppr.rank(ascending=False, method="min")
car = s.groupby("player_id").agg(
    best=("rk", "min"),
    top12=("rk", lambda r: (r <= 12).sum()),
    top24=("rk", lambda r: (r <= 24).sum()),
    top36=("rk", lambda r: (r <= 36).sum()),
    seasons=("season", "nunique"),
).reset_index()
m = m.merge(car, left_on="gsis_id", right_on="player_id", how="left")
for t in ("top12", "top24", "top36"):
    m[t] = m[t].fillna(0)
    m["hit" + t[3:]] = m[t] > 0
m["band"] = pd.cut(m.hand_size, bins=BANDS[0], labels=BANDS[1], right=True)

print(f"{POS}: combine attendees with hand size {CLASSES[0]}-{CLASSES[1]}: {n_combine}; matched: {len(m)}")


def table(d, title):
    t = d.groupby("band", observed=False).agg(
        n=("player", "count"), top12=("hit12", "sum"), top24=("hit24", "sum"), top36=("hit36", "sum"))
    for h in ("top12", "top24", "top36"):
        t[h + "%"] = (100 * t[h] / t.n).round(0)
    print(f"\n{title}\n{t.to_string()}")


table(m, "All matched combine attendees")
table(m[m.draft_round.notna()], "Drafted")
table(m[m.draft_round <= 3], "Drafted, NFL rounds 1-3")

print("\nMedian hand size: all", m.hand_size.median(),
      "| ever top-12", m[m.hit12].hand_size.median(),
      "| ever top-24", m[m.hit24].hand_size.median(),
      "| never top-24", m[~m.hit24].hand_size.median(),
      "| never top-36", m[~m.hit36].hand_size.median())
r = m[m.draft_round <= 3].dropna(subset=["best"])
print("Correlation, hand size vs best career rank, NFL rounds 1-3 (n=%d): %.3f"
      % (len(r), r[["hand_size", "best"]].corr().iloc[0, 1]))

small = BANDS[0][1]
k = m[m.hand_size <= (9.375 if POS == "TE" else small)]
k = k.sort_values(["top12", "top24", "best"], ascending=[False, False, True])
print(f"\nHands <= {9.375 if POS == 'TE' else small}\":")
print(k[["player", "year", "hand_size", "height", "weight", "forty_yard_dash", "draft_round",
         "draft_pick", "top12", "top24", "best"]].head(40).to_string(index=False))

if OUT:
    m.drop(columns=["k", "yr"]).to_csv(OUT, index=False)
