"""Regression tests for the README's numbers beyond the headline table.

Each test recomputes, from data/clean_nifty.csv and src/, a number printed in a notebook output
(notebooks 02, 03, 05, 06, 07 and 08) and quoted in the README, research note or guide.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from scipy.stats import binomtest

from engine import Config, get_baseline, get_events, load_clean
from posthoc_checks import PERIODS, difference, random_trades, smallest_detectable_effect
from research_stats import bootstrap_ci, diff_test, summarize

DATA = Path(__file__).resolve().parents[1] / "data" / "clean_nifty.csv"
DEV_END, OOS_START = "2017-12-31", "2018-01-01"
COST = 2 * Config().cost_per_side


@pytest.fixture(scope="module")
def df():
    return load_clean(DATA)


def test_event_counts(df):
    # 02_validation: 200 days <= -2%; 03_events: 145 raw / 92 declustered dev events, 2364 baseline days
    assert (df["Close"].pct_change() <= -0.02).sum() == 200
    assert len(get_events(df, Config(decluster=False), end=DEV_END)) == 145
    assert len(get_events(df, Config(), end=DEV_END)) == 92
    assert len(get_baseline(df, Config(), end=DEV_END)) == 2364
    # dev and OOS events together are exactly the full-sample events (no trade dropped at the boundary)
    full = get_events(df, Config())
    dev, oos = get_events(df, Config(), end=DEV_END), get_events(df, Config(), start=OOS_START)
    assert len(full) == 131 and set(full.index) == set(dev.index) | set(oos.index)


# 05_robustness output: (threshold %, hold) -> (n_events, diff %, one-sided Welch p)
GRID = {
    (-1.5, 1): (245, -0.071, 0.691),
    (-1.5, 3): (177, 0.079, 0.388),
    (-1.5, 5): (146, 0.223, 0.246),
    (-1.5, 10): (103, -0.110, 0.581),
    (-2.0, 1): (145, -0.144, 0.752),
    (-2.0, 3): (111, 0.151, 0.348),
    (-2.0, 5): (92, -0.049, 0.539),
    (-2.0, 10): (70, 0.394, 0.299),
    (-3.0, 1): (60, -0.209, 0.685),
    (-3.0, 3): (46, -0.023, 0.513),
    (-3.0, 5): (41, 0.581, 0.254),
    (-3.0, 10): (31, 0.133, 0.463),
}


def test_robustness_grid(df):
    ps, diffs = [], []
    for (thr, hold), (n, diff, p) in GRID.items():
        cfg = Config(threshold=thr / 100, hold=hold)
        ev = get_events(df, cfg, end=DEV_END)["fwd_ret"]
        base = get_baseline(df, cfg, end=DEV_END)["fwd_ret"]
        r = diff_test(ev, base, block=20, n_boot=2000)
        assert len(ev) == n
        assert r["diff_%"] == pytest.approx(diff, abs=0.0005)
        assert r["p_one_sided"] == pytest.approx(p, abs=0.0005)
        assert r["ci_lo_%"] < 0 < r["ci_hi_%"]  # README: all 12 confidence intervals include 0
        ps.append(r["p_one_sided"])
        diffs.append(r["diff_%"])
    assert round(min(ps), 3) == 0.246 and min(ps) > 0.05 / 12  # nothing passes Bonferroni
    assert sum(d > 0 for d in diffs) == 6  # mixed signs
    assert all(GRID[(t, 1)][1] < 0 for t in (-1.5, -2.0, -3.0))  # hold = 1 negative at every threshold


def test_oos_rule_fails_all_three_conditions(df):
    cfg = Config()
    ev = get_events(df, cfg, start=OOS_START)
    base = get_baseline(df, cfg, start=OOS_START)
    s_ev, s_base = summarize(ev["fwd_ret"], COST), summarize(base["fwd_ret"])
    r = diff_test(ev["fwd_ret"], base["fwd_ret"])
    assert not s_ev["mean_%"] > s_base["mean_%"]  # (1) event mean > baseline mean
    assert not (r["ci_lo_%"] > 0 or r["ci_hi_%"] < 0)  # (2) CI for the difference excludes 0
    assert not s_ev["net_mean_%"] > 0  # (3) net mean > 0 after costs
    # "Why these statistics" and the guide
    assert round(s_ev["median_%"], 3) == -0.007 and round(s_ev["skew"], 2) == -1.98
    assert round(s_ev["win_rate_%"], 1) == 48.7 and round(s_base["win_rate_%"], 1) == 53.4
    assert round(s_ev["net_mean_%"], 3) == -0.207
    assert (ev.index.year == 2020).sum() == 14


def test_development_risk_numbers(df):
    cfg = Config()
    s_ev = summarize(get_events(df, cfg, end=DEV_END)["fwd_ret"], COST)
    s_base = summarize(get_baseline(df, cfg, end=DEV_END)["fwd_ret"])
    assert round(s_ev["std_%"], 1) == 4.7 and round(s_base["std_%"], 1) == 3.1
    assert round(s_ev["net_mean_%"], 3) == -0.030


def test_falsification(df):
    cfg = Config()
    ev, base = get_events(df, cfg), get_baseline(df, cfg)
    r = diff_test(ev["fwd_ret"], base["fwd_ret"], block=20, n_boot=2000)
    assert r["diff_%"] == pytest.approx(-0.100, abs=0.0005)
    assert (round(r["ci_lo_%"], 2), round(r["ci_hi_%"], 2)) == (-0.88, 0.71)

    keep_ev, keep_base = ~ev.index.year.isin([2008, 2020]), ~base.index.year.isin([2008, 2020])
    r = diff_test(ev.loc[keep_ev, "fwd_ret"], base.loc[keep_base, "fwd_ret"], block=20, n_boot=2000)
    assert keep_ev.sum() == 90
    assert r["diff_%"] == pytest.approx(0.571, abs=0.0005)
    assert (round(r["ci_lo_%"], 2), round(r["ci_hi_%"], 2)) == (-0.16, 1.31)

    k, n, p0 = (ev["fwd_ret"] > 0).sum(), len(ev), (base["fwd_ret"] > 0).mean()
    assert (round(k / n * 100, 1), round(p0 * 100, 1)) == (49.6, 54.0)
    assert round(binomtest(k, n, p0, alternative="greater").pvalue, 2) == 0.86


def test_backtest(df):
    # Same arithmetic as notebooks/08_backtest.ipynb
    cfg = Config()
    trades = get_events(df, cfg)
    net = trades["fwd_ret"] - COST
    gross_eq, net_eq = np.cumprod(1 + trades["fwd_ret"].to_numpy()), np.cumprod(1 + net.to_numpy())
    max_dd = (net_eq / np.maximum.accumulate(net_eq) - 1).min()
    first_entry = df.loc[df.index > trades.index[0], "Open"].iloc[0]
    bh = df.loc[trades.index[0] :, "Close"]

    assert len(trades) == 131
    assert round((net > 0).mean() * 100, 1) == 49.6
    assert round(net.mean() * 100, 3) == -0.083
    assert round((gross_eq[-1] - 1) * 100, 1) == -11.9
    assert round((net_eq[-1] - 1) * 100, 1) == -22.7
    assert round(max_dd * 100, 1) == -52.7
    assert round((bh.iloc[-1] / first_entry - 1) * 100, 1) == 336.8
    assert round((bh / bh.cummax() - 1).min() * 100, 1) == -59.9
    assert round(len(trades) * cfg.hold / len(df) * 100, 1) == 14.0


def test_bootstrap_details(df):
    # 04_stats output: 95% interval of the event mean and the share of resampled differences at or below 0
    ev, base = (f(df, Config(), end=DEV_END)["fwd_ret"] for f in (get_events, get_baseline))
    assert (bootstrap_ci(ev) * 100).round(3).tolist() == [-0.904, 1.037]
    assert diff_test(ev, base)["boot_share_diff<=0"] == pytest.approx(0.529, abs=0.0005)
    assert summarize([1.0, 2.0, 3.0])["std_%"] == pytest.approx(100.0)  # sample standard deviation


@pytest.mark.parametrize(
    "period, cfg, diff, lo, hi, detectable",
    [
        ("development", Config(), -0.05, -1.02, 0.93, 1.4),
        ("out-of-sample", Config(), -0.22, -1.81, 1.11, 2.1),
        ("development", Config(hold=6), 0.27, -0.66, 1.25, 1.4),
        ("out-of-sample", Config(hold=6), 0.14, -1.42, 1.58, 2.1),
        ("development", Config(decluster=False), 0.15, -0.76, 1.09, 1.3),
    ],
)
def test_known_issues_numbers(df, period, cfg, diff, lo, hi, detectable):
    r = difference(df, cfg, *PERIODS[period])
    assert (round(r["diff_%"], 2), round(r["ci_lo_%"], 2), round(r["ci_hi_%"], 2)) == (diff, lo, hi)
    assert round(smallest_detectable_effect(r), 1) == detectable


def test_grid_on_the_out_of_sample_period(df):
    results = {}
    for thr, hold in GRID:
        cfg = Config(threshold=thr / 100, hold=hold)
        ev, base = (f(df, cfg, start=OOS_START)["fwd_ret"] for f in (get_events, get_baseline))
        results[thr, hold] = diff_test(ev, base, n_boot=10)
    assert [cell for cell, r in results.items() if r["diff_%"] <= 0] == [(-2.0, 5)]
    assert round(min(r["p_one_sided"] for r in results.values()), 3) == 0.020


def test_random_trades_with_the_same_exposure(df):
    trades = get_events(df, Config())
    assert round(trades["fwd_ret"].mean() * 100, 2) == 0.02
    assert (trades.loc["2020-02":"2020-03"].shape[0], trades.loc["2020"].shape[0]) == (6, 14)
    draws = random_trades(df, len(trades))
    assert np.percentile(draws, [5, 50, 95]).round().tolist() == [-41, -2, 60]


def test_random_trades_never_overlap():
    # Every 2-day trade gains 1% before costs, and 3 of them fill 6 days exactly, so there is only one possible total.
    days = pd.bdate_range("2020-01-01", periods=7)
    prices = pd.DataFrame({"Open": 100.0, "Close": 101.0}, index=days)
    totals = random_trades(prices, 3, hold=2, n_draws=5)
    assert totals == pytest.approx([((1.01 - COST) ** 3 - 1) * 100] * 5)
