# Live scorecard: grades past weeks' projections against actual fantasy points.
# Added 2026-09-28. Run by the scheduled task after 09b (and by hand any time).
#
# Design (decided with the user 2026-09-28):
#   - Which projection is graded: for each team-game, the LATEST run made
#     before that game was played. In practice that's Friday's run, and
#     Tuesday's for Thursday games (played before Friday's run).
#   - Weeks 1-3 of 2026 were rebuilt afterwards (13a_backfill_history.R; final
#     lines, today's model) and are graded separately (source = "rebuilt").
#     Live grading starts with week 4.
#   - If the projected kicker didn't kick in the game (injury, cut, benched),
#     the game is left out of the accuracy numbers and counted as a "wrong
#     starter" instead. If the team attempted no kicks at all, the projected
#     kicker is graded with 0 points.
#   - Since 2026-11-03: weeks 1-4 were also rebuilt with BOTH models (13a_backfill_new_model.R,
#     sources "rebuilt_new" / "rebuilt_prev"). The focal comparison is new_model_season vs
#     previous_model_season (rebuilt weeks 1-4 + the live projections from week 5), on identical
#     games, with the paired difference in data/scorecard_new_vs_previous.csv.
#   - Since 2026-10-06 (week 5) the live projection comes from the new model
#     (09n_new_model.R). The previous model ran alongside through week 12; its rows
#     (source = "prev_model") are graded the same way, on their own. It was retired
#     after week 12 (#52), so the new-vs-previous comparison covers weeks 1-12 only
#     (the pairing below drops weeks without previous-model rows). Live weeks before
#     week 5 were the previous model.
#   - Also since 2026-10-06: data/scorecard_dome_accurate.csv tracks one group the
#     new model may run low on (test #38): games played indoors (dome, or roof
#     recorded as closed) by kickers whose 40-49 accuracy going in was 82.2% or
#     better. It compares their actual 40-49 yard attempts per game with each
#     model's expected attempts.
#   Scoring: 3/4/5 per made FG (0-39 / 40-49 / 50+ yards), -1 per missed FG
#   (blocked included), +1 per made XP - credited to the kicker who kicked.
#
# Reads data/projection_history.csv (09b, 13a) and nflverse play-by-play and
# schedules. Writes data/scorecard_games.csv (one row per graded kicker-game)
# and data/scorecard_summary.csv (per week and per source, plus all weeks).
#
# Columns in the summary:
#   graded / wrong_starter : kicker-games graded / left out because someone else kicked
#   mse_model / mse_ppg / mse_league : mean squared error of the projection, of
#     the kicker's points per game going into the week (league average for a
#     kicker with no history yet), and of the league average
#   bias : average projection minus average actual
#   range_hit / range_claimed : share of actual scores inside the middle-80%
#     range vs the probability the model said the range held
#   rank_corr : Spearman correlation between projected and actual points
#   top12_minus_rest : average actual points of the 12 highest projections
#     minus the average of the rest (is the ranking useful?)

suppressMessages({library(dplyr); library(readr)})
source("00_nflverse_data.R")

HISTORY_PATH <- "data/projection_history.csv"
PREV_MODEL_LAST_WEEK <- 12   # 2026: the previous model was retired after week 12 (#52). Its week-13 rows from the
                             # 2026-12-01 run (made before the switch) are ignored, so every comparison stops at week 12.
if (!file.exists(HISTORY_PATH)) stop("No ", HISTORY_PATH, " yet - run 09b first.")
hist <- read_csv(HISTORY_PATH, show_col_types = FALSE, col_types = cols(run_date = col_character(), gameday = col_character()))
seasons <- sort(unique(hist$season))
pbp <- load_pbp_data(seasons)
sched <- load_schedule_data(seasons)
done <- sched |> filter(!is.na(result)) |> pull(game_id)

# Actual points by kicker
fg <- pbp |> filter(field_goal_attempt == 1, !is.na(kicker_player_id)) |>
  mutate(pts = ifelse(field_goal_result == "made", ifelse(kick_distance <= 39, 3, ifelse(kick_distance <= 49, 4, 5)), -1)) |>
  group_by(game_id, posteam, kicker_player_id) |> summarise(fg_pts = sum(pts), .groups = "drop")
