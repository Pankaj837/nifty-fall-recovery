# Does NIFTY recover after a big one-day fall?

[![CI](https://github.com/Pankaj837/nifty-fall-recovery/actions/workflows/ci.yml/badge.svg)](https://github.com/Pankaj837/nifty-fall-recovery/actions/workflows/ci.yml)

> The version submitted is tagged [`submission`](https://github.com/Pankaj837/nifty-fall-recovery/tree/submission).
> Later commits add the license, the project guide, tests, CI and corrections to the wording; the analysis and its numbers
> are unchanged. Checks added later are labelled as such.

**Video walkthrough:** https://drive.google.com/file/d/1bPec_e7YnrYV135RkV16kavYnTllTXiq/view?usp=sharing 

**Result: no evidence for the hypothesis**, in the development period or out-of-sample. A 12-cell robustness grid on the development period shows nothing significant either. The samples are small, so this is not proof that there is no effect.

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

- **Out-of-sample:** the pre-set rule (difference > 0, CI excludes 0, net mean > 0 after costs) failed on all three conditions. 14 of 39 events fall in 2020, 6 of them in the February-March crash.

- **Falsification (diagnostic, run after seeing OOS):** full-sample difference is -0.10%, CI [-0.88, 0.71], win rate 49.6% vs 54.0%, sign-test p = 0.86. Excluding 2008 and 2020, the difference becomes +0.57% with CI [-0.16, 1.31]. This was found post-hoc and is exploratory only.

- **Backtest (demonstration only, `08_backtest.ipynb`):** 131 trades, net return -22.7% (gross -11.9%), max trade-level drawdown -52.7%, time in market 14%. Buy and hold returned +336.8%, but that is not like for like: it is always invested, while the strategy is invested 14% of the time and its idle cash is assumed to earn nothing. 131 random 5-day trades with the same costs give a median of -2% and a 5-95% range of -41% to +60%, so -22.7% is within luck. The average trade was flat before costs (+0.02%); compounding such volatile returns turned that into -11.9%, and costs did the rest.

## What would count against the hypothesis

Intervals that include 0 and a negative net mean after costs, which is what I observed, mean that the hypothesis is **not supported**. They do not disprove it. For that, the upper end of the interval would have to lie below the smallest bounce worth trading (say +0.3%), and mine are at +0.9% and +1.1%.

## Limitations

- Small samples (n = 92 and n = 39). The confidence intervals are about +-1 to 2% wide, so a small real effect could not be detected: to find an effect 80% of the time it would have to be about 1.4% in development and 2.1% out-of-sample.

- Events cluster in 2008 and 2020, and results depend on those regimes.

- Yahoo is a single unaudited source. One date (2026-09-22) is unexplained. My gap check only flags gaps of more than 4 calendar days, so other single missing sessions would go unnoticed.

- Bootstrap CIs vary slightly between runs and settings (seed and n_boot).

- Costs are a flat assumption. Real slippage in crashes would be higher, and the NIFTY index itself is not directly tradable (a future or ETF would be used).

- The backtest covers the full sample including OOS, uses trade-level drawdown, and is not a strategy proposal.

## Known issues (found after submission)

- **The exit rule was reworded after the first definitions commit.** Commit `18f2be7` said "close of the 5th trading day
  after entry". Half an hour later `6c95d53` made it "entry day = day 1", in the same commit as the first event listing
  and before any average or test was computed. With the first wording, one day longer, the differences are +0.27%
  [-0.66, +1.25] in development and +0.14% [-1.42, +1.58] out-of-sample. Both intervals still include 0, but the sign changes.
- **The sign also depends on skipping overlapping events.** Keeping all 145 development events gives +0.15% [-0.76, +1.09]
  instead of -0.05%. That interval treats overlapping trades as independent, so it is too narrow.
- **The robustness grid covers the development period only.** The same 12 cells from 2018 on, computed in December 2026,
  give a positive difference in 11, all except the main one. The smallest one-sided p-value is 0.020 against the
  Bonferroni cutoff of 0.0042, and the cells overlap heavily, so this is still no evidence. "Hold = 1 is negative" does not repeat.
- **The out-of-sample period was not completely unseen.** No forward returns after 2017 were computed before the grid was
  finished, but the data checks covered all years, so I had seen the 2020 falls. The pass rule and its result are in the
  same commit, so Git cannot prove their order.

[`src/posthoc_checks.py`](src/posthoc_checks.py) computes these numbers and the random-trade comparison. They were made after the results
were known, so they show how fragile the result is and are not new evidence.

A December 2026 audit recomputed every number in the notebooks, this README and `docs/` from the committed data; they all
reproduce. Two more issues were found. Neither changes a reported number or the conclusion.

- **Open prices before late 2010 are stale.** In `data/clean_nifty.csv` the Open is almost always the previous
  close plus a tiny amount until about Q4 2010: the median |Open / previous Close - 1| is 0.03% in 2007-2010 against
  0.28% from 2011, and 63% of 2007-2010 opens are within 0.05% of the previous close. 53 of the 92 development
  events fall in 2007-2010, so for them "entry at the next open" is in practice entry at the event-day close, and
  the overnight move is missed. Those trades use the price that the entry rule above rules out as look-ahead, because the
  signal is only known once that price has passed.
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
- **Bootstrap CI for the difference:** it needs no normality assumption, and block resampling respects the overlap in baseline returns. It shows which differences are compatible with the data. Here the interval includes 0, so the data cannot tell "no effect" from a small effect. The intervals are about +-1 to 2% wide, so even a real 1% effect would be missed about half the time in development and more often out-of-sample. This is "no evidence", not "proof of no effect".
- **Welch t-test:** secondary only, because overlapping returns make its p-value optimistic. In practice the event side dominates the uncertainty, so it agrees closely with the bootstrap.
- **Statistical vs economic significance:** even the best-looking grid cell (+0.58%) was not significant. It would be large against 0.10% costs if it were real, but with 41 events I cannot tell it from noise, so I make no economic claim.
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
