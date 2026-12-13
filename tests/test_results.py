"""Regression tests: the README's headline numbers, recomputed from data/clean_nifty.csv."""

from pathlib import Path

import pytest

from engine import Config, get_baseline, get_events, load_clean
from research_stats import bootstrap_ci, diff_test, summarize

DATA = Path(__file__).resolve().parents[1] / "data" / "clean_nifty.csv"
PERIODS = {"development": (None, "2017-12-31"), "out_of_sample": ("2018-01-01", None)}


@pytest.fixture(scope="module")
def df():
    return load_clean(DATA)


def test_clean_data_matches_the_readme(df):
    assert len(df) == 4664
    assert str(df.index.min().date()) == "2007-09-17" and str(df.index.max().date()) == "2026-09-21"


@pytest.mark.parametrize(
    "period, n, event_mean, base_mean, diff, ci",
    [
        ("development", 92, 0.070, 0.118, -0.049, (-1.0, 0.9)),
        ("out_of_sample", 39, -0.107, 0.116, -0.224, (-1.81, 1.11)),
    ],
)
def test_headline_results(df, period, n, event_mean, base_mean, diff, ci):
    start, end = PERIODS[period]
    cfg = Config()  # -2 % threshold, hold 5, declustered
    ev = get_events(df, cfg, start, end)["fwd_ret"]
    base = get_baseline(df, cfg, start, end)["fwd_ret"]
    assert len(ev) == n
    assert summarize(ev)["mean_%"] == pytest.approx(event_mean, abs=0.0005)
    assert summarize(base)["mean_%"] == pytest.approx(base_mean, abs=0.0005)
    d = diff_test(ev, base)
    assert d["diff_%"] == pytest.approx(diff, abs=0.0005)
    assert d["ci_lo_%"] == pytest.approx(ci[0], abs=0.05) and d["ci_hi_%"] == pytest.approx(ci[1], abs=0.05)
    assert d["ci_lo_%"] < 0 < d["ci_hi_%"]  # the conclusion: no evidence for the hypothesis


def test_statistics_are_seeded_and_repeatable():
    x = [0.01, -0.02, 0.03, 0.0, 0.015, -0.005]
    assert (bootstrap_ci(x) == bootstrap_ci(x)).all()
    assert diff_test(x, x * 5) == diff_test(x, x * 5)
