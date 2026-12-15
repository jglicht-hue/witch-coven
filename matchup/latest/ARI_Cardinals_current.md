# ARI Arizona Cardinals — Matchup Witch data, 2026 (current)

Source: nflverse (play-by-play, NGS participation, FTN charting, player stats, snap counts). Built 2026-12-15 14:53 UTC. Regular season only.
- 2026: weeks 1–14, 208 games, last game 2026-12-14; NGS participation NO (route, man/zone, coverage, pressure unavailable)

## 2026 DEFENSE — ARI Arizona Cardinals (13 games)

Flags, 2026 (leads to test, not verdicts; rank 1 = best D, among teams with enough plays; see README):

Weak (bottom ~15%):
- pass D, EPA/dropback: 0.216 (lg 0.044; 31/32)
- PPR/tgt, RB screen: 2.63 (lg 1.60; 31/32; n=17)
- PPR/tgt, TE: 2.09 (lg 1.77; 31/32; n=92)
- pass EPA/att, short middle: +0.37 (lg +0.05; 31/32; n=39)
- pass EPA/att, int right: +0.49 (lg +0.25; 29/32; n=30)
- pass EPA/att, int left: +0.53 (lg +0.25; 28/32; n=29)
- PPR/g allowed, TE: 15.6 (lg 13.1; 28/32)
- pass EPA/att, deep right: +0.79 (lg +0.37; 28/32; n=19)

Strong (top ~15%):
- rush EPA, runs, right guard: -0.209 (lg -0.040; 2/32; n=16)
- rush EPA, runs, left end: -0.286 (lg 0.018; 5/32; n=28)

