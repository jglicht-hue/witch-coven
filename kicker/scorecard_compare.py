"""Weekly model evaluation for Kicker Wizerd (added 2026-11-17, Kicker Wizerd chat).

Use:  python3 -I scorecard_compare.py kd/kicker/latest/scorecard_games.csv \
          [--dome kd/kicker/latest/scorecard_dome_accurate.csv] [--boot 2000] [--seed 1]
Prints markdown tables: new model vs previous model vs kicker PPG vs league average,
for the season so far and for live weeks only (week 5 on).

Comparison sets (season to date):
  new model      = rebuilt_new (weeks 1-4) + live (week 5 on)
  previous model = rebuilt_prev (weeks 1-4) + prev_model (week 5 on)
  PPG            = kicker_ppg_pre (league_ppg when missing, as 13_scorecard.R does)
  league average = league_ppg
Wrong-starter rows are dropped; rows are paired on week, game and team so every method is
graded on the same kicker-games.

Measures: squared error (MSE); bias (projection - actual) and 80% range hit vs claimed
(models only); within-week Spearman rank correlation, averaged over weeks weighted by
kicker-games (models and PPG; a constant can't rank); the same among pre-game top-16 kickers
(top16pre; picking the group by PPG squeezes PPG's spread, so it handicaps PPG); top-12 picks
(each method's 12 highest each week: average actual points, overlap, disputed picks).

Previous model (updated 2026-12-01, #52): it was retired after 2026 week 12, so it has
rows for weeks 1-12 only. The new model, PPG and league average are graded on every week;
the new-vs-previous head-to-head is reported separately on weeks 1-12 (PREV_LAST_WEEK).

Uncertainty: every measure is built from per-week sums, so whole weeks are resampled with
replacement (week-block bootstrap, as in test #44). For each head-to-head the script reports
the difference, a 90% interval, the share of resamples in which the first method is better,
weeks won, and a rough number of kicker-games needed to reach z = 2.
Verdict words (project evidence bar, 2026-10-06): "ahead" at 95%+ of resamples, "leaning"
at 75-95%, otherwise "tied".

Benchmarks (2016-2025, test #44, claude/44_trailing_ppg_log.md): the model beat PPG by 0.59
squared error, within-week Spearman 0.19 vs 0.10 (top 16: 0.18 vs 0.09); the model trailed
PPG on squared error in 19% of 4-week runs.

Needs pandas and numpy only.
"""
import argparse
import numpy as np
import pandas as pd

BENCH = {"mse_gap": 0.59, "rho_new": 0.19, "rho_ppg": 0.10, "rho16_new": 0.18, "rho16_ppg": 0.09,
         "trail_share_4wk": 0.19}
DOME_ACC = 0.822
METHODS = ["new", "prev", "ppg"]
PREV_LAST_WEEK = 12   # 2026: previous model retired after week 12 (#52)
LABEL = {"new": "New model", "prev": "Previous model", "ppg": "Kicker PPG", "league": "League avg"}


def spearman(x, y):
    x, y = pd.Series(x).rank(), pd.Series(y).rank()
    if x.std() == 0 or y.std() == 0:
        return np.nan
    return float(np.corrcoef(x, y)[0, 1])


def load(path):
    d = pd.read_csv(path)
    d = d[~d.wrong_starter.astype(str).str.upper().eq("TRUE")].copy()
    d["kicker_ppg_pre"] = d.kicker_ppg_pre.fillna(d.league_ppg)
    new = pd.concat([d[(d.source == "rebuilt_new") & (d.week <= 4)], d[(d.source == "live") & (d.week >= 5)]])
    prev = pd.concat([d[(d.source == "rebuilt_prev") & (d.week <= 4)], d[(d.source == "prev_model") & (d.week >= 5)]])
    key = ["season", "week", "game_id", "team"]
    keep = key + ["kicker_player_name", "actual", "kicker_ppg_pre", "league_ppg", "top16pre",
                  "projected_points", "in_range", "outcome_range_prob", "is_enclosed", "krate_4049"]
    m = new[keep].merge(prev[key + ["projected_points", "in_range", "outcome_range_prob"]], on=key,
                        suffixes=("_new", "_prev"), how="left")
    m = m.rename(columns={"projected_points_new": "new", "projected_points_prev": "prev",
                          "kicker_ppg_pre": "ppg", "league_ppg": "league"})
    m["top16pre"] = m.top16pre.astype(str).str.upper().eq("TRUE")
    paired = m.projected_points_prev.notna() if "projected_points_prev" in m else m.prev.notna()
    unpaired = int(((m.week <= PREV_LAST_WEEK) & ~paired).sum()) + (len(prev) - int(paired.sum()))
    return m, unpaired


