# TB Tampa Bay Buccaneers — Matchup Witch data, 2026 (current)

Source: nflverse (play-by-play, NGS participation, FTN charting, player stats, snap counts). Built 2026-12-08 14:53 UTC. Regular season only.
- 2026: weeks 1–13, 193 games, last game 2026-12-07; NGS participation NO (route, man/zone, coverage, pressure unavailable)

## 2026 DEFENSE — TB Tampa Bay Buccaneers (12 games)

Flags, 2026 (leads to test, not verdicts; rank 1 = best D, among teams with enough plays; see README):

Weak (bottom ~15%):
- rush EPA, ≤6 box: 0.045 (lg -0.038; 30/32; n=100)
- rush EPA, runs, middle: 0.073 (lg -0.047; 29/32; n=76)
- rush EPA, runs, right end: 0.190 (lg 0.007; 29/32; n=35)
- rush EPA, runs, right tackle: 0.110 (lg -0.005; 29/32; n=24)

Strong (top ~15%):
- rush EPA, runs, left guard: -0.286 (lg -0.049; 1/32; n=28)
- rush EPA, runs, left end: -0.414 (lg 0.021; 1/32; n=22)
- PPR/g allowed, RB: 18.4 (lg 22.2; 3/32)
- rush EPA, 7 box: -0.134 (lg -0.033; 3/32; n=110)
- pass EPA/att, short right: -0.14 (lg +0.02; 3/32; n=109)
- pass EPA/att, int right: -0.24 (lg +0.26; 3/32; n=31)
- pass D, 20+ yd completions/game: 2.33 (lg 2.97; 4/32)
- PPR/tgt, RB: 1.26 (lg 1.53; 4/32; n=64)
- PPR/g allowed, QB: 12.6 (lg 16.3; 5/32)
- pass EPA/att, int middle: +0.18 (lg +0.49; 5/32; n=20)