Throw funnel (opp. QBs' share of att here vs their usual; % change; listed when chance would produce a shift this big less than 5% of the time):
- int middle: 11% vs 6% (+86.1%; 380 att)

Fantasy points allowed (PPR, nflverse scoring incl. rushing, fumbles, 2-pt). Rank 1 = fewest allowed.

| pos | PPR total | PPR/game | rank |
|---|---|---|---|
| QB | 249.5 | 19.2 | 26 |
| RB | 301.6 | 23.2 | 23 |
| WR | 416.6 | 32.0 | 17 |
| TE | 202.7 | 15.6 | 28 |

Unit stats (rank 1 = best defense):

| stat | value | rank |
|---|---|---|
| EPA/dropback | 0.216 | 31 |
| YPA | 7.74 | 25 |
| Comp % | 64% | 20 |
| 20+ yd completions/game | 2.77 | 13 |
| Sack rate | 6% | 22 |
| Pressure rate (NGS) | – | – |
| Blitz rate (FTN: 1+ blitzer) | 33% | – |
| Man coverage rate (NGS) | – | – |
| EPA/rush (designed runs) | -0.035 | 13 |
| YPC | 4.01 | 13 |
| Rush success rate | 45% | 25 |
| Stuff rate (≤0 yds) | 16% | 24 |
| 10+ yd runs/game | 2.38 | 16 |
| 20+ yd runs/game | 0.23 | – |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing offense's adjusted rating from its other games; diff = allowed − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best defense; thin = games where that rating rests on under 100 plays; method in README):

| stat | allowed | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 4.01 | 4.33 | -0.32 | 3.78 | 10/32 | 13 | 0 |
| Run success rate | 44.9% | 44.2% | +1.5% | 43.1% | 18/32 | 13 | 0 |
| EPA/rush | -0.035 | -0.013 | -0.021 | -0.054 | 10/32 | 13 | 0 |
| EPA/dropback | 0.216 | 0.070 | +0.145 | 0.189 | 30/32 | 13 | 0 |
| YPA | 7.74 | 7.37 | +0.37 | 7.55 | 22/32 | 13 | 0 |
| Sack rate | 5.7% | 6.4% | −11.9% | 5.8% | 22/32 | 13 | 0 |

QB rushing allowed (runs + scrambles): 28 car, 204 yds, 3 TD; 15.7 yds/g (rank 12/32; lg 16.8); scramble rate 4% (lg 5%)

Passing allowed by throw (rank by EPA/att among teams with ≥8 att; share = opp. QBs' share of att here, usual = their share in other games):

| cell | att | comp | YPA | TD | INT | EPA | rank | share | usual |
|---|---|---|---|---|---|---|---|---|---|
| short left | 99 | 69% | 6.93 | 3 | 2 | 0.10 | 23/32 | 26% | 26% |
| short middle | 39 | 77% | 5.13 | 6 | 0 | 0.37 | 31/32 | 10% | 12% |
| short right | 99 | 75% | 4.86 | 5 | 0 | 0.06 | 23/32 | 26% | 29% |
| int left | 29 | 62% | 11.83 | 1 | 0 | 0.53 | 28/32 | 8% | 8% |
| int middle | 40 | 60% | 10.12 | 3 | 3 | 0.42 | 13/32 | 11% | 6% |
| int right | 30 | 57% | 10.60 | 3 | 1 | 0.49 | 29/32 | 8% | 7% |
| deep left | 19 | 26% | 8.00 | 0 | 0 | 0.26 | 12/32 | 5% | 4% |
| deep middle | 7 | 57% | 13.00 | 3 | 0 | 1.43 | – | 2% | 3% |
| deep right | 19 | 37% | 15.16 | 3 | 1 | 0.79 | 28/32 | 5% | 5% |

Targets allowed by receiver position:

| pos | tgt | catch | YPT | TD | PPR/tgt |
|---|---|---|---|---|---|
| RB | 70 | 66% | 5.84 | 2 | 1.41 |
| WR | 208 | 64% | 8.81 | 15 | 1.95 |
| TE | 92 | 74% | 6.99 | 10 | 2.09 |

Run defense by bucket (box count from FTN charting):

| type | bucket | rushes | YPC | success | EPA/rush |
|---|---|---|---|---|---|
| box | 7 | 171 | 4.22 | 46% | 0.002 |
| box | 8+ | 34 | 2.32 | 44% | -0.214 |
| box | ≤6 | 156 | 4.15 | 44% | -0.037 |
| direction/gap | ? | 2 | 1.00 | 50% | -0.223 |
| direction/gap | left end | 28 | 3.29 | 39% | -0.286 |
| direction/gap | left guard | 21 | 4.90 | 33% | -0.123 |
| direction/gap | left tackle | 50 | 3.78 | 50% | -0.005 |
| direction/gap | middle | 170 | 3.99 | 49% | -0.005 |
| direction/gap | right end | 35 | 4.94 | 40% | 0.034 |
| direction/gap | right guard | 16 | 3.75 | 31% | -0.209 |
| direction/gap | right tackle | 39 | 3.85 | 41% | 0.046 |
| offense formation | shotgun | 95 | 4.31 | 48% | 0.007 |
| offense formation | under center | 266 | 3.91 | 44% | -0.050 |

RB targets allowed by route type:

| route | tgt | catch | YPT | PPR/tgt |
|---|---|---|---|---|
| (route n/a) | 53 | 58% | 4.38 | 1.02 |
| screen | 17 | 88% | 10.41 | 2.63 |

Week by week: top scorer at each position vs this defense (RB line = car-yds-TD rush, tgt, rec-yds-TD):

| wk | pos | opp | top player | line | PPR | pos total PPR |
|---|---|---|---|---|---|---|
| 1 | RB | LAC | Omarion Hampton | 12-43-1 rush, 0 tgt 0-0-0 rec | 8.3 | 9.2 |
| 2 | RB | SEA | Emanuel Wilson | 21-92-0 rush, 1 tgt 0-0-0 rec | 9.2 | 16.7 |
| 3 | RB | SF | Christian McCaffrey | 15-75-1 rush, 5 tgt 4-41-0 rec | 21.6 | 23.3 |
| 4 | RB | NYG | Cam Skattebo | 18-58-0 rush, 1 tgt 1-8-0 rec | 7.6 | 11.6 |
| 5 | RB | DET | Jahmyr Gibbs | 25-151-2 rush, 6 tgt 5-56-0 rec | 37.7 | 38.8 |
| 6 | RB | LA | Blake Corum | 9-42-0 rush, 2 tgt 2-18-1 rec | 14.0 | 23.7 |
| 7 | RB | DEN | RJ Harvey | 3-6-0 rush, 2 tgt 2-54-1 rec | 14.0 | 31.2 |
| 8 | RB | DAL | Javonte Williams | 24-56-0 rush, 2 tgt 1-1-0 rec | 6.7 | 12.0 |
| 9 | RB | SEA | Jadarian Price | 9-24-0 rush, 4 tgt 4-54-0 rec | 11.8 | 21.4 |
| 10 | RB | LA | Blake Corum | 17-100-1 rush, 4 tgt 3-19-0 rec | 20.9 | 34.2 |
| 11 | RB | KC | Emmett Johnson | 23-105-1 rush, 4 tgt 4-38-0 rec | 24.3 | 25.8 |
| 12 | RB | WAS | Jacory Croskey-Merritt | 12-14-2 rush, 4 tgt 2-3-0 rec | 15.7 | 24.2 |
| 13 | RB | PHI | Saquon Barkley | 13-100-2 rush, 1 tgt 1-8-0 rec | 23.8 | 29.5 |
| 1 | TE | LAC | David Njoku | 5 tgt, 5-58-0 | 10.8 | 16.0 |
| 2 | TE | SEA | AJ Barner | 1 tgt, 1-8-0 (+1-1 rush) | 7.9 | 10.6 |
| 3 | TE | SF | George Kittle | 7 tgt, 6-82-2 | 26.2 | 26.2 |
| 4 | TE | NYG | Isaiah Likely | 12 tgt, 7-66-0 | 13.6 | 21.7 |
| 5 | TE | DET | Sam LaPorta | 5 tgt, 5-88-1 | 19.8 | 21.9 |
| 6 | TE | LA | Colby Parkinson | 6 tgt, 5-31-1 | 14.1 | 18.3 |
| 7 | TE | DEN | Evan Engram | 3 tgt, 1-2-0 | 1.2 | 1.2 |
| 8 | TE | DAL | Brevyn Spann-Ford | 5 tgt, 4-31-0 | 7.1 | 7.1 |
| 9 | TE | SEA | AJ Barner | 4 tgt, 2-7-1 (+3-3 rush) | 15.0 | 15.0 |
| 10 | TE | LA | Tyler Higbee | 4 tgt, 3-17-1 | 10.7 | 22.7 |
| 11 | TE | KC | Travis Kelce | 7 tgt, 6-74-2 | 25.4 | 30.5 |
| 12 | TE | WAS | Chig Okonkwo | 7 tgt, 4-28-0 | 6.8 | 6.8 |
| 13 | TE | PHI | Eli Stowers | 4 tgt, 3-17-0 | 4.7 | 4.7 |
| 1 | WR | LAC | Ladd McConkey | 7 tgt, 5-82-1 | 19.2 | 27.9 |
| 2 | WR | SEA | Jaxon Smith-Njigba | 11 tgt, 9-155-3 | 42.5 | 53.4 |
| 3 | WR | SF | Deebo Samuel Sr. | 0 tgt, 0-80-1 (+2-14 rush) | 15.4 | 35.8 |
| 4 | WR | NYG | Malik Nabers | 7 tgt, 6-112-1 | 23.2 | 36.4 |
| 5 | WR | DET | Jameson Williams | 4 tgt, 2-47-2 | 18.7 | 31.6 |
| 6 | WR | LA | Puka Nacua | 7 tgt, 6-80-0 | 14.0 | 24.4 |
| 7 | WR | DEN | Jaylen Waddle | 7 tgt, 4-48-0 | 8.8 | 25.4 |
| 8 | WR | DAL | Ryan Flournoy | 4 tgt, 3-38-1 (+1-3 rush) | 13.1 | 32.7 |
| 9 | WR | SEA | Jaxon Smith-Njigba | 10 tgt, 7-51-0 | 12.1 | 22.5 |
| 10 | WR | LA | Xavier Smith | 2 tgt, 2-40-1 | 12.0 | 30.4 |
| 11 | WR | KC | Xavier Worthy | 4 tgt, 2-38-1 | 11.8 | 39.1 |
| 12 | WR | WAS | Stefon Diggs | 7 tgt, 7-66-0 | 13.6 | 23.6 |
| 13 | WR | PHI | DeVonta Smith | 8 tgt, 4-60-1 | 16.0 | 33.4 |

Week by week: QBs vs this defense (main QB = most attempts + sacks + carries; rush = car-yds-TD; pts = nflverse fantasy points: 4-pt pass TD, −2 INT, −2 fumble lost):

| wk | opp | QB | cmp/att | pass yds | pass TD | INT | sk | rush | FL | pts | other QBs | all-QB pts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | LAC | Justin Herbert | 17/27 | 209 | 1 | 1 | 3 | 5-29-0 | 0 | 13.3 | – | 13.3 |
| 2 | SEA | Drew Lock | 19/26 | 235 | 3 | 0 | 1 | 0-0-0 | 0 | 21.4 | – | 21.4 |
| 3 | SF | Brock Purdy | 15/27 | 297 | 4 | 0 | 0 | 2-34-0 | 0 | 31.3 | – | 31.3 |
| 4 | NYG | Jameis Winston | 18/29 | 250 | 3 | 2 | 4 | 0-0-0 | 0 | 18.0 | – | 18.0 |
| 5 | DET | Jared Goff | 19/30 | 271 | 3 | 0 | 3 | 1-1-1 | 0 | 28.9 | – | 28.9 |
| 6 | LA | Matthew Stafford | 25/33 | 222 | 2 | 0 | 3 | 0-0-0 | 0 | 16.9 | – | 16.9 |
| 7 | DEN | Bo Nix | 15/29 | 222 | 1 | 0 | 1 | 7-73-1 | 0 | 26.2 | – | 26.2 |
| 8 | DAL | Dak Prescott | 19/29 | 195 | 1 | 0 | 4 | 7-20-1 | 0 | 19.8 | – | 19.8 |
| 9 | SEA | Drew Lock | 19/28 | 175 | 1 | 0 | 0 | 5-16-0 | 0 | 12.6 | – | 12.6 |
| 10 | LA | Matthew Stafford | 18/26 | 249 | 3 | 1 | 2 | 2-(-2)-0 | 0 | 19.8 | – | 19.8 |
| 11 | KC | Patrick Mahomes | 27/39 | 324 | 3 | 0 | 1 | 0-0-0 | 0 | 25.0 | Justin Fields 0/1, 2 car, -0.2 pts | 24.8 |
| 12 | WAS | Jayden Daniels | 21/30 | 160 | 0 | 1 | 1 | 5-27-0 | 0 | 7.1 | Marcus Mariota 0/0, 3 car, -0.3 pts | 6.8 |
| 13 | PHI | Joe Milton III | 15/28 | 155 | 2 | 2 | 1 | 5-(-4)-0 | 0 | 9.8 | – | 9.8 |

Game by game, 2026: allowed (expected vs that offense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | LAC | 16 | 3.25 (3.94) | 38% (40%) | -0.22 (-0.11) | 35 | -0.12 (-0.10) | 7.74 (6.85) |
| 2 | SEA | 40 | 4.05 (3.94) | 42% (40%) | -0.12 (-0.10) | 27 | 0.50 (0.09) | 9.04 (8.22) |
| 3 | SF | 21 | 5.05 (4.82) | 52% (49%) | 0.04 (0.07) | 28 | 0.72 (0.32) | 11.00 (8.98) |
| 4 | NYG | 29 | 3.07 (3.82) | 34% (42%) | -0.24 (-0.05) | 34 | 0.07 (0.04) | 8.33 (6.92) |
| 5 | DET | 32 | 5.09 (4.68) | 50% (50%) | 0.16 (0.03) | 33 | 0.45 (0.17) | 9.03 (8.20) |
| 6 | LA | 20 | 4.60 (5.17) | 50% (48%) | -0.08 (0.06) | 37 | -0.10 (0.04) | 6.53 (7.03) |
| 7 | DEN | 22 | 4.14 (3.68) | 50% (41%) | -0.02 (-0.01) | 32 | 0.29 (0.03) | 7.66 (6.35) |
| 8 | DAL | 34 | 2.26 (4.35) | 38% (47%) | -0.20 (0.04) | 37 | 0.10 (0.19) | 6.72 (7.50) |
| 9 | SEA | 29 | 3.72 (3.94) | 41% (40%) | -0.07 (-0.10) | 29 | 0.22 (0.09) | 6.25 (8.22) |
| 10 | LA | 44 | 4.64 (5.17) | 55% (48%) | 0.10 (0.06) | 28 | 0.49 (0.04) | 9.58 (7.03) |
| 11 | KC | 29 | 4.14 (4.69) | 34% (47%) | -0.00 (0.05) | 40 | 0.45 (0.16) | 8.31 (7.82) |
| 12 | WAS | 22 | 2.55 (4.11) | 36% (43%) | -0.10 (-0.02) | 35 | -0.03 (-0.00) | 5.33 (6.96) |
| 13 | PHI | 23 | 5.57 (3.43) | 61% (35%) | 0.24 (-0.13) | 29 | -0.05 (-0.14) | 5.54 (5.79) |

## 2026 OFFENSE — ARI Arizona Cardinals

Usage concentrations (share well above league avg at his position):
- Josh Johnson (QB, 48 att): short right 40% (lg 29%)
- Gardner Minshew (QB, 50 att): short middle 18% (lg 13%); short right 40% (lg 29%); deep right 10% (lg 5%)
- Kendrick Bourne (WR, 38 tgt): short left 45% (avg 22%); short middle 26% (avg 10%)
- Simi Fehoko (WR, 17 tgt): int right 24% (avg 9%)
- Michael Wilson (WR, 88 tgt): int right 20% (avg 9%)
- Jalen Brooks (WR, 17 tgt): short middle 29% (avg 10%); deep right 18% (avg 8%)
- Elijah Higgins (TE, 24 tgt): short left 38% (avg 25%)
- Marvin Harrison Jr. (WR, 13 tgt): deep left 23% (avg 7%); int left 23% (avg 10%)
- Reggie Virgil (WR, 16 tgt): deep left 19% (avg 7%); deep right 19% (avg 8%)
- Harrison Wallace III (WR, 23 tgt): short left 39% (avg 22%); short right 39% (avg 23%)

Team passing context:

| stat | value |
|---|---|
| Dropbacks | 505 |
| EPA/dropback | -0.070 |
| Sack rate | 7% |
| Pressure rate faced (NGS) | – |
| EPA/db clean | – |
| EPA/db under pressure | – |
| Blitz rate faced (FTN) | 28% |
| EPA/db vs blitz | -0.176 |
| EPA/db vs no blitz | -0.029 |
| Pass rate over expected | −3.8% vs expected |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing defense's adjusted rating from its other games; diff = gained − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best offense; thin = games where that rating rests on under 100 plays; method in README):

| stat | gained | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 4.10 | 3.86 | +0.24 | 4.33 | 10/32 | 13 | 0 |
| Run success rate | 43.1% | 40.3% | +6.9% | 45.3% | 9/32 | 13 | 0 |
| EPA/rush | -0.025 | -0.049 | +0.024 | -0.009 | 14/32 | 13 | 0 |
| EPA/dropback | -0.070 | 0.022 | -0.093 | -0.049 | 26/32 | 13 | 0 |
| YPA | 6.20 | 6.82 | -0.62 | 6.57 | 24/32 | 13 | 0 |
| Sack rate | 7.1% | 6.5% | +9.5% | 7.1% | 20/32 | 13 | 0 |

QB throw map (share of att, EPA/att in parentheses; ≥40 att):

| QB | att | short left | short middle | short right | int left | int middle | int right | deep left | deep middle | deep right |
|---|---|---|---|---|---|---|---|---|---|---|
| Josh Johnson | 48 | 23% (-0.23) | 12% (-0.17) | 40% (-0.14) | 6% (-0.85) | 4% (-0.29) | 6% (-0.52) | 4% (0.51) | 0% | 4% (-0.59) |
| Jacoby Brissett | 303 | 27% (-0.09) | 15% (-0.08) | 29% (-0.00) | 5% (0.21) | 4% (0.82) | 10% (0.32) | 4% (-0.24) | 1% (0.32) | 5% (-0.40) |
| Gardner Minshew | 50 | 12% (0.79) | 18% (0.35) | 40% (-0.21) | 0% | 4% (2.21) | 10% (1.05) | 4% (0.03) | 2% (-1.20) | 10% (0.11) |
| league | 13495 | 26% (0.01) | 13% (0.05) | 29% (0.02) | 7% (0.25) | 6% (0.49) | 8% (0.25) | 4% (0.31) | 2% (0.48) | 5% (0.37) |

Player usage, season totals (RZ opps = carries + targets inside the 10 / 5):

| player | pos | G | snap% avg | tgt | tgt share | air yds share | aDOT | rec-yds-TD | YAC/rec | MOF tgt% | car | car share | rush yds-TD | RZ10 opps | RZ5 opps | PPR | PPR/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Trey McBride | TE | 13 | 89% | 126 | 29% | 24% | 6.5 | 96-820-7 | 3.0 | 21% | 1 | 0% | 4-0 | 14 | 5 | 218.4 | 16.8 |
| Tyler Allgeier | RB | 13 | 59% | 29 | 7% | -1% | -1.7 | 25-148-2 | 7.6 | 10% | 151 | 46% | 630-3 | 12 | 5 | 132.8 | 10.2 |
| Michael Wilson | WR | 9 | 88% | 88 | 20% | 28% | 10.8 | 51-546-2 | 2.8 | 11% | 3 | 1% | 28-0 | 14 | 10 | 120.7 | 13.4 |
| Jacoby Brissett | QB | 8 | 95% | 1 | 0% | 0% | 2.0 | 1-7-0 | 5.0 | 0% | 29 | 9% | 87-1 | 5 | 3 | 111.2 | 13.9 |
| Jeremiyah Love | RB | 6 | 43% | 14 | 3% | 0% | 0.6 | 11-36-1 | 2.7 | 21% | 76 | 23% | 268-1 | 7 | 3 | 53.4 | 8.9 |
| Kendrick Bourne | WR | 7 | 55% | 38 | 9% | 6% | 5.7 | 26-263-0 | 5.3 | 32% | 0 | 0% | 0-0 | 2 | 1 | 52.3 | 7.5 |
| Elijah Higgins | TE | 11 | 47% | 24 | 5% | 2% | 2.8 | 19-166-1 | 6.4 | 12% | 0 | 0% | 0-0 | 4 | 1 | 41.6 | 3.8 |
| Harrison Wallace III | WR | 4 | 38% | 23 | 5% | 3% | 4.8 | 18-209-0 | 7.8 | 8% | 0 | 0% | 0-0 | 1 | 1 | 38.9 | 9.7 |
| Bam Knight | RB | 8 | 23% | 12 | 3% | 2% | 4.5 | 7-53-0 | 6.7 | 25% | 48 | 15% | 276-0 | 6 | 2 | 37.9 | 4.7 |
| Reggie Virgil | WR | 4 | 25% | 16 | 4% | 8% | 17.8 | 5-168-2 | 19.4 | 25% | 0 | 0% | 0-0 | 2 | 0 | 33.8 | 8.4 |
| Kedon Slovis | QB | 2 | 59% | 0 | 0% | 0% | – | 0-0-0 | – | – | 4 | 1% | 19-0 | 0 | 0 | 28.2 | 14.1 |
| Gardner Minshew | QB | 2 | 71% | 0 | 0% | 0% | – | 0-0-0 | – | – | 1 | 0% | 4-0 | 1 | 0 | 26.6 | 13.3 |
| Simi Fehoko | WR | 11 | 36% | 17 | 4% | 7% | 13.2 | 8-95-1 | 2.8 | 29% | 3 | 1% | 7-0 | 1 | 1 | 24.2 | 2.2 |
| Marvin Harrison Jr. | WR | 4 | 74% | 13 | 3% | 6% | 15.5 | 5-85-1 | 1.6 | 23% | 0 | 0% | 0-0 | 2 | 1 | 19.5 | 4.9 |
| Teagan Quitoriano | TE | 2 | 22% | 3 | 1% | 1% | 6.3 | 3-23-2 | 1.3 | 33% | 0 | 0% | 0-0 | 1 | 1 | 17.3 | 8.7 |
| Jalen Brooks | WR | 6 | 27% | 17 | 4% | 7% | 14.8 | 5-81-0 | 5.2 | 41% | 0 | 0% | 0-0 | 2 | 0 | 13.1 | 2.2 |
| Devin Duvernay | WR | 12 | 11% | 7 | 2% | 1% | 6.1 | 6-57-0 | 4.3 | 29% | 0 | 0% | 0-0 | 0 | 0 | 11.7 | 1.0 |
| Josh Johnson | QB | 3 | 61% | 0 | 0% | 0% | – | 0-0-0 | – | – | 4 | 1% | 7-0 | 0 | 0 | 9.8 | 3.3 |
| Hunter Long | TE | 8 | 41% | 6 | 1% | 2% | 8.7 | 5-43-0 | 0.6 | 83% | 0 | 0% | 0-0 | 0 | 0 | 9.3 | 1.2 |
| Zay Jones | WR | 3 | 38% | 5 | 1% | 2% | 14.6 | 2-23-0 | 4.0 | 0% | 1 | 0% | 1-0 | 0 | 0 | 4.4 | 1.5 |
| Evan Hull | RB | 3 | 4% | 2 | 0% | -0% | -5.5 | 0-0-0 | – | 0% | 6 | 2% | 17-0 | 0 | 0 | 1.7 | 0.6 |
| Jerome Ford | RB | 1 | 6% | 0 | 0% | 0% | – | 0-0-0 | – | – | 3 | 1% | 9-0 | 0 | 0 | 0.9 | 0.9 |
| Carson Beck | QB | 1 | 100% | 0 | 0% | 0% | – | 0-0-0 | – | – | 1 | 0% | 1-0 | 0 | 0 | 0.4 | 0.4 |

Target depth mix (air yards):

| player | behind LOS | 0-9 | 10-19 | 20+ |
|---|---|---|---|---|
| Kendrick Bourne | 8% | 74% | 16% | 3% |
| Zay Jones | 0% | 40% | 40% | 20% |
| Devin Duvernay | 29% | 43% | 14% | 14% |
| Simi Fehoko | 0% | 41% | 41% | 18% |
| Hunter Long | 0% | 50% | 50% | 0% |
| Bam Knight | 17% | 67% | 8% | 8% |
| Tyler Allgeier | 69% | 31% | 0% | 0% |
| Trey McBride | 11% | 65% | 17% | 6% |
| Michael Wilson | 17% | 36% | 27% | 19% |
| Jalen Brooks | 6% | 41% | 24% | 29% |
| Elijah Higgins | 33% | 58% | 4% | 4% |
| Marvin Harrison Jr. | 8% | 23% | 38% | 31% |
| Jeremiyah Love | 36% | 64% | 0% | 0% |
| Reggie Virgil | 0% | 44% | 12% | 44% |
| Harrison Wallace III | 22% | 65% | 0% | 13% |

RB rushing by bucket (≥8 carries):

| RB | type | bucket | car | YPC | success | EPA/rush |
|---|---|---|---|---|---|---|
| Tyler Allgeier | formation | shotgun | 45 | 3.16 | 40% | -0.091 |
| Tyler Allgeier | formation | under center | 106 | 4.60 | 41% | 0.025 |
| Tyler Allgeier | box | 7 | 65 | 4.34 | 48% | 0.049 |
| Tyler Allgeier | box | 8+ | 11 | 2.09 | 18% | -0.283 |
| Tyler Allgeier | box | ≤6 | 75 | 4.33 | 37% | -0.020 |
| Tyler Allgeier | direction/gap | left end | 20 | 6.10 | 40% | 0.103 |
| Tyler Allgeier | direction/gap | left guard | 2 | 3.00 | 0% | -0.208 |
| Tyler Allgeier | direction/gap | left tackle | 32 | 4.62 | 53% | 0.073 |
| Tyler Allgeier | direction/gap | middle | 63 | 3.63 | 30% | -0.093 |
| Tyler Allgeier | direction/gap | right end | 10 | 4.60 | 60% | 0.160 |
| Tyler Allgeier | direction/gap | right guard | 9 | 2.56 | 33% | -0.191 |
| Tyler Allgeier | direction/gap | right tackle | 15 | 3.73 | 53% | 0.037 |
| Jeremiyah Love | formation | shotgun | 15 | 3.07 | 40% | -0.159 |
| Jeremiyah Love | formation | under center | 61 | 3.64 | 43% | -0.071 |
| Jeremiyah Love | box | 7 | 41 | 3.49 | 41% | -0.179 |
| Jeremiyah Love | box | ≤6 | 35 | 3.57 | 43% | 0.019 |
| Jeremiyah Love | direction/gap | left end | 11 | 5.82 | 55% | 0.383 |
| Jeremiyah Love | direction/gap | left guard | 10 | 3.30 | 40% | -0.132 |
| Jeremiyah Love | direction/gap | left tackle | 8 | 1.12 | 25% | -0.288 |
| Jeremiyah Love | direction/gap | middle | 23 | 2.39 | 30% | -0.368 |
| Jeremiyah Love | direction/gap | right end | 10 | 5.50 | 60% | 0.089 |
| Jeremiyah Love | direction/gap | right guard | 5 | 4.60 | 60% | 0.107 |
| Jeremiyah Love | direction/gap | right tackle | 9 | 3.22 | 44% | -0.028 |
| Bam Knight | formation | shotgun | 14 | 8.36 | 43% | 0.136 |
| Bam Knight | formation | under center | 34 | 4.68 | 44% | -0.129 |
| Bam Knight | box | 7 | 21 | 8.67 | 62% | 0.211 |
| Bam Knight | box | 8+ | 8 | 2.12 | 25% | -0.310 |
| Bam Knight | box | ≤6 | 19 | 4.05 | 32% | -0.232 |
| Bam Knight | direction/gap | left end | 8 | 9.00 | 62% | 0.273 |
| Bam Knight | direction/gap | left guard | 1 | 13.00 | 100% | 0.721 |
| Bam Knight | direction/gap | left tackle | 7 | 10.14 | 43% | 0.013 |
| Bam Knight | direction/gap | middle | 18 | 4.33 | 39% | -0.145 |
| Bam Knight | direction/gap | right end | 6 | 1.00 | 0% | -0.566 |
| Bam Knight | direction/gap | right guard | 3 | 3.00 | 67% | -0.054 |
| Bam Knight | direction/gap | right tackle | 5 | 5.40 | 60% | 0.141 |

Week by week usage:

| player | pos | wk | opp | snap% | tgt | tgt share | rec-yds-TD | aDOT | car | car share | rush yds-TD | PPR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bam Knight | RB | 2 | SEA | 6% | 0 | 0% | 0-0-0 | – | 2 | 12% | 24-0 | 2.4 |
| Bam Knight | RB | 5 | DET | 8% | 0 | 0% | 0-0-0 | – | 1 | 6% | 8-0 | 0.8 |
| Bam Knight | RB | 6 | LA | 44% | 2 | 6% | 2-18-0 | 3.0 | 15 | 43% | 80-0 | 11.8 |
| Bam Knight | RB | 7 | DEN | 53% | 5 | 11% | 3-15-0 | 2.6 | 7 | 29% | 48-0 | 9.3 |
| Bam Knight | RB | 8 | DAL | 22% | 2 | 5% | 1-10-0 | 4.5 | 3 | 11% | 8-0 | 0.8 |
| Bam Knight | RB | 10 | LA | 54% | 2 | 12% | 0-0-0 | 15.0 | 5 | 45% | 19-0 | 1.9 |
| Bam Knight | RB | 11 | KC | 46% | 1 | 3% | 1-10-0 | -4.0 | 7 | 33% | 35-0 | 5.5 |
| Bam Knight | RB | 12 | WAS | 19% | 0 | 0% | 0-0-0 | – | 8 | 24% | 54-0 | 5.4 |
| Carson Beck | QB | 10 | LA | 100% | 0 | 0% | 0-0-0 | – | 1 | 9% | 1-0 | 0.4 |
| Devin Duvernay | WR | 1 | LAC | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 2 | SEA | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 3 | SF | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 4 | NYG | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 5 | DET | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 6 | LA | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 7 | DEN | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 8 | DAL | 42% | 2 | 5% | 2-14-0 | 2.5 | 0 | 0% | 0-0 | 3.4 |
| Devin Duvernay | WR | 9 | SEA | 45% | 2 | 7% | 2-8-0 | 3.5 | 0 | 0% | 0-0 | 2.8 |
| Devin Duvernay | WR | 10 | LA | 29% | 3 | 18% | 2-35-0 | 10.3 | 0 | 0% | 0-0 | 5.5 |
| Devin Duvernay | WR | 11 | KC | 4% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Devin Duvernay | WR | 12 | WAS | 8% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Elijah Higgins | TE | 2 | SEA | 26% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Elijah Higgins | TE | 3 | SF | 40% | 3 | 6% | 3-20-0 | 2.7 | 0 | 0% | 0-0 | 5.0 |
| Elijah Higgins | TE | 4 | NYG | 36% | 2 | 6% | 2-19-1 | 1.0 | 0 | 0% | 0-0 | 9.9 |
| Elijah Higgins | TE | 5 | DET | 53% | 3 | 7% | 3-57-0 | 9.0 | 0 | 0% | 0-0 | 8.7 |
| Elijah Higgins | TE | 6 | LA | 44% | 3 | 9% | 3-28-0 | 0.7 | 0 | 0% | 0-0 | 5.8 |
| Elijah Higgins | TE | 7 | DEN | 48% | 3 | 7% | 3-17-0 | 1.0 | 0 | 0% | 0-0 | 4.7 |
| Elijah Higgins | TE | 8 | DAL | 32% | 4 | 10% | 2-10-0 | 1.5 | 0 | 0% | 0-0 | 3.0 |
| Elijah Higgins | TE | 9 | SEA | 66% | 2 | 7% | 2-11-0 | 2.0 | 0 | 0% | 0-0 | 3.1 |
| Elijah Higgins | TE | 11 | KC | 57% | 1 | 3% | 1-4-0 | -1.0 | 0 | 0% | 0-0 | 1.4 |
| Elijah Higgins | TE | 12 | WAS | 65% | 3 | 11% | 0-0-0 | 5.0 | 0 | 0% | 0-0 | 0.0 |
| Elijah Higgins | TE | 13 | PHI | 44% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Evan Hull | RB | 9 | SEA | 4% | 1 | 3% | 0-0-0 | -6.0 | 0 | 0% | 0-0 | 0.0 |
| Evan Hull | RB | 12 | WAS | 5% | 0 | 0% | 0-0-0 | – | 2 | 6% | 3-0 | 0.3 |
| Evan Hull | RB | 13 | PHI | 16% | 1 | 4% | 0-0-0 | -5.0 | 4 | 10% | 14-0 | 1.4 |
| Gardner Minshew | QB | 8 | DAL | 42% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 19.5 |
| Gardner Minshew | QB | 9 | SEA | 100% | 0 | 0% | 0-0-0 | – | 1 | 6% | 4-0 | 7.0 |
| Harrison Wallace III | WR | 10 | LA | 14% | 1 | 6% | 1-9-0 | 2.0 | 0 | 0% | 0-0 | 1.9 |
| Harrison Wallace III | WR | 11 | KC | 64% | 7 | 23% | 4-57-0 | 8.9 | 0 | 0% | 0-0 | 9.7 |
| Harrison Wallace III | WR | 12 | WAS | 33% | 5 | 19% | 3-29-0 | 1.0 | 0 | 0% | 0-0 | 5.9 |
| Harrison Wallace III | WR | 13 | PHI | 73% | 10 | 42% | 10-114-0 | 4.2 | 0 | 0% | 0-0 | 21.4 |
| Hunter Long | TE | 1 | LAC | 35% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Hunter Long | TE | 2 | SEA | 30% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Hunter Long | TE | 3 | SF | 34% | 1 | 2% | 1-5-0 | 5.0 | 0 | 0% | 0-0 | 1.5 |
| Hunter Long | TE | 4 | NYG | 30% | 1 | 3% | 1-10-0 | 9.0 | 0 | 0% | 0-0 | 2.0 |
| Hunter Long | TE | 10 | LA | 57% | 2 | 12% | 1-7-0 | 9.0 | 0 | 0% | 0-0 | 1.7 |
| Hunter Long | TE | 11 | KC | 41% | 1 | 3% | 1-11-0 | 10.0 | 0 | 0% | 0-0 | 2.1 |
| Hunter Long | TE | 12 | WAS | 63% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Hunter Long | TE | 13 | PHI | 37% | 1 | 4% | 1-10-0 | 10.0 | 0 | 0% | 0-0 | 2.0 |
| Jacoby Brissett | QB | 1 | LAC | 100% | 0 | 0% | 0-0-0 | – | 6 | 18% | 14-0 | 16.5 |
| Jacoby Brissett | QB | 2 | SEA | 100% | 0 | 0% | 0-0-0 | – | 1 | 6% | 7-0 | 6.5 |
| Jacoby Brissett | QB | 3 | SF | 100% | 0 | 0% | 0-0-0 | – | 4 | 15% | 4-1 | 25.6 |
| Jacoby Brissett | QB | 4 | NYG | 100% | 0 | 0% | 0-0-0 | – | 4 | 15% | 18-0 | 10.4 |
| Jacoby Brissett | QB | 5 | DET | 100% | 1 | 2% | 1-7-0 | 2.0 | 2 | 11% | 19-0 | 25.3 |
| Jacoby Brissett | QB | 6 | LA | 100% | 0 | 0% | 0-0-0 | – | 2 | 6% | 2-0 | 6.9 |
| Jacoby Brissett | QB | 7 | DEN | 100% | 0 | 0% | 0-0-0 | – | 7 | 29% | 16-0 | 16.5 |
| Jacoby Brissett | QB | 8 | DAL | 58% | 0 | 0% | 0-0-0 | – | 3 | 11% | 7-0 | 3.5 |
| Jalen Brooks | WR | 2 | SEA | 4% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Jalen Brooks | WR | 3 | SF | 5% | 1 | 2% | 0-0-0 | 12.0 | 0 | 0% | 0-0 | 0.0 |
| Jalen Brooks | WR | 4 | NYG | 5% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Jalen Brooks | WR | 5 | DET | 53% | 7 | 15% | 2-16-0 | 14.6 | 0 | 0% | 0-0 | 3.6 |
| Jalen Brooks | WR | 6 | LA | 53% | 3 | 9% | 2-30-0 | 11.3 | 0 | 0% | 0-0 | 5.0 |
| Jalen Brooks | WR | 7 | DEN | 64% | 6 | 14% | 1-35-0 | 17.3 | 0 | 0% | 0-0 | 4.5 |
| Jeremiyah Love | RB | 1 | LAC | 43% | 4 | 11% | 2-9-0 | 1.2 | 11 | 32% | 41-1 | 13.0 |
| Jeremiyah Love | RB | 2 | SEA | 40% | 3 | 12% | 3-16-0 | 0.0 | 9 | 53% | 29-0 | 7.5 |
| Jeremiyah Love | RB | 3 | SF | 64% | 5 | 10% | 5-19-1 | 1.8 | 21 | 78% | 90-0 | 21.9 |
| Jeremiyah Love | RB | 4 | NYG | 45% | 1 | 3% | 1-(-8)-0 | -7.0 | 14 | 54% | 63-0 | 6.5 |
| Jeremiyah Love | RB | 5 | DET | 49% | 1 | 2% | 0-0-0 | 1.0 | 12 | 67% | 22-0 | 2.2 |
| Jeremiyah Love | RB | 8 | DAL | 19% | 0 | 0% | 0-0-0 | – | 9 | 33% | 23-0 | 2.3 |
| Jerome Ford | RB | 13 | PHI | 6% | 0 | 0% | 0-0-0 | – | 3 | 8% | 9-0 | 0.9 |
| Josh Johnson | QB | 11 | KC | 100% | 0 | 0% | 0-0-0 | – | 2 | 10% | 5-0 | 10.7 |
| Josh Johnson | QB | 12 | WAS | 76% | 0 | 0% | 0-0-0 | – | 2 | 6% | 2-0 | -1.2 |
| Josh Johnson | QB | 13 | PHI | 6% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.2 |
| Kedon Slovis | QB | 12 | WAS | 24% | 0 | 0% | 0-0-0 | – | 1 | 3% | 9-0 | 6.8 |
| Kedon Slovis | QB | 13 | PHI | 94% | 0 | 0% | 0-0-0 | – | 3 | 8% | 10-0 | 21.4 |
| Kendrick Bourne | WR | 1 | LAC | 67% | 8 | 22% | 8-75-0 | 5.0 | 0 | 0% | 0-0 | 15.5 |
| Kendrick Bourne | WR | 2 | SEA | 60% | 3 | 12% | 2-11-0 | 3.3 | 0 | 0% | 0-0 | 3.1 |
| Kendrick Bourne | WR | 3 | SF | 55% | 3 | 6% | 2-22-0 | 2.0 | 0 | 0% | 0-0 | 4.2 |
| Kendrick Bourne | WR | 5 | DET | 49% | 8 | 17% | 5-70-0 | 9.0 | 0 | 0% | 0-0 | 12.0 |
| Kendrick Bourne | WR | 6 | LA | 57% | 8 | 24% | 5-47-0 | 3.9 | 0 | 0% | 0-0 | 9.7 |
| Kendrick Bourne | WR | 7 | DEN | 56% | 6 | 14% | 3-9-0 | 5.5 | 0 | 0% | 0-0 | 3.9 |
| Kendrick Bourne | WR | 8 | DAL | 31% | 2 | 5% | 1-29-0 | 11.5 | 0 | 0% | 0-0 | 3.9 |
| Marvin Harrison Jr. | WR | 1 | LAC | 79% | 3 | 8% | 1-33-0 | 23.7 | 0 | 0% | 0-0 | 4.3 |
| Marvin Harrison Jr. | WR | 2 | SEA | 74% | 1 | 4% | 0-0-0 | 3.0 | 0 | 0% | 0-0 | 0.0 |
| Marvin Harrison Jr. | WR | 3 | SF | 77% | 5 | 10% | 3-40-0 | 17.0 | 0 | 0% | 0-0 | 7.0 |
| Marvin Harrison Jr. | WR | 4 | NYG | 65% | 4 | 11% | 1-12-1 | 10.8 | 0 | 0% | 0-0 | 8.2 |
| Michael Wilson | WR | 1 | LAC | 85% | 7 | 19% | 5-56-0 | 11.9 | 0 | 0% | 0-0 | 10.6 |
| Michael Wilson | WR | 2 | SEA | 94% | 7 | 27% | 2-18-0 | 7.1 | 0 | 0% | 0-0 | 3.8 |
| Michael Wilson | WR | 3 | SF | 93% | 17 | 34% | 11-89-1 | 9.5 | 0 | 0% | 0-0 | 25.9 |
| Michael Wilson | WR | 4 | NYG | 94% | 13 | 37% | 7-95-0 | 9.5 | 0 | 0% | 0-0 | 16.5 |
| Michael Wilson | WR | 5 | DET | 84% | 7 | 15% | 4-30-0 | 14.4 | 0 | 0% | 0-0 | 7.3 |
| Michael Wilson | WR | 6 | LA | 92% | 7 | 21% | 4-32-0 | 12.3 | 0 | 0% | 0-0 | 7.2 |
| Michael Wilson | WR | 7 | DEN | 90% | 8 | 18% | 4-55-0 | 9.5 | 2 | 8% | 11-0 | 10.6 |
| Michael Wilson | WR | 8 | DAL | 79% | 15 | 37% | 8-111-1 | 16.0 | 1 | 4% | 17-0 | 26.8 |
| Michael Wilson | WR | 9 | SEA | 83% | 7 | 24% | 6-60-0 | 3.7 | 0 | 0% | 0-0 | 12.0 |
| Reggie Virgil | WR | 5 | DET | 18% | 5 | 11% | 2-29-0 | 12.6 | 0 | 0% | 0-0 | 4.9 |
| Reggie Virgil | WR | 8 | DAL | 47% | 2 | 5% | 0-0-0 | 18.5 | 0 | 0% | 0-0 | 0.0 |
| Reggie Virgil | WR | 9 | SEA | 34% | 4 | 14% | 1-25-0 | 23.2 | 0 | 0% | 0-0 | 3.5 |
| Reggie Virgil | WR | 13 | PHI | 66% | 5 | 21% | 2-114-2 | 18.2 | 0 | 0% | 0-0 | 25.4 |
| Simi Fehoko | WR | 1 | LAC | 8% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 3 | SF | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 4 | NYG | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 5 | DET | 4% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 6 | LA | 8% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 8 | DAL | 49% | 1 | 2% | 1-17-0 | 17.0 | 0 | 0% | 0-0 | 2.7 |
| Simi Fehoko | WR | 9 | SEA | 49% | 1 | 3% | 0-0-0 | 25.0 | 0 | 0% | 0-0 | 0.0 |
| Simi Fehoko | WR | 10 | LA | 74% | 2 | 12% | 1-21-0 | 20.0 | 0 | 0% | 0-0 | 3.1 |
| Simi Fehoko | WR | 11 | KC | 93% | 5 | 16% | 1-2-1 | 13.6 | 3 | 14% | 7-0 | 7.9 |
| Simi Fehoko | WR | 12 | WAS | 92% | 7 | 26% | 4-49-0 | 9.9 | 0 | 0% | 0-0 | 8.9 |
| Simi Fehoko | WR | 13 | PHI | 76% | 1 | 4% | 1-6-0 | 5.0 | 0 | 0% | 0-0 | 1.6 |
| Teagan Quitoriano | TE | 5 | DET | 41% | 2 | 4% | 2-15-2 | 7.5 | 0 | 0% | 0-0 | 15.5 |
| Teagan Quitoriano | TE | 9 | SEA | 36% | 1 | 3% | 1-8-0 | 4.0 | 0 | 0% | 0-0 | 1.8 |
| Trey McBride | TE | 1 | LAC | 80% | 13 | 35% | 9-95-1 | 6.8 | 0 | 0% | 0-0 | 24.5 |
| Trey McBride | TE | 2 | SEA | 88% | 10 | 38% | 8-41-1 | 3.6 | 0 | 0% | 0-0 | 18.1 |
| Trey McBride | TE | 3 | SF | 91% | 11 | 22% | 9-75-0 | 5.2 | 0 | 0% | 0-0 | 16.5 |
| Trey McBride | TE | 4 | NYG | 97% | 12 | 34% | 7-31-0 | 5.8 | 0 | 0% | 0-0 | 10.1 |
| Trey McBride | TE | 5 | DET | 90% | 10 | 22% | 9-66-1 | 7.5 | 0 | 0% | 0-0 | 21.6 |
| Trey McBride | TE | 6 | LA | 97% | 9 | 26% | 7-53-0 | 3.1 | 0 | 0% | 0-0 | 12.3 |
| Trey McBride | TE | 7 | DEN | 93% | 13 | 30% | 10-111-1 | 8.2 | 0 | 0% | 0-0 | 27.1 |
| Trey McBride | TE | 8 | DAL | 95% | 8 | 20% | 7-72-1 | 7.4 | 0 | 0% | 0-0 | 20.2 |
| Trey McBride | TE | 9 | SEA | 83% | 8 | 28% | 7-54-0 | 5.2 | 0 | 0% | 0-0 | 12.4 |
| Trey McBride | TE | 10 | LA | 83% | 5 | 29% | 5-37-0 | 4.6 | 0 | 0% | 0-0 | 8.7 |
| Trey McBride | TE | 11 | KC | 80% | 14 | 45% | 9-54-0 | 3.7 | 1 | 5% | 4-0 | 14.8 |
| Trey McBride | TE | 12 | WAS | 94% | 9 | 33% | 6-67-1 | 10.7 | 0 | 0% | 0-0 | 18.7 |
| Trey McBride | TE | 13 | PHI | 87% | 4 | 17% | 3-64-1 | 20.8 | 0 | 0% | 0-0 | 13.4 |
| Tyler Allgeier | RB | 1 | LAC | 59% | 2 | 5% | 2-9-0 | -2.5 | 17 | 50% | 61-0 | 9.0 |
| Tyler Allgeier | RB | 2 | SEA | 64% | 2 | 8% | 2-9-0 | -1.5 | 5 | 29% | 10-0 | 3.9 |
| Tyler Allgeier | RB | 3 | SF | 36% | 4 | 8% | 4-10-0 | -5.5 | 2 | 7% | -1-0 | 4.9 |
| Tyler Allgeier | RB | 4 | NYG | 55% | 2 | 6% | 2-7-0 | -3.0 | 8 | 31% | 42-1 | 12.9 |
| Tyler Allgeier | RB | 5 | DET | 44% | 2 | 4% | 2-9-0 | 4.5 | 3 | 17% | 7-0 | 3.6 |
| Tyler Allgeier | RB | 6 | LA | 56% | 2 | 6% | 1-10-0 | -1.5 | 18 | 51% | 38-0 | 5.8 |
| Tyler Allgeier | RB | 7 | DEN | 47% | 3 | 7% | 3-30-0 | -2.0 | 8 | 33% | 19-0 | 7.9 |
| Tyler Allgeier | RB | 8 | DAL | 59% | 5 | 12% | 5-44-1 | 0.4 | 11 | 41% | 147-1 | 36.1 |
| Tyler Allgeier | RB | 9 | SEA | 96% | 3 | 10% | 2-0-0 | -4.0 | 17 | 94% | 46-0 | 6.6 |
| Tyler Allgeier | RB | 10 | LA | 46% | 1 | 6% | 0-0-0 | 5.0 | 5 | 45% | 14-0 | 1.4 |
| Tyler Allgeier | RB | 11 | KC | 54% | 0 | 0% | 0-0-0 | – | 7 | 33% | 23-0 | 2.3 |
| Tyler Allgeier | RB | 12 | WAS | 76% | 1 | 4% | 1-13-1 | -1.0 | 21 | 62% | 83-0 | 16.6 |
| Tyler Allgeier | RB | 13 | PHI | 79% | 2 | 8% | 1-7-0 | -4.0 | 29 | 74% | 141-1 | 21.8 |
| Zay Jones | WR | 10 | LA | 20% | 1 | 6% | 0-0-0 | 41.0 | 0 | 0% | 0-0 | 0.0 |
| Zay Jones | WR | 11 | KC | 57% | 2 | 6% | 1-17-0 | 11.5 | 1 | 5% | 1-0 | 2.8 |
| Zay Jones | WR | 12 | WAS | 37% | 2 | 7% | 1-6-0 | 4.5 | 0 | 0% | 0-0 | 1.6 |

Game by game, 2026: gained (expected vs that defense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | LAC | 30 | 3.60 (4.13) | 37% (40%) | -0.03 (-0.00) | 39 | 0.24 (0.06) | 7.49 (7.64) |
| 2 | SEA | 16 | 3.94 (3.16) | 31% (36%) | -0.29 (-0.09) | 31 | -0.20 (-0.14) | 3.39 (5.36) |
| 3 | SF | 27 | 3.44 (3.65) | 59% (42%) | 0.07 (-0.09) | 53 | 0.17 (-0.03) | 5.49 (6.83) |
| 4 | NYG | 24 | 4.79 (4.44) | 46% (41%) | 0.11 (-0.05) | 39 | -0.39 (0.11) | 4.74 (7.07) |
| 5 | DET | 17 | 2.24 (3.82) | 29% (44%) | -0.21 (-0.01) | 53 | 0.10 (0.11) | 6.36 (7.00) |
| 6 | LA | 35 | 3.43 (3.61) | 43% (39%) | -0.06 (-0.11) | 35 | 0.00 (-0.06) | 6.23 (6.35) |
| 7 | DEN | 22 | 3.73 (4.16) | 32% (38%) | -0.08 (-0.05) | 53 | -0.09 (-0.05) | 5.67 (6.30) |
| 8 | DAL | 25 | 7.88 (5.00) | 36% (47%) | 0.21 (0.05) | 50 | 0.04 (0.23) | 7.14 (8.65) |
| 9 | SEA | 18 | 2.78 (3.16) | 33% (36%) | -0.14 (-0.09) | 33 | -0.16 (-0.14) | 5.53 (5.36) |
| 10 | LA | 10 | 3.30 (3.61) | 40% (39%) | -0.14 (-0.11) | 24 | -0.67 (-0.06) | 6.00 (6.35) |
| 11 | KC | 19 | 3.74 (3.69) | 47% (38%) | -0.11 (-0.06) | 36 | -0.13 (-0.05) | 5.00 (6.48) |
| 12 | WAS | 33 | 4.30 (3.48) | 55% (41%) | -0.05 (-0.07) | 29 | -0.36 (0.09) | 6.07 (7.17) |
| 13 | PHI | 37 | 4.59 (3.84) | 51% (41%) | 0.09 (-0.02) | 30 | 0.05 (0.13) | 12.60 (7.22) |
