# Matchup Witch playbook: data sources and known quirks

Read this before the first live pull in a chat (anything beyond the cached docs). It is part of the project instructions, moved out so it isn't resent with every message.

- Cached data (use first): project docs under `claude/data/`, built from nflverse.
  `claude/data/history/{CODE}_{Nickname}_history.md` covers 2023–2025 and never
  changes; `claude/data/current/{CODE}_{Nickname}_current.md` covers the current
  season and is rewritten every Tuesday morning; `LEAGUE_history.md` and
  `LEAGUE_current.md` hold league averages. `claude/data/v1.1_README.md` lists exactly
  what they contain: points allowed by position with ranks, pass and run defense
  unit stats, coverage mix, targets allowed by position/route/man-zone, run
  defense by box count and direction, week-by-week top scorers and QBs faced, and
  offense usage (snap share, target and carry share, air yards, aDOT, red-zone
  work, QB pressure and blitz splits, RB run buckets). Since v1.2 they also have,
  per season: each defense's Flags (top and bottom ~15% in every bucket), throw
  funnel, passing allowed by throw depth and location, and QB rushing allowed;
  and each offense's usage concentrations and QB throw map. Current-season docs
  have no route, man/zone, coverage-shell or pressure data (NGS participation
  isn't posted in season). Their target counts leave out DPIs.
  Still pull these live every time: routes run, route participation, TPRR, YPRR and
  first downs per route (all from `per_route.py`, below), DPI drawn and red-zone
  looks (`v1_witch_dpi.py`, `v1_witch_redzone.py`, below), individual defender
  coverage stats, injuries and practice reports, inactives, QB
  status, depth charts, lines, props, weather, ECR, and coordinator confirmation.
  For QBs, also pull live: his passing lines and splits, pass rusher stats, and OL
  grades and win rates.
  The sources below are fallbacks for anything the docs don't cover, and for games
  after a doc's "last game" date.
- Benchmarks: grading comes from the benchmark table (`v1_witch_bench.py`, see
  "Benchmark table" below), not from the bands or carry-forward fits in
  `claude/v1_Matchup_Witch_benchmarks.md`. Use that doc only for section 5, what
  travels when a player changes teams. Any mention of the Redraft Witch's guardrails
  or grimoire belongs to her project; don't look for them.
- Pro-Football-Reference, full-season points allowed by position:
  pro-football-reference.com/years/{YEAR}/fantasy-points-against-{QB|RB|WR|TE}.htm
  Standard scoring; add receptions for PPR. Includes WR/TE rushing, so it runs
  slightly higher than receiving-only totals. QB scoring there is 4-point passing
  TDs and −2 INT, same as the docs.
- FFToday per-game points allowed by team:
  fftoday.com/stats/fantasystats.php?o=2&TeamID={ID}&Season={YEAR}&PosID={10 QB|20 RB|30 WR|40 TE}&Side=Allowed&LeagueID=
  (Eagles = 9016). Reliable for the current season only; the Season parameter often
  gets ignored for past seasons. Includes targets.
- PFR box scores (from the team schedule page /teams/{abbr}/{YEAR}.htm): the
  passing, receiving and rushing tables work, but snap counts and play-by-play are
  hidden from page fetches. Pull every opposing player and identify positions yourself.
- nflverse (best for routes, coverage, run direction, box counts, blitz, pressure
  and snap counts). Needs code execution plus GitHub access:
  github.com/nflverse/nflverse-data/releases/download/
    pbp/play_by_play_{YEAR}.parquet   (EPA, success, air yards, YAC, pass location,
      run_location, run_gap, shotgun, spread_line; for QBs also cpoe, qb_dropback,
      qb_scramble, sack, interception, fumble_lost)
    pbp_participation/pbp_participation_{YEAR}.parquet   (route, man/zone, coverage
      type, defenders_in_box, number_of_pass_rushers, was_pressure; join on
      game_id + play_id)
    stats_player/stats_player_week_{YEAR}.parquet   (weekly stat lines incl.
      passing, sacks, fumbles lost and fantasy points; posted for the current season)
    snap_counts/snap_counts_{YEAR}.parquet   (weekly offensive snap % by player;
      posted for the current season)
    rosters/roster_{YEAR}.parquet   (positions; weekly team, useful for tracking
      players who changed teams)
  Route charting covers only the targeted receiver's route. nflverse does not
  label zone vs gap runs. Participation data for the current season is usually not
  posted yet, so current-season route and coverage detail must come from articles
  (PFF, Fantasy Points, PlayerProfiler) or play-by-play depth and location only.
  If code or GitHub isn't available, say so and use web sources: PlayerProfiler,
  4for4, PFF/Fantasy Points articles, rbsdm.com (EPA and success-rate team
  rankings), ESPN win rates.
- Routes and per-route stats (routes run, route participation, TPRR, YPRR, first
  downs per route): run `per_route.py`. The script, its failure table and its limits
  are in the project doc `claude/per_route_guide.md`.
  - Setup: the script is in the coven repo (see "Start of every chat" in the
    instructions): `coven/matchup/per_route.py`. The repo copy was
    checked against the guide's copy check (`36e64eeb64db`) and the Tre Harris line
    (2025: 294 routes, TPRR 0.146, YPRR 1.10, first downs per route 0.061) on
    Oct 19, 2026; no need to rerun them. If the clone or a run is blocked even after
    my go, stop (instructions, step 1); never rebuild or retype the guide's script to
    get around a block.
  - Run: `python3 per_route.py "Player Name"`, with `--season 2025` for last season
    and `--team {nflverse code}` only if the name is ambiguous. It needs code
    execution, pandas and GitHub access.
  - Each stat is a division across two sources. Routes come only from the PFF weekly
    recap tables (one file per team per week, on a PFF writer's GitHub; unofficial,
    and the address could change). Targets, receiving yards and receiving first downs
    come only from nflverse weekly player stats. nflverse has no route counts; the PFF
    table has no first downs.
  - Route participation is the script's `route_sh` column: his routes ÷ the table's
    Team Total routes, which is the team's dropbacks.
  - Take targets from nflverse, not the PFF table (PFF's count is sometimes off by
    one). A game with routes and no target counts, with zero yards. Running backs are
    `HB` and fullbacks `FB` in the PFF table; the Rams are `LA` in nflverse.
  - nflverse targets leave out DPIs, so TPRR does too. For a receiver who draws a
    lot of DPI, say that his TPRR understates how often he's thrown at.
  - Coverage: 2025 and 2026 only. Expect a Sunday game's table and stats within a day
    or two (the lag was not measured). Name any week that is missing.
  - Per-route percentiles come from the benchmark table (below).
  - If the script fails, follow the guide's section 7. If the shell can't reach
    GitHub, fetch the PFF table by page fetch at
    `https://llmnj.github.io/html_tests/{season}_{week}_{Team_Name}.html`. If routes
    still can't be had, say so and fall back to PFF, PlayerProfiler, Fantasy Points or
    FTN articles. Name the source for each number; mixing providers within a
    comparison is fine.
  - The guide points to a grimoire, a `v1.3_witch_usage.py` script and a benchmarks
    doc. None of them is in this project except this project's own benchmarks doc
    (above); don't look for the others.
  - Snap share comes from nflverse snap_counts.
- DPI and red-zone scripts: `v1_witch_dpi.py` (DPI drawn by receiver) and
  `v1_witch_redzone.py` (red-zone and end-zone looks by week, with team totals).
  Written by the Redraft Witch; code, method and test record are in the project doc
  `claude/v1_redzone_DPI_scripts.md`.
  - Why: nflverse logs every DPI as `play_type == "no_play"` with no
    `receiver_player_id`, so every target count built on nflverse (play-by-play
    targets, weekly stats, the cached docs, `per_route.py`) leaves DPIs out.
    `v1_witch_dpi.py` reads the intended receiver from the play description and
    matches jersey number and team to the nflverse roster.
  - Setup: both scripts are in the coven repo:
    `coven/shared/v1_witch_dpi.py` and `coven/shared/v1_witch_redzone.py`.
    The repo copies were checked against the doc's copy checks (`bfed932eaf16`,
    `e88be7e229b5`) and its settled lines (Tre Harris: 2 DPIs for 54 yards in Weeks
    1–2; Fannin Weeks 1–5 red-zone targets 0, 0, 2, 1, 0 vs team 1, 4, 4, 4, 2) on
    Oct 19, 2026; no need to rerun them. If the clone or a run is blocked even after
    my go, stop (instructions, step 1); never rebuild or retype the doc's scripts.
  - Run: `python3 v1_witch_dpi.py "Name" "Name"` and
    `python3 v1_witch_redzone.py "Name" "Name"`, with names spelled as in nflverse
    weekly stats (e.g. "Harold Fannin Jr.", "Ollie Gordon II"). Both read the CSV
    files into `./witch_cache` and refresh them after 6 hours. Both are hard-coded
    to 2026; don't estimate a last-season comparison.
  - Definitions: red zone = inside the opponent's 20; end-zone target =
    `air_yards >= yardline_100`; two-point tries excluded. DPIs are not in the
    red-zone counts; the DPI script's `rz` column counts DPIs drawn inside the 20.
  - The DPI script prints every DPI it couldn't match. If one involves the player
    or a named alternative, name it and count it by hand from the description.
  - Red-zone samples are small: under ~20 looks, show the share anyway, marked †, with
    "† Not enough red-zone looks to confidently judge yet (X of 20)" under it (ground
    rules).
  - DPI committed by a defense is in neither script. Count it from play-by-play
    (`penalty_type` containing "Defensive Pass Interference", grouped by
    `defteam`, regular season), and check that the league total matches the DPI
    script's header count.
  - The scripts' notes mention the grimoire and a "guardrail 19". Those belong to
    the Redraft Witch's project; don't look for them.
