# Does NIFTY recover after a big one-day fall?

[![CI](https://github.com/Pankaj837/nifty-fall-recovery/actions/workflows/ci.yml/badge.svg)](https://github.com/Pankaj837/nifty-fall-recovery/actions/workflows/ci.yml)

> The version submitted is tagged [`submission`](https://github.com/Pankaj837/nifty-fall-recovery/tree/submission).
> Later commits add the license, the project guide, tests and CI; the analysis and its numbers are unchanged.

**Video walkthrough:** https://drive.google.com/file/d/1bPec_e7YnrYV135RkV16kavYnTllTXiq/view?usp=sharing 

**Result: no evidence for the hypothesis.** This holds in the development period, out-of-sample, and across a robustness grid.

## Hypothesis

After NIFTY 50 falls 2% or more close-to-close in one day, the average 5-day forward return is higher than the average 5-day forward return on normal days.

## Data

- Source: Yahoo Finance via `yfinance`, ticker `^NSEI` (NIFTY 50 price index, daily). Downloaded 2026-09-23.

- Raw range: 2007-09-17 to 2026-09-23 (4665 rows). Fields: Date, Open, High, Low, Close.

- Cleaning (see `notebooks/02_validation.ipynb`): no duplicates, missing values or invalid OHLC found. Kept all extreme moves (2008, 2009-05-18, 2020) because they are real events. Dropped the last row (2026-09-23, Volume 0, possibly incomplete). 2026-09-22 is missing and I did not verify why. Dropped Adj Close (identical to Close) and Volume.

- Clean file: `data/clean_nifty.csv` (4664 rows, ends 2026-09-21).

- Price index only: dividends are ignored.

## Method

- **Event:** close-to-close return <= -2%. Alternatives tested: -1.5%, -3%.

- **Entry:** next trading day's open. The return is only known at the close, so buying at that close would be look-ahead.

- **Exit:** close of day `hold`, where the entry day counts as day 1. Main hold = 5. Alternatives: 1, 3, 10.

- **Overlap:** an event is skipped while a previous trade is still open (declustering).

- **Baseline:** all non-event days, with the same entry and exit rule and the same period.

- **Costs:** 0.05% per side, 0.10% round trip.

- **Split:** development = 2007-09 to 2017-12, out-of-sample = 2018-01 onward. Trades that would end after the period boundary are dropped.

- **Statistics:** mean, median, win rate, std, skew, bootstrap CI for the mean, and a difference-in-means test. The event side is resampled i.i.d. and the baseline is block-bootstrapped (block = 20 days) because baseline returns overlap. The Welch t-test p-value is optimistic for the same reason, so the bootstrap CI is the main evidence.

## Results

| Test (-2%, hold 5) | n events | Event mean | Baseline mean | Difference | 95% CI for difference |
|---|---|---|---|---|---|
| Development | 92 | 0.070% | 0.118% | -0.049% | about [-1.0, +0.9] |
| Out-of-sample | 39 | -0.107% | 0.116% | -0.224% | [-1.81, +1.11] |

- **Robustness grid** (3 thresholds x 4 holds, development only): all 12 confidence intervals include 0. The smallest p-value is 0.246, against a Bonferroni cutoff of 0.0042. The signs are mixed. Hold = 1 is negative at every threshold.

- **Out-of-sample:** the pre-set rule (difference > 0, CI excludes 0, net mean > 0 after costs) failed on all three conditions. 14 of 39 events fall in 2020.

- **Falsification (diagnostic, run after seeing OOS):** full-sample difference is -0.10%, CI [-0.88, 0.71], win rate 49.6% vs 54.0%, sign-test p = 0.86. Excluding 2008 and 2020, the difference becomes +0.57% with CI [-0.16, 1.31]. This was found post-hoc and is exploratory only.

- **Backtest (demonstration only, `08_backtest.ipynb`):** 131 trades, net return -22.7% (gross -11.9%), max trade-level drawdown -52.7%, time in market 14%. Buy and hold returned +336.8%.

## What would make me reject the hypothesis

Confidence intervals for the difference that include 0 in both periods, and a negative net mean after costs. Both were observed.

## Limitations

- Small samples (n = 92 and n = 39). The confidence intervals are about +-1 to 2% wide, so a small real effect could not be detected.

- Events cluster in 2008 and 2020, and results depend on those regimes.

- Yahoo is a single unaudited source. One date (2026-09-22) is unexplained.

- Bootstrap CIs vary slightly between runs and settings (seed and n_boot).

- Costs are a flat assumption. Real slippage in crashes would be higher, and the NIFTY index itself is not directly tradable (a future or ETF would be used).

- The backtest covers the full sample including OOS, uses trade-level drawdown, and is not a strategy proposal.

## Known issues (found after submission)

A later audit recomputed every number in the notebooks, this README and `docs/` from the committed data; they all
reproduce. Two issues were found. Neither changes a reported number or the conclusion.

- **Open prices before late 2010 are stale.** In `data/clean_nifty.csv` the Open is almost always the previous
  close plus a tiny amount until about Q4 2010: the median |Open / previous Close - 1| is 0.03% in 2007-2010 against
  0.28% from 2011, and 63% of 2007-2010 opens are within 0.05% of the previous close. 53 of the 92 development
  events fall in 2007-2010, so for them "entry at the next open" is in practice entry at the event-day close, and
  the overnight move is missed. This is a data-quality problem, not look-ahead (no later information is used).
  Over 2011-2026, the next open after an event is on average 0.18% above the event-day close, against 0.10% after
  a baseline day. In the development years 2011-2017 alone the sign is reversed (0.00% against 0.11%, a difference
  of -0.11 percentage point with SE 0.13). So the stale opens probably shift the development event-minus-baseline
  difference by about 0.1 percentage point, but the direction is uncertain. Either way it is small against the
  +-1% confidence interval, so the "no evidence" conclusion stands. A second data source (e.g. NSE's own index
  files) would be needed to correct it.
- **`docs/Research_Note.pdf` lost two minus signs.** Section 11 reads "The difference is, 0.05%" and "The difference
  is, 0.22%"; both should be negative (-0.05% and -0.22%), as in the notebooks, this README and
  `docs/research_note.md`. The PDF is left as submitted.

## Why these statistics
- **Mean and median:** the mean is the expected return but a few crash days can pull it. The median shows the typical event. Out-of-sample they differ (mean -0.107%, median -0.007%), and the skew of -1.98 shows the crash tail.
- **Win rate:** shows how often a trade makes money. Out-of-sample it was 48.7% for events against 53.4% for normal days.
- **Std, skew, worst case:** measure risk. In development, event trades had a std of 4.7% against 3.1% for normal days.
- **Bootstrap CI for the difference:** it needs no normality assumption, and block resampling respects the overlap in baseline returns. It shows which differences are compatible with the data. Here the interval includes 0, so the data cannot tell "no effect" from a small effect. The intervals are about +-1 to 2% wide, so an effect of up to about 1% could exist undetected. This is "no evidence", not "proof of no effect".
- **Welch t-test:** secondary only, because overlapping returns make its p-value optimistic.
- **Statistical vs economic significance:** even the best-looking grid cell (+0.58%) was not significant, and it is small compared with a 4.7% std and 0.10% costs.
- **Data snooping and overfitting:** the primary test was fixed in advance, and no parameter was tuned. The 12-cell grid is judged against a Bonferroni cutoff (0.0042), and the best cell was not picked. The "excluding 2008 and 2020" result is post-hoc and exploratory. The OOS period was run once with a pre-set rule.

## Reproduce

```bash
python -m venv venv
venv\Scripts\activate          # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
jupyter notebook
```

Run the notebooks in order: `01_data` (download, or use the saved `data/raw_nifty.csv`), `02_validation`, `03_events`, `04_stats`, `05_robustness`, `06_oos` (run once), `07_falsification`, `08_backtest`.

The engine is `src/engine.py` (configure with `Config(threshold, hold, decluster, cost_per_side)`) and the statistics are in `src/research_stats.py`. `requirements-lock-windows.txt` pins the exact environment the notebooks were run in.

### Tests

```bash
pip install -r requirements-dev.txt
pytest -q
```

The tests check the trading rules on hand-built price series (entry at the next open, exit on the close of day `hold`, inclusive threshold, declustering, trades that must finish inside their period) and recompute the reported results from `data/clean_nifty.csv`: the headline table, the event counts, all 12 robustness-grid cells, the out-of-sample pass/fail rule, the falsification diagnostics and the backtest totals. The published numbers cannot silently drift from the code. GitHub Actions runs them, the linter and a notebook validity check on every push.

## Repository layout

`data/` raw and clean data. `src/` engine and statistics. `notebooks/` analysis in order. `tests/` rule and regression tests. `docs/` research note, AI usage note, AI log, and a [complete guide](docs/NIFTY_Project_Complete_Guide.md) that explains the project from zero (concepts, timeline, code and every notebook cell).

## License

[MIT](LICENSE). NIFTY 50 price data comes from Yahoo Finance via `yfinance` and is subject to Yahoo's terms.
