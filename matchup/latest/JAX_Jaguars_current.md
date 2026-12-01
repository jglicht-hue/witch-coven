# JAX Jacksonville Jaguars — Matchup Witch data, 2026 (current)

Source: nflverse (play-by-play, NGS participation, FTN charting, player stats, snap counts). Built 2026-12-01 14:54 UTC. Regular season only.
- 2026: weeks 1–12, 179 games, last game 2026-11-30; NGS participation NO (route, man/zone, coverage, pressure unavailable)

## 2026 DEFENSE — JAX Jacksonville Jaguars (11 games)

Flags, 2026 (leads to test, not verdicts; rank 1 = best D, among teams with enough plays; see README):

Weak (bottom ~15%):
- rush EPA, runs, right tackle: 0.317 (lg -0.002; 32/32; n=21)
- pass D, sack rate: 5% (lg 7%; 30/32)
- QB rush yds/g allowed, all QBs: 21.0 (lg 16.6; 28/32; n=43)

Strong (top ~15%):
- run D, EPA/rush: -0.145 (lg -0.033; 1/32)
- rush EPA, ≤6 box: -0.301 (lg -0.034; 1/32; n=69)
- pass EPA/att, short left: -0.29 (lg +0.01; 2/32; n=114)
- PPR/g allowed, RB: 17.5 (lg 22.4; 2/32)
- pass EPA/att, short right: -0.21 (lg +0.02; 2/32; n=100)
- pass EPA/att, short middle: -0.29 (lg +0.04; 2/32; n=39)
- rush EPA, runs, left tackle: -0.304 (lg -0.013; 2/32; n=25)
- run D, 10+ yd runs/game: 1.55 (lg 2.30; 4/32)
- rush EPA, runs, left guard: -0.270 (lg -0.043; 4/32; n=27)

