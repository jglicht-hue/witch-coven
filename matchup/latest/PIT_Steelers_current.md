# PIT Pittsburgh Steelers — Matchup Witch data, 2026 (current)

Source: nflverse (play-by-play, NGS participation, FTN charting, player stats, snap counts). Built 2026-12-29 14:53 UTC. Regular season only.
- 2026: weeks 1–16, 240 games, last game 2026-12-28; NGS participation NO (route, man/zone, coverage, pressure unavailable)

## 2026 DEFENSE — PIT Pittsburgh Steelers (15 games)

Flags, 2026 (leads to test, not verdicts; rank 1 = best D, among teams with enough plays; see README):

Weak (bottom ~15%):
- pass EPA/att, deep right: +0.94 (lg +0.36; 30/32; n=22)

Strong (top ~15%):
- run D, success rate: 36% (lg 42%; 1/32)
- pass EPA/att, short right: -0.20 (lg +0.02; 1/32; n=136)
- rush EPA, 7 box: -0.165 (lg -0.035; 1/32; n=161)
- run D, EPA/rush: -0.127 (lg -0.035; 2/32)
- PPR/g allowed, TE: 9.7 (lg 13.0; 2/32)
- run D, stuff rate: 22% (lg 18%; 2/32)
- pass EPA/att, deep left: -0.03 (lg +0.32; 3/32; n=27)
- PPR/tgt, WR: 1.43 (lg 1.73; 3/32; n=318)
- rush EPA, runs, right guard: -0.150 (lg -0.034; 3/32; n=38)
- rush EPA, runs, middle: -0.135 (lg -0.041; 3/32; n=109)
- rush EPA, runs, right tackle: -0.182 (lg -0.013; 3/32; n=39)
- run D, YPC: 3.50 (lg 4.09; 4/32)
- PPR/g allowed, QB: 11.7 (lg 16.2; 4/32)
- run D, 10+ yd runs/game: 1.67 (lg 2.29; 5/32)
- QB rush yds/g allowed, all QBs: 11.3 (lg 16.6; 5/32; n=40)
- pass D, YPA: 6.57 (lg 7.15; 5/32)
- rush EPA, ≤6 box: -0.099 (lg -0.038; 5/32; n=153)