- Benchmark table: `coven/shared/bench/v1_witch_bench.py`, in the same clone.
  - Run: `python3 coven/shared/bench/v1_witch_bench.py "Name"`, plus `--since N` for
    the current-role window (N = its first week) and `--team XXX` if the name is
    ambiguous. Run it from the same working folder as the other scripts, so
    `witch_cache` is shared. Names as in nflverse weekly stats.
  - `--pool WR` (TE only): ranks a TE among WR seasons instead of TE seasons. Use it
    whenever he's competing with a WR for the slot (flex, or a WR named as an
    alternative). His figure is still adjusted with the TE fit; only the ranking pool
    changes. The header says "ranked among WRs" and the fine print names the pool.
    Expect his percentiles to drop, most of all in the per-route stats (Trey McBride
    through Week 12: yards per route 84th among TEs, 70th among WRs). There's no RB
    pool: an RB's role (carries) has no WR counterpart.
  - It prints a markdown table (each cell is the value with its percentile, e.g.
    "16.6% (69th)"; a second column for the window), any † lines, and one italic
    fine-print line. Paste all of it as printed.
  - Stats: WR and TE: snap share, route share, target share, first-read share (FTN
    charting, `read_thrown == 1`), red-zone target share, end-zone targets per game,
    targets, yards and first downs per route. RB: snap share, route share, carry
    share, red-zone and inside-5 carry share, target share, weighted opportunity per
    game (1.28 × red-zone carries + 2.39 × red-zone targets + 0.47 × other carries +
    1.54 × other targets), and the three per-route stats.
  - Percentile: among full seasons at his position with 8+ games, 2018–2025
    (first-read share 2022–2025), after adjusting his figure for the games it rests
    on. The adjustment comes from how well a player's first n games predicted the
    rest of his season (`bench_fit.csv`), so a hot 4-game stretch isn't ranked like a
    full season. Route share uses 2025 seasons and snap share's adjustment.
    Per-route stats rank among 2025 seasons with WR 250+, TE 200+ or RB 100+ routes
    (93 WRs, 48 TEs, 65 RBs), unadjusted.
  - Reading it: a typical top-24 WR sits near the 90th percentile in target share, a
    typical top-12 TE near the 93rd, and a typical top-24 RB near the 86th in carry
    share.
  - Minimums: 20 targets for the target-based stats, 20 carries for carry share, 20
    team red-zone looks for red-zone and inside-5 shares, 20 touches for weighted
    opportunity, and the route minimum for per-route stats. Below one, the cell still
    shows the value and percentile, marked †, and a line under the table gives the
    count ("† Not enough routes to confidently judge yet: Wks 8–11 140 of 250").
  - FTN charting can lag a few days behind play-by-play; the fine print names the
    weeks it covers. Name any completed week it's missing.
  - Its routes come from the same PFF tables as `per_route.py`. If the two disagree
    on a week's routes, say so.
  - The reference tables (`bench_fit.csv`, `bench_pct.csv`) are rebuilt with
    `build_ref.py` from the benchmarks_v2 data; don't rebuild them in a chat.
