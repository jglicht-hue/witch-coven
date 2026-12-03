# Matchup Witch playbook: QB

Read this for any QB in a matchup question (the player or an alternative). It is part of the project instructions, moved out so it is read only when needed. Steps refer to the core process in the instructions.

## Step 0 additions (current state)
- His own practice status and any hint of a benching or a backup taking
  first-team reps; and the opposing QB's status (a backup on the other side
  changes game script).
- His WRs, TEs and pass-catching RBs: who's out, who absorbs the work, and
  whether that player is better or worse against this coverage.
- Every offensive line starter's status, who replaces anyone out, and how the
  replacement has played. A backup tackle against a top edge rusher is the
  most common way a good QB matchup turns bad.
- Weather in detail, sized with the QB weather study
  (`claude/v1.1_QB_Weather_Study.md`) as in step 0 of the instructions: −0.12
  points per mph of sustained wind and −2.5 for rain at kickoff, added together,
  against his opponent-adjusted baseline. Above 20 mph it may be worse, but there
  aren't enough games to size it. Cold below 40°F and snow are described, not
  sized, and can't carry the call. Any other weather effect is "unmeasured."
  Final weather is part of the lineup-lock news.
- Pass rate over expected from the team doc, and what the implied total means
  for his TD chances.
- If I haven't said my league format (1QB vs superflex, passing TD points),
  ask along with the alternatives.

## Position deep dive (step 6)
- Production and style, this season vs last, week by week: snap share, dropbacks,
  pass attempts, completions, passing yards, TDs, INTs, sacks, designed rushes vs
  scrambles, rushing yards and TDs, carries inside the 10 and inside the 5
  (including sneaks), fantasy points. Flag any game he left early or was pulled.
- Style profile: aDOT, deep-throw rate (20+ air yards), time to throw, play-action
  rate, screen rate, shotgun rate, CPOE, EPA per dropback, TD rate, INT rate,
  turnover-worthy play rate (PFF) if a source has it, sack rate, pressure-to-sack
  rate, scramble rate. Flag every meaningful change from last season.
- Where his points come from: share from passing yards, passing TDs and rushing. A
  QB who gets a big share from rushing is less exposed to a tough pass defense and
  more exposed to a defense that contains QB runs.
- Target distribution: his top receivers' target and air-yards shares (team doc),
  who he looks to in the red zone, and whether that changed with any injury.
- His splits, with dropbacks for each: clean vs under pressure, blitzed vs not, man
  vs zone, play-action vs not, and by coverage shell (Cover 0/1/2/3/4/6) if a source
  has it. Report completion %, YPA, TD and INT rates, sack rate and EPA per dropback.
  The team docs have team-level clean/pressure and blitz/no-blitz EPA; individual
  splits come from PFF, Fantasy Points, FTN or past-season nflverse participation.
- Line each split up with what this defense does: if they blitz a lot, how does he
  do against the blitz, and does his team keep backs and TEs in to block? If they
  play mostly two-high zone, how does he do against Cover 2/4/6, and do they allow
  underneath completions and YAC? If they play a lot of man, does he have receivers
  who win against man?
- Defense by throw depth and location: completion %, YPA, TD rate, INT rate and EPA
  per attempt allowed on short (0–9 air yards), intermediate (10–19) and deep (20+)
  throws, and left/middle/right, vs the league average. Use the team doc's
  "Passing allowed by throw" grid and the QB's throw map (both cached); compute
  from play-by-play only for games after the doc's last game. Compare to where he
  throws most and how efficient he is there.
- Rushing path: his designed runs and scrambles per game against the defense's QB
  rushing and scramble rate allowed. Does the defense use a spy or contain rushers
  (scouting reports, beat writers)? Does his team call QB runs near the goal line?
- Turnover and sack risk: his INT rate, fumble rate and pressure-to-sack rate
  against the defense's INT rate, takeaway rate and sack rate. Name the defenders
  most responsible for takeaways and sacks.
- His receivers vs their coverage: for his top 2–3 pass-catchers, the likely CB,
  slot or safety matchup and how that defender has played. Don't redo a full WR
  analysis; flag only matchups that clearly open up or shut down a big share of his
  targets.
- Comps: find the QBs who faced this defense (current coordinator era) with the
  most similar profile: rushing volume (designed runs and scrambles per game), aDOT
  and deep-throw rate, time to throw, play-action rate, pressure-to-sack rate.
  Discount backups, garbage-time relief and any QB in his own offense. Show their
  stat lines plus pressure rate faced, sacks taken, deep-throw results and rushing.
- For the 2–3 closest comps, list their key dropbacks: every pressured dropback,
  deep throw (20+ air yards), red-zone dropback and scramble, with down, air yards,
  result, coverage and number of pass rushers where a source has them.
- No benchmarks exist for any QB stat; the benchmarks doc doesn't apply here.
