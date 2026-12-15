# JAX Jacksonville Jaguars — Matchup Witch data, 2026 (current)

Source: nflverse (play-by-play, NGS participation, FTN charting, player stats, snap counts). Built 2026-12-15 14:53 UTC. Regular season only.
- 2026: weeks 1–14, 208 games, last game 2026-12-14; NGS participation NO (route, man/zone, coverage, pressure unavailable)

## 2026 DEFENSE — JAX Jacksonville Jaguars (13 games)

Flags, 2026 (leads to test, not verdicts; rank 1 = best D, among teams with enough plays; see README):

Weak (bottom ~15%):
- rush EPA, runs, right tackle: 0.273 (lg -0.002; 32/32; n=26)
- pass EPA/att, deep right: 1.07 (lg +0.37; 30/32; n=24)
- pass D, sack rate: 5% (lg 7%; 28/32)

Strong (top ~15%):
- run D, EPA/rush: -0.159 (lg -0.033; 1/32)
- pass EPA/att, short left: -0.30 (lg +0.01; 1/32; n=128)
- PPR/g allowed, TE: 9.7 (lg 13.1; 1/32)
- PPR/g allowed, RB: 16.8 (lg 22.2; 1/32)
- rush EPA, ≤6 box: -0.253 (lg -0.033; 1/32; n=81)
- rush EPA, runs, left guard: -0.311 (lg -0.049; 1/32; n=34)
- pass EPA/att, short right: -0.25 (lg +0.02; 1/32; n=121)
- pass EPA/att, short middle: -0.23 (lg +0.05; 2/32; n=47)
- rush EPA, runs, left tackle: -0.307 (lg -0.027; 2/32; n=26)
- PPR/tgt, TE: 1.53 (lg 1.77; 3/32; n=82)
- rush EPA, runs, middle: -0.159 (lg -0.040; 3/32; n=70)
- run D, success rate: 38% (lg 42%; 3/32)
- run D, YPC: 3.54 (lg 4.09; 4/32)
- run D, 10+ yd runs/game: 1.38 (lg 2.26; 4/32)
- pass D, EPA/dropback: -0.061 (lg 0.044; 5/32)
- rush EPA, 7 box: -0.121 (lg -0.035; 5/32; n=99)