- QB splits and grades: PFF (pressure, blitz, play-action, time in pocket,
  turnover-worthy plays, pass-block and pass-rush grades), Next Gen Stats (time to
  throw, aggressiveness, CPOE), rbsdm.com (EPA and CPOE by QB), Fantasy Points, FTN,
  ESPN pass-rush and pass-block win rates.
- Weather: NFL weather pages (e.g. RotoWire's) and forecast services; recheck on
  game day. For games already played, the nflverse play-by-play `weather` column
  has a text description with conditions, temperature and wind (e.g. "Steady rain
  ... Wind: E 11 mph"); read wind from that text, because the numeric `wind` and
  `temp` columns are often empty. If the text is missing for an outdoor game, say
  so.
- Prop lines: BetMGM, FanDuel and DraftKings player-prop pages, or BettingPros.
  Newspaper odds roundups (e.g., the Philadelphia Inquirer) often list props too.
- Consensus rankings: FantasyPros weekly ECR (1QB and superflex for QBs).
- Injuries and QB news: team sites, beat writers and RotoWire/CBS/NBC player news
  (search "{team} injury report week {N}" and "{player} injury update").
- PFF fantasy takeaways (role context): PFF's weekly "Recap: immediate fantasy
  football takeaways" articles. These are not the PFF route tables that
  `per_route.py` reads.
  - When: only when step 1 finds a role change, a breakout, or a teammate exit the
    box score doesn't explain. Not a default pull; a combined page is long.
  - Use for: why a role changed. Snap splits by down and personnel (11/12/13),
    goal-line and short-yardage roles, backfield and receiver rotations, in-game
    injury exits, and who picked up an injured player's work. Each is a lead:
    confirm it with `per_route.py` and nflverse snap counts before it supports a
    current-role window or a breakout call. Personnel splits are PFF's own numbers:
    label them as PFF's, give the games they cover, and don't let them carry the
    call alone. Cite each article in Sources.
  - Don't use for: snap share (nflverse snap_counts), routes, route share or TPRR
    (`per_route.py`); when PFF's count differs, ours wins. Nor for current injury
    status: use the official report (above). The articles have no coverage data,
    grades, YPRR or first-read share.
  - Finding them: the URL changes week to week (one combined page, or separate
    Thursday, Sunday and Monday recaps plus single-game pieces). Don't guess URLs.
    1. Search pff.com for "NFL Week {N} Recap immediate fantasy football
       takeaways". Fallback: "PFF Week {N} fantasy takeaways {team}".
    2. Keep only current-season results; the titles repeat every year.
    3. Fetch the article(s) covering his game and the opponent's.
    4. Combined pages run past 100k characters. If his game isn't in the first
       part, fetch the next part (the fetch note gives the offset).
  - Timing: usually posted the night of the game; Sunday's may be updated
    overnight. If an article reports news that changes the decision, flag it right
    away (ground rules).