Throw funnel (opp. QBs' share of att here vs their usual; % change; listed when chance would produce a shift this big less than 5% of the time):
- short left: 31% vs 26% (+19.5%; 373 att)

Fantasy points allowed (PPR, nflverse scoring incl. rushing, fumbles, 2-pt). Rank 1 = fewest allowed.

| pos | PPR total | PPR/game | rank |
|---|---|---|---|
| QB | 164.1 | 14.9 | 10 |
| RB | 192.6 | 17.5 | 2 |
| WR | 366.3 | 33.3 | 21 |
| TE | 112.8 | 10.3 | 7 |

Unit stats (rank 1 = best defense):

| stat | value | rank |
|---|---|---|
| EPA/dropback | -0.061 | 6 |
| YPA | 6.84 | 11 |
| Comp % | 65% | 24 |
| 20+ yd completions/game | 2.45 | 6 |
| Sack rate | 5% | 30 |
| Pressure rate (NGS) | – | – |
| Blitz rate (FTN: 1+ blitzer) | 32% | – |
| Man coverage rate (NGS) | – | – |
| EPA/rush (designed runs) | -0.145 | 1 |
| YPC | 3.60 | 7 |
| Rush success rate | 39% | 6 |
| Stuff rate (≤0 yds) | 20% | 9 |
| 10+ yd runs/game | 1.55 | 4 |
| 20+ yd runs/game | 0.18 | – |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing offense's adjusted rating from its other games; diff = allowed − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best defense; thin = games where that rating rests on under 100 plays; method in README):

| stat | allowed | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 3.60 | 3.86 | -0.25 | 3.87 | 13/32 | 11 | 0 |
| Run success rate | 39.2% | 41.5% | −5.4% | 40.4% | 7/32 | 11 | 0 |
| EPA/rush | -0.145 | -0.058 | -0.087 | -0.119 | 1/32 | 11 | 0 |
| EPA/dropback | -0.061 | 0.014 | -0.074 | -0.036 | 6/32 | 11 | 0 |
| YPA | 6.84 | 6.81 | +0.03 | 7.16 | 17/32 | 11 | 0 |
| Sack rate | 5.0% | 6.8% | −26.5% | 4.8% | 31/32 | 11 | 0 |

QB rushing allowed (runs + scrambles): 43 car, 231 yds, 3 TD; 21.0 yds/g (rank 28/32; lg 16.6); scramble rate 6% (lg 5%)

Passing allowed by throw (rank by EPA/att among teams with ≥8 att; share = opp. QBs' share of att here, usual = their share in other games):

| cell | att | comp | YPA | TD | INT | EPA | rank | share | usual |
|---|---|---|---|---|---|---|---|---|---|
| short left | 114 | 72% | 4.74 | 3 | 6 | -0.29 | 2/32 | 31% | 26% |
| short middle | 39 | 67% | 5.00 | 0 | 1 | -0.29 | 2/32 | 10% | 12% |
| short right | 100 | 73% | 4.42 | 5 | 3 | -0.21 | 2/32 | 27% | 30% |
| int left | 24 | 62% | 10.29 | 0 | 1 | 0.35 | 22/32 | 6% | 7% |
| int middle | 23 | 65% | 10.78 | 1 | 1 | 0.63 | 24/32 | 6% | 6% |
| int right | 35 | 54% | 8.71 | 1 | 0 | 0.34 | 19/32 | 9% | 8% |
| deep left | 13 | 31% | 12.62 | 0 | 0 | 0.14 | 11/32 | 3% | 4% |
| deep middle | 9 | 33% | 16.11 | 1 | 0 | 0.68 | 14/17 | 2% | 2% |
| deep right | 18 | 44% | 15.44 | 1 | 0 | 0.70 | 23/32 | 5% | 5% |

Targets allowed by receiver position:

| pos | tgt | catch | YPT | TD | PPR/tgt |
|---|---|---|---|---|---|
| RB | 71 | 82% | 5.11 | 1 | 1.41 |
| WR | 219 | 65% | 8.37 | 6 | 1.65 |
| TE | 69 | 65% | 5.32 | 5 | 1.62 |

Run defense by bucket (box count from FTN charting):

| type | bucket | rushes | YPC | success | EPA/rush |
|---|---|---|---|---|---|
| box | 7 | 84 | 4.05 | 30% | -0.093 |
| box | 8+ | 55 | 2.71 | 49% | -0.021 |
| box | ≤6 | 69 | 3.83 | 41% | -0.301 |
| direction/gap | ? | 4 | 0.00 | 0% | -2.261 |
| direction/gap | left end | 39 | 3.18 | 44% | -0.156 |
| direction/gap | left guard | 27 | 2.19 | 41% | -0.270 |
| direction/gap | left tackle | 25 | 4.60 | 28% | -0.304 |
| direction/gap | middle | 60 | 2.87 | 35% | -0.134 |
| direction/gap | right end | 37 | 4.35 | 49% | -0.001 |
| direction/gap | right guard | 19 | 2.95 | 32% | -0.113 |
| direction/gap | right tackle | 21 | 7.10 | 52% | 0.317 |
| offense formation | shotgun | 105 | 4.04 | 45% | -0.176 |
| offense formation | under center | 127 | 3.24 | 35% | -0.118 |

RB targets allowed by route type:

| route | tgt | catch | YPT | PPR/tgt |
|---|---|---|---|---|
| (route n/a) | 54 | 81% | 5.41 | 1.47 |
| screen | 17 | 82% | 4.18 | 1.24 |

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

Game by game, 2026: allowed (expected vs that offense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CLE | 19 | 3.53 (3.48) | 47% (37%) | -0.08 (-0.16) | 30 | -0.18 (0.01) | 9.32 (7.11) |
| 2 | DEN | 25 | 4.28 (3.68) | 44% (42%) | -0.08 (-0.01) | 31 | 0.22 (-0.02) | 9.29 (5.68) |
| 3 | NE | 23 | 2.78 (4.15) | 35% (41%) | -0.07 (-0.06) | 37 | -0.32 (0.15) | 7.90 (8.30) |
| 4 | CIN | 13 | 1.38 (4.06) | 23% (41%) | -0.24 (-0.04) | 58 | 0.09 (0.28) | 7.93 (8.00) |
| 5 | PHI | 17 | 1.18 (3.49) | 24% (36%) | -0.49 (-0.08) | 42 | -0.01 (-0.13) | 5.50 (6.08) |
| 6 | HOU | 24 | 4.54 (2.98) | 42% (33%) | 0.06 (-0.16) | 35 | 0.30 (0.11) | 9.18 (7.31) |
| 8 | IND | 21 | 4.67 (4.39) | 43% (46%) | -0.23 (0.05) | 37 | -0.49 (-0.19) | 5.07 (5.43) |
| 9 | BAL | 33 | 4.94 (4.14) | 39% (44%) | -0.07 (-0.04) | 21 | -0.55 (0.03) | 3.00 (7.61) |
| 10 | TEN | 14 | 4.71 (4.06) | 57% (47%) | -0.02 (-0.04) | 43 | -0.04 (-0.10) | 5.92 (6.00) |
| 11 | NYG | 19 | 2.16 (3.91) | 26% (41%) | -0.38 (-0.06) | 43 | -0.03 (0.03) | 4.44 (7.27) |
| 12 | TEN | 24 | 3.46 (4.06) | 46% (47%) | -0.16 (-0.04) | 44 | 0.05 (-0.10) | 7.03 (6.00) |

## 2026 OFFENSE — JAX Jacksonville Jaguars

Usage concentrations (share well above league avg at his position):
- Trevor Lawrence (QB, 335 att): int left 13% (lg 7%)
- Jakobi Meyers (WR, 61 tgt): int middle 21% (avg 8%)
- Parker Washington (WR, 81 tgt): int left 22% (avg 10%)
- Travis Hunter (WR, 13 tgt): short left 54% (avg 22%); short middle 23% (avg 10%)
- Josh Cameron (WR, 30 tgt): short middle 20% (avg 10%)
- Ameer Abdullah (RB, 31 car): runs left tackle 29% (avg 13%); vs 8+ box 22% (avg 7%)

Team passing context:

| stat | value |
|---|---|
| Dropbacks | 370 |
| EPA/dropback | 0.209 |
| Sack rate | 5% |
| Pressure rate faced (NGS) | – |
| EPA/db clean | – |
| EPA/db under pressure | – |
| Blitz rate faced (FTN) | 28% |
| EPA/db vs blitz | 0.087 |
| EPA/db vs no blitz | 0.248 |
| Pass rate over expected | −0.1% vs expected |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing defense's adjusted rating from its other games; diff = gained − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best offense; thin = games where that rating rests on under 100 plays; method in README):

| stat | gained | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 4.06 | 4.24 | -0.18 | 3.94 | 22/32 | 11 | 0 |
| Run success rate | 44.2% | 42.5% | +4.1% | 44.4% | 12/32 | 11 | 0 |
| EPA/rush | 0.012 | -0.016 | +0.028 | -0.004 | 13/32 | 11 | 0 |
| EPA/dropback | 0.209 | 0.076 | +0.133 | 0.171 | 6/32 | 11 | 0 |
| YPA | 8.39 | 7.42 | +0.97 | 8.11 | 4/32 | 11 | 0 |
| Sack rate | 4.9% | 6.8% | −28.6% | 4.6% | 5/32 | 11 | 0 |

QB throw map (share of att, EPA/att in parentheses; ≥40 att):

| QB | att | short left | short middle | short right | int left | int middle | int right | deep left | deep middle | deep right |
|---|---|---|---|---|---|---|---|---|---|---|
| Trevor Lawrence | 335 | 25% (-0.06) | 10% (0.05) | 22% (0.33) | 13% (0.28) | 10% (0.87) | 7% (0.24) | 6% (0.57) | 2% (0.62) | 4% (1.14) |
| league | 11641 | 26% (0.01) | 13% (0.04) | 28% (0.02) | 7% (0.20) | 6% (0.45) | 8% (0.27) | 5% (0.30) | 2% (0.54) | 5% (0.37) |

Player usage, season totals (RZ opps = carries + targets inside the 10 / 5):

| player | pos | G | snap% avg | tgt | tgt share | air yds share | aDOT | rec-yds-TD | YAC/rec | MOF tgt% | car | car share | rush yds-TD | RZ10 opps | RZ5 opps | PPR | PPR/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trevor Lawrence | QB | 11 | 97% | 0 | 0% | 0% | – | 0-0-0 | – | – | 30 | 10% | 114-1 | 1 | 0 | 203.1 | 18.5 |
| Parker Washington | WR | 10 | 75% | 81 | 25% | 37% | 13.3 | 44-748-6 | 5.7 | 20% | 2 | 1% | 13-0 | 6 | 1 | 156.1 | 15.6 |
| Bhayshul Tuten | RB | 10 | 53% | 23 | 7% | -2% | -2.7 | 21-226-3 | 13.6 | 9% | 158 | 51% | 642-5 | 16 | 10 | 155.8 | 15.6 |
| Jakobi Meyers | WR | 11 | 77% | 61 | 19% | 23% | 10.9 | 39-553-2 | 2.9 | 33% | 2 | 1% | 2-0 | 10 | 4 | 106.5 | 9.7 |
| Brenton Strange | TE | 11 | 75% | 48 | 15% | 13% | 7.9 | 40-439-2 | 4.0 | 27% | 0 | 0% | 0-0 | 3 | 1 | 95.9 | 8.7 |
| Chris Rodriguez Jr. | RB | 11 | 28% | 7 | 2% | 0% | 0.3 | 5-49-0 | 8.0 | 29% | 75 | 24% | 299-7 | 13 | 10 | 81.8 | 7.4 |
| Josh Cameron | WR | 11 | 40% | 30 | 9% | 9% | 8.9 | 20-292-3 | 6.3 | 29% | 0 | 0% | 0-0 | 5 | 3 | 67.2 | 6.1 |
| Brian Thomas Jr. | WR | 10 | 47% | 30 | 9% | 13% | 13.0 | 15-171-3 | 0.7 | 13% | 0 | 0% | 0-0 | 4 | 2 | 50.1 | 5.0 |
| Nate Boerkircher | TE | 9 | 49% | 15 | 5% | 4% | 8.3 | 11-159-2 | 5.5 | 13% | 0 | 0% | 0-0 | 3 | 2 | 38.9 | 4.3 |
| Ameer Abdullah | RB | 10 | 9% | 5 | 2% | -1% | -4.4 | 4-24-0 | 10.8 | 0% | 31 | 10% | 131-0 | 3 | 1 | 19.5 | 1.9 |
| Tanner Koziol | TE | 4 | 14% | 4 | 1% | 0% | 2.5 | 4-31-0 | 5.2 | 0% | 0 | 0% | 0-0 | 0 | 0 | 7.1 | 1.8 |
| LeQuint Allen Jr. | RB | 10 | 14% | 11 | 3% | 1% | 1.5 | 5-18-0 | 3.4 | 36% | 2 | 1% | 2-0 | 1 | 1 | 7.0 | 0.7 |
| C.J. Williams | WR | 1 | 12% | 1 | 0% | -0% | -1.0 | 1-11-0 | 12.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 2.1 | 2.1 |
| Quintin Morris | TE | 8 | 16% | 2 | 1% | 0% | 2.5 | 1-7-0 | 4.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 1.7 | 0.2 |
| Quinn Ewers | QB | 1 | 12% | 0 | 0% | 0% | – | 0-0-0 | – | – | 0 | 0% | 0-0 | 0 | 0 | 0.3 | 0.3 |
| Nick Mullens | QB | 1 | 12% | 0 | 0% | 0% | – | 0-0-0 | – | – | 3 | 1% | -3-0 | 0 | 0 | -0.3 | -0.3 |

Target depth mix (air yards):

| player | behind LOS | 0-9 | 10-19 | 20+ |
|---|---|---|---|---|
| Ameer Abdullah | 100% | 0% | 0% | 0% |
| Jakobi Meyers | 8% | 31% | 49% | 11% |
| Parker Washington | 7% | 36% | 33% | 23% |
| Chris Rodriguez Jr. | 29% | 71% | 0% | 0% |
| Brenton Strange | 6% | 58% | 27% | 8% |
| Brian Thomas Jr. | 3% | 33% | 47% | 17% |
| LeQuint Allen Jr. | 27% | 73% | 0% | 0% |
| nan | 38% | 54% | 8% | 0% |
| Bhayshul Tuten | 74% | 26% | 0% | 0% |
| Josh Cameron | 13% | 40% | 33% | 13% |
| Nate Boerkircher | 0% | 73% | 13% | 13% |

RB rushing by bucket (≥8 carries):

| RB | type | bucket | car | YPC | success | EPA/rush |
|---|---|---|---|---|---|---|
| Bhayshul Tuten | formation | shotgun | 36 | 3.11 | 31% | -0.162 |
| Bhayshul Tuten | formation | under center | 122 | 4.34 | 45% | 0.006 |
| Bhayshul Tuten | box | 7 | 61 | 4.84 | 54% | 0.045 |
| Bhayshul Tuten | box | 8+ | 13 | 3.15 | 31% | -0.004 |
| Bhayshul Tuten | box | ≤6 | 84 | 3.64 | 35% | -0.093 |
| Bhayshul Tuten | direction/gap | left end | 24 | 4.50 | 46% | -0.064 |
| Bhayshul Tuten | direction/gap | left guard | 19 | 3.32 | 32% | -0.118 |
| Bhayshul Tuten | direction/gap | left tackle | 16 | 4.62 | 50% | 0.163 |
| Bhayshul Tuten | direction/gap | middle | 31 | 3.77 | 32% | -0.086 |
| Bhayshul Tuten | direction/gap | right end | 19 | 3.95 | 47% | 0.003 |
| Bhayshul Tuten | direction/gap | right guard | 20 | 2.70 | 40% | -0.214 |
| Bhayshul Tuten | direction/gap | right tackle | 29 | 5.21 | 48% | 0.100 |
| Chris Rodriguez Jr. | formation | shotgun | 24 | 4.88 | 50% | 0.203 |
| Chris Rodriguez Jr. | formation | under center | 51 | 3.57 | 45% | 0.029 |
| Chris Rodriguez Jr. | box | 7 | 37 | 4.24 | 43% | 0.084 |
| Chris Rodriguez Jr. | box | 8+ | 7 | 5.86 | 71% | 0.464 |
| Chris Rodriguez Jr. | box | ≤6 | 19 | 3.32 | 37% | -0.080 |
| Chris Rodriguez Jr. | direction/gap | left end | 4 | 3.25 | 25% | -0.162 |
| Chris Rodriguez Jr. | direction/gap | left guard | 16 | 6.00 | 50% | 0.279 |
| Chris Rodriguez Jr. | direction/gap | left tackle | 7 | 3.00 | 57% | 0.268 |
| Chris Rodriguez Jr. | direction/gap | middle | 25 | 5.12 | 72% | 0.264 |
| Chris Rodriguez Jr. | direction/gap | right end | 2 | 4.00 | 50% | 0.124 |
| Chris Rodriguez Jr. | direction/gap | right guard | 12 | 2.58 | 25% | -0.118 |
| Chris Rodriguez Jr. | direction/gap | right tackle | 9 | 0.22 | 0% | -0.533 |
| Ameer Abdullah | formation | shotgun | 7 | 5.29 | 29% | -0.038 |
| Ameer Abdullah | formation | under center | 24 | 3.92 | 42% | -0.106 |
| Ameer Abdullah | box | 7 | 5 | 0.40 | 0% | -0.460 |
| Ameer Abdullah | box | 8+ | 5 | 0.60 | 0% | -0.430 |
| Ameer Abdullah | box | ≤6 | 13 | 6.38 | 69% | 0.182 |
| Ameer Abdullah | direction/gap | left end | 2 | 13.00 | 50% | 0.513 |
| Ameer Abdullah | direction/gap | left guard | 1 | 5.00 | 100% | 0.265 |
| Ameer Abdullah | direction/gap | left tackle | 9 | 3.00 | 44% | -0.137 |
| Ameer Abdullah | direction/gap | middle | 6 | 4.17 | 17% | -0.479 |
| Ameer Abdullah | direction/gap | right end | 5 | 2.60 | 40% | -0.081 |
| Ameer Abdullah | direction/gap | right guard | 5 | 4.40 | 40% | 0.022 |
| Ameer Abdullah | direction/gap | right tackle | 3 | 4.33 | 33% | 0.099 |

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
| C.J. Williams | WR | 12 | TEN | 5% | 1 | 4% | 1-11-0 | -1.0 | 0 | 0% | 0-0 | 2.1 |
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
| Nate Boerkircher | TE | 1 | CLE | 67% | 1 | 5% | 1-9-0 | 2.0 | 0 | 0% | 0-0 | 1.9 |
| Nate Boerkircher | TE | 3 | NE | 45% | 1 | 4% | 0-0-0 | 4.0 | 0 | 0% | 0-0 | 0.0 |
| Nate Boerkircher | TE | 4 | CIN | 34% | 2 | 9% | 1-15-0 | 4.5 | 0 | 0% | 0-0 | 2.5 |
| Nate Boerkircher | TE | 5 | PHI | 49% | 2 | 5% | 2-20-0 | 7.0 | 0 | 0% | 0-0 | 4.0 |
| Nate Boerkircher | TE | 6 | HOU | 55% | 2 | 5% | 2-8-1 | 2.5 | 0 | 0% | 0-0 | 8.8 |
| Nate Boerkircher | TE | 8 | IND | 48% | 1 | 6% | 1-31-1 | 25.0 | 0 | 0% | 0-0 | 10.1 |
| Nate Boerkircher | TE | 9 | BAL | 55% | 3 | 12% | 2-61-0 | 14.7 | 0 | 0% | 0-0 | 8.1 |
| Nate Boerkircher | TE | 10 | TEN | 49% | 2 | 6% | 1-12-0 | 9.5 | 0 | 0% | 0-0 | 2.2 |
| Nate Boerkircher | TE | 12 | TEN | 68% | 1 | 4% | 1-3-0 | 3.0 | 0 | 0% | 0-0 | 1.3 |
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

Game by game, 2026: gained (expected vs that defense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CLE | 28 | 4.54 (4.34) | 57% (42%) | -0.03 (-0.02) | 24 | 0.65 (-0.02) | 10.65 (6.71) |
| 2 | DEN | 24 | 3.96 (4.21) | 46% (35%) | 0.07 (-0.07) | 31 | -0.10 (-0.02) | 6.52 (6.61) |
| 3 | NE | 28 | 4.61 (4.05) | 57% (39%) | 0.21 (-0.06) | 31 | 0.20 (0.08) | 6.50 (7.80) |
| 4 | CIN | 25 | 4.52 (4.27) | 40% (42%) | 0.06 (-0.03) | 28 | 0.28 (0.07) | 9.46 (7.32) |
| 5 | PHI | 24 | 3.21 (3.92) | 29% (42%) | -0.22 (0.01) | 44 | 0.23 (0.09) | 8.49 (7.06) |
| 6 | HOU | 24 | 3.96 (3.79) | 50% (41%) | 0.04 (-0.04) | 43 | 0.24 (0.01) | 7.46 (7.57) |
| 8 | IND | 31 | 5.65 (4.74) | 45% (48%) | 0.15 (0.02) | 22 | 0.21 (0.05) | 12.82 (8.10) |
| 9 | BAL | 29 | 2.69 (3.72) | 41% (45%) | -0.12 (-0.01) | 26 | 0.19 (0.07) | 9.31 (7.61) |
| 10 | TEN | 34 | 2.97 (4.56) | 32% (44%) | -0.08 (0.02) | 37 | 0.48 (0.20) | 10.35 (8.21) |
| 11 | NYG | 16 | 4.81 (4.49) | 38% (41%) | 0.06 (-0.03) | 51 | -0.13 (0.07) | 6.27 (6.82) |
| 12 | TEN | 22 | 4.14 (4.56) | 50% (44%) | 0.02 (0.02) | 33 | 0.27 (0.20) | 8.32 (8.21) |