xp <- pbp |> filter(extra_point_attempt == 1, !is.na(kicker_player_id)) |>
  group_by(game_id, posteam, kicker_player_id) |> summarise(xp_pts = sum(extra_point_result == "good", na.rm = TRUE), .groups = "drop")
kicked <- full_join(fg, xp, by = c("game_id", "posteam", "kicker_player_id")) |>
  mutate(actual = coalesce(fg_pts, 0) + coalesce(xp_pts, 0))
team_kicked <- kicked |> distinct(game_id, posteam) |> mutate(team_had_kicks = TRUE)

# The graded projection per team-game: latest run before the game; live preferred over rebuilt.
# The previous model's rows (source = "prev_model") are graded separately: its latest run before the game.
graded_proj <- bind_rows(
  hist |> filter(game_id %in% done, !played_at_run, !source %in% c("prev_model", "rebuilt_new", "rebuilt_prev")) |>
    mutate(src_rank = ifelse(source == "live", 1, 2)) |>
    group_by(game_id, team) |> filter(src_rank == min(src_rank)) |>
    slice_max(run_date, n = 1, with_ties = FALSE) |> ungroup() |> select(-src_rank),
  hist |> filter(game_id %in% done, !played_at_run, source %in% c("prev_model", "rebuilt_new", "rebuilt_prev")) |>
    group_by(game_id, team, source) |> slice_max(run_date, n = 1, with_ties = FALSE) |> ungroup()) |>
  filter(!(source == "prev_model" & week > PREV_MODEL_LAST_WEEK))

games <- graded_proj |>
  left_join(kicked |> select(game_id, team = posteam, kicker_player_id, actual), by = c("game_id", "team", "kicker_player_id")) |>
  left_join(team_kicked |> rename(team = posteam), by = c("game_id", "team")) |>
  mutate(team_had_kicks = coalesce(team_had_kicks, FALSE),
         wrong_starter = is.na(actual) & team_had_kicks,
         actual = ifelse(!team_had_kicks, 0, actual),
         in_range = actual >= outcome_low & actual <= outcome_high)
write_csv(games |> mutate(across(where(is.double), ~ round(.x, 4))), "data/scorecard_games.csv")

grade <- function(d) {
  g <- d |> filter(!wrong_starter)
  top <- (if ("week" %in% names(g)) group_by(g, week) else g) |>
    mutate(r = rank(-projected_points, ties.method = "first")) |> ungroup()  # rank within each week
  tibble(graded = nrow(g), wrong_starter = sum(d$wrong_starter),
         mse_model = mean((g$actual - g$projected_points)^2), mse_ppg = mean((g$actual - coalesce(g$kicker_ppg_pre, g$league_ppg))^2),
         mse_league = mean((g$actual - g$league_ppg)^2), bias = mean(g$projected_points) - mean(g$actual),
         range_hit = mean(g$in_range), range_claimed = mean(g$outcome_range_prob),
         rank_corr = if (nrow(g) > 2) cor(g$projected_points, g$actual, method = "spearman") else NA_real_,
         top12_minus_rest = mean(top$actual[top$r <= 12]) - mean(top$actual[top$r > 12]))
}
# --- The focal comparison: new model vs previous model, whole season, identical games (added 2026-11-03) ---
# new_model_season      = weeks 1-4 rebuilt with the new model (13a_backfill_new_model.R) + the live new model from week 5
# previous_model_season = weeks 1-4 rebuilt with the previous model                      + the previous model from week 5
# Weeks 1-4 use the schedule's final betting lines for both models (a live run saw earlier lines);
# from week 5 both are the projections actually made each week. NEW_MODEL_FIRST_LIVE_WEEK = 5.
NEW_MODEL_FIRST_LIVE_WEEK <- 5
cmp <- bind_rows(
  games |> filter(source == "rebuilt_new" | (source == "live" & week >= NEW_MODEL_FIRST_LIVE_WEEK & week <= PREV_MODEL_LAST_WEEK)) |> mutate(source = "new_model_season"),
  games |> filter(source == "rebuilt_prev" | (source == "prev_model" & week >= NEW_MODEL_FIRST_LIVE_WEEK & week <= PREV_MODEL_LAST_WEEK)) |> mutate(source = "previous_model_season"))