def week_table(m, methods=METHODS):
    models = [k for k in ("new", "prev") if k in methods]
    pairs = [("new", "ppg")] + ([("new", "prev")] if "prev" in methods else [])
    rows = []
    for w, g in m.groupby("week"):
        r = {"week": w, "n": len(g), "act_sum": g.actual.sum()}
        for k in methods + ["league"]:
            r["sse_" + k] = ((g[k] - g.actual) ** 2).sum()
        for k in models:
            r["err_" + k] = (g[k] - g.actual).sum()
            r["hit_" + k] = g["in_range_" + k].astype(str).str.upper().eq("TRUE").sum()
            r["claim_" + k] = g["outcome_range_prob_" + k].sum()
        g16 = g[g.top16pre]
        r["n16"] = len(g16)
        tops = {}
        for k in methods:
            r["rho_" + k] = spearman(g[k], g.actual)
            r["rho16_" + k] = spearman(g16[k], g16.actual) if len(g16) > 2 else np.nan
            tops[k] = set(g.nlargest(12, k).index)
            r["top12_" + k] = g.loc[list(tops[k]), "actual"].mean()
        for a, b in pairs:
            only_a, only_b = tops[a] - tops[b], tops[b] - tops[a]
            r[f"overlap_{a}_{b}"] = len(tops[a] & tops[b])
            r[f"ndisp_{a}_{b}"] = len(only_a)
            r[f"dispA_{a}_{b}"] = g.loc[list(only_a), "actual"].sum()
            r[f"dispB_{a}_{b}"] = g.loc[list(only_b), "actual"].sum()
        rows.append(r)
    return pd.DataFrame(rows)


def agg(W, methods=METHODS):
    """Season-level measures from per-week sums (works on bootstrap resamples too)."""
    models = [k for k in ("new", "prev") if k in methods]
    pairs = [("new", "ppg")] + ([("new", "prev")] if "prev" in methods else [])
    n, n16 = W.n.sum(), W.n16.sum()
    out = {}
    for k in methods + ["league"]:
        out["mse_" + k] = W["sse_" + k].sum() / n
    for k in methods:
        ok = W["rho_" + k].notna()
        out["rho_" + k] = np.average(W.loc[ok, "rho_" + k], weights=W.loc[ok, "n"])
        ok16 = W["rho16_" + k].notna()
        out["rho16_" + k] = np.average(W.loc[ok16, "rho16_" + k], weights=W.loc[ok16, "n16"]) if ok16.any() else np.nan
        out["top12_" + k] = W["top12_" + k].mean()
    for k in models:
        out["bias_" + k] = W["err_" + k].sum() / n
        out["hit_" + k] = W["hit_" + k].sum() / n
        out["claim_" + k] = W["claim_" + k].sum() / n
    for a, b in pairs:
        nd = W[f"ndisp_{a}_{b}"].sum()
        out[f"overlap_{a}_{b}"] = W[f"overlap_{a}_{b}"].mean()
        out[f"ndisp_{a}_{b}"] = nd
        out[f"dispA_{a}_{b}"] = W[f"dispA_{a}_{b}"].sum() / nd if nd else np.nan
        out[f"dispB_{a}_{b}"] = W[f"dispB_{a}_{b}"].sum() / nd if nd else np.nan
    out["n"], out["n16"], out["weeks"] = n, n16, len(W)
    return out


# (name, function giving "first method better" difference, label)
CONTRASTS = [
    ("Squared error (lower better)", lambda o, a, b: o["mse_" + b] - o["mse_" + a]),
    ("Rank correlation, all kickers", lambda o, a, b: o["rho_" + a] - o["rho_" + b]),
    ("Rank correlation, top 16", lambda o, a, b: o["rho16_" + a] - o["rho16_" + b]),
    ("Top-12 picks, avg actual pts", lambda o, a, b: o["top12_" + a] - o["top12_" + b]),
]