Throw funnel (opp. QBs' share of att here vs their usual; % change; listed when chance would produce a shift this big less than 5% of the time):
- deep right: 3% vs 5% (−52.7%; 386 att)

Fantasy points allowed (PPR, nflverse scoring incl. rushing, fumbles, 2-pt). Rank 1 = fewest allowed.

| pos | PPR total | PPR/game | rank |
|---|---|---|---|
| QB | 151.2 | 12.6 | 5 |
| RB | 220.8 | 18.4 | 3 |
| WR | 375.6 | 31.3 | 14 |
| TE | 175.3 | 14.6 | 26 |

Unit stats (rank 1 = best defense):

| stat | value | rank |
|---|---|---|
| EPA/dropback | -0.057 | 6 |
| YPA | 7.19 | 16 |
| Comp % | 64% | 16 |
| 20+ yd completions/game | 2.33 | 4 |
| Sack rate | 5% | 26 |
| Pressure rate (NGS) | – | – |
| Blitz rate (FTN: 1+ blitzer) | 41% | – |
| Man coverage rate (NGS) | – | – |
| EPA/rush (designed runs) | -0.031 | 18 |
| YPC | 3.94 | 12 |
| Rush success rate | 40% | 9 |
| Stuff rate (≤0 yds) | 20% | 10 |
| 10+ yd runs/game | 1.92 | 10 |
| 20+ yd runs/game | 0.58 | – |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing offense's adjusted rating from its other games; diff = allowed − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best defense; thin = games where that rating rests on under 100 plays; method in README):

| stat | allowed | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 3.94 | 4.12 | -0.19 | 3.91 | 12/32 | 12 | 0 |
| Run success rate | 40.1% | 42.2% | −4.9% | 40.3% | 9/32 | 12 | 0 |
| EPA/rush | -0.031 | -0.037 | +0.005 | -0.029 | 19/32 | 12 | 0 |
| EPA/dropback | -0.057 | 0.062 | -0.119 | -0.077 | 3/32 | 12 | 0 |
| YPA | 7.19 | 7.35 | -0.16 | 7.03 | 15/32 | 12 | 0 |
| Sack rate | 5.1% | 6.5% | −20.8% | 5.2% | 28/32 | 12 | 0 |

QB rushing allowed (runs + scrambles): 28 car, 149 yds, 0 TD; 12.4 yds/g (rank 8/32; lg 16.7); scramble rate 4% (lg 5%)

Passing allowed by throw (rank by EPA/att among teams with ≥8 att; share = opp. QBs' share of att here, usual = their share in other games):

| cell | att | comp | YPA | TD | INT | EPA | rank | share | usual |
|---|---|---|---|---|---|---|---|---|---|
| short left | 100 | 77% | 5.25 | 4 | 1 | -0.06 | 12/32 | 26% | 26% |
| short middle | 54 | 72% | 6.17 | 1 | 2 | -0.02 | 9/32 | 14% | 13% |
| short right | 109 | 70% | 5.29 | 4 | 5 | -0.14 | 3/32 | 28% | 28% |
| int left | 37 | 49% | 8.43 | 2 | 2 | 0.12 | 11/32 | 9% | 7% |
| int middle | 20 | 55% | 14.30 | 2 | 3 | 0.18 | 5/32 | 5% | 6% |
| int right | 31 | 42% | 6.81 | 0 | 4 | -0.24 | 3/32 | 8% | 7% |
| deep left | 15 | 40% | 15.13 | 1 | 0 | 0.53 | 26/32 | 4% | 5% |
| deep middle | 14 | 36% | 14.14 | 2 | 1 | 0.31 | 7/20 | 4% | 2% |
| deep right | 10 | 40% | 14.30 | 0 | 0 | 0.45 | 19/32 | 3% | 5% |

Targets allowed by receiver position:

| pos | tgt | catch | YPT | TD | PPR/tgt |
|---|---|---|---|---|---|
| RB | 64 | 77% | 4.94 | 0 | 1.26 |
| WR | 214 | 63% | 8.25 | 10 | 1.73 |
| TE | 98 | 67% | 7.45 | 6 | 1.79 |

Run defense by bucket (box count from FTN charting):

| type | bucket | rushes | YPC | success | EPA/rush |
|---|---|---|---|---|---|
| box | 7 | 110 | 3.18 | 34% | -0.134 |
| box | 8+ | 42 | 4.19 | 50% | 0.056 |
| box | ≤6 | 100 | 4.66 | 43% | 0.045 |
| direction/gap | ? | 1 | 0.00 | 0% | -0.159 |
| direction/gap | left end | 22 | 1.64 | 27% | -0.414 |
| direction/gap | left guard | 28 | 3.18 | 36% | -0.286 |
| direction/gap | left tackle | 38 | 2.95 | 32% | -0.155 |
| direction/gap | middle | 76 | 4.28 | 47% | 0.073 |
| direction/gap | right end | 35 | 4.57 | 51% | 0.190 |
| direction/gap | right guard | 28 | 4.86 | 39% | 0.016 |
| direction/gap | right tackle | 24 | 5.58 | 33% | 0.110 |
| offense formation | shotgun | 85 | 4.76 | 38% | -0.020 |
| offense formation | under center | 167 | 3.51 | 41% | -0.037 |

RB targets allowed by route type:

| route | tgt | catch | YPT | PPR/tgt |
|---|---|---|---|---|
| (route n/a) | 52 | 77% | 5.19 | 1.29 |
| screen | 12 | 75% | 3.83 | 1.13 |

Week by week: top scorer at each position vs this defense (RB line = car-yds-TD rush, tgt, rec-yds-TD):

| wk | pos | opp | top player | line | PPR | pos total PPR |
|---|---|---|---|---|---|---|
| 1 | RB | CIN | Chase Brown | 16-56-1 rush, 6 tgt 5-22-0 rec | 18.8 | 26.8 |
| 2 | RB | CLE | Quinshon Judkins | 12-21-0 rush, 5 tgt 5-27-0 rec | 9.8 | 12.2 |
| 3 | RB | MIN | Aaron Jones | 17-58-0 rush, 6 tgt 5-34-0 rec | 14.2 | 14.5 |
| 4 | RB | GB | MarShawn Lloyd | 7-13-0 rush, 5 tgt 5-36-0 rec | 9.9 | 16.6 |
| 5 | RB | DAL | Javonte Williams | 12-45-1 rush, 3 tgt 2-17-0 rec | 14.2 | 14.7 |
| 6 | RB | PIT | Jaylen Warren | 14-50-0 rush, 4 tgt 2-28-0 rec | 9.8 | 17.7 |
| 7 | RB | CAR | Chuba Hubbard | 7-33-0 rush, 5 tgt 4-27-0 rec | 10.0 | 22.8 |
| 8 | RB | ATL | Bijan Robinson | 19-76-0 rush, 1 tgt 0-0-0 rec | 7.6 | 10.1 |
| 9 | RB | CHI | D'Andre Swift | 12-31-0 rush, 1 tgt 0-0-0 rec | 3.1 | 5.6 |
| 11 | RB | DET | Jahmyr Gibbs | 23-98-2 rush, 5 tgt 4-20-0 rec | 27.8 | 29.4 |
| 12 | RB | CAR | Chuba Hubbard | 25-198-3 rush, 5 tgt 4-22-0 rec | 44.0 | 43.7 |
| 13 | RB | LAC | Omarion Hampton | 16-49-0 rush, 0 tgt 0-0-0 rec | 4.9 | 6.7 |
| 1 | TE | CIN | Mike Gesicki | 7 tgt, 5-78-1 | 18.8 | 25.1 |
| 2 | TE | CLE | Harold Fannin Jr. | 6 tgt, 5-54-0 | 10.4 | 19.1 |
| 3 | TE | MIN | T.J. Hockenson | 4 tgt, 2-11-0 | 3.1 | 3.1 |
| 4 | TE | GB | Tucker Kraft | 7 tgt, 6-42-1 (+1-3 rush) | 16.5 | 24.3 |
| 5 | TE | DAL | Jake Ferguson | 6 tgt, 3-19-0 | 4.9 | 6.8 |
| 6 | TE | PIT | Darnell Washington | 6 tgt, 4-25-1 | 12.5 | 15.6 |
| 7 | TE | CAR | Darren Waller | 2 tgt, 1-50-1 | 12.0 | 19.7 |
| 8 | TE | ATL | Kyle Pitts | 5 tgt, 2-6-0 | 2.6 | 4.5 |
| 9 | TE | CHI | Colston Loveland | 6 tgt, 4-54-0 | 9.4 | 13.7 |
| 11 | TE | DET | Sam LaPorta | 6 tgt, 3-62-0 | 9.2 | 18.2 |
| 12 | TE | CAR | Mitchell Evans | 4 tgt, 3-19-1 | 10.9 | 14.8 |
| 13 | TE | LAC | David Njoku | 5 tgt, 5-38-0 | 8.8 | 10.4 |
| 1 | WR | CIN | Tee Higgins | 6 tgt, 3-59-0 | 8.9 | 19.1 |
| 2 | WR | CLE | Denzel Boston | 7 tgt, 5-95-1 | 20.5 | 30.7 |
| 3 | WR | MIN | Jordan Addison | 9 tgt, 5-90-1 | 20.0 | 32.3 |
| 4 | WR | GB | Matthew Golden | 7 tgt, 3-21-1 (+1-6 rush) | 11.7 | 20.2 |
| 5 | WR | DAL | George Pickens | 13 tgt, 9-130-1 | 28.0 | 51.1 |
| 6 | WR | PIT | Germie Bernard | 12 tgt, 11-87-1 | 25.7 | 46.0 |
| 7 | WR | CAR | Tetairoa McMillan | 6 tgt, 4-40-0 | 8.0 | 13.9 |
| 8 | WR | ATL | Jahan Dotson | 5 tgt, 2-95-0 | 11.5 | 14.7 |
| 9 | WR | CHI | Luther Burden III | 10 tgt, 7-97-1 | 20.7 | 46.2 |
| 11 | WR | DET | Jameson Williams | 4 tgt, 4-93-1 | 19.3 | 34.0 |
| 12 | WR | CAR | Jalen Coker | 7 tgt, 6-162-1 | 28.2 | 43.4 |
| 13 | WR | LAC | Ladd McConkey | 9 tgt, 6-112-0 | 17.2 | 24.0 |

Week by week: QBs vs this defense (main QB = most attempts + sacks + carries; rush = car-yds-TD; pts = nflverse fantasy points: 4-pt pass TD, −2 INT, −2 fumble lost):

| wk | opp | QB | cmp/att | pass yds | pass TD | INT | sk | rush | FL | pts | other QBs | all-QB pts |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CIN | Joe Burrow | 25/35 | 254 | 1 | 1 | 1 | 5-20-0 | 0 | 14.2 | – | 14.2 |
| 2 | CLE | Deshaun Watson | 24/30 | 238 | 2 | 0 | 2 | 7-22-0 | 0 | 19.7 | – | 19.7 |
| 3 | MIN | Kyler Murray | 15/29 | 168 | 1 | 1 | 3 | 2-17-0 | 0 | 10.4 | – | 10.4 |
| 4 | GB | Jordan Love | 22/30 | 197 | 2 | 1 | 0 | 4-(-8)-0 | 0 | 13.1 | – | 13.1 |
| 5 | DAL | Dak Prescott | 24/42 | 316 | 1 | 2 | 0 | 0-0-0 | 0 | 12.6 | – | 12.6 |
| 6 | PIT | Aaron Rodgers | 33/49 | 253 | 2 | 1 | 5 | 1-(-1)-0 | 0 | 16.0 | – | 16.0 |
| 7 | CAR | Bryce Young | 14/27 | 163 | 1 | 2 | 5 | 1-9-0 | 1 | 5.4 | Kenny Pickett 3/4, 1 car, 3.4 pts | 8.8 |
| 8 | ATL | Michael Penix Jr. | 8/24 | 125 | 0 | 4 | 0 | 5-11-0 | 0 | -1.9 | – | -1.9 |
| 9 | CHI | Caleb Williams | 22/37 | 279 | 2 | 4 | 1 | 5-16-0 | 0 | 12.8 | – | 12.8 |
| 11 | DET | Jared Goff | 20/28 | 279 | 2 | 0 | 1 | 5-12-0 | 0 | 20.4 | – | 20.4 |
| 12 | CAR | Bryce Young | 22/29 | 304 | 2 | 0 | 2 | 0-0-0 | 0 | 20.2 | – | 20.2 |
| 13 | LAC | Justin Herbert | 17/28 | 189 | 0 | 2 | 2 | 3-14-0 | 0 | 5.0 | – | 5.0 |

Game by game, 2026: allowed (expected vs that offense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CIN | 25 | 4.04 (3.89) | 48% (39%) | 0.12 (-0.08) | 37 | -0.04 (0.24) | 7.26 (8.02) |
| 2 | CLE | 18 | 1.78 (3.76) | 22% (41%) | -0.42 (-0.12) | 35 | 0.22 (-0.02) | 7.93 (7.37) |
| 3 | MIN | 21 | 2.90 (3.90) | 33% (40%) | -0.14 (-0.07) | 34 | -0.23 (-0.02) | 5.79 (6.87) |
| 4 | GB | 22 | 4.45 (2.74) | 41% (36%) | -0.22 (-0.19) | 30 | 0.18 (0.11) | 6.57 (8.02) |
| 5 | DAL | 13 | 3.85 (4.17) | 46% (46%) | 0.09 (0.01) | 43 | -0.07 (0.18) | 7.35 (7.41) |
| 6 | PIT | 21 | 4.29 (4.55) | 43% (43%) | -0.01 (0.03) | 52 | -0.18 (-0.04) | 5.38 (6.39) |
| 7 | CAR | 16 | 4.00 (4.01) | 50% (41%) | 0.09 (-0.00) | 38 | -0.32 (0.11) | 6.77 (7.27) |
| 8 | ATL | 27 | 3.41 (4.82) | 30% (46%) | -0.19 (0.04) | 25 | -0.67 (-0.10) | 5.21 (7.20) |
| 9 | CHI | 17 | 3.29 (4.38) | 41% (42%) | -0.18 (0.01) | 41 | -0.16 (0.12) | 7.54 (7.74) |
| 11 | DET | 26 | 3.88 (4.86) | 62% (48%) | 0.23 (0.03) | 30 | 0.34 (0.17) | 9.96 (8.24) |
| 12 | CAR | 27 | 7.22 (4.01) | 41% (41%) | 0.30 (-0.00) | 31 | 0.27 (0.11) | 10.48 (7.27) |
| 13 | LAC | 19 | 2.74 (4.15) | 21% (42%) | -0.20 (-0.11) | 33 | 0.03 (-0.18) | 6.75 (6.71) |

## 2026 OFFENSE — TB Tampa Bay Buccaneers

Usage concentrations (share well above league avg at his position):
- Chris Godwin Jr. (WR, 54 tgt): short left 37% (avg 22%)
- Kenny Gainwell (RB, 67 car): vs 7 box 76% (avg 47%)
- Sean Tucker (RB, 15 car): runs left guard 33% (avg 13%); vs 7 box 80% (avg 47%)

Team passing context:

| stat | value |
|---|---|
| Dropbacks | 420 |
| EPA/dropback | -0.092 |
| Sack rate | 9% |
| Pressure rate faced (NGS) | – |
| EPA/db clean | – |
| EPA/db under pressure | – |
| Blitz rate faced (FTN) | 29% |
| EPA/db vs blitz | -0.197 |
| EPA/db vs no blitz | -0.049 |
| Pass rate over expected | −12.7% vs expected |

Opponent-adjusted run and pass, 2026 (expected = league avg + each opposing defense's adjusted rating from its other games; diff = gained − expected, or for rates the % change vs expected; adjusted = league avg + diff; rank 1 = best offense; thin = games where that rating rests on under 100 plays; method in README):

| stat | gained | expected | diff | adjusted | rank | games | thin |
|---|---|---|---|---|---|---|---|
| Run YPC | 4.82 | 4.31 | +0.51 | 4.60 | 6/32 | 12 | 0 |
| Run success rate | 42.3% | 42.0% | +0.9% | 42.8% | 16/32 | 12 | 0 |
| EPA/rush | 0.014 | -0.019 | +0.034 | -0.001 | 11/32 | 12 | 0 |
| EPA/dropback | -0.092 | 0.032 | -0.124 | -0.082 | 27/32 | 12 | 0 |
| YPA | 6.24 | 7.11 | -0.87 | 6.32 | 28/32 | 12 | 0 |
| Sack rate | 8.8% | 7.1% | +23.6% | 8.2% | 26/32 | 12 | 0 |

QB throw map (share of att, EPA/att in parentheses; ≥40 att):

| QB | att | short left | short middle | short right | int left | int middle | int right | deep left | deep middle | deep right |
|---|---|---|---|---|---|---|---|---|---|---|
| Baker Mayfield | 247 | 29% (0.09) | 9% (-0.08) | 27% (-0.22) | 8% (-0.09) | 6% (0.67) | 9% (0.32) | 3% (-0.18) | 3% (0.70) | 5% (-0.01) |
| Jalon Daniels | 98 | 29% (0.04) | 6% (0.02) | 37% (-0.26) | 8% (-1.10) | 6% (-0.13) | 5% (0.44) | 4% (0.92) | 0% | 5% (0.53) |
| league | 12496 | 26% (0.01) | 13% (0.05) | 28% (0.02) | 7% (0.21) | 6% (0.49) | 8% (0.26) | 5% (0.31) | 2% (0.53) | 5% (0.37) |

Player usage, season totals (RZ opps = carries + targets inside the 10 / 5):

| player | pos | G | snap% avg | tgt | tgt share | air yds share | aDOT | rec-yds-TD | YAC/rec | MOF tgt% | car | car share | rush yds-TD | RZ10 opps | RZ5 opps | PPR | PPR/g |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bucky Irving | RB | 12 | 66% | 37 | 11% | -1% | -1.1 | 30-184-2 | 7.5 | 8% | 230 | 61% | 1122-10 | 24 | 14 | 228.6 | 19.1 |
| Emeka Egbuka | WR | 10 | 82% | 75 | 23% | 28% | 9.7 | 45-427-3 | 4.0 | 23% | 3 | 1% | 12-1 | 7 | 3 | 112.9 | 11.3 |
| Baker Mayfield | QB | 9 | 98% | 0 | 0% | 0% | – | 0-0-0 | – | – | 32 | 8% | 156-2 | 3 | 3 | 104.2 | 11.6 |
| Kenny Gainwell | RB | 11 | 37% | 30 | 9% | -0% | -0.2 | 23-187-1 | 9.0 | 3% | 67 | 18% | 321-0 | 4 | 1 | 79.8 | 7.3 |
| Chris Godwin Jr. | WR | 12 | 81% | 54 | 16% | 10% | 4.8 | 41-345-0 | 5.5 | 17% | 4 | 1% | 30-0 | 2 | 1 | 76.5 | 6.4 |
| Ted Hurst III | WR | 11 | 54% | 41 | 12% | 23% | 14.7 | 21-307-3 | 2.1 | 17% | 0 | 0% | 0-0 | 2 | 2 | 69.7 | 6.3 |
| Cade Otton | TE | 11 | 94% | 53 | 16% | 15% | 7.6 | 33-337-0 | 5.6 | 28% | 0 | 0% | 0-0 | 3 | 2 | 66.7 | 6.1 |
| Tez Johnson | WR | 12 | 40% | 26 | 8% | 16% | 16.5 | 14-294-1 | 5.4 | 8% | 5 | 1% | 11-0 | 1 | 0 | 50.5 | 4.2 |
| Jalon Daniels | QB | 5 | 63% | 1 | 0% | -0% | -6.0 | 1-(-3)-0 | 3.0 | 100% | 22 | 6% | 123-0 | 0 | 0 | 35.0 | 7.0 |
| Sean Tucker | RB | 7 | 4% | 1 | 0% | 0% | 4.0 | 1-9-0 | 5.0 | 100% | 15 | 4% | 80-2 | 3 | 3 | 21.9 | 3.1 |
| Bauer Sharp | TE | 10 | 14% | 7 | 2% | 2% | 7.6 | 5-72-0 | 4.2 | 14% | 0 | 0% | 0-0 | 0 | 0 | 12.2 | 1.2 |
| Payne Durham | TE | 4 | 29% | 2 | 1% | 0% | 3.0 | 1-5-0 | 3.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 1.5 | 0.4 |
| Kameron Johnson | WR | 10 | 3% | 2 | 1% | 0% | 1.0 | 1-3-0 | 4.0 | 0% | 0 | 0% | 0-0 | 0 | 0 | 1.3 | 0.1 |
| Jalen McMillan | WR | 2 | 15% | 3 | 1% | 1% | 10.3 | 0-0-0 | – | 0% | 0 | 0% | 0-0 | 0 | 0 | 0.0 | 0.0 |

Target depth mix (air yards):

| player | behind LOS | 0-9 | 10-19 | 20+ |
|---|---|---|---|---|
| Chris Godwin Jr. | 30% | 50% | 15% | 6% |
| Kenny Gainwell | 53% | 40% | 7% | 0% |
| Cade Otton | 11% | 53% | 28% | 8% |
| Bucky Irving | 68% | 27% | 5% | 0% |
| Emeka Egbuka | 16% | 41% | 29% | 13% |
| Tez Johnson | 8% | 35% | 35% | 23% |
| Ted Hurst III | 0% | 37% | 32% | 32% |
| Bauer Sharp | 29% | 29% | 29% | 14% |

RB rushing by bucket (≥8 carries):

| RB | type | bucket | car | YPC | success | EPA/rush |
|---|---|---|---|---|---|---|
| Bucky Irving | formation | shotgun | 99 | 4.36 | 34% | -0.020 |
| Bucky Irving | formation | under center | 131 | 5.27 | 45% | 0.075 |
| Bucky Irving | box | 7 | 135 | 5.71 | 42% | 0.120 |
| Bucky Irving | box | 8+ | 9 | 1.33 | 44% | -0.222 |
| Bucky Irving | box | ≤6 | 86 | 3.94 | 37% | -0.074 |
| Bucky Irving | direction/gap | ? | 2 | 7.50 | 0% | -2.198 |
| Bucky Irving | direction/gap | left end | 24 | 7.79 | 54% | 0.281 |
| Bucky Irving | direction/gap | left guard | 39 | 2.97 | 33% | -0.086 |
| Bucky Irving | direction/gap | left tackle | 34 | 6.59 | 47% | 0.109 |
| Bucky Irving | direction/gap | middle | 43 | 3.77 | 51% | 0.055 |
| Bucky Irving | direction/gap | right end | 13 | 4.77 | 31% | 0.078 |
| Bucky Irving | direction/gap | right guard | 33 | 6.09 | 33% | 0.134 |
| Bucky Irving | direction/gap | right tackle | 42 | 3.69 | 33% | -0.064 |
| Kenny Gainwell | formation | shotgun | 25 | 4.88 | 40% | -0.026 |
| Kenny Gainwell | formation | under center | 42 | 4.74 | 50% | 0.005 |
| Kenny Gainwell | box | 7 | 51 | 4.73 | 51% | 0.029 |
| Kenny Gainwell | box | ≤6 | 16 | 5.00 | 31% | -0.121 |
| Kenny Gainwell | direction/gap | left end | 6 | 8.00 | 67% | 0.314 |
| Kenny Gainwell | direction/gap | left guard | 8 | 3.88 | 50% | 0.206 |
| Kenny Gainwell | direction/gap | left tackle | 6 | 4.67 | 17% | -0.431 |
| Kenny Gainwell | direction/gap | middle | 13 | 2.92 | 23% | -0.182 |
| Kenny Gainwell | direction/gap | right end | 12 | 3.33 | 33% | -0.190 |
| Kenny Gainwell | direction/gap | right guard | 10 | 4.80 | 60% | -0.071 |
| Kenny Gainwell | direction/gap | right tackle | 12 | 7.33 | 75% | 0.331 |
| Sean Tucker | formation | shotgun | 2 | 4.00 | 50% | -0.274 |
| Sean Tucker | formation | under center | 13 | 5.54 | 46% | -0.233 |
| Sean Tucker | box | 7 | 12 | 5.83 | 42% | -0.328 |
| Sean Tucker | box | 8+ | 1 | 2.00 | 100% | 0.911 |
| Sean Tucker | box | ≤6 | 2 | 4.00 | 50% | -0.274 |
| Sean Tucker | direction/gap | left guard | 5 | 9.60 | 20% | 0.071 |
| Sean Tucker | direction/gap | left tackle | 3 | 1.67 | 67% | -0.400 |
| Sean Tucker | direction/gap | middle | 5 | 4.40 | 60% | -0.336 |
| Sean Tucker | direction/gap | right guard | 2 | 2.50 | 50% | -0.524 |

Week by week usage:

| player | pos | wk | opp | snap% | tgt | tgt share | rec-yds-TD | aDOT | car | car share | rush yds-TD | PPR |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Baker Mayfield | QB | 1 | CIN | 100% | 0 | 0% | 0-0-0 | – | 5 | 25% | 30-1 | 11.6 |
| Baker Mayfield | QB | 2 | CLE | 100% | 0 | 0% | 0-0-0 | – | 4 | 16% | 29-0 | 12.2 |
| Baker Mayfield | QB | 3 | MIN | 94% | 0 | 0% | 0-0-0 | – | 2 | 10% | 6-0 | 11.3 |
| Baker Mayfield | QB | 7 | CAR | 90% | 0 | 0% | 0-0-0 | – | 1 | 2% | 1-0 | 6.7 |
| Baker Mayfield | QB | 8 | ATL | 100% | 0 | 0% | 0-0-0 | – | 4 | 7% | 14-0 | 1.4 |
| Baker Mayfield | QB | 9 | CHI | 100% | 0 | 0% | 0-0-0 | – | 1 | 4% | 0-0 | 7.7 |
| Baker Mayfield | QB | 11 | DET | 100% | 0 | 0% | 0-0-0 | – | 6 | 21% | 36-0 | 19.1 |
| Baker Mayfield | QB | 12 | CAR | 100% | 0 | 0% | 0-0-0 | – | 2 | 12% | 20-0 | 14.9 |
| Baker Mayfield | QB | 13 | LAC | 100% | 0 | 0% | 0-0-0 | – | 7 | 18% | 20-1 | 19.4 |
| Bauer Sharp | TE | 1 | CIN | 2% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 3 | MIN | 9% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 4 | GB | 6% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 5 | DAL | 6% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 6 | PIT | 5% | 1 | 2% | 1-21-0 | 21.0 | 0 | 0% | 0-0 | 3.1 |
| Bauer Sharp | TE | 7 | CAR | 25% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 9 | CHI | 12% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 11 | DET | 17% | 1 | 3% | 0-0-0 | -2.0 | 0 | 0% | 0-0 | 0.0 |
| Bauer Sharp | TE | 12 | CAR | 14% | 4 | 9% | 3-36-0 | 4.8 | 0 | 0% | 0-0 | 6.6 |
| Bauer Sharp | TE | 13 | LAC | 30% | 1 | 4% | 1-15-0 | 15.0 | 0 | 0% | 0-0 | 2.5 |
| Bucky Irving | RB | 1 | CIN | 61% | 7 | 26% | 7-48-0 | -3.6 | 8 | 40% | 45-1 | 20.3 |
| Bucky Irving | RB | 2 | CLE | 78% | 4 | 12% | 4-1-0 | -5.5 | 17 | 68% | 89-0 | 13.0 |
| Bucky Irving | RB | 3 | MIN | 52% | 4 | 11% | 2-12-0 | 3.5 | 15 | 71% | 46-0 | 7.8 |
| Bucky Irving | RB | 4 | GB | 59% | 0 | 0% | 0-0-0 | – | 16 | 52% | 61-0 | 6.1 |
| Bucky Irving | RB | 5 | DAL | 54% | 3 | 12% | 2-10-1 | 0.3 | 21 | 54% | 165-1 | 31.5 |
| Bucky Irving | RB | 6 | PIT | 85% | 3 | 7% | 2-3-0 | -3.0 | 19 | 76% | 46-0 | 6.9 |
| Bucky Irving | RB | 7 | CAR | 59% | 2 | 18% | 1-4-0 | -3.0 | 24 | 49% | 106-2 | 24.0 |
| Bucky Irving | RB | 8 | ATL | 50% | 0 | 0% | 0-0-0 | – | 27 | 48% | 170-1 | 21.0 |
| Bucky Irving | RB | 9 | CHI | 69% | 5 | 17% | 4-28-0 | -0.4 | 20 | 71% | 97-2 | 28.5 |
| Bucky Irving | RB | 11 | DET | 68% | 4 | 13% | 3-32-0 | 4.5 | 18 | 64% | 68-1 | 19.0 |
| Bucky Irving | RB | 12 | CAR | 72% | 2 | 4% | 2-13-0 | -6.0 | 15 | 88% | 144-2 | 29.7 |
| Bucky Irving | RB | 13 | LAC | 80% | 3 | 12% | 3-33-1 | 1.3 | 30 | 77% | 85-0 | 20.8 |
| Cade Otton | TE | 1 | CIN | 98% | 5 | 19% | 3-26-0 | 6.4 | 0 | 0% | 0-0 | 5.6 |
| Cade Otton | TE | 2 | CLE | 89% | 6 | 18% | 5-38-0 | 7.5 | 0 | 0% | 0-0 | 8.8 |
| Cade Otton | TE | 3 | MIN | 94% | 6 | 17% | 3-56-0 | 10.2 | 0 | 0% | 0-0 | 8.6 |
| Cade Otton | TE | 4 | GB | 95% | 6 | 23% | 4-37-0 | 3.8 | 0 | 0% | 0-0 | 7.7 |
| Cade Otton | TE | 5 | DAL | 92% | 4 | 16% | 3-25-0 | 6.0 | 0 | 0% | 0-0 | 5.5 |
| Cade Otton | TE | 6 | PIT | 100% | 2 | 5% | 1-4-0 | -2.0 | 0 | 0% | 0-0 | 1.4 |
| Cade Otton | TE | 7 | CAR | 89% | 1 | 9% | 0-0-0 | 9.0 | 0 | 0% | 0-0 | 0.0 |
| Cade Otton | TE | 9 | CHI | 100% | 8 | 27% | 4-25-0 | 7.4 | 0 | 0% | 0-0 | 6.5 |
| Cade Otton | TE | 11 | DET | 97% | 3 | 10% | 1-8-0 | 16.0 | 0 | 0% | 0-0 | 1.8 |
| Cade Otton | TE | 12 | CAR | 83% | 8 | 18% | 5-60-0 | 7.5 | 0 | 0% | 0-0 | 11.0 |
| Cade Otton | TE | 13 | LAC | 91% | 4 | 16% | 4-58-0 | 11.8 | 0 | 0% | 0-0 | 9.8 |
| Chris Godwin Jr. | WR | 1 | CIN | 86% | 4 | 15% | 4-40-0 | 0.8 | 1 | 5% | 3-0 | 8.3 |
| Chris Godwin Jr. | WR | 2 | CLE | 86% | 3 | 9% | 3-46-0 | 11.0 | 1 | 4% | 12-0 | 8.8 |
| Chris Godwin Jr. | WR | 3 | MIN | 62% | 4 | 11% | 3-25-0 | 4.0 | 0 | 0% | 0-0 | 5.5 |
| Chris Godwin Jr. | WR | 4 | GB | 89% | 7 | 27% | 6-31-0 | 2.3 | 0 | 0% | 0-0 | 9.1 |
| Chris Godwin Jr. | WR | 5 | DAL | 88% | 3 | 12% | 3-37-0 | 1.7 | 1 | 3% | 3-0 | 7.0 |
| Chris Godwin Jr. | WR | 6 | PIT | 92% | 8 | 20% | 4-37-0 | 6.8 | 0 | 0% | 0-0 | 7.7 |
| Chris Godwin Jr. | WR | 7 | CAR | 73% | 5 | 45% | 4-27-0 | -1.6 | 0 | 0% | 0-0 | 6.7 |
| Chris Godwin Jr. | WR | 8 | ATL | 82% | 1 | 33% | 0-0-0 | 16.0 | 0 | 0% | 0-0 | 0.0 |
| Chris Godwin Jr. | WR | 9 | CHI | 91% | 3 | 10% | 2-16-0 | 9.0 | 1 | 4% | 12-0 | 4.8 |
| Chris Godwin Jr. | WR | 11 | DET | 87% | 3 | 10% | 3-13-0 | -1.3 | 0 | 0% | 0-0 | 4.3 |
| Chris Godwin Jr. | WR | 12 | CAR | 87% | 8 | 18% | 5-39-0 | 7.0 | 0 | 0% | 0-0 | 8.9 |
| Chris Godwin Jr. | WR | 13 | LAC | 52% | 5 | 20% | 4-34-0 | 8.6 | 0 | 0% | 0-0 | 5.4 |
| Emeka Egbuka | WR | 1 | CIN | 86% | 6 | 22% | 5-63-0 | 14.0 | 0 | 0% | 0-0 | 11.3 |
| Emeka Egbuka | WR | 2 | CLE | 86% | 5 | 15% | 3-16-1 | 15.0 | 1 | 4% | -3-0 | 10.3 |
| Emeka Egbuka | WR | 3 | MIN | 74% | 9 | 26% | 5-62-0 | 10.1 | 0 | 0% | 0-0 | 11.2 |
| Emeka Egbuka | WR | 4 | GB | 94% | 4 | 15% | 2-13-0 | 4.5 | 0 | 0% | 0-0 | 3.3 |
| Emeka Egbuka | WR | 5 | DAL | 89% | 9 | 36% | 6-38-0 | 7.9 | 1 | 3% | 14-1 | 17.2 |
| Emeka Egbuka | WR | 6 | PIT | 86% | 16 | 39% | 7-48-1 | 8.5 | 0 | 0% | 0-0 | 17.8 |
| Emeka Egbuka | WR | 9 | CHI | 76% | 5 | 17% | 3-38-0 | 13.6 | 1 | 4% | 1-0 | 6.9 |
| Emeka Egbuka | WR | 11 | DET | 71% | 5 | 16% | 2-18-0 | 14.2 | 0 | 0% | 0-0 | 3.8 |
| Emeka Egbuka | WR | 12 | CAR | 93% | 9 | 20% | 7-74-1 | 9.1 | 0 | 0% | 0-0 | 20.4 |
| Emeka Egbuka | WR | 13 | LAC | 67% | 7 | 28% | 5-57-0 | 4.1 | 0 | 0% | 0-0 | 10.7 |
| Jalen McMillan | WR | 3 | MIN | 3% | 1 | 3% | 0-0-0 | 15.0 | 0 | 0% | 0-0 | 0.0 |
| Jalen McMillan | WR | 13 | LAC | 32% | 2 | 8% | 0-0-0 | 8.0 | 0 | 0% | 0-0 | 0.0 |
| Jalon Daniels | QB | 3 | MIN | 6% | 0 | 0% | 0-0-0 | – | 1 | 5% | 9-0 | -1.1 |
| Jalon Daniels | QB | 4 | GB | 100% | 0 | 0% | 0-0-0 | – | 8 | 26% | 55-0 | 11.4 |
| Jalon Daniels | QB | 5 | DAL | 100% | 0 | 0% | 0-0-0 | – | 7 | 18% | 23-0 | 13.9 |
| Jalon Daniels | QB | 6 | PIT | 100% | 1 | 2% | 1-(-3)-0 | -6.0 | 4 | 16% | 39-0 | 11.2 |
| Jalon Daniels | QB | 7 | CAR | 10% | 0 | 0% | 0-0-0 | – | 2 | 4% | -3-0 | -0.3 |
| Kameron Johnson | WR | 1 | CIN | 9% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 2 | CLE | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 3 | MIN | 1% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 4 | GB | 8% | 2 | 8% | 1-3-0 | 1.0 | 0 | 0% | 0-0 | 1.3 |
| Kameron Johnson | WR | 5 | DAL | 3% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 6 | PIT | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 7 | CAR | 3% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 9 | CHI | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 11 | DET | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kameron Johnson | WR | 13 | LAC | 3% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Kenny Gainwell | RB | 1 | CIN | 46% | 1 | 4% | 1-3-0 | -5.0 | 5 | 25% | 15-0 | 2.8 |
| Kenny Gainwell | RB | 2 | CLE | 35% | 4 | 12% | 3-5-0 | -3.8 | 2 | 8% | 10-0 | 4.5 |
| Kenny Gainwell | RB | 3 | MIN | 46% | 5 | 14% | 2-14-0 | 3.0 | 3 | 14% | -4-0 | 3.0 |
| Kenny Gainwell | RB | 4 | GB | 43% | 2 | 8% | 2-22-1 | -0.5 | 3 | 10% | 5-0 | 10.7 |
| Kenny Gainwell | RB | 5 | DAL | 36% | 4 | 16% | 3-10-0 | -6.8 | 4 | 10% | 18-0 | 5.8 |
| Kenny Gainwell | RB | 6 | PIT | 15% | 1 | 2% | 1-7-0 | -6.0 | 2 | 8% | 17-0 | 3.4 |
| Kenny Gainwell | RB | 7 | CAR | 30% | 0 | 0% | 0-0-0 | – | 14 | 29% | 88-0 | 8.8 |
| Kenny Gainwell | RB | 8 | ATL | 50% | 1 | 33% | 0-0-0 | -4.0 | 25 | 45% | 140-0 | 14.0 |
| Kenny Gainwell | RB | 9 | CHI | 38% | 3 | 10% | 3-60-0 | 6.0 | 5 | 18% | 16-0 | 10.6 |
| Kenny Gainwell | RB | 11 | DET | 41% | 5 | 16% | 4-43-0 | 2.4 | 4 | 14% | 16-0 | 9.9 |
| Kenny Gainwell | RB | 12 | CAR | 25% | 4 | 9% | 4-23-0 | 1.8 | 0 | 0% | 0-0 | 6.3 |
| Payne Durham | TE | 3 | MIN | 55% | 1 | 3% | 0-0-0 | 4.0 | 0 | 0% | 0-0 | 0.0 |
| Payne Durham | TE | 5 | DAL | 38% | 1 | 4% | 1-5-0 | 2.0 | 0 | 0% | 0-0 | 1.5 |
| Payne Durham | TE | 9 | CHI | 21% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Payne Durham | TE | 11 | DET | 22% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Sean Tucker | RB | 4 | GB | 5% | 0 | 0% | 0-0-0 | – | 3 | 10% | 10-1 | 7.0 |
| Sean Tucker | RB | 5 | DAL | 10% | 0 | 0% | 0-0-0 | – | 5 | 13% | 18-0 | 1.8 |
| Sean Tucker | RB | 7 | CAR | 14% | 0 | 0% | 0-0-0 | – | 7 | 14% | 52-1 | 11.2 |
| Sean Tucker | RB | 8 | ATL | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Sean Tucker | RB | 9 | CHI | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Sean Tucker | RB | 12 | CAR | 11% | 1 | 2% | 1-9-0 | 4.0 | 0 | 0% | 0-0 | 1.9 |
| Sean Tucker | RB | 13 | LAC | 0% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Ted Hurst III | WR | 1 | CIN | 75% | 3 | 11% | 3-36-0 | 11.3 | 0 | 0% | 0-0 | 6.6 |
| Ted Hurst III | WR | 2 | CLE | 74% | 7 | 21% | 2-27-0 | 20.7 | 0 | 0% | 0-0 | 4.7 |
| Ted Hurst III | WR | 3 | MIN | 75% | 3 | 9% | 1-40-1 | 23.7 | 0 | 0% | 0-0 | 11.0 |
| Ted Hurst III | WR | 4 | GB | 40% | 3 | 12% | 2-25-0 | 9.0 | 0 | 0% | 0-0 | 4.5 |
| Ted Hurst III | WR | 6 | PIT | 50% | 6 | 15% | 3-40-0 | 13.0 | 0 | 0% | 0-0 | 7.0 |
| Ted Hurst III | WR | 7 | CAR | 56% | 1 | 9% | 0-0-0 | 4.0 | 0 | 0% | 0-0 | 0.0 |
| Ted Hurst III | WR | 8 | ATL | 42% | 1 | 33% | 0-0-0 | 27.0 | 0 | 0% | 0-0 | 0.0 |
| Ted Hurst III | WR | 9 | CHI | 1% | 1 | 3% | 0-0-0 | 9.0 | 0 | 0% | 0-0 | 0.0 |
| Ted Hurst III | WR | 11 | DET | 64% | 7 | 23% | 5-56-2 | 8.6 | 0 | 0% | 0-0 | 22.6 |
| Ted Hurst III | WR | 12 | CAR | 66% | 6 | 13% | 3-46-0 | 16.3 | 0 | 0% | 0-0 | 7.6 |
| Ted Hurst III | WR | 13 | LAC | 57% | 3 | 12% | 2-37-0 | 17.0 | 0 | 0% | 0-0 | 5.7 |
| Tez Johnson | WR | 1 | CIN | 23% | 1 | 4% | 0-0-0 | 9.0 | 1 | 5% | -4-0 | -0.4 |
| Tez Johnson | WR | 2 | CLE | 29% | 4 | 12% | 1-49-0 | 38.0 | 0 | 0% | 0-0 | 5.9 |
| Tez Johnson | WR | 3 | MIN | 23% | 2 | 6% | 1-8-0 | 24.5 | 0 | 0% | 0-0 | 1.8 |
| Tez Johnson | WR | 4 | GB | 56% | 2 | 8% | 2-17-0 | 7.5 | 1 | 3% | 10-0 | 4.7 |
| Tez Johnson | WR | 5 | DAL | 39% | 1 | 4% | 1-64-0 | 33.0 | 0 | 0% | 0-0 | 7.4 |
| Tez Johnson | WR | 6 | PIT | 34% | 3 | 7% | 2-7-0 | 2.0 | 0 | 0% | 0-0 | 2.7 |
| Tez Johnson | WR | 7 | CAR | 65% | 2 | 18% | 2-33-1 | 15.0 | 1 | 2% | 14-0 | 12.7 |
| Tez Johnson | WR | 8 | ATL | 42% | 0 | 0% | 0-0-0 | – | 0 | 0% | 0-0 | 0.0 |
| Tez Johnson | WR | 9 | CHI | 79% | 5 | 17% | 2-76-0 | 20.2 | 0 | 0% | 0-0 | 9.6 |
| Tez Johnson | WR | 11 | DET | 29% | 3 | 10% | 2-17-0 | 0.7 | 0 | 0% | 0-0 | 3.7 |
| Tez Johnson | WR | 12 | CAR | 38% | 3 | 7% | 1-23-0 | 10.7 | 0 | 0% | 0-0 | 3.3 |
| Tez Johnson | WR | 13 | LAC | 25% | 0 | 0% | 0-0-0 | – | 2 | 5% | -9-0 | -0.9 |

Game by game, 2026: gained (expected vs that defense; * = its rating rests on under 100 plays):

| wk | opp | rush | YPC | success | EPA/rush | db | EPA/db | YPA |
|---|---|---|---|---|---|---|---|---|
| 1 | CIN | 15 | 3.93 (4.51) | 47% (43%) | 0.06 (-0.02) | 36 | -0.23 (0.10) | 7.71 (7.40) |
| 2 | CLE | 22 | 5.05 (4.38) | 50% (43%) | 0.07 (-0.05) | 40 | -0.19 (-0.02) | 5.35 (6.86) |
| 3 | MIN | 18 | 2.33 (4.34) | 22% (39%) | -0.18 (-0.05) | 46 | -0.19 (-0.11) | 5.86 (6.74) |
| 4 | GB | 25 | 3.80 (4.29) | 44% (45%) | -0.01 (-0.04) | 36 | -0.07 (-0.06) | 5.48 (6.03) |
| 5 | DAL | 32 | 6.81 (5.18) | 50% (46%) | 0.10 (0.07) | 31 | 0.16 (0.22) | 7.56 (8.58) |
| 6 | PIT | 21 | 3.00 (3.63) | 29% (39%) | -0.17 (-0.07) | 52 | -0.29 (0.03) | 3.81 (7.35) |
| 7 | CAR | 47 | 5.55 (4.40) | 55% (39%) | 0.15 (-0.03) | 11 | 0.41 (0.09) | 5.82 (6.74) |
| 8 | ATL | 54 | 5.96 (3.88) | 46% (42%) | -0.04 (-0.05) | 5 | -1.03 (0.03) | 0.00 (6.97) |
| 9 | CHI | 29 | 4.41 (4.77) | 41% (43%) | -0.02 (0.03) | 36 | -0.28 (-0.06) | 7.59 (7.18) |
| 11 | DET | 22 | 3.82 (3.81) | 36% (43%) | -0.09 (-0.02) | 42 | 0.15 (0.10) | 5.84 (7.07) |
| 12 | CAR | 15 | 9.60 (4.40) | 60% (39%) | 0.55 (-0.03) | 55 | -0.11 (0.09) | 6.87 (6.74) |
| 13 | LAC | 33 | 2.33 (4.23) | 18% (41%) | -0.12 (0.02) | 30 | 0.30 (0.07) | 8.36 (7.75) |
