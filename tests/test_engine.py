"""Trading-rule tests on hand-built price series, where the right answer is known exactly."""

import numpy as np
import pandas as pd
import pytest

from engine import Config, get_baseline, get_events, prepare


def prices(closes, opens=None):
    idx = pd.bdate_range("2020-01-01", periods=len(closes), name="Date")
    closes = np.asarray(closes, dtype=float)
    opens = closes if opens is None else np.asarray(opens, dtype=float)
    return pd.DataFrame({"Open": opens, "High": closes, "Low": closes, "Close": closes}, index=idx)


def test_entry_is_next_open_and_exit_is_close_of_day_hold():
    # Day 0: -3% close-to-close fall. Entry = open of day 1, exit = close of day `hold` (entry day = day 1).
    closes = [100, 97, 98, 99, 100, 101, 102, 103]
    opens = [100, 100, 97.5, 98.5, 99.5, 100.5, 101.5, 102.5]
    d = prepare(prices(closes, opens), hold=3)
    row = d.iloc[1]  # the -3% day
    assert row["entry_price"] == 97.5  # open of the NEXT day: no look-ahead at the event close
    assert row["exit_price"] == 100  # close of the 3rd trading day after the event
    assert row["fwd_ret"] == pytest.approx(100 / 97.5 - 1)


def test_event_threshold_is_inclusive():
    df = prices([100, 98, 98, 98, 98, 98, 98, 98])  # exactly -2.0%
    assert len(get_events(df, Config(threshold=-0.02, hold=2))) == 1


def test_declustering_skips_events_while_a_trade_is_open():
    # Falls of ~-5% on days 1, 2 and 4; with hold=3 the trade from day 1 is busy until day 4.
    closes = [100, 95, 90, 91, 86, 87, 88, 89, 90, 91]
    events = get_events(prices(closes), Config(threshold=-0.02, hold=3, decluster=True))
    assert [prices(closes).index.get_loc(t) for t in events.index] == [1, 4]
    events_all = get_events(prices(closes), Config(threshold=-0.02, hold=3, decluster=False))
    assert len(events_all) == 3


def test_trades_must_finish_inside_the_period():
    closes = [100, 95] + [96] * 8
    df = prices(closes)
    end = df.index[3]  # the trade from day 1 with hold=5 would exit on day 6, after `end`
    assert get_events(df, Config(hold=5), end=end).empty
    assert len(get_events(df, Config(hold=5))) == 1


def test_baseline_is_every_other_day_with_a_complete_trade():
    closes = [100, 95, 96, 97, 98, 99, 100, 101]
    df = prices(closes)
    cfg = Config(hold=2)
    base = get_baseline(df, cfg)
    events = get_events(df, Config(hold=2, decluster=False))
    d = prepare(df, 2)
    complete = d["fwd_ret"].notna() & d["ret"].notna()
    assert len(base) + len(events) == complete.sum()
    assert base.index.intersection(events.index).empty