def week_wins(W, a, b, name):
    if name.startswith("Squared"):
        s = (W["sse_" + b] - W["sse_" + a])
    elif name.endswith("all kickers"):
        s = W["rho_" + a] - W["rho_" + b]
    elif name.endswith("top 16"):
        s = W["rho16_" + a] - W["rho16_" + b]
    else:
        s = W["top12_" + a] - W["top12_" + b]
    s = s.dropna()
    return int((s > 0).sum()), len(s)


def verdict(share, a, b):
    if share >= 0.95:
        return f"{LABEL[a]} ahead"
    if share <= 0.05:
        return f"{LABEL[b]} ahead"
    if share >= 0.75:
        return f"leaning {LABEL[a]}"
    if share <= 0.25:
        return f"leaning {LABEL[b]}"
    return "tied"


def report(W, title, boot, rng, methods=METHODS):
    has_prev = "prev" in methods
    pairs = [("new", "ppg")] + ([("new", "prev")] if has_prev else [])
    o = agg(W, methods)
    idx = rng.integers(0, len(W), size=(boot, len(W)))
    B = [agg(W.iloc[i], methods) for i in idx]
    cols = ["new"] + (["prev"] if has_prev else []) + ["ppg"]
    def row(label, vals):
        print(f"| {label} | " + " | ".join(vals) + " |")
    print(f"\n## {title}: {o['weeks']} weeks, {o['n']} kicker-games ({o['n16']} pre-game top 16)\n")
    print("| Measure | " + " | ".join(LABEL[k] for k in cols + ["league"]) + " |\n|" + "---|" * (len(cols) + 2))
    row("Squared error", [f"{o['mse_' + k]:.2f}" for k in cols + ["league"]])
    row("Bias (projection − actual)", [f"{o['bias_' + k]:+.2f}" if k in ("new", "prev") else "—" for k in cols] + ["—"])
    row("80% range hit (claimed)", [f"{o['hit_' + k]:.1%} ({o['claim_' + k]:.1%})" if k in ("new", "prev") else "—" for k in cols] + ["—"])
    row("Rank correlation, all kickers", [f"{o['rho_' + k]:.3f}" for k in cols] + ["can't rank"])
    row("Rank correlation, top 16", [f"{o['rho16_' + k]:.3f}" for k in cols] + ["can't rank"])
    row("Top-12 picks, avg actual pts", [f"{o['top12_' + k]:.2f}" for k in cols] + ["—"])
    for a, b in pairs:
        print(f"\nTop-12 lists, {LABEL[a]} vs {LABEL[b]}: share {o[f'overlap_{a}_{b}']:.1f} of 12 per week; "
              f"{o[f'ndisp_{a}_{b}']} disputed picks averaged {o[f'dispA_{a}_{b}']:.2f} ({LABEL[a]} only) vs "
              f"{o[f'dispB_{a}_{b}']:.2f} ({LABEL[b]} only).")
    print("\n| Head-to-head | Measure | Difference (+ = first better) | 90% interval | Share of resamples first better | Weeks won | Verdict | Games to reach z = 2 |")
    print("|---|---|---|---|---|---|---|---|")
    for a, b in pairs:
        for name, f in CONTRASTS:
            est = f(o, a, b)
            bs = np.array([f(x, a, b) for x in B], dtype=float)
            bs = bs[~np.isnan(bs)]
            lo, hi = np.percentile(bs, [5, 95])
            share = (bs > 0).mean()
            sd = bs.std(ddof=1)
            z = abs(est) / sd if sd > 0 else np.inf
            if z >= 2:
                need = "already"
            elif z < 0.5:
                need = "no edge visible"
            else:
                need = f"~{int(round(o['n'] * (2 / z) ** 2, -1))}"
            won, tot = week_wins(W, a, b, name)
            print(f"| {LABEL[a]} vs {LABEL[b]} | {name} | {est:+.3f} | {lo:+.3f} to {hi:+.3f} | {share:.0%} | {won} of {tot} | "
                  f"{verdict(share, a, b)} | {need} |")
    return o


def per_week(W):
    print("\n## By week\n")
    print("| Week | Games | New | Previous | PPG | League | Best squared error | Rank corr new / PPG |\n|---|---|---|---|---|---|---|---|")
    for _, r in W.iterrows():
        mse = {k: r["sse_" + k] / r.n for k in METHODS + ["league"] if not pd.isna(r.get("sse_" + k, np.nan))}
        best = min(mse, key=mse.get)
        print(f"| {int(r.week)}{'*' if r.week <= 4 else ''} | {int(r.n)} | {mse['new']:.2f} | {(f"{mse['prev']:.2f}" if 'prev' in mse else '—')} | {mse['ppg']:.2f} | "
              f"{mse['league']:.2f} | {LABEL[best]} | {r.rho_new:.2f} / {r.rho_ppg:.2f} |")
    print("\n*Weeks 1-4 rebuilt afterwards with final lines.")