# paired difference: the same kicker-games graded under both models (squared error, new minus previous; negative = new is better)
pair <- inner_join(
  cmp |> filter(source == "new_model_season", !wrong_starter) |> select(game_id, team, kicker_player_id, week, actual, new = projected_points, new_hit = in_range),
  cmp |> filter(source == "previous_model_season", !wrong_starter) |> select(game_id, team, kicker_player_id, prev = projected_points, prev_hit = in_range),
  by = c("game_id", "team", "kicker_player_id")) |> mutate(d = (actual - new)^2 - (actual - prev)^2)
pair_stats <- function(x) tibble(games = nrow(x), mse_new = mean((x$actual - x$new)^2), mse_previous = mean((x$actual - x$prev)^2),
  mean_diff = mean(x$d), se_diff = sd(x$d) / sqrt(nrow(x)), z = mean(x$d) / (sd(x$d) / sqrt(nrow(x))),
  rank_corr_new = suppressWarnings(cor(x$new, x$actual, method = "spearman")), rank_corr_previous = suppressWarnings(cor(x$prev, x$actual, method = "spearman")),
  weeks_new_better = NA_integer_)
pair_tbl <- bind_rows(pair |> group_by(week) |> group_modify(~ pair_stats(.x)) |> ungroup() |> mutate(week = as.character(week)),
                      pair_stats(pair) |> mutate(week = "all", weeks_new_better = sum((pair |> group_by(week) |> summarise(m = mean(d)) |> pull(m)) < 0))) |>
  mutate(across(where(is.double), ~ round(.x, 3)))
write_csv(pair_tbl, "data/scorecard_new_vs_previous.csv")
message("New vs previous model, same games, whole season (squared error; negative difference = new better):")
print(as.data.frame(pair_tbl))
games_all <- bind_rows(games, cmp)

summary_tbl <- bind_rows(
  games_all |> group_by(source, season, week) |> group_modify(~ grade(.x)) |> ungroup() |> mutate(week = as.character(week)),
  games_all |> group_by(source, season) |> group_modify(~ grade(.x)) |> ungroup() |> mutate(week = "all")) |>
  arrange(source, season, week) |> mutate(across(where(is.double), ~ round(.x, 3)))
write_csv(summary_tbl, "data/scorecard_summary.csv")
message("Scorecard: ", nrow(games), " kicker-games graded or checked (", sum(games$wrong_starter), " wrong starter)")
print(as.data.frame(summary_tbl))

# --- Accurate dome kickers' 40-49 yard attempts (added 2026-10-06, test #38) -------------
# The new model expects about 0.55 attempts per game from 40-49 for this group; in 2023-25
# they averaged 0.81, in 2016-22 about 0.59. This table shows which it is tracking.
ACCURATE_4049 <- 0.822   # top third of kicker 40-49 accuracy over 2016-2025
TRACK_PATH <- "data/scorecard_dome_accurate.csv"
if (all(c("exp_att_4049", "is_enclosed", "krate_4049") %in% names(games))) {
  att <- pbp |> filter(field_goal_attempt == 1, !is.na(kicker_player_id), kick_distance >= 40, kick_distance <= 49) |>
    count(game_id, team = posteam, kicker_player_id, name = "att_4049")
  indoors <- sched |> transmute(game_id, played_indoors = roof %in% c("dome", "closed"))   # the roof as recorded after the game
  grp <- games |> left_join(indoors, by = "game_id") |> filter(!wrong_starter, !is.na(exp_att_4049), played_indoors, krate_4049 >= ACCURATE_4049) |>
    left_join(att, by = c("game_id", "team", "kicker_player_id")) |> mutate(att_4049 = coalesce(att_4049, 0L))
  track <- grp |> group_by(source, season) |>
    summarise(kicker_games = n(), actual_att_4049_per_game = round(mean(att_4049), 3), expected_att_4049_per_game = round(mean(exp_att_4049), 3),
              actual_points_per_game = round(mean(actual), 2), projected_points_per_game = round(mean(projected_points), 2), .groups = "drop")
  write_csv(track, TRACK_PATH)
  message("Accurate dome kickers (40-49 accuracy ", ACCURATE_4049, "+, roof closed or dome): ", if (nrow(track)) "" else "no graded games yet")
  if (nrow(track)) print(as.data.frame(track))
}