Throw funnel (opp. QBs' share of att here vs their usual; % change; listed when chance would produce a shift this big less than 5% of the time):
- short left: 31% vs 27% (+14.2%; 521 att)
- int right: 5% vs 8% (−40.3%; 521 att)

Fantasy points allowed (PPR, nflverse scoring incl. rushing, fumbles, 2-pt). Rank 1 = fewest allowed.

| pos | PPR total | PPR/game | rank |
|---|---|---|---|
| QB | 175.1 | 11.7 | 4 |
| RB | 327.8 | 21.9 | 17 |
| WR | 454.3 | 30.3 | 11 |
| TE | 146.0 | 9.7 | 2 |

Unit stats (rank 1 = best defense):

| stat | value | rank |
|---|---|---|
| EPA/dropback | -0.028 | 6 |
| YPA | 6.57 | 5 |
| Comp % | 64% | 21 |
| 20+ yd completions/game | 2.80 | 12 |
| Sack rate | 7% | 13 |
| Pressure rate (NGS) | – | – |
| Blitz rate (FTN: 1+ blitzer) | 31% | – |
| Man coverage rate (NGS) | – | – |
| EPA/rush (designed runs) | -0.127 | 2 |
| YPC | 3.50 | 4 |
| Rush success rate | 36% | 1 |
| Stuff rate (≤0 yds) | 22% | 2 |
| 10+ yd runs/game | 1.67 | 5 |
| 20+ yd runs/game | 0.53 | – |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing offense's adjusted rating from its other games; diff = allowed − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best defense; thin = games where that rating rests on under 100 plays; method in README):

| stat | allowed | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 3.50 | 4.03 | -0.53 | 3.55 | 5/32 | 15 | 0 |
| Run success rate | 36.4% | 41.6% | −12.5% | 37.2% | 2/32 | 15 | 0 |
| EPA/rush | -0.127 | -0.033 | -0.094 | -0.128 | 2/32 | 15 | 0 |
| EPA/dropback | -0.028 | 0.025 | -0.053 | -0.014 | 9/32 | 15 | 0 |
| YPA | 6.57 | 6.96 | -0.39 | 6.76 | 8/32 | 15 | 0 |
| Sack rate | 6.8% | 6.9% | −1.4% | 6.5% | 14/32 | 15 | 0 |

QB rushing allowed (runs + scrambles): 40 car, 170 yds, 0 TD; 11.3 yds/g (rank 5/32; lg 16.6); scramble rate 4% (lg 5%)

Passing allowed by throw (rank by EPA/att among teams with ≥8 att; share = opp. QBs' share of att here, usual = their share in other games):

| cell | att | comp | YPA | TD | INT | EPA | rank | share | usual |
|---|---|---|---|---|---|---|---|---|---|
| short left | 162 | 77% | 5.22 | 5 | 1 | 0.05 | 18/32 | 31% | 27% |
| short middle | 75 | 64% | 5.43 | 1 | 2 | -0.13 | 7/32 | 14% | 12% |
| short right | 136 | 66% | 4.53 | 5 | 4 | -0.20 | 1/32 | 26% | 29% |
| int left | 36 | 53% | 9.14 | 0 | 1 | 0.32 | 21/32 | 7% | 7% |
| int middle | 28 | 61% | 9.68 | 1 | 1 | 0.39 | 14/32 | 5% | 5% |
| int right | 26 | 50% | 7.27 | 0 | 0 | 0.28 | 19/32 | 5% | 8% |
| deep left | 27 | 33% | 10.37 | 0 | 2 | -0.03 | 3/32 | 5% | 4% |
| deep middle | 9 | 33% | 10.78 | 1 | 1 | 0.48 | 18/26 | 2% | 2% |
| deep right | 22 | 50% | 17.55 | 1 | 0 | 0.94 | 30/32 | 4% | 5% |

Targets allowed by receiver position:

| pos | tgt | catch | YPT | TD | PPR/tgt |
|---|---|---|---|---|---|
| RB | 108 | 78% | 5.47 | 3 | 1.49 |
| WR | 318 | 60% | 6.98 | 7 | 1.43 |
| TE | 82 | 70% | 7.44 | 4 | 1.73 |

Run defense by bucket (box count from FTN charting):

| type | bucket | rushes | YPC | success | EPA/rush |
|---|---|---|---|---|---|
| box | 7 | 161 | 3.20 | 39% | -0.165 |
| box | 8+ | 24 | 1.83 | 33% | -0.047 |
| box | ≤6 | 153 | 4.08 | 34% | -0.099 |
| direction/gap | ? | 2 | -10.00 | 0% | -2.969 |
| direction/gap | left end | 25 | 5.92 | 44% | 0.027 |
| direction/gap | left guard | 46 | 3.48 | 33% | -0.063 |
| direction/gap | left tackle | 52 | 3.12 | 35% | -0.184 |
| direction/gap | middle | 109 | 2.76 | 36% | -0.135 |
| direction/gap | right end | 27 | 5.00 | 52% | 0.092 |
| direction/gap | right guard | 38 | 4.66 | 39% | -0.150 |
| direction/gap | right tackle | 39 | 3.08 | 28% | -0.182 |
| offense formation | shotgun | 156 | 3.64 | 38% | -0.105 |
| offense formation | under center | 182 | 3.38 | 35% | -0.145 |

RB targets allowed by route type:

| route | tgt | catch | YPT | PPR/tgt |
|---|---|---|---|---|
| (route n/a) | 86 | 78% | 5.26 | 1.44 |
| screen | 22 | 77% | 6.32 | 1.68 |

Week by week: top scorer at each position vs this defense (RB line = car-yds-TD rush, tgt, rec-yds-TD):

| wk | pos | opp | top player | line | PPR | pos total PPR |
|---|---|---|---|---|---|---|
| 1 | RB | ATL | Bijan Robinson | 21-83-0 rush, 10 tgt 8-90-1 rec | 31.3 | 34.4 |
| 2 | RB | NE | TreVeyon Henderson | 16-76-1 rush, 0 tgt 0-0-0 rec | 13.6 | 18.6 |
| 3 | RB | CIN | Chase Brown | 13-61-0 rush, 2 tgt 2-8-0 rec | 8.9 | 11.3 |
| 4 | RB | CLE | Quinshon Judkins | 17-53-1 rush, 7 tgt 6-43-0 rec | 21.6 | 34.0 |
| 5 | RB | IND | Jonathan Taylor | 15-45-0 rush, 4 tgt 3-37-0 rec | 11.2 | 14.1 |
| 6 | RB | TB | Bucky Irving | 19-46-0 rush, 3 tgt 2-3-0 rec | 6.9 | 10.3 |
| 7 | RB | NO | Alvin Kamara | 6-5-0 rush, 7 tgt 7-57-0 rec | 13.2 | 19.0 |
| 8 | RB | CLE | Dylan Sampson | 1-7-0 rush, 8 tgt 6-62-0 rec | 12.9 | 19.8 |
| 10 | RB | CIN | Chase Brown | 10-44-0 rush, 9 tgt 8-39-2 rec | 28.3 | 43.4 |
| 11 | RB | PHI | Saquon Barkley | 17-75-1 rush, 0 tgt 0-0-0 rec | 13.5 | 14.4 |
| 12 | RB | DEN | Jonah Coleman | 15-26-0 rush, 10 tgt 8-46-0 rec | 15.2 | 19.4 |
| 13 | RB | HOU | David Montgomery | 7-10-0 rush, 5 tgt 4-29-0 rec | 7.9 | 15.8 |
| 14 | RB | JAX | Bhayshul Tuten | 20-79-1 rush, 1 tgt 0-0-0 rec | 13.9 | 26.7 |
| 15 | RB | BAL | Derrick Henry | 10-40-1 rush, 4 tgt 3-4-0 rec | 13.4 | 26.4 |
| 16 | RB | CAR | Chuba Hubbard | 27-124-1 rush, 4 tgt 2-13-0 rec | 17.7 | 20.2 |
| 1 | TE | ATL | Kyle Pitts | 1 tgt, 0-0-0 | 0.0 | 0.0 |
| 2 | TE | NE | Hunter Henry | 5 tgt, 3-40-0 | 7.0 | 11.0 |
| 3 | TE | CIN | Mike Gesicki | 3 tgt, 3-37-1 | 12.7 | 17.0 |
| 4 | TE | CLE | Harold Fannin Jr. | 5 tgt, 3-27-1 | 11.7 | 11.7 |
| 5 | TE | IND | Tyler Warren | 9 tgt, 7-83-0 (+1-1 rush) | 21.4 | 26.2 |
| 6 | TE | TB | Bauer Sharp | 1 tgt, 1-21-0 | 3.1 | 4.5 |
| 7 | TE | NO | Noah Fant | 2 tgt, 2-11-0 | 3.1 | 6.0 |
| 8 | TE | CLE | Harold Fannin Jr. | 12 tgt, 10-154-0 | 23.4 | 25.3 |
| 10 | TE | CIN | Drew Sample | 3 tgt, 3-15-1 | 10.5 | 13.8 |
| 11 | TE | PHI | Dallas Goedert | 1 tgt, 1-38-0 | 4.8 | 4.8 |
| 12 | TE | DEN | Adam Trautman | 2 tgt, 2-17-0 | 3.7 | 5.3 |
| 13 | TE | HOU | Marlin Klein | 2 tgt, 2-12-1 | 9.2 | 10.7 |
| 14 | TE | JAX | Nate Boerkircher | 1 tgt, 1-17-0 | 2.7 | 2.7 |
| 15 | TE | BAL | Mark Andrews | 4 tgt, 3-23-0 | 5.3 | 7.1 |
| 16 | TE | CAR | Tommy Tremble | 3 tgt, 0-0-0 (+1--1 rush) | -0.1 | -0.1 |
| 1 | WR | ATL | Drake London | 4 tgt, 2-29-0 (+1-6 rush) | 5.5 | 9.9 |
| 2 | WR | NE | Romeo Doubs | 4 tgt, 3-96-0 | 12.6 | 21.1 |
| 3 | WR | CIN | Ja'Marr Chase | 12 tgt, 9-98-1 | 24.8 | 52.9 |
| 4 | WR | CLE | Denzel Boston | 7 tgt, 4-89-0 | 12.9 | 32.1 |
| 5 | WR | IND | Keenan Allen | 9 tgt, 5-45-0 | 9.5 | 22.6 |
| 6 | WR | TB | Emeka Egbuka | 16 tgt, 7-48-1 | 17.8 | 35.2 |
| 7 | WR | NO | Devaughn Vele | 5 tgt, 5-54-1 | 16.4 | 39.9 |
| 8 | WR | CLE | Denzel Boston | 11 tgt, 6-37-0 | 9.7 | 17.7 |
| 10 | WR | CIN | Ja'Marr Chase | 14 tgt, 11-231-0 | 34.1 | 55.7 |
| 11 | WR | PHI | Darius Cooper | 5 tgt, 4-59-0 | 9.9 | 20.3 |
| 12 | WR | DEN | Jaylen Waddle | 8 tgt, 5-53-0 | 10.3 | 20.8 |
| 13 | WR | HOU | Xavier Hutchinson | 7 tgt, 4-83-0 | 12.3 | 33.8 |
| 14 | WR | JAX | Jakobi Meyers | 12 tgt, 9-88-1 | 23.8 | 35.7 |
| 15 | WR | BAL | Zay Flowers | 10 tgt, 6-44-0 | 10.4 | 20.7 |
| 16 | WR | CAR | Tetairoa McMillan | 15 tgt, 10-117-0 | 21.7 | 35.9 |

Week by week: QBs vs this defense (main QB = most attempts + sacks + carries; rush = car-yds-TD; pts = nflverse fantasy points: 4-pt pass TD, −2 INT, −2 fumble lost):

| wk | opp | QB | cmp/att | pass yds | pass TD | INT | sk | rush | FL | pts | other QBs | all-QB pts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ATL | Cooper Rush | 12/22 | 143 | 1 | 2 | 4 | 0-0-0 | 0 | 5.7 | – | 5.7 |
| 2 | NE | Drake Maye | 14/22 | 208 | 0 | 1 | 3 | 4-17-0 | 0 | 8.0 | – | 8.0 |
| 3 | CIN | Joe Burrow | 28/37 | 282 | 3 | 0 | 1 | 2-13-0 | 1 | 22.6 | – | 22.6 |
| 4 | CLE | Deshaun Watson | 24/33 | 268 | 1 | 1 | 2 | 7-22-0 | 1 | 12.9 | – | 12.9 |
| 5 | IND | Daniel Jones | 24/44 | 267 | 0 | 0 | 1 | 3-4-0 | 0 | 11.1 | – | 11.1 |
| 6 | TB | Jalon Daniels | 22/43 | 164 | 1 | 2 | 5 | 4-39-0 | 0 | 11.2 | – | 11.2 |
| 7 | NO | Tyler Shough | 30/38 | 278 | 1 | 1 | 2 | 3-7-0 | 0 | 13.8 | – | 13.8 |
| 8 | CLE | Deshaun Watson | 27/39 | 324 | 0 | 0 | 8 | 3-2-0 | 1 | 11.2 | Shedeur Sanders 2/2, 0 car, 0.1 pts | 11.2 |
| 10 | CIN | Joe Burrow | 35/44 | 409 | 4 | 0 | 1 | 1-8-0 | 0 | 33.2 | – | 33.2 |
| 11 | PHI | Joe Milton III | 11/21 | 141 | 0 | 0 | 3 | 5-7-0 | 0 | 6.3 | – | 6.3 |
| 12 | DEN | Bo Nix | 22/40 | 169 | 0 | 2 | 3 | 1-7-0 | 1 | 1.5 | – | 1.5 |
| 13 | HOU | C.J. Stroud | 25/39 | 238 | 1 | 1 | 1 | 2-3-0 | 0 | 11.8 | – | 11.8 |
| 14 | JAX | Trevor Lawrence | 17/28 | 175 | 1 | 1 | 0 | 7-2-0 | 1 | 7.2 | – | 7.2 |
| 15 | BAL | Jacoby Brissett | 23/37 | 181 | 0 | 1 | 3 | 5-1-0 | 0 | 5.3 | – | 5.3 |
| 16 | CAR | Bryce Young | 18/34 | 172 | 1 | 0 | 3 | 5-24-0 | 0 | 13.3 | – | 13.3 |

Game by game, 2026: allowed (expected vs that offense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | ATL | 31 | 3.87 (4.49) | 45% (43%) | -0.08 (0.00) | 26 | -0.48 (-0.08) | 6.50 (7.02) |
| 2 | NE | 24 | 4.96 (3.94) | 50% (39%) | 0.01 (-0.08) | 27 | -0.16 (0.10) | 9.45 (7.88) |
| 3 | CIN | 16 | 4.38 (4.06) | 50% (41%) | 0.06 (-0.06) | 40 | 0.33 (0.15) | 7.62 (7.54) |
| 4 | CLE | 23 | 3.74 (3.62) | 35% (42%) | -0.15 (-0.08) | 37 | 0.23 (-0.01) | 8.12 (7.19) |
| 5 | IND | 24 | 2.75 (4.54) | 33% (47%) | 0.01 (0.02) | 45 | -0.04 (-0.22) | 6.07 (5.41) |
| 6 | TB | 21 | 3.00 (4.62) | 29% (43%) | -0.17 (0.01) | 52 | -0.29 (-0.04) | 3.81 (6.45) |
| 7 | NO | 16 | 0.75 (3.66) | 6% (40%) | -0.41 (-0.08) | 41 | 0.24 (0.00) | 7.32 (6.46) |
| 8 | CLE | 13 | 2.46 (3.62) | 23% (42%) | -0.44 (-0.08) | 50 | -0.15 (-0.01) | 7.95 (7.19) |
| 10 | CIN | 19 | 3.68 (4.06) | 47% (41%) | 0.07 (-0.06) | 44 | 0.47 (0.15) | 9.74 (7.54) |
| 11 | PHI | 24 | 3.92 (3.64) | 33% (37%) | -0.09 (-0.12) | 24 | -0.21 (-0.11) | 6.71 (5.93) |
| 12 | DEN | 25 | 2.64 (3.73) | 36% (42%) | -0.16 (0.00) | 44 | -0.42 (0.07) | 4.22 (6.62) |
| 13 | HOU | 17 | 3.24 (3.20) | 41% (33%) | -0.06 (-0.14) | 41 | 0.07 (0.08) | 6.10 (6.91) |
| 14 | JAX | 32 | 3.50 (3.90) | 44% (44%) | -0.08 (0.00) | 30 | 0.08 (0.09) | 6.25 (7.34) |
| 15 | BAL | 19 | 3.68 (4.23) | 32% (43%) | -0.18 (-0.06) | 42 | -0.18 (0.00) | 4.89 (7.52) |
| 16 | CAR | 34 | 4.35 (4.49) | 29% (43%) | -0.31 (0.07) | 41 | -0.04 (0.15) | 5.06 (7.87) |

## 2026 OFFENSE — PIT Pittsburgh Steelers

Usage concentrations (share well above league avg at his position):
- Mason Rudolph (QB, 120 att): short right 38% (lg 29%)
- Darnell Washington (TE, 43 tgt): short middle 28% (avg 17%)
- Roman Wilson (WR, 39 tgt): deep right 18% (avg 7%)
- Germie Bernard (WR, 78 tgt): short right 36% (avg 23%)
- Rico Dowdle (RB, 94 car): runs left guard 23% (avg 13%)

Team passing context:

| stat | value |
|---|---|
| Dropbacks | 565 |
| EPA/dropback | -0.085 |
| Sack rate | 7% |
| Pressure rate faced (NGS) | – |
| EPA/db clean | – |
| EPA/db under pressure | – |
| Blitz rate faced (FTN) | 27% |
| EPA/db vs blitz | -0.210 |
| EPA/db vs no blitz | -0.038 |
| Pass rate over expected | −2.5% vs expected |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing defense's adjusted rating from its other games; diff = gained − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best offense; thin = games where that rating rests on under 100 plays; method in README):

| stat | gained | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 4.09 | 4.18 | -0.09 | 3.99 | 18/32 | 15 | 0 |
| Run success rate | 40.6% | 42.0% | −3.3% | 41.0% | 22/32 | 15 | 0 |
| EPA/rush | -0.045 | -0.034 | -0.011 | -0.046 | 17/32 | 15 | 0 |
| EPA/dropback | -0.085 | 0.037 | -0.121 | -0.082 | 28/32 | 15 | 0 |
| YPA | 6.40 | 7.28 | -0.88 | 6.26 | 30/32 | 15 | 0 |
| Sack rate | 6.5% | 6.6% | −0.3% | 6.6% | 16/32 | 15 | 0 |

QB throw map (share of att, EPA/att in parentheses; ≥40 att):

| QB | att | short left | short middle | short right | int left | int middle | int right | deep left | deep middle | deep right |
|---|---|---|---|---|---|---|---|---|---|---|
| Aaron Rodgers | 357 | 25% (-0.09) | 14% (0.38) | 31% (-0.03) | 4% (-0.24) | 6% (0.38) | 5% (0.41) | 6% (0.37) | 2% (-0.01) | 6% (-0.28) |
| Mason Rudolph | 120 | 22% (-0.29) | 11% (-0.17) | 38% (-0.22) | 8% (0.02) | 5% (0.08) | 5% (0.26) | 7% (1.61) | 2% (-0.64) | 4% (0.68) |
| league | 15522 | 25% (0.02) | 13% (0.04) | 29% (0.02) | 7% (0.24) | 6% (0.48) | 8% (0.22) | 4% (0.32) | 2% (0.43) | 5% (0.36) |

Player usage, season totals (RZ opps = carries + targets inside the 10 / 5):

| player | pos | G | snap% avg | tgt | tgt share | air yds share | aDOT | rec-yds-TD | YAC/rec | MOF tgt% | car | car share | rush yds-TD | RZ10 opps | RZ5 opps | PPR | PPR/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jaylen Warren | RB | 15 | 66% | 58 | 12% | -3% | -1.7 | 42-385-1 | 11.5 | 17% | 212 | 57% | 940-2 | 9 | 4 | 190.5 | 12.7 |
| DK Metcalf | WR | 15 | 90% | 109 | 23% | 38% | 13.3 | 56-734-3 | 3.4 | 18% | 1 | 0% | 11-0 | 8 | 3 | 150.5 | 10.0 |
| Aaron Rodgers | QB | 10 | 97% | 0 | 0% | 0% | – | 0-0-0 | – | – | 19 | 5% | 51-0 | 1 | 1 | 148.7 | 14.9 |
| Pat Freiermuth | TE | 14 | 66% | 59 | 12% | 11% | 7.0 | 46-432-6 | 4.5 | 24% | 8 | 2% | 8-1 | 6 | 5 | 132.0 | 9.4 |
| Germie Bernard | WR | 14 | 74% | 78 | 16% | 15% | 7.1 | 52-514-1 | 6.1 | 22% | 3 | 1% | 10-0 | 2 | 0 | 110.4 | 7.9 |
| Darnell Washington | TE | 14 | 64% | 43 | 9% | 6% | 5.2 | 29-380-3 | 8.6 | 36% | 0 | 0% | 0-0 | 6 | 4 | 85.0 | 6.1 |
| Rico Dowdle | RB | 12 | 39% | 37 | 8% | -1% | -1.4 | 28-143-0 | 7.3 | 14% | 94 | 25% | 352-1 | 7 | 2 | 79.5 | 6.6 |
| Roman Wilson | WR | 11 | 37% | 39 | 8% | 17% | 16.4 | 22-337-2 | 4.7 | 18% | 0 | 0% | 0-0 | 1 | 0 | 67.7 | 6.2 |
| Mason Rudolph | QB | 7 | 54% | 0 | 0% | 0% | – | 0-0-0 | – | – | 17 | 5% | 37-1 | 1 | 1 | 48.5 | 6.9 |
| Max Hurleman | WR | 6 | 16% | 14 | 3% | 5% | 12.3 | 10-136-1 | 2.9 | 29% | 0 | 0% | 0-0 | 0 | 0 | 29.6 | 4.9 |
| Michael Pittman | WR | 8 | 51% | 21 | 4% | 5% | 9.4 | 13-135-0 | 3.4 | 19% | 0 | 0% | 0-0 | 1 | 0 | 26.5 | 3.3 |
| Ben Skowronek | WR | 5 | 14% | 5 | 1% | 1% | 5.8 | 4-32-1 | 0.5 | 20% | 0 | 0% | 0-0 | 0 | 0 | 13.2 | 2.6 |
| Brandon Smith | WR | 3 | 47% | 5 | 1% | 1% | 4.6 | 4-39-0 | 3.5 | 20% | 0 | 0% | 0-0 | 0 | 0 | 7.9 | 2.6 |
| Lew Nichols III | RB | 12 | 4% | 1 | 0% | -0% | -6.0 | 1-2-0 | 8.0 | 0% | 11 | 3% | 56-0 | 2 | 0 | 6.8 | 0.6 |
| Drew Allar | QB | 1 | 17% | 0 | 0% | 0% | – | 0-0-0 | – | – | 1 | 0% | 3-1 | 0 | 0 | 6.8 | 6.8 |
| Robert Tonyan | TE | 5 | 10% | 6 | 1% | 1% | 8.5 | 3-11-0 | 2.0 | 50% | 0 | 0% | 0-0 | 0 | 0 | 4.1 | 0.8 |
| Brandon Johnson | WR | 1 | 11% | 1 | 0% | 0% | 6.0 | 1-9-0 | 3.0 | 100% | 0 | 0% | 0-0 | 0 | 0 | 1.9 | 1.9 |
| Travis Homer | RB | 6 | 1% | 0 | 0% | 0% | – | 0-0-0 | – | – | 6 | 2% | 15-0 | 1 | 0 | 1.5 | 0.2 |
| Riley Nowakowski | RB | 8 | 9% | 1 | 0% | 0% | 2.0 | 0-0-0 | – | 0% | 0 | 0% | 0-0 | 0 | 0 | 0.0 | 0.0 |
| Will Howard | QB | 1 | 83% | 0 | 0% | 0% | – | 0-0-0 | – | – | 2 | 1% | 0-0 | 0 | 0 | -3.4 | -3.4 |

Target depth mix (air yards):

| player | behind LOS | 0-9 | 10-19 | 20+ |
|---|---|---|---|---|
| Robert Tonyan | 17% | 33% | 50% | 0% |
| DK Metcalf | 12% | 37% | 24% | 28% |
| Rico Dowdle | 76% | 22% | 3% | 0% |
| Michael Pittman | 10% | 57% | 24% | 10% |
| Brandon Smith | 20% | 60% | 20% | 0% |
| Ben Skowronek | 40% | 40% | 0% | 20% |
| Pat Freiermuth | 10% | 68% | 10% | 12% |
| Jaylen Warren | 79% | 21% | 0% | 0% |
| Darnell Washington | 19% | 58% | 21% | 2% |
| Roman Wilson | 15% | 26% | 23% | 36% |
| Max Hurleman | 0% | 50% | 29% | 21% |
| Germie Bernard | 28% | 44% | 15% | 13% |

RB rushing by bucket (≥8 carries):

| RB | type | bucket | car | YPC | success | EPA/rush |
|---|---|---|---|---|---|---|
| Jaylen Warren | formation | shotgun | 76 | 4.97 | 47% | 0.079 |
| Jaylen Warren | formation | under center | 136 | 4.13 | 33% | -0.144 |
| Jaylen Warren | box | 7 | 94 | 4.49 | 41% | -0.029 |
| Jaylen Warren | box | 8+ | 10 | 2.30 | 30% | -0.400 |
| Jaylen Warren | box | ≤6 | 108 | 4.58 | 36% | -0.063 |
| Jaylen Warren | direction/gap | left end | 25 | 5.00 | 36% | -0.146 |
| Jaylen Warren | direction/gap | left guard | 34 | 5.32 | 41% | 0.076 |
| Jaylen Warren | direction/gap | left tackle | 31 | 2.58 | 19% | -0.241 |
| Jaylen Warren | direction/gap | middle | 59 | 5.59 | 47% | 0.040 |
| Jaylen Warren | direction/gap | right end | 15 | 4.20 | 40% | -0.059 |
| Jaylen Warren | direction/gap | right guard | 26 | 3.81 | 46% | -0.138 |
| Jaylen Warren | direction/gap | right tackle | 22 | 2.82 | 27% | -0.132 |
| Rico Dowdle | formation | shotgun | 35 | 3.23 | 31% | -0.224 |
| Rico Dowdle | formation | under center | 59 | 4.05 | 37% | -0.088 |
| Rico Dowdle | box | 7 | 41 | 3.34 | 37% | -0.101 |
| Rico Dowdle | box | 8+ | 10 | 6.10 | 40% | -0.216 |
| Rico Dowdle | box | ≤6 | 43 | 3.58 | 33% | -0.156 |
| Rico Dowdle | direction/gap | ? | 1 | 7.00 | 100% | 0.400 |
| Rico Dowdle | direction/gap | left end | 9 | 0.33 | 11% | -0.386 |
| Rico Dowdle | direction/gap | left guard | 22 | 3.41 | 36% | -0.267 |
| Rico Dowdle | direction/gap | left tackle | 13 | 3.62 | 31% | -0.049 |
| Rico Dowdle | direction/gap | middle | 27 | 4.26 | 37% | -0.140 |
| Rico Dowdle | direction/gap | right end | 7 | 7.29 | 71% | 0.310 |
| Rico Dowdle | direction/gap | right guard | 9 | 2.89 | 22% | -0.170 |
| Rico Dowdle | direction/gap | right tackle | 6 | 4.67 | 33% | -0.052 |
| Lew Nichols III | formation | shotgun | 1 | 0.00 | 0% | -0.338 |
| Lew Nichols III | formation | under center | 10 | 5.60 | 80% | 0.252 |
| Lew Nichols III | box | 7 | 7 | 4.00 | 71% | 0.114 |
| Lew Nichols III | box | ≤6 | 4 | 7.00 | 75% | 0.345 |
| Lew Nichols III | direction/gap | left guard | 2 | 2.00 | 50% | -0.063 |
| Lew Nichols III | direction/gap | left tackle | 1 | 13.00 | 100% | 1.102 |
| Lew Nichols III | direction/gap | middle | 3 | 3.00 | 67% | -0.222 |
| Lew Nichols III | direction/gap | right end | 1 | 9.00 | 100% | 0.477 |
| Lew Nichols III | direction/gap | right guard | 1 | 8.00 | 100% | 0.336 |
| Lew Nichols III | direction/gap | right tackle | 3 | 4.33 | 67% | 0.352 |

Week by week usage:

| player | pos | wk | opp | snap% | tgt | tgt share | rec-yds-TD | aDOT | car | car share | rush yds-TD | PPR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aaron Rodgers | QB | 1 | ATL | 100% | 0 | 0% | 0-0-0 | – | 3 | 14% | -3-0 | 12.5 |
| Aaron Rodgers | QB | 2 | NE | 96% | 0 | 0% | 0-0-0 | – | 1 | 4% | 5-0 | 4.0 |
| Aaron Rodgers | QB | 3 | CIN | 100% | 0 | 0% | 0-0-0 | – | 3 | 13% | 10-0 | 22.7 |
| Aaron Rodgers | QB | 4 | CLE | 100% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 22.0 |
| Aaron Rodgers | QB | 5 | IND | 97% | 0 | 0% | 0-0-0 | – | 1 | 5% | 6-0 | 22.0 |
| Aaron Rodgers | QB | 6 | TB | 100% | 0 | 0% | 0-0-0 | – | 1 | 5% | -1-0 | 16.0 |
| Aaron Rodgers | QB | 7 | NO | 100% | 0 | 0% | 0-0-0 | – | 3 | 10% | 6-0 | 13.1 |
| Aaron Rodgers | QB | 8 | CLE | 95% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 4.9 |
| Aaron Rodgers | QB | 10 | CIN | 82% | 0 | 0% | 0-0-0 | – | 2 | 9% | -1-0 | 15.6 |
| Aaron Rodgers | QB | 11 | PHI | 100% | 0 | 0% | 0-0-0 | – | 5 | 25% | 29-0 | 16.0 |
| Ben Skowronek | WR | 2 | NE | 21% | 1 | 3% | 1-2-0 | 1.0 | 0 | 0% | 0-0 | 1.2 |
| Ben Skowronek | WR | 3 | CIN | 18% | 1 | 3% | 1-23-1 | 23.0 | 0 | 0% | 0-0 | 9.3 |
| Ben Skowronek | WR | 4 | CLE | 11% | 2 | 5% | 1-7-0 | 2.5 | 0 | 0% | 0-0 | 1.7 |
| Ben Skowronek | WR | 10 | CIN | 16% | 1 | 3% | 1-0-0 | 0.0 | 0 | 0% | 0-0 | 1.0 |
| Ben Skowronek | WR | 11 | PHI | 24% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Brandon Johnson | WR | 8 | CLE | 17% | 1 | 5% | 1-9-0 | 6.0 | 0 | 0% | 0-0 | 1.9 |
| Brandon Smith | WR | 6 | TB | 52% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Brandon Smith | WR | 7 | NO | 45% | 2 | 7% | 2-24-0 | 9.0 | 0 | 0% | 0-0 | 4.4 |
| Brandon Smith | WR | 10 | CIN | 77% | 3 | 10% | 2-15-0 | 1.7 | 0 | 0% | 0-0 | 3.5 |
| DK Metcalf | WR | 1 | ATL | 96% | 10 | 27% | 4-40-0 | 20.4 | 0 | 0% | 0-0 | 8.0 |
| DK Metcalf | WR | 2 | NE | 97% | 9 | 24% | 4-27-0 | 6.9 | 0 | 0% | 0-0 | 6.7 |
| DK Metcalf | WR | 3 | CIN | 95% | 5 | 16% | 3-31-1 | 14.6 | 0 | 0% | 0-0 | 12.1 |
| DK Metcalf | WR | 4 | CLE | 97% | 9 | 23% | 5-115-0 | 17.2 | 0 | 0% | 0-0 | 16.5 |
| DK Metcalf | WR | 5 | IND | 92% | 4 | 13% | 3-12-0 | 3.8 | 1 | 5% | 11-0 | 5.3 |
| DK Metcalf | WR | 6 | TB | 95% | 15 | 34% | 11-93-0 | 7.9 | 0 | 0% | 0-0 | 20.3 |
| DK Metcalf | WR | 7 | NO | 92% | 6 | 21% | 2-56-0 | 18.3 | 0 | 0% | 0-0 | 7.6 |
| DK Metcalf | WR | 8 | CLE | 92% | 6 | 27% | 1-4-0 | 12.0 | 0 | 0% | 0-0 | 1.4 |
| DK Metcalf | WR | 10 | CIN | 82% | 6 | 21% | 2-54-1 | 25.5 | 0 | 0% | 0-0 | 15.4 |
| DK Metcalf | WR | 11 | PHI | 62% | 4 | 9% | 1-2-0 | 12.5 | 0 | 0% | 0-0 | 1.2 |
| DK Metcalf | WR | 12 | DEN | 79% | 4 | 31% | 3-36-1 | 11.5 | 0 | 0% | 0-0 | 12.6 |
| DK Metcalf | WR | 13 | HOU | 92% | 7 | 25% | 4-59-0 | 10.0 | 0 | 0% | 0-0 | 9.9 |
| DK Metcalf | WR | 14 | JAX | 95% | 6 | 23% | 3-91-0 | 16.8 | 0 | 0% | 0-0 | 12.1 |
| DK Metcalf | WR | 15 | BAL | 90% | 7 | 19% | 6-67-0 | 9.3 | 0 | 0% | 0-0 | 12.7 |
| DK Metcalf | WR | 16 | CAR | 93% | 11 | 33% | 4-47-0 | 14.6 | 0 | 0% | 0-0 | 8.7 |
| Darnell Washington | TE | 1 | ATL | 64% | 2 | 5% | 2-18-0 | 3.0 | 0 | 0% | 0-0 | 3.8 |
| Darnell Washington | TE | 2 | NE | 53% | 2 | 5% | 1-7-0 | 2.0 | 0 | 0% | 0-0 | 1.7 |
| Darnell Washington | TE | 3 | CIN | 76% | 4 | 13% | 3-67-0 | 4.0 | 0 | 0% | 0-0 | 9.7 |
| Darnell Washington | TE | 4 | CLE | 71% | 5 | 13% | 3-27-1 | 8.0 | 0 | 0% | 0-0 | 11.7 |
| Darnell Washington | TE | 5 | IND | 63% | 3 | 10% | 2-12-0 | 5.7 | 0 | 0% | 0-0 | 3.2 |
| Darnell Washington | TE | 6 | TB | 71% | 6 | 14% | 4-25-1 | 4.2 | 0 | 0% | 0-0 | 12.5 |
| Darnell Washington | TE | 7 | NO | 56% | 1 | 4% | 1-4-1 | 4.0 | 0 | 0% | 0-0 | 7.4 |
| Darnell Washington | TE | 8 | CLE | 63% | 5 | 23% | 3-94-0 | 7.8 | 0 | 0% | 0-0 | 12.4 |
| Darnell Washington | TE | 10 | CIN | 49% | 3 | 10% | 1-5-0 | 8.3 | 0 | 0% | 0-0 | 1.5 |
| Darnell Washington | TE | 11 | PHI | 58% | 3 | 7% | 3-22-0 | 1.3 | 0 | 0% | 0-0 | 5.2 |
| Darnell Washington | TE | 13 | HOU | 66% | 2 | 7% | 1-54-0 | 10.0 | 0 | 0% | 0-0 | 6.4 |
| Darnell Washington | TE | 14 | JAX | 54% | 2 | 8% | 1-6-0 | 3.0 | 0 | 0% | 0-0 | 1.6 |
| Darnell Washington | TE | 15 | BAL | 64% | 2 | 5% | 1-10-0 | 7.0 | 0 | 0% | 0-0 | 2.0 |
| Darnell Washington | TE | 16 | CAR | 70% | 3 | 9% | 3-29-0 | 1.3 | 0 | 0% | 0-0 | 5.9 |
| Drew Allar | QB | 16 | CAR | 17% | 0 | 0% | 0-0-0 | – | 1 | 4% | 3-1 | 6.8 |
| Germie Bernard | WR | 2 | NE | 79% | 8 | 22% | 4-35-0 | 8.8 | 0 | 0% | 0-0 | 7.5 |
| Germie Bernard | WR | 3 | CIN | 27% | 1 | 3% | 1-14-0 | 14.0 | 0 | 0% | 0-0 | 2.4 |
| Germie Bernard | WR | 4 | CLE | 40% | 2 | 5% | 2-11-0 | 4.5 | 0 | 0% | 0-0 | 3.1 |
| Germie Bernard | WR | 5 | IND | 92% | 9 | 30% | 6-80-0 | 6.0 | 1 | 5% | 4-0 | 14.4 |
| Germie Bernard | WR | 6 | TB | 94% | 12 | 27% | 11-87-1 | 1.8 | 0 | 0% | 0-0 | 25.7 |
| Germie Bernard | WR | 7 | NO | 91% | 5 | 18% | 3-27-0 | 8.4 | 0 | 0% | 0-0 | 5.7 |
| Germie Bernard | WR | 8 | CLE | 85% | 5 | 23% | 5-30-0 | 0.6 | 0 | 0% | 0-0 | 8.0 |
| Germie Bernard | WR | 10 | CIN | 95% | 3 | 10% | 0-0-0 | 22.7 | 1 | 4% | 10-0 | 1.0 |
| Germie Bernard | WR | 11 | PHI | 94% | 10 | 23% | 6-40-0 | 6.5 | 0 | 0% | 0-0 | 10.0 |
| Germie Bernard | WR | 12 | DEN | 77% | 2 | 15% | 1-58-0 | 18.0 | 0 | 0% | 0-0 | 6.8 |
| Germie Bernard | WR | 13 | HOU | 72% | 2 | 7% | 1-7-0 | 0.0 | 1 | 4% | -4-0 | 1.3 |
| Germie Bernard | WR | 14 | JAX | 89% | 4 | 15% | 3-26-0 | 7.0 | 0 | 0% | 0-0 | 5.6 |
| Germie Bernard | WR | 15 | BAL | 84% | 9 | 24% | 6-46-0 | 8.8 | 0 | 0% | 0-0 | 10.6 |
| Germie Bernard | WR | 16 | CAR | 90% | 6 | 18% | 3-53-0 | 10.2 | 0 | 0% | 0-0 | 8.3 |
| Jaylen Warren | RB | 1 | ATL | 37% | 6 | 16% | 5-27-0 | -1.0 | 10 | 48% | 46-0 | 10.3 |
| Jaylen Warren | RB | 2 | NE | 71% | 4 | 11% | 2-34-0 | -2.8 | 11 | 48% | 43-0 | 9.7 |
| Jaylen Warren | RB | 3 | CIN | 90% | 4 | 13% | 3-49-0 | -0.5 | 17 | 74% | 127-0 | 20.6 |
| Jaylen Warren | RB | 4 | CLE | 97% | 6 | 15% | 3-33-0 | 0.7 | 17 | 89% | 93-0 | 15.6 |
| Jaylen Warren | RB | 5 | IND | 87% | 6 | 20% | 6-87-1 | -3.8 | 15 | 68% | 101-1 | 36.8 |
| Jaylen Warren | RB | 6 | TB | 75% | 4 | 9% | 2-28-0 | 1.0 | 14 | 64% | 50-0 | 9.8 |
| Jaylen Warren | RB | 7 | NO | 62% | 4 | 14% | 3-36-0 | -1.8 | 18 | 60% | 101-0 | 16.7 |
| Jaylen Warren | RB | 8 | CLE | 58% | 2 | 9% | 1-0-0 | 2.5 | 17 | 52% | 143-1 | 21.3 |
| Jaylen Warren | RB | 10 | CIN | 38% | 6 | 21% | 5-26-0 | -4.7 | 7 | 30% | 15-0 | 9.1 |
| Jaylen Warren | RB | 11 | PHI | 68% | 3 | 7% | 2-1-0 | -2.7 | 9 | 45% | 28-0 | 4.9 |
| Jaylen Warren | RB | 12 | DEN | 67% | 2 | 15% | 1-0-0 | -1.5 | 20 | 65% | 46-0 | 5.6 |
| Jaylen Warren | RB | 13 | HOU | 79% | 3 | 11% | 3-24-0 | -0.3 | 18 | 64% | 63-0 | 11.7 |
| Jaylen Warren | RB | 14 | JAX | 54% | 5 | 19% | 3-22-0 | -3.0 | 13 | 62% | 42-0 | 9.4 |
| Jaylen Warren | RB | 15 | BAL | 57% | 2 | 5% | 2-10-0 | -3.0 | 13 | 38% | 19-0 | 4.9 |
| Jaylen Warren | RB | 16 | CAR | 50% | 1 | 3% | 1-8-0 | -3.0 | 13 | 54% | 23-0 | 4.1 |
| Lew Nichols III | RB | 3 | CIN | 5% | 0 | 0% | 0-0-0 | – | 1 | 4% | 0-0 | 0.0 |
| Lew Nichols III | RB | 4 | CLE | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 5 | IND | 13% | 0 | 0% | 0-0-0 | – | 1 | 5% | 6-0 | 0.6 |
| Lew Nichols III | RB | 6 | TB | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 7 | NO | 5% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 10 | CIN | 15% | 1 | 3% | 1-2-0 | -6.0 | 6 | 26% | 43-0 | 5.5 |
| Lew Nichols III | RB | 11 | PHI | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 12 | DEN | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 13 | HOU | 13% | 0 | 0% | 0-0-0 | – | 2 | 7% | 3-0 | 0.3 |
| Lew Nichols III | RB | 14 | JAX | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 15 | BAL | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Lew Nichols III | RB | 16 | CAR | 2% | 0 | 0% | 0-0-0 | – | 1 | 4% | 4-0 | 0.4 |
| Mason Rudolph | QB | 2 | NE | 4% | 0 | 0% | 0-0-0 | – | 1 | 4% | 3-0 | 0.3 |
| Mason Rudolph | QB | 5 | IND | 3% | 0 | 0% | 0-0-0 | – | 2 | 9% | -2-0 | -0.2 |
| Mason Rudolph | QB | 10 | CIN | 18% | 0 | 0% | 0-0-0 | – | 1 | 4% | 9-0 | 1.0 |
| Mason Rudolph | QB | 12 | DEN | 100% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 9.7 |
| Mason Rudolph | QB | 13 | HOU | 100% | 0 | 0% | 0-0-0 | – | 5 | 18% | 2-0 | 13.6 |
| Mason Rudolph | QB | 14 | JAX | 100% | 0 | 0% | 0-0-0 | – | 2 | 10% | 6-0 | 7.8 |
| Mason Rudolph | QB | 15 | BAL | 100% | 0 | 0% | 0-0-0 | – | 6 | 18% | 19-1 | 16.3 |
| Max Hurleman | WR | 11 | PHI | 31% | 7 | 16% | 6-61-1 | 10.6 | 0 | 0% | 0-0 | 18.1 |
| Max Hurleman | WR | 12 | DEN | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Max Hurleman | WR | 13 | HOU | 18% | 3 | 11% | 2-56-0 | 18.3 | 0 | 0% | 0-0 | 7.6 |
| Max Hurleman | WR | 14 | JAX | 14% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Max Hurleman | WR | 15 | BAL | 9% | 2 | 5% | 1-11-0 | 11.5 | 0 | 0% | 0-0 | 2.1 |
| Max Hurleman | WR | 16 | CAR | 23% | 2 | 6% | 1-8-0 | 10.0 | 0 | 0% | 0-0 | 1.8 |
| Michael Pittman | WR | 1 | ATL | 88% | 3 | 8% | 3-58-0 | 11.0 | 0 | 0% | 0-0 | 8.8 |
| Michael Pittman | WR | 3 | CIN | 73% | 5 | 16% | 2-16-0 | 8.0 | 0 | 0% | 0-0 | 3.6 |
| Michael Pittman | WR | 4 | CLE | 72% | 4 | 10% | 2-15-0 | 10.0 | 0 | 0% | 0-0 | 3.5 |
| Michael Pittman | WR | 12 | DEN | 38% | 2 | 15% | 1-7-0 | 16.5 | 0 | 0% | 0-0 | 1.7 |
| Michael Pittman | WR | 13 | HOU | 26% | 2 | 7% | 2-29-0 | 11.5 | 0 | 0% | 0-0 | 4.9 |
| Michael Pittman | WR | 14 | JAX | 51% | 1 | 4% | 1-7-0 | 7.0 | 0 | 0% | 0-0 | 1.7 |
| Michael Pittman | WR | 15 | BAL | 28% | 3 | 8% | 1-(-1)-0 | 6.0 | 0 | 0% | 0-0 | 0.9 |
| Michael Pittman | WR | 16 | CAR | 32% | 1 | 3% | 1-4-0 | 4.0 | 0 | 0% | 0-0 | 1.4 |
| Pat Freiermuth | TE | 1 | ATL | 73% | 5 | 14% | 5-46-1 | 4.2 | 0 | 0% | 0-0 | 15.6 |
| Pat Freiermuth | TE | 2 | NE | 66% | 5 | 14% | 4-32-0 | 9.4 | 1 | 4% | 2-0 | 7.4 |
| Pat Freiermuth | TE | 3 | CIN | 60% | 4 | 13% | 2-30-0 | 12.5 | 1 | 4% | 1-0 | 5.1 |
| Pat Freiermuth | TE | 4 | CLE | 75% | 5 | 13% | 3-17-1 | 7.4 | 0 | 0% | 0-0 | 10.7 |
| Pat Freiermuth | TE | 5 | IND | 68% | 7 | 23% | 5-44-2 | 10.4 | 1 | 5% | 1-0 | 21.5 |
| Pat Freiermuth | TE | 6 | TB | 72% | 3 | 7% | 2-11-0 | 5.0 | 0 | 0% | 0-0 | 3.1 |
| Pat Freiermuth | TE | 7 | NO | 53% | 4 | 14% | 2-20-0 | 8.2 | 0 | 0% | 0-0 | 4.0 |
| Pat Freiermuth | TE | 8 | CLE | 53% | 2 | 9% | 2-35-0 | 11.5 | 1 | 3% | 1-1 | 11.6 |
| Pat Freiermuth | TE | 10 | CIN | 54% | 3 | 10% | 2-35-1 | 10.7 | 0 | 0% | 0-0 | 11.5 |
| Pat Freiermuth | TE | 11 | PHI | 58% | 5 | 12% | 5-39-0 | 3.6 | 1 | 5% | 1-0 | 9.0 |
| Pat Freiermuth | TE | 12 | DEN | 75% | 1 | 8% | 1-1-0 | -3.0 | 0 | 0% | 0-0 | 1.1 |
| Pat Freiermuth | TE | 13 | HOU | 75% | 6 | 21% | 4-28-1 | 2.2 | 0 | 0% | 0-0 | 12.8 |
| Pat Freiermuth | TE | 14 | JAX | 79% | 4 | 15% | 4-52-0 | 9.8 | 0 | 0% | 0-0 | 9.2 |
| Pat Freiermuth | TE | 15 | BAL | 69% | 5 | 14% | 5-42-0 | 2.8 | 3 | 9% | 2-0 | 9.4 |
| Rico Dowdle | RB | 1 | ATL | 58% | 5 | 14% | 2-6-0 | 0.8 | 8 | 38% | 15-0 | 4.1 |
| Rico Dowdle | RB | 2 | NE | 26% | 2 | 5% | 2-22-0 | 1.0 | 7 | 30% | 22-0 | 6.4 |
| Rico Dowdle | RB | 6 | TB | 27% | 4 | 9% | 3-9-0 | -2.8 | 7 | 32% | 40-0 | 7.9 |
| Rico Dowdle | RB | 7 | NO | 44% | 6 | 21% | 6-45-0 | -1.0 | 9 | 30% | 41-0 | 14.6 |
| Rico Dowdle | RB | 8 | CLE | 47% | 0 | 0% | 0-0-0 | – | 15 | 45% | 56-1 | 11.6 |
| Rico Dowdle | RB | 10 | CIN | 49% | 2 | 7% | 2-8-0 | -4.0 | 5 | 22% | 26-0 | 5.4 |
| Rico Dowdle | RB | 11 | PHI | 32% | 5 | 12% | 4-19-0 | -3.2 | 5 | 25% | 15-0 | 7.4 |
| Rico Dowdle | RB | 12 | DEN | 38% | 1 | 8% | 1-3-0 | 0.0 | 11 | 35% | 71-0 | 6.4 |
| Rico Dowdle | RB | 13 | HOU | 11% | 1 | 4% | 1-(-7)-0 | -8.0 | 2 | 7% | 0-0 | 0.3 |
| Rico Dowdle | RB | 14 | JAX | 46% | 3 | 12% | 3-7-0 | -2.7 | 6 | 29% | 8-0 | 4.5 |
| Rico Dowdle | RB | 15 | BAL | 43% | 4 | 11% | 3-20-0 | -0.8 | 12 | 35% | 38-0 | 6.8 |
| Rico Dowdle | RB | 16 | CAR | 50% | 4 | 12% | 1-11-0 | 0.8 | 7 | 29% | 20-0 | 4.1 |
| Riley Nowakowski | RB | 1 | ATL | 12% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 5 | IND | 8% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 6 | TB | 1% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 8 | CLE | 12% | 1 | 5% | 0-0-0 | 2.0 | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 11 | PHI | 4% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 12 | DEN | 19% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 14 | JAX | 7% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Riley Nowakowski | RB | 16 | CAR | 13% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Robert Tonyan | TE | 3 | CIN | 6% | 1 | 3% | 1-2-0 | 0.0 | 0 | 0% | 0-0 | 1.2 |
| Robert Tonyan | TE | 10 | CIN | 15% | 1 | 3% | 0-0-0 | 13.0 | 0 | 0% | 0-0 | 0.0 |
| Robert Tonyan | TE | 13 | HOU | 16% | 1 | 4% | 1-5-0 | 2.0 | 0 | 0% | 0-0 | 1.5 |
| Robert Tonyan | TE | 15 | BAL | 11% | 1 | 3% | 1-4-0 | 3.0 | 0 | 0% | 0-0 | 1.4 |
| Robert Tonyan | TE | 16 | CAR | 37% | 2 | 6% | 0-0-0 | 16.5 | 0 | 0% | 0-0 | 0.0 |
| Roman Wilson | WR | 1 | ATL | 55% | 6 | 16% | 3-26-0 | 21.0 | 0 | 0% | 0-0 | 5.6 |
| Roman Wilson | WR | 2 | NE | 79% | 6 | 16% | 5-28-0 | 3.5 | 0 | 0% | 0-0 | 7.8 |
| Roman Wilson | WR | 3 | CIN | 39% | 6 | 19% | 3-60-1 | 16.7 | 0 | 0% | 0-0 | 15.0 |
| Roman Wilson | WR | 4 | CLE | 31% | 6 | 15% | 3-74-1 | 20.2 | 0 | 0% | 0-0 | 16.4 |
| Roman Wilson | WR | 5 | IND | 33% | 1 | 3% | 0-0-0 | 13.0 | 0 | 0% | 0-0 | 0.0 |
| Roman Wilson | WR | 11 | PHI | 69% | 6 | 14% | 3-43-0 | 15.2 | 0 | 0% | 0-0 | 7.3 |
| Roman Wilson | WR | 12 | DEN | 10% | 1 | 8% | 1-37-0 | 36.0 | 0 | 0% | 0-0 | 4.7 |
| Roman Wilson | WR | 13 | HOU | 7% | 1 | 4% | 1-31-0 | 31.0 | 0 | 0% | 0-0 | 4.1 |
| Roman Wilson | WR | 14 | JAX | 4% | 1 | 4% | 1-20-0 | 20.0 | 0 | 0% | 0-0 | 3.0 |
| Roman Wilson | WR | 15 | BAL | 36% | 2 | 5% | 0-0-0 | 29.0 | 0 | 0% | 0-0 | 0.0 |
| Roman Wilson | WR | 16 | CAR | 40% | 3 | 9% | 2-18-0 | 7.0 | 0 | 0% | 0-0 | 3.8 |
| Travis Homer | RB | 2 | NE | 3% | 0 | 0% | 0-0-0 | – | 2 | 9% | 16-0 | 1.6 |
| Travis Homer | RB | 3 | CIN | 5% | 0 | 0% | 0-0-0 | – | 1 | 4% | 0-0 | 0.0 |
| Travis Homer | RB | 4 | CLE | 3% | 0 | 0% | 0-0-0 | – | 2 | 11% | -1-0 | -0.1 |
| Travis Homer | RB | 6 | TB | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Travis Homer | RB | 7 | NO | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Travis Homer | RB | 10 | CIN | 3% | 0 | 0% | 0-0-0 | – | 1 | 4% | 0-0 | 0.0 |
| Will Howard | QB | 16 | CAR | 83% | 0 | 0% | 0-0-0 | – | 2 | 8% | 0-0 | -3.4 |

Game by game, 2026: gained (expected vs that defense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | ATL | 18 | 3.39 (4.23) | 28% (42%) | -0.20 (-0.05) | 43 | -0.26 (0.10) | 5.39 (7.16) |
| 2 | NE | 21 | 3.95 (4.06) | 33% (42%) | -0.05 (-0.04) | 46 | -0.39 (0.09) | 4.67 (7.54) |
| 3 | CIN | 20 | 6.40 (4.25) | 45% (42%) | 0.12 (-0.03) | 36 | 0.18 (0.08) | 8.85 (7.76) |
| 4 | CLE | 20 | 4.70 (4.20) | 55% (41%) | 0.10 (-0.09) | 46 | 0.05 (-0.01) | 7.29 (6.56) |
| 5 | IND | 19 | 6.47 (5.00) | 58% (47%) | 0.37 (0.01) | 33 | 0.14 (0.04) | 7.58 (7.88) |
| 6 | TB | 21 | 4.29 (3.98) | 43% (38%) | -0.01 (-0.03) | 52 | -0.18 (-0.07) | 5.38 (7.32) |
| 7 | NO | 27 | 5.26 (4.33) | 44% (45%) | 0.11 (0.02) | 34 | 0.12 (0.01) | 7.07 (7.71) |
| 8 | CLE | 33 | 6.06 (4.20) | 55% (41%) | 0.26 (-0.09) | 25 | -0.04 (-0.01) | 7.17 (6.56) |
| 10 | CIN | 21 | 4.48 (4.25) | 52% (42%) | 0.08 (-0.03) | 37 | -0.00 (0.08) | 4.39 (7.76) |
| 11 | PHI | 17 | 3.12 (4.07) | 29% (43%) | -0.13 (0.01) | 52 | -0.13 (0.13) | 5.16 (7.50) |
| 12 | DEN | 31 | 3.77 (4.20) | 23% (38%) | -0.33 (-0.01) | 16 | 0.19 (-0.03) | 9.47 (6.42) |
| 13 | HOU | 25 | 2.68 (4.13) | 40% (42%) | -0.14 (-0.02) | 29 | 0.32 (-0.03) | 9.86 (7.02) |
| 14 | JAX | 20 | 2.50 (3.73) | 35% (38%) | -0.35 (-0.15) | 33 | -0.26 (-0.07) | 7.97 (6.84) |
| 15 | BAL | 30 | 2.00 (3.57) | 37% (45%) | -0.23 (-0.03) | 47 | -0.10 (0.07) | 4.86 (7.56) |
| 16 | CAR | 22 | 2.18 (4.73) | 32% (44%) | -0.24 (0.03) | 36 | -0.49 (0.07) | 5.24 (6.96) |