def dome_group(m, dome_path):
    print("\n## Accurate kickers indoors\n")
    g = m[(m.krate_4049 >= DOME_ACC) & (m.is_enclosed >= 0.5)]
    for k in ("new", "prev"):
        gk, mk = g[g[k].notna()], m[m[k].notna()]
        gb = (gk[k] - gk.actual).mean()
        ob = (mk[k] - mk.actual).mean()
        se = np.sqrt(((mk[k] - mk.actual) ** 2).mean()) / np.sqrt(len(gk)) if len(gk) else np.nan
        print(f"- {LABEL[k]}: group bias {gb:+.2f} on {len(gk)} kicker-games vs {ob:+.2f} overall; "
              f"gap {gb - ob:+.2f} (standard error ≈ {se:.2f}, z ≈ {(gb - ob) / se:.1f}). "
              "The quirk flag says projections run too LOW for this group (a negative gap).")
    print("  (Group picked from krate_4049 ≥ 0.822 and is_enclosed ≥ 0.5, the projection's expected venue; "
          "the pipeline's file below uses the roof as recorded.)")
    if dome_path:
        print("\nPipeline file (`scorecard_dome_accurate.csv`):\n")
        dd = pd.read_csv(dome_path)
        try:
            print(dd.to_markdown(index=False))
        except ImportError:  # to_markdown needs the tabulate package
            print(dd.to_string(index=False))


def benchmarks(o):
    print("\n## Against 2016-2025 (test #44)\n")
    print(f"- Squared error, PPG minus new: 2026 {o['mse_ppg'] - o['mse_new']:+.2f} vs +{BENCH['mse_gap']:.2f} historically "
          f"(model trailed PPG in {BENCH['trail_share_4wk']:.0%} of 4-week runs).")
    print(f"- Rank correlation, all kickers: 2026 new {o['rho_new']:.2f} / PPG {o['rho_ppg']:.2f} vs "
          f"{BENCH['rho_new']:.2f} / {BENCH['rho_ppg']:.2f} historically.")
    print(f"- Rank correlation, top 16: 2026 new {o['rho16_new']:.2f} / PPG {o['rho16_ppg']:.2f} vs "
          f"{BENCH['rho16_new']:.2f} / {BENCH['rho16_ppg']:.2f} historically.")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("games")
    p.add_argument("--dome", default=None)
    p.add_argument("--boot", type=int, default=2000)
    p.add_argument("--seed", type=int, default=1)
    a = p.parse_args()
    rng = np.random.default_rng(a.seed)
    m, unpaired = load(a.games)
    NP = ["new", "ppg"]
    W = week_table(m, NP)                                  # every week: new model, PPG, league average
    mp = m[m.prev.notna() & (m.week <= PREV_LAST_WEEK)]
    Wp = week_table(mp)                                    # weeks 1-12: with the previous model
    print(f"# Model evaluation, 2026 weeks {int(W.week.min())}-{int(W.week.max())}")
    print(f"Week-block bootstrap, {a.boot} resamples. Wrong starters dropped. Rows missing a previous-model match in weeks 1-{PREV_LAST_WEEK}: {unpaired}.")
    o = report(W, "Season so far", a.boot, rng, NP)
    report(W[W.week >= 5].reset_index(drop=True), "Live only (week 5 on)", a.boot, rng, NP)
    print(f"\n# New model vs previous model (final: weeks 1-{int(Wp.week.max())}; the previous model was retired after week {PREV_LAST_WEEK})")
    report(Wp, f"Weeks 1-{int(Wp.week.max())}", a.boot, rng)
    report(Wp[Wp.week >= 5].reset_index(drop=True), f"Live weeks 5-{int(Wp.week.max())}", a.boot, rng)
    W = W.merge(Wp[["week", "sse_prev"]], on="week", how="left")
    per_week(W)
    benchmarks(o)
    dome_group(m, a.dome)


if __name__ == "__main__":
    main()