Throw funnel (opp. QBs' share of att here vs their usual; % change; listed when chance would produce a shift this big less than 5% of the time):
- short left: 29% vs 25% (+17.0%; 436 att)

Fantasy points allowed (PPR, nflverse scoring incl. rushing, fumbles, 2-pt). Rank 1 = fewest allowed.

| pos | PPR total | PPR/game | rank |
|---|---|---|---|
| QB | 193.1 | 14.9 | 9 |
| RB | 217.8 | 16.8 | 1 |
| WR | 441.8 | 34.0 | 23 |
| TE | 126.6 | 9.7 | 1 |

Unit stats (rank 1 = best defense):

| stat | value | rank |
|---|---|---|
| EPA/dropback | -0.061 | 5 |
| YPA | 6.92 | 14 |
| Comp % | 64% | 17 |
| 20+ yd completions/game | 2.69 | 9 |
| Sack rate | 5% | 28 |
| Pressure rate (NGS) | – | – |
| Blitz rate (FTN: 1+ blitzer) | 34% | – |
| Man coverage rate (NGS) | – | – |
| EPA/rush (designed runs) | -0.159 | 1 |
| YPC | 3.54 | 4 |
| Rush success rate | 38% | 3 |
| Stuff rate (≤0 yds) | 19% | 15 |
| 10+ yd runs/game | 1.38 | 4 |
| 20+ yd runs/game | 0.15 | – |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing offense's adjusted rating from its other games; diff = allowed − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best defense; thin = games where that rating rests on under 100 plays; method in README):

| stat | allowed | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 3.54 | 3.93 | -0.40 | 3.70 | 8/32 | 13 | 0 |
| Run success rate | 38.0% | 41.3% | −7.9% | 39.2% | 7/32 | 13 | 0 |
| EPA/rush | -0.159 | -0.046 | -0.113 | -0.146 | 1/32 | 13 | 0 |
| EPA/dropback | -0.061 | 0.016 | -0.078 | -0.033 | 8/32 | 13 | 0 |
| YPA | 6.92 | 6.91 | +0.01 | 7.20 | 16/32 | 13 | 0 |
| Sack rate | 5.1% | 6.8% | −24.6% | 4.9% | 31/32 | 13 | 0 |

QB rushing allowed (runs + scrambles): 45 car, 237 yds, 3 TD; 18.2 yds/g (rank 23/32; lg 16.8); scramble rate 5% (lg 5%)

Passing allowed by throw (rank by EPA/att among teams with ≥8 att; share = opp. QBs' share of att here, usual = their share in other games):

| cell | att | comp | YPA | TD | INT | EPA | rank | share | usual |
|---|---|---|---|---|---|---|---|---|---|
| short left | 128 | 70% | 4.65 | 3 | 6 | -0.30 | 1/32 | 29% | 25% |
| short middle | 47 | 70% | 5.06 | 0 | 1 | -0.23 | 2/32 | 11% | 12% |
| short right | 121 | 70% | 4.27 | 5 | 4 | -0.25 | 1/32 | 28% | 30% |
| int left | 29 | 55% | 9.24 | 0 | 1 | 0.21 | 13/32 | 7% | 7% |
| int middle | 25 | 64% | 10.68 | 1 | 1 | 0.61 | 22/32 | 6% | 6% |
| int right | 37 | 51% | 8.24 | 1 | 0 | 0.29 | 17/32 | 8% | 8% |
| deep left | 16 | 44% | 16.94 | 0 | 0 | 0.51 | 27/32 | 4% | 4% |
| deep middle | 11 | 27% | 13.18 | 1 | 0 | 0.46 | 14/24 | 3% | 2% |
| deep right | 24 | 50% | 17.62 | 4 | 0 | 1.07 | 30/32 | 6% | 5% |

Targets allowed by receiver position:

| pos | tgt | catch | YPT | TD | PPR/tgt |
|---|---|---|---|---|---|
| RB | 81 | 80% | 5.00 | 1 | 1.38 |
| WR | 251 | 65% | 8.72 | 9 | 1.74 |
| TE | 82 | 63% | 5.30 | 5 | 1.53 |

Run defense by bucket (box count from FTN charting):

| type | bucket | rushes | YPC | success | EPA/rush |
|---|---|---|---|---|---|
| box | 7 | 99 | 3.97 | 30% | -0.121 |
| box | 8+ | 76 | 2.96 | 43% | -0.060 |
| box | ≤6 | 81 | 3.80 | 43% | -0.253 |
| direction/gap | ? | 4 | 0.00 | 0% | -2.261 |
| direction/gap | left end | 45 | 2.89 | 40% | -0.221 |
| direction/gap | left guard | 34 | 2.06 | 35% | -0.311 |
| direction/gap | left tackle | 26 | 4.54 | 27% | -0.307 |
| direction/gap | middle | 70 | 3.00 | 37% | -0.159 |
| direction/gap | right end | 43 | 4.23 | 49% | -0.003 |
| direction/gap | right guard | 28 | 3.36 | 29% | -0.082 |
| direction/gap | right tackle | 26 | 6.62 | 50% | 0.273 |
| offense formation | shotgun | 114 | 4.00 | 44% | -0.181 |
| offense formation | under center | 162 | 3.21 | 34% | -0.144 |

RB targets allowed by route type:

| route | tgt | catch | YPT | PPR/tgt |
|---|---|---|---|---|
| (route n/a) | 62 | 81% | 5.29 | 1.43 |
| screen | 19 | 79% | 4.05 | 1.19 |

Week by week: top scorer at each position vs this defense (RB line = car-yds-TD rush, tgt, rec-yds-TD):

| wk | pos | opp | top player | line | PPR | pos total PPR |
|---|---|---|---|---|---|---|
| 1 | RB | CLE | Quinshon Judkins | 12-33-0 rush, 2 tgt 2-17-0 rec | 7.0 | 12.6 |
| 2 | RB | DEN | Jonah Coleman | 10-39-1 rush, 3 tgt 3-19-0 rec | 14.8 | 24.5 |
| 3 | RB | NE | Rhamondre Stevenson | 7-22-0 rush, 3 tgt 3-16-0 rec | 6.8 | 14.4 |
| 4 | RB | CIN | Chase Brown | 9-10-0 rush, 11 tgt 11-71-0 rec | 19.1 | 19.8 |
| 5 | RB | PHI | Will Shipley | 5-6-1 rush, 2 tgt 1-7-0 rec | 8.3 | 11.5 |
| 6 | RB | HOU | Jawhar Jordan | 6-43-1 rush, 1 tgt 1-7-0 rec | 12.0 | 22.1 |
| 8 | RB | IND | Jonathan Taylor | 8-23-0 rush, 5 tgt 4-24-0 rec | 6.7 | 13.9 |
| 9 | RB | BAL | Justice Hill | 9-85-1 rush, 3 tgt 3-7-0 rec | 18.2 | 23.8 |
| 10 | RB | TEN | Tony Pollard | 9-33-0 rush, 9 tgt 8-66-1 rec | 23.9 | 27.7 |
| 11 | RB | NYG | Cam Skattebo | 14-34-0 rush, 7 tgt 3-14-0 rec | 5.8 | 7.8 |
| 12 | RB | TEN | Tony Pollard | 20-75-0 rush, 5 tgt 5-17-0 rec | 14.2 | 14.5 |
| 13 | RB | CHI | Kyle Monangai | 12-55-0 rush, 1 tgt 1-13-0 rec | 7.8 | 11.3 |
| 14 | RB | PIT | Jaylen Warren | 13-42-0 rush, 5 tgt 3-22-0 rec | 9.4 | 13.9 |
| 1 | TE | CLE | Harold Fannin Jr. | 3 tgt, 2-21-0 | 4.1 | 6.5 |
| 2 | TE | DEN | Nate Adkins | 3 tgt, 3-32-1 (+1-6 rush) | 12.8 | 15.5 |
| 3 | TE | NE | Hunter Henry | 2 tgt, 1-5-0 | 1.5 | 1.5 |
| 4 | TE | CIN | Mike Gesicki | 5 tgt, 3-40-1 | 13.0 | 14.2 |
| 5 | TE | PHI | Dallas Goedert | 9 tgt, 6-38-0 | 9.8 | 9.8 |
| 6 | TE | HOU | Foster Moreau | 2 tgt, 2-7-2 | 14.7 | 23.4 |
| 8 | TE | IND | Tyler Warren | 10 tgt, 4-18-0 | 5.8 | 5.8 |
| 9 | TE | BAL | Mark Andrews | 2 tgt, 2-19-0 (+2-0 rush) | 3.9 | 5.4 |
| 10 | TE | TEN | Daniel Bellinger | 3 tgt, 2-6-1 | 8.6 | 14.9 |
| 11 | TE | NYG | Isaiah Likely | 3 tgt, 1-35-0 | 4.5 | 9.4 |
| 12 | TE | TEN | Gunnar Helm | 4 tgt, 3-25-0 | 5.5 | 6.4 |
| 13 | TE | CHI | Stephen Carlson | 4 tgt, 2-10-0 | 3.0 | 3.0 |
| 14 | TE | PIT | Pat Freiermuth | 4 tgt, 4-52-0 | 9.2 | 10.8 |
| 1 | WR | CLE | Denzel Boston | 4 tgt, 2-59-1 | 13.9 | 26.3 |
| 2 | WR | DEN | Jaylen Waddle | 10 tgt, 8-138-0 | 21.8 | 32.6 |
| 3 | WR | NE | Mack Hollins | 9 tgt, 6-87-0 | 14.7 | 33.5 |
| 4 | WR | CIN | Tee Higgins | 16 tgt, 11-157-0 | 26.7 | 55.5 |
| 5 | WR | PHI | Darius Cooper | 3 tgt, 2-71-1 | 15.1 | 35.7 |
| 6 | WR | HOU | Jaylin Noel | 4 tgt, 4-107-1 | 20.7 | 44.6 |
| 8 | WR | IND | Keenan Allen | 7 tgt, 7-67-0 | 13.7 | 30.3 |
| 9 | WR | BAL | Zay Flowers | 6 tgt, 3-6-0 (+3-17 rush) | 5.3 | 9.3 |
| 10 | WR | TEN | Elic Ayomanor | 10 tgt, 5-79-0 | 12.9 | 27.1 |
| 11 | WR | NYG | Malik Nabers | 12 tgt, 7-55-1 | 18.5 | 26.0 |
| 12 | WR | TEN | Carnell Tate | 9 tgt, 8-141-0 | 22.1 | 45.4 |
| 13 | WR | CHI | Rome Odunze | 7 tgt, 5-129-2 | 29.9 | 53.1 |
| 14 | WR | PIT | DK Metcalf | 6 tgt, 3-91-0 | 12.1 | 22.4 |

Week by week: QBs vs this defense (main QB = most attempts + sacks + carries; rush = car-yds-TD; pts = nflverse fantasy points: 4-pt pass TD, −2 INT, −2 fumble lost):

| wk | opp | QB | cmp/att | pass yds | pass TD | INT | sk | rush | FL | pts | other QBs | all-QB pts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CLE | Deshaun Watson | 16/22 | 205 | 1 | 1 | 5 | 6-38-0 | 0 | 14.0 | – | 14.0 |
| 2 | DEN | Bo Nix | 22/31 | 288 | 1 | 1 | 0 | 5-6-0 | 0 | 14.1 | – | 14.1 |
| 3 | NE | Drake Maye | 14/25 | 199 | 0 | 2 | 3 | 4-18-0 | 1 | 3.8 | Tommy DeVito 3/5, 1 car, 1.4 pts | 5.2 |
| 4 | CIN | Joe Burrow | 39/54 | 428 | 1 | 2 | 2 | 3-6-1 | 0 | 23.7 | – | 23.7 |
| 5 | PHI | Jalen Hurts | 21/40 | 220 | 1 | 0 | 1 | 2-2-0 | 0 | 13.0 | – | 13.0 |
| 6 | HOU | C.J. Stroud | 24/34 | 312 | 3 | 1 | 0 | 1-5-0 | 0 | 23.0 | – | 23.0 |
| 8 | IND | Daniel Jones | 19/28 | 144 | 1 | 2 | 3 | 4-7-0 | 0 | 6.5 | Anthony Richardson 2/2, 2 car, 0.7 pts | 7.2 |
| 9 | BAL | Joe Fagnano | 10/18 | 60 | 0 | 2 | 1 | 3-13-0 | 0 | -0.3 | – | -0.3 |
| 10 | TEN | Cam Ward | 28/39 | 231 | 2 | 1 | 1 | 3-39-0 | 0 | 19.1 | – | 19.1 |
| 11 | NYG | J.J. McCarthy | 18/38 | 173 | 1 | 0 | 1 | 7-33-0 | 0 | 14.2 | Jameis Winston 0/1, 3 car, 6.5 pts | 20.7 |
| 12 | TEN | Cam Ward | 27/36 | 253 | 1 | 0 | 2 | 7-43-1 | 0 | 24.4 | – | 24.4 |
| 13 | CHI | Caleb Williams | 17/34 | 234 | 3 | 0 | 1 | 3-(-2)-0 | 0 | 21.2 | – | 21.2 |
| 14 | PIT | Mason Rudolph | 19/30 | 231 | 0 | 1 | 3 | 2-6-0 | 0 | 7.8 | – | 7.8 |

Game by game, 2026: allowed (expected vs that offense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CLE | 19 | 3.53 (3.62) | 47% (39%) | -0.08 (-0.12) | 30 | -0.18 (0.03) | 9.32 (7.21) |
| 2 | DEN | 25 | 4.28 (3.61) | 44% (41%) | -0.08 (-0.02) | 31 | 0.22 (0.01) | 9.29 (6.14) |
| 3 | NE | 23 | 2.78 (4.09) | 35% (39%) | -0.07 (-0.07) | 37 | -0.32 (0.13) | 7.90 (8.25) |
| 4 | CIN | 13 | 1.38 (4.06) | 23% (41%) | -0.24 (-0.05) | 58 | 0.09 (0.22) | 7.93 (7.92) |
| 5 | PHI | 17 | 1.18 (3.77) | 24% (38%) | -0.49 (-0.08) | 42 | -0.01 (-0.17) | 5.50 (5.74) |
| 6 | HOU | 24 | 4.54 (3.04) | 42% (33%) | 0.06 (-0.15) | 35 | 0.30 (0.10) | 9.18 (6.98) |
| 8 | IND | 21 | 4.67 (4.30) | 43% (46%) | -0.23 (0.03) | 37 | -0.49 (-0.17) | 5.07 (5.55) |
| 9 | BAL | 33 | 4.94 (4.20) | 39% (43%) | -0.07 (-0.04) | 21 | -0.55 (0.03) | 3.00 (7.76) |
| 10 | TEN | 14 | 4.71 (3.87) | 57% (44%) | -0.02 (-0.04) | 43 | -0.04 (-0.04) | 5.92 (6.46) |
| 11 | NYG | 19 | 2.16 (3.83) | 26% (42%) | -0.38 (-0.06) | 43 | -0.03 (0.03) | 4.44 (7.24) |
| 12 | TEN | 24 | 3.46 (3.87) | 46% (44%) | -0.16 (-0.04) | 44 | 0.05 (-0.04) | 7.03 (6.46) |
| 13 | CHI | 24 | 3.75 (4.32) | 29% (43%) | -0.15 (0.00) | 35 | 0.13 (0.08) | 6.88 (7.74) |
| 14 | PIT | 20 | 2.50 (4.52) | 35% (43%) | -0.35 (0.02) | 33 | -0.26 (-0.04) | 7.97 (6.28) |

## 2026 OFFENSE — JAX Jacksonville Jaguars

Usage concentrations (share well above league avg at his position):
- Trevor Lawrence (QB, 401 att): int left 13% (lg 7%)
- Jakobi Meyers (WR, 88 tgt): int middle 20% (avg 8%)
- Parker Washington (WR, 81 tgt): int left 22% (avg 10%)
- Brian Thomas Jr. (WR, 37 tgt): int left 22% (avg 10%)
- LeQuint Allen Jr. (RB, 12 tgt): short middle 33% (avg 18%)
- Travis Hunter (WR, 16 tgt): short left 44% (avg 22%)
- Ameer Abdullah (RB, 43 car): runs left tackle 23% (avg 13%)

Team passing context:

| stat | value |
|---|---|
| Dropbacks | 442 |
| EPA/dropback | 0.143 |
| Sack rate | 5% |
| Pressure rate faced (NGS) | – |
| EPA/db clean | – |
| EPA/db under pressure | – |
| Blitz rate faced (FTN) | 29% |
| EPA/db vs blitz | 0.048 |
| EPA/db vs no blitz | 0.187 |
| Pass rate over expected | −1.5% vs expected |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing defense's adjusted rating from its other games; diff = gained − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best offense; thin = games where that rating rests on under 100 plays; method in README):

| stat | gained | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 3.98 | 4.16 | -0.18 | 3.91 | 21/32 | 13 | 0 |
| Run success rate | 43.4% | 42.3% | +2.6% | 43.6% | 13/32 | 13 | 0 |
| EPA/rush | 0.004 | -0.026 | +0.030 | -0.003 | 12/32 | 13 | 0 |
| EPA/dropback | 0.143 | 0.070 | +0.072 | 0.117 | 9/32 | 13 | 0 |
| YPA | 7.82 | 7.50 | +0.32 | 7.50 | 12/32 | 13 | 0 |
| Sack rate | 4.5% | 6.8% | −33.8% | 4.2% | 3/32 | 13 | 0 |

QB throw map (share of att, EPA/att in parentheses; ≥40 att):

| QB | att | short left | short middle | short right | int left | int middle | int right | deep left | deep middle | deep right |
|---|---|---|---|---|---|---|---|---|---|---|
| Trevor Lawrence | 401 | 25% (-0.04) | 11% (0.02) | 22% (0.21) | 13% (0.22) | 10% (0.82) | 7% (0.05) | 6% (0.37) | 2% (0.38) | 4% (0.85) |
| league | 13495 | 26% (0.01) | 13% (0.05) | 29% (0.02) | 7% (0.25) | 6% (0.49) | 8% (0.25) | 4% (0.31) | 2% (0.48) | 5% (0.37) |

Player usage, season totals (RZ opps = carries + targets inside the 10 / 5):

| player | pos | G | snap% avg | tgt | tgt share | air yds share | aDOT | rec-yds-TD | YAC/rec | MOF tgt% | car | car share | rush yds-TD | RZ10 opps | RZ5 opps | PPR | PPR/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trevor Lawrence | QB | 13 | 97% | 0 | 0% | 0% | – | 0-0-0 | – | – | 42 | 11% | 162-2 | 2 | 0 | 220.9 | 17.0 |
| Bhayshul Tuten | RB | 11 | 54% | 24 | 6% | -2% | -2.9 | 21-226-3 | 13.6 | 12% | 178 | 48% | 721-6 | 21 | 11 | 169.7 | 15.4 |
| Parker Washington | WR | 10 | 75% | 81 | 21% | 31% | 13.3 | 44-748-6 | 5.7 | 20% | 2 | 1% | 13-0 | 6 | 1 | 156.1 | 15.6 |
| Jakobi Meyers | WR | 13 | 79% | 88 | 23% | 25% | 10.1 | 57-724-3 | 2.3 | 32% | 2 | 1% | 2-0 | 12 | 5 | 147.6 | 11.4 |
| Brenton Strange | TE | 12 | 74% | 49 | 13% | 11% | 8.2 | 40-439-2 | 4.0 | 27% | 0 | 0% | 0-0 | 3 | 1 | 95.9 | 8.0 |
| Chris Rodriguez Jr. | RB | 12 | 28% | 8 | 2% | -0% | -0.2 | 6-54-0 | 8.2 | 38% | 82 | 22% | 316-7 | 13 | 10 | 85.0 | 7.1 |
| Josh Cameron | WR | 13 | 48% | 42 | 11% | 9% | 7.6 | 27-356-3 | 5.8 | 30% | 0 | 0% | 0-0 | 5 | 3 | 80.6 | 6.2 |
| Brian Thomas Jr. | WR | 12 | 49% | 37 | 10% | 16% | 15.5 | 16-181-3 | 0.7 | 13% | 0 | 0% | 0-0 | 4 | 2 | 52.1 | 4.3 |
| Nate Boerkircher | TE | 11 | 50% | 19 | 5% | 5% | 8.5 | 14-186-2 | 4.8 | 11% | 0 | 0% | 0-0 | 3 | 2 | 44.6 | 4.1 |
| Ameer Abdullah | RB | 12 | 11% | 7 | 2% | -1% | -3.1 | 6-42-0 | 10.2 | 0% | 43 | 12% | 182-0 | 3 | 1 | 28.4 | 2.4 |
| Tanner Koziol | TE | 5 | 14% | 7 | 2% | 1% | 6.1 | 6-49-0 | 4.5 | 43% | 0 | 0% | 0-0 | 0 | 0 | 10.9 | 2.2 |
| J.K. Dobbins | RB | 1 | 20% | 0 | 0% | 0% | – | 0-0-0 | – | – | 9 | 2% | 47-1 | 12 | 8 | 10.7 | 10.7 |
| LeQuint Allen Jr. | RB | 11 | 15% | 12 | 3% | 1% | 2.0 | 6-29-0 | 3.5 | 33% | 2 | 1% | 2-0 | 1 | 1 | 9.1 | 0.8 |
| C.J. Williams | WR | 2 | 10% | 2 | 1% | -0% | -2.0 | 1-11-0 | 12.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 2.1 | 1.1 |
| Quintin Morris | TE | 8 | 16% | 2 | 1% | 0% | 2.5 | 1-7-0 | 4.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 1.7 | 0.2 |
| Quinn Ewers | QB | 1 | 12% | 0 | 0% | 0% | – | 0-0-0 | – | – | 0 | 0% | 0-0 | 0 | 0 | 0.3 | 0.3 |
| Nick Mullens | QB | 1 | 12% | 0 | 0% | 0% | – | 0-0-0 | – | – | 3 | 1% | -3-0 | 0 | 0 | -0.3 | -0.3 |

Target depth mix (air yards):

| player | behind LOS | 0-9 | 10-19 | 20+ |
|---|---|---|---|---|
| Ameer Abdullah | 86% | 14% | 0% | 0% |
| Jakobi Meyers | 7% | 40% | 45% | 8% |
| Parker Washington | 7% | 36% | 33% | 23% |
| Chris Rodriguez Jr. | 38% | 62% | 0% | 0% |
| Brenton Strange | 6% | 57% | 27% | 10% |
| Brian Thomas Jr. | 3% | 30% | 43% | 24% |
| LeQuint Allen Jr. | 25% | 75% | 0% | 0% |
| nan | 31% | 44% | 12% | 12% |
| Bhayshul Tuten | 75% | 25% | 0% | 0% |
| Tanner Koziol | 0% | 86% | 0% | 14% |
| Josh Cameron | 19% | 40% | 31% | 10% |
| Nate Boerkircher | 5% | 63% | 21% | 11% |

RB rushing by bucket (≥8 carries):

| RB | type | bucket | car | YPC | success | EPA/rush |
|---|---|---|---|---|---|---|
| Bhayshul Tuten | formation | shotgun | 43 | 2.93 | 30% | -0.176 |
| Bhayshul Tuten | formation | under center | 135 | 4.41 | 45% | 0.014 |
| Bhayshul Tuten | box | 7 | 61 | 4.84 | 54% | 0.045 |
| Bhayshul Tuten | box | 8+ | 13 | 3.15 | 31% | -0.004 |
| Bhayshul Tuten | box | ≤6 | 84 | 3.64 | 35% | -0.093 |
| Bhayshul Tuten | direction/gap | left end | 24 | 4.50 | 46% | -0.064 |
| Bhayshul Tuten | direction/gap | left guard | 22 | 3.23 | 32% | -0.052 |
| Bhayshul Tuten | direction/gap | left tackle | 18 | 4.89 | 56% | 0.174 |
| Bhayshul Tuten | direction/gap | middle | 42 | 3.38 | 31% | -0.125 |
| Bhayshul Tuten | direction/gap | right end | 21 | 4.05 | 48% | 0.047 |
| Bhayshul Tuten | direction/gap | right guard | 21 | 2.81 | 38% | -0.270 |
| Bhayshul Tuten | direction/gap | right tackle | 30 | 5.60 | 50% | 0.127 |
| Chris Rodriguez Jr. | formation | shotgun | 25 | 4.72 | 48% | 0.180 |
| Chris Rodriguez Jr. | formation | under center | 57 | 3.47 | 42% | -0.011 |
| Chris Rodriguez Jr. | box | 7 | 51 | 3.84 | 43% | 0.070 |
| Chris Rodriguez Jr. | box | 8+ | 7 | 5.86 | 71% | 0.464 |
| Chris Rodriguez Jr. | box | ≤6 | 24 | 3.29 | 38% | -0.123 |
| Chris Rodriguez Jr. | direction/gap | left end | 4 | 3.25 | 25% | -0.162 |
| Chris Rodriguez Jr. | direction/gap | left guard | 18 | 5.39 | 44% | 0.153 |
| Chris Rodriguez Jr. | direction/gap | left tackle | 9 | 2.67 | 44% | 0.127 |
| Chris Rodriguez Jr. | direction/gap | middle | 25 | 5.12 | 72% | 0.264 |
| Chris Rodriguez Jr. | direction/gap | right end | 3 | 3.67 | 33% | 0.017 |
| Chris Rodriguez Jr. | direction/gap | right guard | 13 | 2.54 | 23% | -0.137 |
| Chris Rodriguez Jr. | direction/gap | right tackle | 10 | 1.00 | 10% | -0.423 |
| Ameer Abdullah | formation | shotgun | 11 | 5.36 | 27% | 0.063 |
| Ameer Abdullah | formation | under center | 32 | 3.84 | 41% | -0.117 |
| Ameer Abdullah | box | 7 | 12 | 3.92 | 25% | -0.125 |
| Ameer Abdullah | box | 8+ | 5 | 0.60 | 0% | -0.430 |
| Ameer Abdullah | box | ≤6 | 26 | 5.08 | 50% | 0.023 |
| Ameer Abdullah | direction/gap | left end | 6 | 9.33 | 50% | 0.524 |
| Ameer Abdullah | direction/gap | left guard | 3 | 4.67 | 67% | -0.036 |
| Ameer Abdullah | direction/gap | left tackle | 10 | 2.40 | 40% | -0.219 |
| Ameer Abdullah | direction/gap | middle | 6 | 4.17 | 17% | -0.479 |
| Ameer Abdullah | direction/gap | right end | 6 | 2.17 | 33% | -0.151 |
| Ameer Abdullah | direction/gap | right guard | 8 | 4.12 | 25% | -0.063 |
| Ameer Abdullah | direction/gap | right tackle | 4 | 4.25 | 50% | 0.096 |
| J.K. Dobbins | formation | shotgun | 3 | 9.00 | 67% | 0.724 |
| J.K. Dobbins | formation | under center | 6 | 3.33 | 50% | -0.061 |
| J.K. Dobbins | direction/gap | left end | 1 | 2.00 | 0% | -0.315 |
| J.K. Dobbins | direction/gap | left tackle | 1 | 17.00 | 100% | 0.899 |
| J.K. Dobbins | direction/gap | middle | 7 | 4.00 | 57% | 0.174 |

Week by week usage:

| player | pos | wk | opp | snap% | tgt | tgt share | rec-yds-TD | aDOT | car | car share | rush yds-TD | PPR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Ameer Abdullah | RB | 1 | CLE | 9% | 1 | 5% | 1-0-0 | -3.0 | 4 | 12% | 32-0 | 4.2 |
| Ameer Abdullah | RB | 2 | DEN | 10% | 1 | 4% | 1-2-0 | -6.0 | 3 | 12% | 11-0 | 2.3 |
| Ameer Abdullah | RB | 3 | NE | 11% | 1 | 4% | 0-0-0 | -3.0 | 3 | 10% | 2-0 | 0.2 |
| Ameer Abdullah | RB | 4 | CIN | 2% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Ameer Abdullah | RB | 5 | PHI | 1% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Ameer Abdullah | RB | 6 | HOU | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Ameer Abdullah | RB | 8 | IND | 17% | 0 | 0% | 0-0-0 | – | 6 | 18% | 13-0 | 1.3 |
| Ameer Abdullah | RB | 9 | BAL | 12% | 0 | 0% | 0-0-0 | – | 7 | 23% | 30-0 | 3.0 |
| Ameer Abdullah | RB | 11 | NYG | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Ameer Abdullah | RB | 12 | TEN | 32% | 2 | 7% | 2-22-0 | -5.0 | 8 | 33% | 43-0 | 8.5 |
| Ameer Abdullah | RB | 13 | CHI | 48% | 2 | 6% | 2-18-0 | 0.0 | 12 | 50% | 51-0 | 8.9 |
| Ameer Abdullah | RB | 14 | PIT | 2% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bhayshul Tuten | RB | 1 | CLE | 49% | 1 | 5% | 1-22-0 | -5.0 | 15 | 47% | 66-0 | 9.8 |
| Bhayshul Tuten | RB | 2 | DEN | 51% | 2 | 7% | 2-(-3)-0 | -4.0 | 13 | 54% | 65-1 | 14.2 |
| Bhayshul Tuten | RB | 3 | NE | 48% | 2 | 7% | 2-17-0 | -3.5 | 15 | 50% | 73-1 | 17.0 |
| Bhayshul Tuten | RB | 4 | CIN | 59% | 2 | 9% | 2-18-0 | -1.0 | 17 | 63% | 73-0 | 11.1 |
| Bhayshul Tuten | RB | 5 | PHI | 68% | 3 | 8% | 2-24-0 | -2.7 | 22 | 81% | 72-0 | 11.6 |
| Bhayshul Tuten | RB | 6 | HOU | 58% | 4 | 11% | 4-48-2 | -3.2 | 12 | 44% | 39-0 | 24.7 |
| Bhayshul Tuten | RB | 8 | IND | 50% | 2 | 12% | 2-55-1 | -3.0 | 16 | 48% | 104-1 | 29.9 |
| Bhayshul Tuten | RB | 9 | BAL | 36% | 0 | 0% | 0-0-0 | – | 12 | 40% | 29-1 | 8.9 |
| Bhayshul Tuten | RB | 10 | TEN | 70% | 4 | 12% | 3-25-0 | -1.8 | 26 | 72% | 88-1 | 20.3 |
| Bhayshul Tuten | RB | 11 | NYG | 43% | 3 | 7% | 3-20-0 | -2.0 | 10 | 56% | 33-0 | 8.3 |
| Bhayshul Tuten | RB | 14 | PIT | 58% | 1 | 4% | 0-0-0 | -7.0 | 20 | 56% | 79-1 | 13.9 |
| Brenton Strange | TE | 1 | CLE | 68% | 3 | 15% | 2-23-1 | 11.3 | 0 | 0% | 0-0 | 10.3 |
| Brenton Strange | TE | 2 | DEN | 83% | 2 | 7% | 2-17-0 | 8.5 | 0 | 0% | 0-0 | 3.7 |
| Brenton Strange | TE | 3 | NE | 77% | 5 | 19% | 3-32-0 | 6.4 | 0 | 0% | 0-0 | 6.2 |
| Brenton Strange | TE | 4 | CIN | 87% | 8 | 35% | 7-95-0 | 7.2 | 0 | 0% | 0-0 | 16.5 |
| Brenton Strange | TE | 5 | PHI | 81% | 8 | 22% | 7-68-0 | 7.1 | 0 | 0% | 0-0 | 13.8 |
| Brenton Strange | TE | 6 | HOU | 76% | 7 | 19% | 5-44-0 | 8.0 | 0 | 0% | 0-0 | 9.4 |
| Brenton Strange | TE | 8 | IND | 52% | 2 | 12% | 2-55-0 | 11.0 | 0 | 0% | 0-0 | 7.5 |
| Brenton Strange | TE | 9 | BAL | 79% | 2 | 8% | 2-22-0 | 10.0 | 0 | 0% | 0-0 | 4.2 |
| Brenton Strange | TE | 10 | TEN | 78% | 3 | 9% | 2-9-1 | 11.0 | 0 | 0% | 0-0 | 8.9 |
| Brenton Strange | TE | 11 | NYG | 82% | 3 | 7% | 3-16-0 | 3.7 | 0 | 0% | 0-0 | 4.6 |
| Brenton Strange | TE | 12 | TEN | 58% | 5 | 18% | 5-58-0 | 8.2 | 0 | 0% | 0-0 | 10.8 |
| Brenton Strange | TE | 14 | PIT | 67% | 1 | 4% | 0-0-0 | 21.0 | 0 | 0% | 0-0 | 0.0 |
| Brian Thomas Jr. | WR | 1 | CLE | 35% | 3 | 15% | 3-40-0 | 14.7 | 0 | 0% | 0-0 | 7.0 |
| Brian Thomas Jr. | WR | 2 | DEN | 54% | 8 | 29% | 3-40-0 | 10.2 | 0 | 0% | 0-0 | 7.0 |
| Brian Thomas Jr. | WR | 3 | NE | 37% | 1 | 4% | 1-8-0 | 4.0 | 0 | 0% | 0-0 | 1.8 |
| Brian Thomas Jr. | WR | 4 | CIN | 62% | 2 | 9% | 2-17-1 | 8.5 | 0 | 0% | 0-0 | 9.7 |
| Brian Thomas Jr. | WR | 5 | PHI | 51% | 3 | 8% | 0-0-0 | 12.7 | 0 | 0% | 0-0 | 0.0 |
| Brian Thomas Jr. | WR | 6 | HOU | 21% | 2 | 5% | 0-0-0 | 17.0 | 0 | 0% | 0-0 | 0.0 |
| Brian Thomas Jr. | WR | 8 | IND | 52% | 2 | 12% | 1-12-1 | 19.0 | 0 | 0% | 0-0 | 8.2 |
| Brian Thomas Jr. | WR | 10 | TEN | 48% | 4 | 12% | 3-29-0 | 7.2 | 0 | 0% | 0-0 | 5.9 |
| Brian Thomas Jr. | WR | 11 | NYG | 51% | 3 | 7% | 1-18-1 | 19.7 | 0 | 0% | 0-0 | 8.8 |
| Brian Thomas Jr. | WR | 12 | TEN | 69% | 2 | 7% | 1-7-0 | 22.0 | 0 | 0% | 0-0 | 1.7 |
| Brian Thomas Jr. | WR | 13 | CHI | 56% | 3 | 9% | 0-0-0 | 23.3 | 0 | 0% | 0-0 | 0.0 |
| Brian Thomas Jr. | WR | 14 | PIT | 61% | 4 | 15% | 1-10-0 | 28.2 | 0 | 0% | 0-0 | 2.0 |
| C.J. Williams | WR | 12 | TEN | 5% | 1 | 4% | 1-11-0 | -1.0 | 0 | 0% | 0-0 | 2.1 |
| C.J. Williams | WR | 13 | CHI | 6% | 1 | 3% | 0-0-0 | -3.0 | 0 | 0% | 0-0 | 0.0 |
| Chris Rodriguez Jr. | RB | 1 | CLE | 40% | 0 | 0% | 0-0-0 | – | 6 | 19% | 23-0 | 2.3 |
| Chris Rodriguez Jr. | RB | 2 | DEN | 22% | 0 | 0% | 0-0-0 | – | 6 | 25% | 13-0 | 1.3 |
| Chris Rodriguez Jr. | RB | 3 | NE | 21% | 0 | 0% | 0-0-0 | – | 8 | 27% | 37-1 | 9.7 |
| Chris Rodriguez Jr. | RB | 4 | CIN | 25% | 0 | 0% | 0-0-0 | – | 6 | 22% | 35-1 | 9.5 |
| Chris Rodriguez Jr. | RB | 5 | PHI | 12% | 1 | 3% | 1-6-0 | 2.0 | 2 | 7% | 5-0 | 2.1 |
| Chris Rodriguez Jr. | RB | 6 | HOU | 30% | 1 | 3% | 0-0-0 | 2.0 | 11 | 41% | 55-0 | 5.5 |
| Chris Rodriguez Jr. | RB | 8 | IND | 22% | 1 | 6% | 1-17-0 | 3.0 | 6 | 18% | 41-1 | 12.8 |
| Chris Rodriguez Jr. | RB | 9 | BAL | 45% | 2 | 8% | 2-13-0 | 0.5 | 10 | 33% | 19-1 | 11.2 |
| Chris Rodriguez Jr. | RB | 10 | TEN | 14% | 0 | 0% | 0-0-0 | – | 4 | 11% | 5-0 | 0.5 |
| Chris Rodriguez Jr. | RB | 11 | NYG | 38% | 1 | 2% | 1-13-0 | 3.0 | 4 | 22% | 28-0 | 5.1 |
| Chris Rodriguez Jr. | RB | 12 | TEN | 44% | 1 | 4% | 0-0-0 | -9.0 | 12 | 50% | 38-3 | 21.8 |
| Chris Rodriguez Jr. | RB | 13 | CHI | 27% | 1 | 3% | 1-5-0 | -4.0 | 7 | 29% | 17-0 | 3.2 |
| J.K. Dobbins | RB | 14 | PIT | 20% | 0 | 0% | 0-0-0 | – | 9 | 25% | 47-1 | 10.7 |
| Jakobi Meyers | WR | 1 | CLE | 65% | 2 | 10% | 2-40-1 | 14.5 | 1 | 3% | 2-0 | 12.2 |
| Jakobi Meyers | WR | 2 | DEN | 90% | 1 | 4% | 1-28-0 | 21.0 | 0 | 0% | 0-0 | 3.8 |
| Jakobi Meyers | WR | 3 | NE | 81% | 8 | 30% | 7-64-1 | 8.0 | 0 | 0% | 0-0 | 19.4 |
| Jakobi Meyers | WR | 4 | CIN | 82% | 4 | 17% | 3-33-0 | 8.8 | 0 | 0% | 0-0 | 6.3 |
| Jakobi Meyers | WR | 5 | PHI | 85% | 3 | 8% | 2-37-0 | 10.3 | 0 | 0% | 0-0 | 5.7 |
| Jakobi Meyers | WR | 6 | HOU | 75% | 10 | 27% | 5-83-0 | 11.7 | 0 | 0% | 0-0 | 13.3 |
| Jakobi Meyers | WR | 8 | IND | 54% | 3 | 19% | 2-24-0 | 10.0 | 0 | 0% | 0-0 | 4.4 |
| Jakobi Meyers | WR | 9 | BAL | 68% | 6 | 24% | 4-65-0 | 11.0 | 0 | 0% | 0-0 | 10.5 |
| Jakobi Meyers | WR | 10 | TEN | 81% | 6 | 19% | 3-34-0 | 15.5 | 1 | 3% | 0-0 | 6.4 |
| Jakobi Meyers | WR | 11 | NYG | 83% | 10 | 22% | 4-85-0 | 11.8 | 0 | 0% | 0-0 | 12.5 |
| Jakobi Meyers | WR | 12 | TEN | 88% | 8 | 29% | 6-60-0 | 7.9 | 0 | 0% | 0-0 | 12.0 |
| Jakobi Meyers | WR | 13 | CHI | 92% | 15 | 44% | 9-83-0 | 9.1 | 0 | 0% | 0-0 | 17.3 |
| Jakobi Meyers | WR | 14 | PIT | 78% | 12 | 46% | 9-88-1 | 7.0 | 0 | 0% | 0-0 | 23.8 |
| Josh Cameron | WR | 1 | CLE | 33% | 2 | 10% | 2-20-1 | 9.0 | 0 | 0% | 0-0 | 10.0 |
| Josh Cameron | WR | 2 | DEN | 17% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Josh Cameron | WR | 3 | NE | 37% | 2 | 7% | 1-12-1 | 10.0 | 0 | 0% | 0-0 | 8.2 |
| Josh Cameron | WR | 4 | CIN | 36% | 2 | 9% | 2-42-0 | 3.5 | 0 | 0% | 0-0 | 6.2 |
| Josh Cameron | WR | 5 | PHI | 31% | 6 | 16% | 3-43-0 | 2.3 | 0 | 0% | 0-0 | 7.3 |
| Josh Cameron | WR | 6 | HOU | 51% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Josh Cameron | WR | 8 | IND | 52% | 1 | 6% | 0-0-0 | 28.0 | 0 | 0% | 0-0 | 0.0 |
| Josh Cameron | WR | 9 | BAL | 45% | 1 | 4% | 1-6-0 | 5.0 | 0 | 0% | 0-0 | 1.6 |
| Josh Cameron | WR | 10 | TEN | 33% | 3 | 9% | 3-67-1 | 17.0 | 0 | 0% | 0-0 | 15.7 |
| Josh Cameron | WR | 11 | NYG | 39% | 7 | 16% | 3-44-0 | 14.1 | 0 | 0% | 0-0 | 7.4 |
| Josh Cameron | WR | 12 | TEN | 68% | 6 | 21% | 5-58-0 | 4.3 | 0 | 0% | 0-0 | 10.8 |
| Josh Cameron | WR | 13 | CHI | 94% | 6 | 18% | 2-15-0 | 4.7 | 0 | 0% | 0-0 | 3.5 |
| Josh Cameron | WR | 14 | PIT | 92% | 6 | 23% | 5-49-0 | 3.8 | 0 | 0% | 0-0 | 9.9 |
| LeQuint Allen Jr. | RB | 2 | DEN | 15% | 1 | 4% | 0-0-0 | 4.0 | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 3 | NE | 18% | 2 | 7% | 2-9-0 | 2.0 | 0 | 0% | 0-0 | 2.9 |
| LeQuint Allen Jr. | RB | 4 | CIN | 15% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 5 | PHI | 18% | 2 | 5% | 0-0-0 | 2.5 | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 6 | HOU | 11% | 0 | 0% | 0-0-0 | – | 1 | 4% | 1-0 | 0.1 |
| LeQuint Allen Jr. | RB | 8 | IND | 11% | 1 | 6% | 0-0-0 | 8.0 | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 9 | BAL | 7% | 2 | 8% | 0-0-0 | -0.5 | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 10 | TEN | 16% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| LeQuint Allen Jr. | RB | 11 | NYG | 19% | 1 | 2% | 1-(-1)-0 | -1.0 | 0 | 0% | 0-0 | 0.9 |
| LeQuint Allen Jr. | RB | 12 | TEN | 20% | 2 | 7% | 2-10-0 | -1.0 | 1 | 4% | 1-0 | 3.1 |
| LeQuint Allen Jr. | RB | 14 | PIT | 20% | 1 | 4% | 1-11-0 | 7.0 | 0 | 0% | 0-0 | 2.1 |
| Nate Boerkircher | TE | 1 | CLE | 67% | 1 | 5% | 1-9-0 | 2.0 | 0 | 0% | 0-0 | 1.9 |
| Nate Boerkircher | TE | 3 | NE | 45% | 1 | 4% | 0-0-0 | 4.0 | 0 | 0% | 0-0 | 0.0 |
| Nate Boerkircher | TE | 4 | CIN | 34% | 2 | 9% | 1-15-0 | 4.5 | 0 | 0% | 0-0 | 2.5 |
| Nate Boerkircher | TE | 5 | PHI | 49% | 2 | 5% | 2-20-0 | 7.0 | 0 | 0% | 0-0 | 4.0 |
| Nate Boerkircher | TE | 6 | HOU | 55% | 2 | 5% | 2-8-1 | 2.5 | 0 | 0% | 0-0 | 8.8 |
| Nate Boerkircher | TE | 8 | IND | 48% | 1 | 6% | 1-31-1 | 25.0 | 0 | 0% | 0-0 | 10.1 |
| Nate Boerkircher | TE | 9 | BAL | 55% | 3 | 12% | 2-61-0 | 14.7 | 0 | 0% | 0-0 | 8.1 |
| Nate Boerkircher | TE | 10 | TEN | 49% | 2 | 6% | 1-12-0 | 9.5 | 0 | 0% | 0-0 | 2.2 |
| Nate Boerkircher | TE | 12 | TEN | 68% | 1 | 4% | 1-3-0 | 3.0 | 0 | 0% | 0-0 | 1.3 |
| Nate Boerkircher | TE | 13 | CHI | 68% | 3 | 9% | 2-10-0 | 7.3 | 0 | 0% | 0-0 | 3.0 |
| Nate Boerkircher | TE | 14 | PIT | 48% | 1 | 4% | 1-17-0 | 15.0 | 0 | 0% | 0-0 | 2.7 |
| Nick Mullens | QB | 1 | CLE | 12% | 0 | 0% | 0-0-0 | – | 3 | 9% | -3-0 | -0.3 |
| Parker Washington | WR | 1 | CLE | 61% | 6 | 30% | 5-83-1 | 17.0 | 0 | 0% | 0-0 | 19.3 |
| Parker Washington | WR | 2 | DEN | 81% | 12 | 43% | 7-98-0 | 14.8 | 0 | 0% | 0-0 | 16.8 |
| Parker Washington | WR | 3 | NE | 81% | 5 | 19% | 3-40-1 | 10.0 | 0 | 0% | 0-0 | 13.0 |
| Parker Washington | WR | 4 | CIN | 80% | 3 | 13% | 1-7-0 | 12.7 | 1 | 4% | 3-0 | 2.0 |
| Parker Washington | WR | 5 | PHI | 82% | 9 | 24% | 6-124-2 | 8.8 | 0 | 0% | 0-0 | 30.4 |
| Parker Washington | WR | 6 | HOU | 73% | 11 | 30% | 4-64-0 | 13.9 | 0 | 0% | 0-0 | 10.4 |
| Parker Washington | WR | 8 | IND | 67% | 2 | 12% | 1-16-0 | 9.5 | 1 | 3% | 10-0 | 3.6 |
| Parker Washington | WR | 9 | BAL | 68% | 7 | 28% | 2-61-1 | 8.7 | 0 | 0% | 0-0 | 14.1 |
| Parker Washington | WR | 10 | TEN | 77% | 9 | 28% | 7-152-1 | 15.3 | 0 | 0% | 0-0 | 28.2 |
| Parker Washington | WR | 11 | NYG | 82% | 17 | 38% | 8-103-0 | 15.5 | 0 | 0% | 0-0 | 18.3 |
| Quinn Ewers | QB | 8 | IND | 19% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.3 |
| Quintin Morris | TE | 1 | CLE | 42% | 1 | 5% | 0-0-0 | 2.0 | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 2 | DEN | 22% | 1 | 4% | 1-7-0 | 3.0 | 0 | 0% | 0-0 | 1.7 |
| Quintin Morris | TE | 4 | CIN | 2% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 5 | PHI | 3% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 8 | IND | 20% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 9 | BAL | 11% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 10 | TEN | 8% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Quintin Morris | TE | 12 | TEN | 10% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Tanner Koziol | TE | 8 | IND | 35% | 1 | 6% | 1-8-0 | 1.0 | 0 | 0% | 0-0 | 1.8 |
| Tanner Koziol | TE | 9 | BAL | 21% | 2 | 8% | 2-15-0 | 3.5 | 0 | 0% | 0-0 | 3.5 |
| Tanner Koziol | TE | 10 | TEN | 10% | 1 | 3% | 1-8-0 | 2.0 | 0 | 0% | 0-0 | 1.8 |
| Tanner Koziol | TE | 12 | TEN | 7% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Tanner Koziol | TE | 13 | CHI | 21% | 3 | 9% | 2-18-0 | 11.0 | 0 | 0% | 0-0 | 3.8 |
| Trevor Lawrence | QB | 1 | CLE | 88% | 0 | 0% | 0-0-0 | – | 2 | 6% | 3-0 | 26.1 |
| Trevor Lawrence | QB | 2 | DEN | 100% | 0 | 0% | 0-0-0 | – | 2 | 8% | 6-0 | 6.2 |
| Trevor Lawrence | QB | 3 | NE | 95% | 0 | 0% | 0-0-0 | – | 4 | 13% | 25-0 | 19.8 |
| Trevor Lawrence | QB | 4 | CIN | 100% | 0 | 0% | 0-0-0 | – | 3 | 11% | 0-0 | 13.1 |
| Trevor Lawrence | QB | 5 | PHI | 100% | 0 | 0% | 0-0-0 | – | 3 | 11% | 25-0 | 21.7 |
| Trevor Lawrence | QB | 6 | HOU | 100% | 0 | 0% | 0-0-0 | – | 3 | 11% | 11-0 | 27.3 |
| Trevor Lawrence | QB | 8 | IND | 81% | 0 | 0% | 0-0-0 | – | 3 | 9% | 10-0 | 19.4 |
| Trevor Lawrence | QB | 9 | BAL | 100% | 0 | 0% | 0-0-0 | – | 1 | 3% | -1-0 | 13.6 |
| Trevor Lawrence | QB | 10 | TEN | 100% | 0 | 0% | 0-0-0 | – | 4 | 11% | 27-0 | 26.8 |
| Trevor Lawrence | QB | 11 | NYG | 100% | 0 | 0% | 0-0-0 | – | 3 | 17% | 7-0 | 12.7 |
| Trevor Lawrence | QB | 12 | TEN | 100% | 0 | 0% | 0-0-0 | – | 2 | 8% | 1-1 | 16.4 |
| Trevor Lawrence | QB | 13 | CHI | 100% | 0 | 0% | 0-0-0 | – | 5 | 21% | 46-1 | 10.6 |
| Trevor Lawrence | QB | 14 | PIT | 100% | 0 | 0% | 0-0-0 | – | 7 | 19% | 2-0 | 7.2 |

Game by game, 2026: gained (expected vs that defense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CLE | 28 | 4.54 (4.34) | 57% (42%) | -0.03 (-0.04) | 24 | 0.65 (-0.03) | 10.65 (6.58) |
| 2 | DEN | 24 | 3.96 (4.13) | 46% (36%) | 0.07 (-0.06) | 31 | -0.10 (-0.03) | 6.52 (6.37) |
| 3 | NE | 28 | 4.61 (3.96) | 57% (38%) | 0.21 (-0.09) | 31 | 0.20 (0.06) | 6.50 (7.58) |
| 4 | CIN | 25 | 4.52 (4.24) | 40% (43%) | 0.06 (-0.03) | 28 | 0.28 (0.05) | 9.46 (7.32) |
| 5 | PHI | 24 | 3.21 (3.97) | 29% (43%) | -0.22 (0.01) | 44 | 0.23 (0.13) | 8.49 (7.58) |
| 6 | HOU | 24 | 3.96 (4.06) | 50% (44%) | 0.04 (-0.01) | 43 | 0.24 (0.02) | 7.46 (7.66) |
| 8 | IND | 31 | 5.65 (4.83) | 45% (47%) | 0.15 (0.01) | 22 | 0.21 (0.03) | 12.82 (7.93) |
| 9 | BAL | 29 | 2.69 (3.65) | 41% (45%) | -0.12 (-0.02) | 26 | 0.19 (0.09) | 9.31 (7.65) |
| 10 | TEN | 34 | 2.97 (4.28) | 32% (44%) | -0.08 (0.01) | 37 | 0.48 (0.20) | 10.35 (8.32) |
| 11 | NYG | 16 | 4.81 (4.45) | 38% (41%) | 0.06 (-0.04) | 51 | -0.13 (0.12) | 6.27 (7.15) |
| 12 | TEN | 22 | 4.14 (4.28) | 50% (44%) | 0.02 (0.01) | 33 | 0.27 (0.20) | 8.32 (8.32) |
| 13 | CHI | 22 | 3.59 (4.57) | 32% (43%) | 0.02 (0.01) | 42 | -0.39 (-0.01) | 3.92 (7.84) |
| 14 | PIT | 32 | 3.50 (3.51) | 44% (39%) | -0.08 (-0.09) | 30 | 0.08 (0.00) | 6.25 (7.08) |
