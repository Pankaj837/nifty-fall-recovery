"""Checks added after the results were known (December 2026): how fragile is the result? They are not new evidence.

Run from the repository root: python src/posthoc_checks.py
"""

from pathlib import Path

import numpy as np

from engine import Config, get_baseline, get_events, load_clean, prepare
from research_stats import diff_test

DATA = Path(__file__).resolve().parents[1] / "data" / "clean_nifty.csv"
PERIODS = {"development": (None, "2017-12-31"), "out-of-sample": ("2018-01-01", None)}
COST = 2 * Config().cost_per_side


def difference(df, cfg, start=None, end=None):
    ev, base = (f(df, cfg, start, end)["fwd_ret"] for f in (get_events, get_baseline))
    return {"n": len(ev), **diff_test(ev, base)}


def smallest_detectable_effect(result):
    """True difference (%) that a two-sided 5% test finds 80% of the time, from the bootstrap interval's width."""
    standard_error = (result["ci_hi_%"] - result["ci_lo_%"]) / (2 * 1.96)
    return (1.96 + 0.84) * standard_error


def random_trades(df, n_trades, hold=5, n_draws=10_000, seed=0):
    """Total net returns (%) of `n_trades` non-overlapping `hold`-day trades entered on random days.

    It is in the market as long as the event strategy, so it is a fairer comparison than buy and hold.
    """
    log_net = np.log1p(prepare(df, hold)["fwd_ret"].dropna().to_numpy() - COST)
    rng = np.random.default_rng(seed)
    free_days = len(log_net) - (n_trades - 1) * (hold - 1)
    totals = np.empty(n_draws)
    for i in range(n_draws):  # choosing among the free days, then re-inserting the held days, rules out overlaps
        starts = np.sort(rng.choice(free_days, n_trades, replace=False)) + np.arange(n_trades) * (hold - 1)
        totals[i] = np.expm1(log_net[starts].sum()) * 100
    return totals


def main():
    df = load_clean(DATA)
    variants = {
        "reported": Config(),
        "exit one day later (first wording)": Config(hold=6),
        "overlapping events kept": Config(decluster=False),
    }
    for period, (start, end) in PERIODS.items():
        for name, cfg in variants.items():
            r = difference(df, cfg, start, end)
            print(
                f"{period}, {name}: n={r['n']}, difference {r['diff_%']:+.2f}% "
                f"[{r['ci_lo_%']:+.2f}, {r['ci_hi_%']:+.2f}], detectable {smallest_detectable_effect(r):.1f}%"
            )
    print("\nThe robustness grid on the out-of-sample period:")
    for threshold in (-0.015, -0.02, -0.03):
        for hold in (1, 3, 5, 10):
            r = difference(df, Config(threshold, hold), *PERIODS["out-of-sample"])
            print(f"  {threshold:.1%}, hold {hold}: {r['diff_%']:+.2f}%, one-sided p = {r['p_one_sided']:.3f}")

    trades = get_events(df, Config())["fwd_ret"]
    strategy = (np.prod(1 + trades - COST) - 1) * 100
    draws = random_trades(df, len(trades))
    low, median, high = np.percentile(draws, [5, 50, 95])
    print(f"\nAverage trade before costs: {trades.mean():+.3%}")
    print(
        f"Strategy {strategy:.1f}%; {len(trades)} random trades: median {median:.0f}%, 5-95% {low:.0f}% to {high:.0f}%"
    )
    print(f"Share of random draws below the strategy: {(draws < strategy).mean():.0%}")


if __name__ == "__main__":
    main()
