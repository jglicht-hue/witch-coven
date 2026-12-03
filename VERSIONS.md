# Versions

Projects pin a commit from this list. Newest first. A pinned commit never changes.

| Date | Commit | What changed |
|---|---|---|
| 2026-12-03 | `73148f9` | Matchup `QB.md`: weather numbers from QB weather study v1.1 (two bad-wind games dropped): −0.12 points per mph of sustained wind, −2.5 for rain. Built on `3641efc` (branch `matchup-v2.19`). Pinned by Matchup v2.20. No script changed. |
| 2026-11-29 | `61e9dfd` | Matchup `QB.md`: weather line from QB weather study v1 (−0.10 per mph, −2.6 rain); replaced the unmeasured "15+ mph hurts passing". Pinned by Matchup v2.18. No script changed. (Row added Dec 3; its original row sat on branch `qb-weather-playbook`.) |
| 2026-11-28 | `0af4823` | Small samples shown with a † and a count under the table instead of hidden (owner, Nov 28): `shared/bench/v1_witch_bench.py` (three-column table, "value (percentile)"), Matchup `data_sources.md`, Dynasty `stash.md`. Pinned by Matchup v2.16 and Dynasty v4.7. |
| 2026-11-28 | `0295100` | `v1_witch_bench.py` finds its reference tables when copied out of the clone. Superseded as a pin by `0af4823`. |
| 2026-11-28 | `41981f8` | New `shared/bench/`: benchmark table (stat, value, percentile among 8+ game seasons at the position, adjusted for games played) replacing bands and carry-forward fits for Matchup; `build_ref.py` and its two reference CSVs; Matchup playbooks point to it. See CHECKS.md. |
| 2026-11-27 | `38dd42a` | Matchup `data_sources.md` red-zone line and Dynasty `stash.md`: "not enough ... to confidently judge yet" (owner's final wording). Pinned by Matchup v2.14 and Dynasty v4.6. No script changed. |
| 2026-11-26 | `aae162b` | Matchup `data_sources.md`: first-read share (WR, TE) from `shared/v1.3_witch_usage.py` (FTN charting), with the 2022–2025 band cut points; removes the line saying the project doesn't pull FTN; red-zone small-sample wording replaces "pattern, not a rate." No script changed. Superseded as a pin by `38dd42a`. |
| 2026-11-25 | `a764e47` | Adds `dynasty/tank_sim/` (4 scripts and a README; copied unchanged from the Dynasty doc `v1.2_Tank_Sim_Code.md`, behind Tank Plan v1.9). `rookie_draft.md` says to quote the newest Tank Plan and rerun the sim only once a week or after a notable change, saving the scenarios file and results to the next Tank Plan. Dynasty playbooks for the v4.3 instructions: text moved out with no rule changed (guardrail 16, 28 and 29 detail to `usage_tables.md`; value-source notes to `data_sources.md`; rule 2's hit rates to `rookie_draft.md`; taxi detail to `brew.md`; replaced November values to `history.md`); `stash.md` calls rule 5's bar "the breakout bar." CHECKS and README rows added. No existing script changed. For the Dynasty v4.3 instructions. |
| 2026-11-19 | `0e3b7c7` | `matchup/pipeline/build.py` v1.5 (weekly Matchup team docs): gaps between a rate and its expected or usual rate are shown as a % change (pass rate over expected, throw funnel, opponent-adjusted diff for rates); the throw funnel lists a cell when chance would produce its shift less than 5% of the time (replaces the flat 4/6 percentage-point cutoffs). Pinned by the Matchup weekly build task. No other script changed. |
| 2026-11-01 | `b149db7` | Adds `dynasty/rb_board/` (5 scripts and a README: the 2027 RB prospect board). `playbooks/dynasty/rookie_draft.md`: the draft order is the confirmed rule (non-playoff teams by lowest Max PF, owner Oct 21). README and CHECKS rows added. No existing script changed. For the Dynasty v3.12 instructions. |
| 2026-10-31 | `2e6b246` | Adds `dynasty/rb_prospect_study/` (8 scripts and a README, the study behind Dynasty brief v2.15 section 8). `playbooks/dynasty/rookie_draft.md`: rule 3 gains "for an RB, profile means receiving first" (owner, Oct 31). README and CHECKS rows added. No existing script changed. For the Dynasty v3.11 instructions. |
| 2026-10-22 | `37b67ea` | Redraft, Matchup and Dynasty `data_sources.md` playbooks: stop on a blocked run instead of retyping scripts. Pinned by Redraft v2.14, Matchup v2.8 and the Dynasty v3.10 draft. No script changed. |
| 2026-10-21 | `201469b` | Pinned by Redraft v2.13 (one commit for scripts and playbooks; scripts as `e286060`, playbooks as `25f01df`, `00e53ad` and `dd78d20`). |
| 2026-10-21 | `dd78d20` | Adds `playbooks/dynasty/` for the Dynasty Witch v3.10 draft. No script changed; scripts stay at `e286060`. |
| 2026-10-20 | `25f01df` | Adds `playbooks/redraft/` (data sources, brew, trade check, usage tables, profiles) for Redraft Witch v2.11. No script changed; scripts stay at `e286060`. |
| 2026-10-20 | `e286060` | Adds `kicker/09c_next_week_only.R` for the Wednesday look-ahead task. No other script changed. |
| 2026-10-19 | `00e53ad` | Matchup data-sources playbook: script paths for per-file downloads (`coven/...`). |
| 2026-10-19 | `e8c6d7e` | Adds `playbooks/matchup/` for Matchup Witch v2.7. No script changed. |
| 2026-10-19 | `8c5ccc5` | Adds `kicker/summary.R`, which writes the Kicker weekly summary. No other script changed. |
| 2026-10-19 | `f970d0d` | First checked set of scripts for all five projects (see `CHECKS.md`). Later commits on the same day only changed the README and this file. |
