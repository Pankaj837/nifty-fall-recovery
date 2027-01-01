# NIFTY Fall-Recovery Project: The Complete Guide (0 to 100)

**Author:** Pankaj Gurjar (3rd year, Chemical Engineering, IIT Bombay)
**Assignment:** AlgoChowk, Quant Engineer Intern: "Quantitative Research & Event-Driven Backtesting Challenge"
**Work done:** 23 to 24 September 2026
**Repo:** https://github.com/Pankaj837/nifty-fall-recovery
**Video:** https://drive.google.com/file/d/1bPec_e7YnrYV135RkV16kavYnTllTXiq/view?usp=sharing

> This file is written for future-you. It assumes you know very little about finance, statistics, git, or Python data tools. Read Part 0 first, then jump to whatever you need.

---

## Table of contents

- Part 0: How to use this file
- Part 1: The 60-second summary
- Part 2: The assignment, decoded
- Part 3: Concepts from zero (finance, statistics)
- Part 4: Tools from zero (Python, Jupyter, git, PowerShell)
- Part 5: Timeline: everything we did, step by step, with commands
- Part 6: Repo layout: what every file is for
- Part 7: The data: source, checks, cleaning
- Part 8: Design decisions and how to defend each one
- Part 9: The code, explained line by line
- Part 10: Every notebook cell (copy-paste reference)
- Part 11: All results, with numbers and how to read them
- Part 12: Mistakes we hit and how they were fixed
- Part 13: Honest limitations and open issues
- Part 14: Deliverables and submission status
- Part 15: Cheat sheets (PowerShell, git, Jupyter)
- Part 16: Interview Q&A
- Part 17: If you had more time (future ideas)
- Part 18: Reproduce everything from scratch
- Part 19: The video script

---

## Part 0: How to use this file

- **Just want the result?** Read Part 1.
- **Need to explain the project to someone?** Read Parts 1, 8, 11, 16.
- **Need to re-run or change something?** Read Parts 9, 10, 18.
- **Something broke?** Read Parts 12 and 15.
- **Don't understand a word?** Parts 3 and 4 are glossaries.

Important honesty note: in this project, **the AI (Claude) proposed the definitions, the code, and the commands, and you ran and checked them.** Part 8 tells you which decisions were proposed and which you own. You must understand every one well enough to defend it. That is what the assignment grades ("AI can help write the code. It cannot replace your reasoning.").

---

## Part 1: The 60-second summary

**Question:** After NIFTY 50 falls 2% or more in one day, does the market tend to recover over the next few days?

**Answer: no evidence that it does.**

- **Data:** NIFTY 50 daily prices from Yahoo Finance (`^NSEI`), Sept 2007 to Sept 2026.
- **Event:** close-to-close return of -2% or worse.
- **Trade:** buy at the next day's open, sell at the close of day 5.
- **Compare against:** all normal days, same rules.
- **Development period (2007 to 2017):** 92 events. Event mean +0.070% vs normal-day mean +0.118%. Difference -0.05%, 95% confidence interval about [-1.0%, +0.9%]. Includes zero, so no evidence.
- **Robustness:** 3 thresholds x 4 holding periods = 12 tests. All 12 intervals include zero. Smallest p-value 0.246 vs the Bonferroni cutoff of 0.0042. Signs are mixed.
- **Out-of-sample (2018 to 2026):** 39 events. Event mean -0.107% vs +0.116%. Difference -0.22%, CI [-1.81%, +1.11%]. Our pre-set pass/fail rule failed all 3 conditions. 14 of the 39 events are in 2020; in the February-March COVID crash prices kept falling after the signal (three trades lost 6% to 18%).
- **Falsification (diagnostic only):** excluding 2008 and 2020 flips the difference to +0.57% (CI [-0.16, 1.31]), but that was found after seeing results, so it is an idea for future testing, not a finding.
- **Backtest (demonstration only):** 131 trades, net return -22.7% (gross -11.9%), max trade-level drawdown -52.7%. Buy-and-hold returned +336.8%.
- **Conclusion:** the hypothesis is not supported. A negative result is fully acceptable for this assignment.

---

## Part 2: The assignment, decoded

### What they asked (in plain words)

Test this claim: *"After a significant one-day fall in NIFTY, the market tends to recover over the next few trading days."*

You had to:
1. **Get the data yourself** from a credible source and document source, date range, fields, cleaning.
2. **Define "significant fall" and "recovery" yourself** and explain why.
3. Write a **Research Note (max 2 pages)**: hypothesis, event and recovery definitions, entry/exit, holding period, test period, transaction costs, key assumptions.
4. Build a **Python notebook/app** that validates data, detects events, computes forward returns and statistics. It must be **configurable** (change the threshold or holding period without rewriting code).
5. Give **statistical evidence**: confidence intervals, hypothesis tests, or bootstrap. Explain what the method actually tells you.
6. Compare with a **baseline** (normal days), and test **robustness** (other thresholds, holding periods). Discuss data snooping, multiple testing, post-hoc selection, overfitting.
7. **Out-of-sample validation:** split the data, develop on the first part, test once on the second.
8. **Challenge your own result:** try to disprove it. What evidence would make you reject the hypothesis?
9. A **simple event-driven backtest** with costs, number of trades, cumulative performance, max drawdown. This is an extension, not the main thing.
10. A **conclusion**: Hypothesis, Method, Evidence, Baseline, Robustness, Out-of-sample, Limitations, Conclusion.
11. An **AI Usage Note (max 1 page)**.
12. A **2 to 3 minute video**.

### How they grade

| Area | Weight |
|---|---|
| Quantitative research and experimental design | 25% |
| Statistical reasoning | 20% |
| Critical thinking and falsification | 20% |
| Backtesting methodology | 15% |
| Engineering / code quality | 15% |
| Communication | 5% |

They explicitly do **not** want: highest return, complex maths, huge code, sophisticated strategy, fancy UI. They want: *Define precisely, test carefully, question the result, validate independently, explain clearly.* "Don't optimise for a good backtest. Investigate whether the evidence deserves to be believed."

### Where each requirement lives in our repo

| Requirement | Where |
|---|---|
| Data sourcing and documentation | `notebooks/01_data.ipynb`, README "Data" |
| Data validation and cleaning | `notebooks/02_validation.ipynb` |
| Event detection engine (configurable) | `src/engine.py`, `notebooks/03_events.ipynb` |
| Statistics (mean, median, win rate, CI, bootstrap) | `src/research_stats.py`, `notebooks/04_stats.ipynb` |
| Baseline comparison | `engine.get_baseline`, `04_stats` |
| Robustness grid, multiple testing | `notebooks/05_robustness.ipynb` |
| Out-of-sample | `notebooks/06_oos.ipynb` |
| Falsification | `notebooks/07_falsification.ipynb` |
| Backtest | `notebooks/08_backtest.ipynb` |
| Research Note | `docs/Research_Note.pdf` (source `docs/research_note.md`) |
| AI Usage Note | `docs/AI_Usage_Note.pdf` (source `docs/ai_log.md`) |
| README | `README.md` |
| Video | link in README and email |

---

## Part 3: Concepts from zero

### 3A. Market and trading concepts

**NIFTY 50.** An index of the 50 largest companies listed on India's National Stock Exchange (NSE). Its value moves as a group of stocks moves. It is a *price index*: it ignores dividends. You cannot buy "the index" directly. In real life you'd trade NIFTY futures or an index ETF.

**Trading day.** A day the market is open. Weekends and holidays are not trading days. All "days" in this project mean trading days, never calendar days.

**OHLC.** The four prices recorded for each day:
- **Open:** first price of the day.
- **High:** highest price that day.
- **Low:** lowest price that day.
- **Close:** last price of the day.
Sanity rule: Low <= Open, Close <= High. The validation notebook checks this.

**Close-to-close return.** How much the index changed from yesterday's close to today's close:
`ret_today = Close_today / Close_yesterday - 1`
Example: yesterday 10,000, today 9,800 gives `9800/10000 - 1 = -0.02 = -2%`.

**Significant fall (our definition).** A day with close-to-close return <= -2%. Why -2%: a real shock, but common enough to give many events. (200 such days exist in the whole dataset before removing overlaps.)

**Event.** A day that meets the fall definition. We look at what happens *after* it.

**Forward return.** The return you would earn *after* the event, from the entry price to the exit price:
`fwd_ret = exit_price / entry_price - 1`

**Holding period (`hold`).** How many trading days you stay in the trade. Ours: 5 (main), plus 1, 3, 10 for robustness.

**Entry and exit prices (our rule).**
- The event day's return is only known when the day *ends* (at the close).
- So we cannot buy at that close. That would use information you did not have yet.
- **Entry = the next trading day's Open.** The first price you could really trade.
- **Exit = the Close of day `hold`**, where the entry day counts as day 1.
  - `hold = 1`: buy at next open, sell at that same day's close.
  - `hold = 5`: buy at next open, sell at the close of the 5th day (that is 4 days after the entry day).

**Look-ahead bias.** Accidentally using information from the future to make a decision in the past. Example: buying at the event-day close because you "know" that day was a big fall. In real life, you only know once the day is over, so the earliest realistic entry is the next open. Look-ahead bias makes backtests look better than reality. It is one of the biggest research errors.

**Long / short.** Long = you buy, and profit if price rises. We only test long trades ("buy after a fall").

**Baseline.** The "normal" comparison group. Here: every non-event day, using the same entry rule (next open) and same exit rule (close of day `hold`). Why we need it: NIFTY tends to drift *upward* over time, so a positive return after a fall proves nothing by itself. The real question is: *is the return after a fall better than the return after an ordinary day?*

**Recovery (our definition).** The event group's average forward return is higher than the baseline's. We also report the share of trades that made money (win rate).

**Transaction costs and slippage.**
- **Brokerage and fees:** what you pay to trade.
- **Slippage:** the difference between the price you expected and the price you got.
- We assumed **0.05% per side** (buy and sell), so **0.10% round trip**. It is a flat assumption; in a crash, real slippage would be higher.
- **Gross return** = before costs. **Net return** = after costs.

**Win rate.** The percentage of trades with return > 0.

**Equity curve.** A line showing how 1 rupee of capital grows (or shrinks) trade by trade. `equity = cumulative product of (1 + trade return)`.

**Drawdown and max drawdown.** Drawdown = how far the equity curve is below its previous peak. Max drawdown = the worst such drop. Ours: -52.7% (trade level). It measures the pain of holding the strategy.

**Trade-level drawdown vs daily drawdown.** We only record equity when a trade ends, so we miss the dips *inside* a trade. So our drawdown is understated. (Also why you must not directly compare it with buy-and-hold's -59.9% daily drawdown.)

**Buy and hold.** Buy at the start, hold till the end. The benchmark most strategies must beat. Here it returned +336.8%.

**Market regime.** A period with a distinct market character: bull market (rising), bear market (falling), crash, calm. Behaviour after a fall can differ by regime. E.g. after a fall in a calm bull market, dips often bounce; during a crash (2008, 2020), falls keep coming.

**2008 (Global Financial Crisis) and 2020 (COVID crash).** Two extreme periods with many big falls in a row. They dominate the events and behave very differently from normal times.

**Volatility clustering.** Big moves come in bunches. That is why -2% days cluster in 2008 and 2020.

### 3B. Statistics concepts

**Mean.** The average. Sensitive to extreme values.

**Median.** The middle value when sorted. The "typical" case. If mean and median differ a lot, a few extreme values are pulling the mean.

**Standard deviation (std).** How spread out returns are. Bigger std = riskier / noisier. Ours: events ~4.7% vs baseline ~3.1% (dev).

**Skewness.** Whether the distribution has a longer tail on one side. Negative skew = occasional very large losses. Our OOS events: -1.98 (strong negative skew, from March 2020).

**Sample.** The data you have (92 events) vs the *population*, the underlying truth you want to learn about (all possible future falls). Statistics is about how much the sample can tell you about the population.

**Sampling noise.** If you repeated the experiment on different data, you would get slightly different numbers just by chance. Small samples = big noise.

**Standard error.** How much a sample mean typically wobbles: roughly `std / sqrt(n)`. For 92 events: `4.7 / sqrt(92)` is about 0.49%. So a difference of 0.05% is deep inside the noise.

**Confidence interval (CI).** A range of values that are compatible with the data. A 95% CI, loosely, is a range that would contain the true value in about 95% of repeated experiments. In this project:
- The CI is for the **difference (event mean minus baseline mean)**.
- If the CI **excludes 0**, the data suggests a real difference.
- If it **includes 0**, the data cannot separate "no effect" from "small effect". Ours include 0.
- Width matters: ours are about +-1% (dev) and +-1.5% (OOS). A real effect of 0.3% could hide inside that. So the honest statement is "**no evidence of an effect**", not "**proof of no effect**".

**Bootstrap.** A way to get a CI without formulas. Steps:
1. Take your sample of N returns.
2. Draw N values *with replacement* (some repeat, some are missing).
3. Compute the mean of this fake sample.
4. Repeat thousands of times (we use 2,000 to 10,000).
5. The 2.5th and 97.5th percentiles of those means form the 95% CI.
Advantages: no assumption that returns are bell-shaped (they aren't; they are fat-tailed).

**Block bootstrap.** Ordinary bootstrap assumes each observation is independent. Our **baseline** 5-day returns overlap heavily (Monday's window and Tuesday's window share 4 days), so they are not independent. Block bootstrap resamples **chunks of 20 consecutive baseline days** instead of single days, which keeps the dependence inside each chunk. The result is a more honest (wider) uncertainty.

**Null hypothesis and alternative.**
- Null (H0): event returns are **not** higher than baseline returns.
- Alternative (H1): event returns **are** higher (the claim being tested).
We look for evidence against H0.

**p-value.** The probability of seeing a result at least this extreme *if the null were true*. Small p (say < 0.05) = the data would be surprising under the null. **It is NOT** the probability that the hypothesis is true. Our primary p = 0.539: nothing surprising.

**One-sided test.** We only care if events do *better* than baseline, so we test one direction (`alternative="greater"`).

**Welch t-test.** A standard test for a difference in means between two groups that may have different spreads. Weakness here: it assumes independent observations, and our baseline overlaps, so its p-values are too optimistic. **So the bootstrap CI is our main evidence; the t-test is secondary.**

**Sign test (binomial test).** Asks: is the share of winning trades among events higher than the share among normal days? Ours: 49.6% vs 54.0%, p = 0.861. It ignores the size of returns, so it isn't distorted by extreme crashes.

**Multiple testing.** If you run many tests, some will look "significant" by pure luck. At the 5% level, 1 in 20 tests will pass by chance. We ran 12 (the grid), so the chance of at least one lucky cell is well above 5% (46% if the cells were independent).

**Bonferroni correction.** The simplest fix: divide your significance level by the number of tests: `0.05 / 12 = 0.0042`. Only p-values below 0.0042 count. Ours: the smallest p is 0.246, far above.

**Data snooping / p-hacking / post-hoc selection.** Trying many variants (thresholds, periods, exclusions) and reporting the one that worked. The result then reflects your searching, not reality. Defence: fix your main test in advance, treat other tests as stability checks, and never pick the best cell.

**Overfitting.** Tuning a model so it fits past data perfectly but fails on new data. Defence: few parameters (we only have threshold and hold), nothing tuned on OOS, and an untouched OOS test.

**In-sample (development) vs out-of-sample (OOS).**
- Development: 2007-09 to 2017-12. We look at this freely.
- OOS: 2018-01 onward. Kept untouched until the end, run **once**, with a **pass/fail rule written before running**.
The point: the OOS period is a fair exam because you cannot have tuned to it.

**Data leakage (the boundary rule in our engine).** A trade that starts in Dec 2017 and ends in Jan 2018 would use 2018 prices inside the development period. Our engine drops trades whose exit date is after the period end, so the periods never mix.

**Overlapping / clustered events and independence.** If a fall happens on Monday and again on Tuesday, both trades share the same market episode. They are not independent samples. If treated as independent, the sample size looks bigger than it really is. **Declustering** (our fix): while a trade is open, ignore new events. That cut 145 raw events to 92 in development.

**Statistical power / minimum detectable effect.** With few events and noisy returns, you can only detect large effects. Our intervals were about +-1 to 2% wide, so a true effect of 0.3% could not have been detected. "No evidence" is not "no effect".

**Statistical vs economic significance.** Statistically significant = unlikely to be luck. Economically significant = big enough to matter after costs and risk. Something can be one without the other. Here we found neither: the differences weren't significant, and even the best grid cell (+0.58%) is small against a 4.7% std and 0.10% costs.

**Falsification.** Actively trying to break your own conclusion: remove the crash years, check if it depends on one period, ask "what evidence would make me reject this?" Ours are diagnostics only, because we ran them after seeing the OOS result.

**Pre-registration / freezing rules.** Writing down what counts as success *before* seeing the result. We did it for the OOS test (three conditions). It prevents moving the goalposts.

**Negative result.** "We found no evidence" is a valid, useful result. The assignment says so explicitly.

---

## Part 4: Tools from zero

**Python.** The programming language. We use version 3.13 on Windows.

**Virtual environment (`venv`).** A private copy of Python packages for one project, so projects don't interfere. Created with `python -m venv venv`, switched on with `venv\Scripts\activate` (you see `(venv)` in the prompt).

**pip and `requirements.txt`.** `pip install X` installs a package. `pip freeze` lists everything installed with exact versions. Saving that list in `requirements.txt` lets anyone rebuild the same environment with `pip install -r requirements.txt`.

**Libraries we used:**
- **pandas:** tables of data (`DataFrame`), reading CSVs, dates, `pct_change`, `shift`.
- **numpy:** fast maths on arrays, random sampling for the bootstrap.
- **scipy (`scipy.stats`):** the Welch t-test (`ttest_ind`), skewness, binomial test.
- **statsmodels:** installed but not needed in the end.
- **matplotlib:** the equity-curve chart.
- **yfinance:** downloads Yahoo Finance data.
- **jupyter:** notebooks.

**Jupyter notebook (`.ipynb`).** A document made of *cells*: code cells (run them, output appears below) and markdown cells (text). Good for showing analysis with results next to code. The file must end in `.ipynb`. The "kernel" is the Python process running your cells. Outputs are saved in the file.

**`.py` module.** A plain Python file with reusable functions. Our `engine.py` and `research_stats.py` live in `src/`; notebooks import them with `sys.path.append("../src")`. This is the "research engine" the assignment wants: notebooks call it, the logic isn't copy-pasted into each notebook.

**`dataclass` and `Config`.** `Config` is a tiny settings object: `Config(threshold=-0.02, hold=5)`. Changing an experiment means changing this line, not rewriting the code. That satisfies "configurable".

**Git.** Version control: it records snapshots (commits) of your project so you can see history and go back.
- **Repository (repo):** the project folder tracked by git.
- **Commit:** a saved snapshot with a message.
- **Branch (`main`):** the main line of history.
- **Remote / origin:** the copy of the repo on GitHub.
- **Push:** send local commits to GitHub. **Pull:** fetch GitHub's commits to local.
- **`git add .`:** stage all changes. **`git commit -m "msg"`:** save them. **`git push`:** upload.
- **Rebase:** replay your local commits on top of the remote ones (used when GitHub had a commit you lacked).
- **`.gitignore`:** files git should not track (`venv/`, `__pycache__/`, `.ipynb_checkpoints/`).
- **GitHub Desktop:** a visual app doing the same things.

**PowerShell.** The Windows terminal. Differences from Mac/Linux: `mkdir a, b, c` needs commas; `>` saves files as UTF-16; use `dir` instead of `ls` (both work); `notepad file` opens a file in Notepad.

**CRLF/LF warnings.** "LF will be replaced by CRLF": harmless. Windows and Linux end lines differently.

**Markdown (`.md`).** Plain text with simple formatting (`#` headings, `**bold**`, `-` bullets). GitHub displays README.md as the project front page.

---

## Part 5: Timeline: everything we did, step by step

Environment: Windows, PowerShell, Python 3.13. Folder: the cloned `nifty-fall-recovery` repo.

### Phase 0: Setup
```powershell
mkdir nifty-fall-recovery
cd nifty-fall-recovery
git init
mkdir data, notebooks, src, docs         # commas needed in PowerShell
python -m venv venv
venv\Scripts\activate
pip install pandas numpy scipy statsmodels matplotlib jupyter yfinance
pip freeze | Out-File -Encoding utf8 requirements.txt    # UTF-8 (plain ">" would give UTF-16)
"venv/", ".ipynb_checkpoints/", "__pycache__/" | Out-File -Encoding ascii .gitignore
New-Item README.md, docs\ai_log.md, docs\research_note_draft.md -ItemType File
git add .
git commit -m "initial setup"
git branch -M main
git remote add origin https://github.com/Pankaj837/nifty-fall-recovery.git
git push -u origin main
```

### Phase 1: Lock the definitions BEFORE seeing any result

(One exception: the exit wording was clarified half an hour later, before any average was computed. See Known issues in the README.)
Written in `docs/research_note_draft.md` (see Part 8). This is your defence against data snooping.

### Phase 2: Get the data (`notebooks/01_data.ipynb`)
```python
import yfinance as yf
import pandas as pd

df = yf.download("^NSEI", start="2007-01-01", auto_adjust=False)
df.columns = df.columns.get_level_values(0)
df = df.reset_index()
df.to_csv("../data/raw_nifty.csv", index=False)
```
Result: 4,665 rows, 2007-09-17 to 2026-09-23. The raw file is never edited by hand.

### Phase 3: Validate and clean (`02_validation.ipynb`)
Three check cells plus a save-clean cell (Part 10). Result: the data is clean. We dropped the last row (2026-09-23) and unneeded columns and saved `data/clean_nifty.csv` (4,664 rows, ending 2026-09-21).

### Phase 4: Build the engine (`src/engine.py`) and test it (`03_events.ipynb`)
Development period only. Output: 92 declustered events, 145 raw events, 2,364 baseline days.

### Phase 5: Statistics module (`src/research_stats.py`) and the primary test (`04_stats.ipynb`)
One pre-specified test: threshold -2%, hold 5, dev period. Result: no evidence.

### Phase 6: Robustness grid (`05_robustness.ipynb`)
3 thresholds x 4 holds = 12 cells, dev period only, judged against Bonferroni 0.0042. Result: nothing significant, mixed signs.

### Phase 7: Out-of-sample (`06_oos.ipynb`)
First a markdown cell with the frozen pass/fail rule, then one run on 2018 onward. Result: failed all three conditions.

### Phase 8: Falsification (`07_falsification.ipynb`)
Excluding crash years, sign test. Diagnostics only.

### Phase 9: Backtest (`08_backtest.ipynb`)
Demonstration: 131 trades, costs, drawdown, chart.

### Phase 10: Documents
README, Research Note (PDF), AI Usage Note (PDF), AI log, requirements.txt. PDFs made by pasting text into Google Docs and downloading as PDF, then copying into `docs/` with:
```powershell
copy "<path to>\Research Note.pdf" docs\Research_Note.pdf -Force
copy "<path to>\AI Usage Note.pdf" docs\AI_Usage_Note.pdf -Force
```

### Phase 11: Video and submission
Video recorded and uploaded to Google Drive (link at the top of this file). Link added to README, then emailed with the GitHub link.

### Git history (approximate order)
`initial setup` > `add research definitions` > `download raw NIFTY data` > `clean data and event engine` > `add stats module and primary test` > `robustness grid` > `out-of-sample test` > `falsification checks` > `ai log and falsification notes` > `simple backtest` > `README, research note, AI note` > README additions, PDFs, video link.
One `git push` was rejected ("fetch first") because GitHub had a commit that the laptop did not (from an edit made on the website). Fixed with `git pull --rebase origin main`, then `git push`.

---

## Part 6: Repo layout: what every file is for

```
nifty-fall-recovery/
├── README.md                     Front page: method, results, limitations, known issues, how to run, video link
├── LICENSE                       MIT licence (added after submission)
├── requirements.txt              Packages needed to run the notebooks
├── requirements-dev.txt          Packages needed for the tests and linter (added after submission)
├── requirements-lock-windows.txt Exact package versions the notebooks were run with
├── pyproject.toml                ruff (linter) and pytest settings
├── .gitignore                    Tells git to ignore venv/, checkpoints, caches
├── .github/workflows/ci.yml      GitHub Actions: lint, notebook check and tests on every push
├── tests/                        Rule tests on hand-built prices + regression tests of the reported numbers
├── data/
│   ├── raw_nifty.csv             Untouched download from Yahoo (4,665 rows)
│   └── clean_nifty.csv           Cleaned: Date, Open, High, Low, Close (4,664 rows)
├── src/
│   ├── engine.py                 Config, event detection, baseline, forward returns
│   └── research_stats.py         Summary stats, bootstrap, block bootstrap, difference test
├── notebooks/
│   ├── 01_data.ipynb             Download + source notes
│   ├── 02_validation.ipynb       Data checks + cleaning log
│   ├── 03_events.ipynb           Engine test on dev data
│   ├── 04_stats.ipynb            PRIMARY test (-2%, hold 5, dev)
│   ├── 05_robustness.ipynb       12-cell grid + Bonferroni
│   ├── 06_oos.ipynb              Out-of-sample, run ONCE, pre-set rule
│   ├── 07_falsification.ipynb    Diagnostics (crash years, sign test)
│   └── 08_backtest.ipynb         Demonstration backtest with costs
└── docs/
    ├── Research_Note.pdf         Submitted note (max 2 pages)
    ├── AI_Usage_Note.pdf         Submitted note (max 1 page)
    ├── research_note.md          Text source of the research note
    ├── research_note_draft.md    Definitions written before results
    ├── ai_log.md                 Running AI usage log
    └── NIFTY_Project_Complete_Guide.md   This file
```
Run order for the notebooks: 01, 02, 03, 04, 05, 06 (once), 07, 08.

---

## Part 7: The data

**Source:** Yahoo Finance via `yfinance`, ticker `^NSEI` (NIFTY 50 price index, daily). Downloaded 2026-09-23. Credible enough for the assignment, but it is a single unaudited source.

**Raw range:** 2007-09-17 to 2026-09-23, 4,665 rows. Columns: Date, Adj Close, Close, High, Low, Open, Volume.

**Checks and results (`02_validation`):**

| Check | Result |
|---|---|
| Duplicate dates | 0 |
| Sorted ascending | Yes |
| Missing values | 0 in every column |
| Non-positive prices | 0 |
| High < Low | 0 |
| Open/Close outside High-Low | 0 |
| Zero-range days (High == Low) | 0 |
| Adj Close != Close | 0 (identical for an index, so dropped) |
| Longest calendar gap | 6 days (2014-10-07). Other gaps of 5 days match long weekends and holidays |
| Volume | 0 for many rows (unreliable for an index, so dropped) |

**Big moves (kept on purpose, they are real events):** 2008-01-21 (-8.7%), 2008-10-24 (-12.2%), 2009-05-18 (+17.7%, election-day circuit breaker rally), 2020-03-12 (-8.3%), 2020-03-16 (-7.6%), 2020-03-23 (-13.0%).

**Overall daily returns:** mean +0.044%, std 1.29%, min -12.98%, max +17.74%. Days with return <= -2%: 200.

**Cleaning decisions:**
1. Kept all extreme moves. Removing them would remove exactly the falls we study.
2. Dropped the last row (2026-09-23): Volume 0 while the previous days had volume, so it may be an incomplete bar. Clean data ends 2026-09-21.
3. 2026-09-22 is missing. **Never verified** whether it is a holiday or a Yahoo gap. Left as is and disclosed.
4. Dropped Adj Close and Volume. Kept Date, Open, High, Low, Close.
5. The raw file is untouched.

**Known caveats:** price index only (dividends ignored); the index isn't directly tradable; pre-2011 Open prices are stale in this dataset. This was checked after submission: until about the end of 2010 the Open is almost always the previous close plus a tiny amount (median overnight gap 0.03% in 2007-2010 against 0.28% from 2011). 53 of the 92 development events are in 2007-2010, so for them "buy at the next open" is really "buy at the event-day close". Since 2011 the next open after an event has been on average 0.18% above the event close (0.10% after a normal day), but in the development years 2011-2017 alone the sign is reversed (0.00% against 0.11%). So the stale opens probably shift the development difference by about 0.1 percentage point, in an uncertain direction. That is tiny against the +-1% CI, so the conclusion is unchanged (README, "Known issues").

---

## Part 8: Design decisions and how to defend each one

**Who proposed what:** the AI proposed the initial set of definitions (Batch 2) and you accepted them; you wrote your own one-line reasons for -2%, next-day open, and the 2018 split in `research_note_draft.md`. Be able to defend all of them.

| Decision | Choice | Why (your defence) | Alternatives tested |
|---|---|---|---|
| Hypothesis | 5-day forward return after a fall > baseline | Precise, measurable, comparable against normal days | n/a |
| Event | close-to-close return <= -2% | Real shock, but frequent enough for a usable sample | -1.5%, -3% |
| Entry | Next trading day's open | Return only known at close, so buying that close is look-ahead | not tested |
| Exit | Close of day `hold` (entry day = day 1) | Clear, reproducible | hold 1, 3, 10 |
| Main hold | 5 days (about 1 trading week) | Fixed in advance, matches "next few trading days" | 1, 3, 10 |
| Overlap | Decluster: ignore new events while a trade is open | Nearby falls are one market episode, not independent | raw count reported (145 vs 92); keeping all 145 gives +0.15% instead of -0.05%, still with 0 inside the CI |
| Baseline | All non-event days, same rules, same period | Market drifts up, so compare with normal days | n/a |
| Recovery | Forward return above baseline mean; also win rate | Direct test of the claim | n/a |
| Costs | 0.05% per side, 0.10% round trip | Typical brokerage plus slippage for an index future/ETF | not varied |
| Split | Dev 2007-09 to 2017-12, OOS 2018-01 on | About 10 years of development and almost 9 years of OOS; OOS contains 2020 and a range of regimes | n/a |
| CI method | Bootstrap (event i.i.d., baseline block bootstrap, block = 20) | No normality needed; block keeps overlap dependence | n/a |
| Multiple testing | Bonferroni 0.05/12 = 0.0042 | Simple and conservative | n/a |
| OOS rule | (1) event mean > baseline mean, (2) CI of difference excludes 0, (3) net mean > 0 after costs | Written before running OOS, so the goalposts couldn't move | n/a |
| Backtest | One position at a time, 100% capital per trade, demonstration only | Research found no edge; shown to illustrate costs and drawdown | n/a |

**Why the "primary test" idea matters:** the -2%, 5-day test was fixed in advance. The 12-cell grid is only a stability check. We never choose the best cell.

**Why we kept crash years:** they are real events; deleting them would hide the most important behaviour.

**Why falsification results are diagnostics only:** they were run after seeing the OOS result, so anything "interesting" in them (like +0.57% excluding 2008 and 2020) is a hypothesis for *new* data, not a finding.

---

## Part 9: The code, explained

### 9.1 `src/engine.py` (the research engine)

```python
from dataclasses import dataclass
import pandas as pd


@dataclass
class Config:
    threshold: float = -0.02  # event: close-to-close return <= this
    hold: int = 5  # entry = next open (day 1), exit = close of day `hold`
    decluster: bool = True  # skip events while a trade is still open
    cost_per_side: float = 0.0005


def load_clean(path="../data/clean_nifty.csv"):
    return pd.read_csv(path, parse_dates=["Date"]).set_index("Date")


def prepare(df, hold):
    d = df.copy()
    d["ret"] = d["Close"].pct_change()
    d["entry_price"] = d["Open"].shift(-1)
    d["exit_price"] = d["Close"].shift(-hold)
    d["exit_date"] = d.index.to_series().shift(-hold)
    d["fwd_ret"] = d["exit_price"] / d["entry_price"] - 1
    return d


def _window(d, start, end):
    m = d["fwd_ret"].notna()
    if start:
        m &= d.index >= pd.Timestamp(start)
    if end:  # the whole trade must finish inside the period
        m &= d["exit_date"] <= pd.Timestamp(end)
    return d[m]


def get_events(df, cfg, start=None, end=None):
    d = prepare(df, cfg.hold)
    ev = _window(d, start, end)
    ev = ev[ev["ret"] <= cfg.threshold]
    if cfg.decluster:
        pos = {dt: i for i, dt in enumerate(d.index)}
        keep, busy_until = [], -1
        for dt in ev.index:
            i = pos[dt]
            if i >= busy_until:
                keep.append(dt)
                busy_until = i + cfg.hold
        ev = ev.loc[keep]
    return ev


def get_baseline(df, cfg, start=None, end=None):
    d = prepare(df, cfg.hold)
    b = _window(d, start, end)
    return b[b["ret"] > cfg.threshold]
```

**Line-by-line meaning**

- `Config`: the settings box. Defaults: -2% threshold, 5-day hold, declustering on, 0.05% cost per side. Change an experiment by creating `Config(threshold=-0.03, hold=10)`.
- `load_clean`: reads `clean_nifty.csv`, parses dates, uses the date as the row label. The path `../data/...` works when a notebook runs from `notebooks/`.
- `prepare(df, hold)` adds columns to a copy of the data:
  - `ret`: today's close-to-close return (`pct_change` = today/yesterday - 1).
  - `entry_price`: **tomorrow's Open**. `shift(-1)` pulls the next row's value up to today's row. This is the anti-look-ahead rule.
  - `exit_price`: the Close `hold` rows ahead (`shift(-hold)`).
  - `exit_date`: the date of that exit row.
  - `fwd_ret`: `exit/entry - 1`, the trade's return.
  - The last few rows get `NaN` because there is no future data, so they are automatically excluded.
- `_window(d, start, end)`: keeps rows with valid `fwd_ret`, at or after `start`, and whose **exit date is on or before `end`**. This is the anti-leakage rule: a trade can't peek past the period boundary.
- `get_events`: takes rows in the window with `ret <= threshold`. If `decluster` is on, it walks through events in date order and only keeps an event if we are not still inside a previous trade (`busy_until`). Row numbers (`pos`) are used so "days" are trading days.
- `get_baseline`: all rows in the window with `ret > threshold` (non-event days).

**Known small subtleties (good to mention if asked):**
- Events are declustered, but baseline days are not (they overlap). That is why the baseline uses a block bootstrap.
- Baseline days can fall inside an event's holding window, which slightly blurs the contrast. Accepted as a limitation.
- Costs are subtracted as a flat number (`fwd_ret - 0.001`), an approximation.

### 9.2 `src/research_stats.py` (statistics)

```python
import numpy as np
from scipy import stats


def summarize(x, cost_round_trip=0.0):
    x = np.asarray(x, dtype=float)
    return {
        "n": len(x),
        "mean_%": x.mean() * 100,
        "median_%": np.median(x) * 100,
        "win_rate_%": (x > 0).mean() * 100,
        "std_%": x.std(ddof=1) * 100,
        "skew": stats.skew(x),
        "worst_%": x.min() * 100,
        "best_%": x.max() * 100,
        "net_mean_%": (x - cost_round_trip).mean() * 100,
    }


def bootstrap_ci(x, n_boot=10000, alpha=0.05, seed=42):
    rng = np.random.default_rng(seed)
    x = np.asarray(x, dtype=float)
    means = rng.choice(x, size=(n_boot, len(x)), replace=True).mean(axis=1)
    return np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)])


def block_bootstrap_means(x, block=20, n_boot=5000, seed=43):
    # baseline returns overlap, so resample in blocks to keep their dependence
    rng = np.random.default_rng(seed)
    x = np.asarray(x, dtype=float)
    n = len(x)
    k = int(np.ceil(n / block))
    out = np.empty(n_boot)
    for b in range(n_boot):
        starts = rng.integers(0, n - block + 1, size=k)
        out[b] = np.concatenate([x[s : s + block] for s in starts])[:n].mean()
    return out


def diff_test(ev, base, block=20, n_boot=5000, seed=42):
    ev = np.asarray(ev, dtype=float)
    base = np.asarray(base, dtype=float)
    rng = np.random.default_rng(seed)
    ev_means = rng.choice(ev, size=(n_boot, len(ev)), replace=True).mean(axis=1)
    base_means = block_bootstrap_means(base, block, n_boot, seed + 1)
    diff = ev_means - base_means
    lo, hi = np.percentile(diff, [2.5, 97.5])
    t, p = stats.ttest_ind(ev, base, equal_var=False, alternative="greater")
    return {
        "diff_%": (ev.mean() - base.mean()) * 100,
        "ci_lo_%": lo * 100,
        "ci_hi_%": hi * 100,
        "welch_t": t,
        "p_one_sided": p,
        "boot_share_diff<=0": (diff <= 0).mean(),
    }
```

**What each function does and why**

- `summarize`: one-stop summary. Mean and median (typical vs average), win rate, std (risk), skew (tail shape), worst/best, and `net_mean_%` (mean after subtracting the round-trip cost). `ddof=1` = sample standard deviation.
- `bootstrap_ci`: the plain bootstrap for one mean. `seed` makes results repeatable. `rng.choice(..., replace=True)` draws with replacement. Returns the 2.5th and 97.5th percentiles.
- `block_bootstrap_means`: resamples **chunks of 20 consecutive returns** and glues them until it has `n` values, then takes the mean. Repeated `n_boot` times. Preserves the overlap dependence in the baseline.
- `diff_test`: the main evidence function.
  1. Bootstrap the event mean (i.i.d.).
  2. Block-bootstrap the baseline mean.
  3. Subtract to get a distribution of "event minus baseline".
  4. The 2.5th and 97.5th percentiles are the 95% CI for the difference.
  5. Also compute a one-sided Welch t-test (`p_one_sided`) and `boot_share_diff<=0` (the share of bootstrap differences that are <= 0; a rough p-value: 0.53 means about half the time the difference is not positive).
- Because it uses random numbers, results vary slightly by `seed` and `n_boot` (e.g. the grid uses `n_boot=2000`, so its numbers differ a bit from the 5,000 used in `04_stats`). This is normal. It is listed in the README limitations.

---

## Part 10: Every notebook cell (copy-paste reference)

All notebooks start from `notebooks/`, so paths use `../`.

### 01_data.ipynb
```python
import yfinance as yf
import pandas as pd

df = yf.download("^NSEI", start="2007-01-01", auto_adjust=False)
df.columns = df.columns.get_level_values(0)
df = df.reset_index()
df.to_csv("../data/raw_nifty.csv", index=False)

print(df.head())
print(df.tail())
print(df.shape)
print(df.dtypes)
```
Markdown note in the notebook:
```
Source: Yahoo Finance via yfinance, ticker ^NSEI (NIFTY 50)
Downloaded: 2026-09-23
Range: 2007-09-17 to 2026-09-23 (4665 rows)
Fields: Date, Open, High, Low, Close, Adj Close, Volume
Note: Volume is 0 for the index in many rows and is not used. Raw file is never edited.
```

### 02_validation.ipynb

Cell 1: basic checks
```python
import pandas as pd, numpy as np

df = pd.read_csv("../data/raw_nifty.csv", parse_dates=["Date"])

print("Range:", df["Date"].min(), "to", df["Date"].max(), "| rows:", len(df))
print("Duplicate dates:", df["Date"].duplicated().sum())
print("Sorted ascending:", df["Date"].is_monotonic_increasing)
print("Missing values:\n", df.isna().sum())
```
Cell 2: OHLC validity
```python
ohlc = ["Open", "High", "Low", "Close"]
print("Non-positive prices:", (df[ohlc] <= 0).any(axis=1).sum())
print("High < Low:", (df["High"] < df["Low"]).sum())
print(
    "Open/Close outside High-Low:",
    ((df["High"] < df[["Open", "Close"]].max(axis=1)) | (df["Low"] > df[["Open", "Close"]].min(axis=1))).sum(),
)
print("Zero-range days (High == Low):", (df["High"] == df["Low"]).sum())
print("Adj Close != Close:", (df["Adj Close"] != df["Close"]).sum())
```
Cell 3: gaps and suspicious moves
```python
df["gap_days"] = df["Date"].diff().dt.days
print(df.loc[df["gap_days"] > 4, ["Date", "gap_days"]])

df["ret"] = df["Close"].pct_change()
print(df.loc[df["ret"].abs() > 0.06, ["Date", "Close", "ret"]])
print(df["ret"].describe())
print("Days with ret <= -2%:", (df["ret"] <= -0.02).sum())
print(df.tail(3))
```
Cell 4: save the clean file
```python
raw = pd.read_csv("../data/raw_nifty.csv", parse_dates=["Date"])
clean = raw[["Date", "Open", "High", "Low", "Close"]]
clean = clean[clean["Date"] < "2026-09-23"]  # drop today's possibly incomplete bar
clean.to_csv("../data/clean_nifty.csv", index=False)
print(clean.shape, clean["Date"].min(), clean["Date"].max())
```
Markdown cleaning log:
```
Cleaning log
- No duplicates, missing values or invalid OHLC found.
- Kept all extreme moves (2008, 2009-05-18, 2020): real events.
- Dropped last row (2026-09-23): Volume 0, possibly incomplete bar.
- 2026-09-22 absent: unverified single-day gap, left as is.
- Removed Adj Close (identical to Close) and Volume (unreliable for index).
- Raw file untouched; cleaned file is data/clean_nifty.csv.
```

### 03_events.ipynb
```python
import sys

sys.path.append("../src")
from engine import *

df = load_clean()
cfg = Config(threshold=-0.02, hold=5)

ev = get_events(df, cfg, end="2017-12-31")
base = get_baseline(df, cfg, end="2017-12-31")

print("Dev events (declustered):", len(ev))
print("Dev events (raw):", len(get_events(df, Config(-0.02, 5, decluster=False), end="2017-12-31")))
print("Baseline days:", len(base))
print(ev[["ret", "entry_price", "exit_price", "fwd_ret"]].head(10))
```

### 04_stats.ipynb (the PRIMARY test)
```python
import sys

sys.path.append("../src")
import pandas as pd
from engine import *
from research_stats import *

df = load_clean()
cfg = Config(threshold=-0.02, hold=5)
END = "2017-12-31"

ev = get_events(df, cfg, end=END)
base = get_baseline(df, cfg, end=END)
rt = 2 * cfg.cost_per_side

print(pd.DataFrame({"events": summarize(ev["fwd_ret"], rt), "baseline": summarize(base["fwd_ret"], rt)}).round(3))
print("Event mean 95% bootstrap CI (%):", (bootstrap_ci(ev["fwd_ret"]) * 100).round(3))
print(diff_test(ev["fwd_ret"], base["fwd_ret"], block=20))
```
Markdown: "Primary test (fixed in advance): threshold -2%, hold 5, development period only. This is ONE pre-specified test. Everything else later is robustness, not a search for the best result."
(Ignore `net_mean_%` in the baseline column: costs only apply to event trades.)

### 05_robustness.ipynb
```python
import sys

sys.path.append("../src")
import pandas as pd
from engine import *
from research_stats import *

df = load_clean()
END = "2017-12-31"
rows = []

for thr in [-0.015, -0.02, -0.03]:
    for h in [1, 3, 5, 10]:
        cfg = Config(threshold=thr, hold=h)
        ev = get_events(df, cfg, end=END)
        base = get_baseline(df, cfg, end=END)
        r = diff_test(ev["fwd_ret"], base["fwd_ret"], block=20, n_boot=2000)
        rows.append(
            {
                "thr_%": thr * 100,
                "hold": h,
                "n_events": len(ev),
                "ev_mean_%": ev["fwd_ret"].mean() * 100,
                "base_mean_%": base["fwd_ret"].mean() * 100,
                "diff_%": r["diff_%"],
                "ci_lo_%": r["ci_lo_%"],
                "ci_hi_%": r["ci_hi_%"],
                "p_one_sided": r["p_one_sided"],
                "net_ev_mean_%": (ev["fwd_ret"].mean() - 2 * cfg.cost_per_side) * 100,
            }
        )

grid = pd.DataFrame(rows).round(3)
print(grid.to_string(index=False))
print("Bonferroni p-value cutoff for", len(grid), "tests:", round(0.05 / len(grid), 4))
```
Markdown: "Robustness grid: 3 thresholds x 4 holding periods = 12 tests, development data only. The primary test was fixed in advance (-2%, hold 5). The other 11 cells are only a stability check. I will NOT pick the best cell. With 12 tests at 5%, the chance of at least one false positive is well above 5% (up to 46%), so I compare p-values against the Bonferroni cutoff, not 0.05."

### 06_oos.ipynb (run ONCE)
Markdown cell first (the frozen rule):
```
Out-of-sample test (Jan 2018 onward). Run ONCE. Settings frozen: threshold -2%, hold 5.
Development result: diff -0.05%, CI [-0.98, 0.93], no evidence.
The hypothesis is "persisting" ONLY if: (1) event mean > baseline mean, (2) the
bootstrap CI for the difference excludes 0, and (3) the event mean stays positive
after 0.10% round-trip costs.
Otherwise I report no support. I will not change any setting after seeing this output.
```
Code cell:
```python
import sys

sys.path.append("../src")
import pandas as pd
from engine import *
from research_stats import *

df = load_clean()
cfg = Config(threshold=-0.02, hold=5)
START = "2018-01-01"

ev = get_events(df, cfg, start=START)
base = get_baseline(df, cfg, start=START)
rt = 2 * cfg.cost_per_side

print(pd.DataFrame({"events": summarize(ev["fwd_ret"], rt), "baseline": summarize(base["fwd_ret"], rt)}).round(3))
print("Event mean 95% bootstrap CI (%):", (bootstrap_ci(ev["fwd_ret"]) * 100).round(3))
print(diff_test(ev["fwd_ret"], base["fwd_ret"], block=20))
print(ev[["ret", "fwd_ret"]].round(4).to_string())
print(ev.index.year.value_counts().sort_index())
```
**Rule: never re-run this after changing settings.** Once seen, the OOS period is "used up".

### 07_falsification.ipynb
```python
import sys

sys.path.append("../src")
import pandas as pd, numpy as np
from scipy.stats import binomtest
from engine import *
from research_stats import *

df = load_clean()
cfg = Config(threshold=-0.02, hold=5)
ev_all, base_all = get_events(df, cfg), get_baseline(df, cfg)


def report(name, ev, base):
    r = diff_test(ev["fwd_ret"], base["fwd_ret"], block=20, n_boot=2000)
    print(
        f"{name:20s} n={len(ev):3d} ev={ev['fwd_ret'].mean() * 100:6.3f}% "
        f"base={base['fwd_ret'].mean() * 100:6.3f}% diff={r['diff_%']:6.3f}% "
        f"CI=[{r['ci_lo_%']:.2f}, {r['ci_hi_%']:.2f}]"
    )


report("Full sample", ev_all, base_all)
for label, yrs in [("Excl. 2008", [2008]), ("Excl. 2020", [2020]), ("Excl. 2008 & 2020", [2008, 2020])]:
    report(label, ev_all[~ev_all.index.year.isin(yrs)], base_all[~base_all.index.year.isin(yrs)])

k, n = (ev_all["fwd_ret"] > 0).sum(), len(ev_all)
p0 = (base_all["fwd_ret"] > 0).mean()
print(
    "Event win rate:",
    round(k / n, 3),
    "| baseline:",
    round(p0, 3),
    "| sign-test p:",
    round(binomtest(k, n, p0, alternative="greater").pvalue, 3),
)
```
Markdown: "Diagnostics only, run after seeing OOS. They cannot change the conclusion. They only show whether the result depends on the crash years. Excluding 2008 and 2020 flips the sign of the difference (+0.57%) but the CI still includes 0. This subgroup was chosen after seeing results (post-hoc), so it is exploratory only."

### 08_backtest.ipynb
```python
import sys

sys.path.append("../src")
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
from engine import *

df = load_clean()
cfg = Config(threshold=-0.02, hold=5)
cost = 2 * cfg.cost_per_side  # 0.10% round trip (brokerage + slippage)

trades = get_events(df, cfg)[["ret", "entry_price", "exit_date", "exit_price", "fwd_ret"]].copy()
trades["net_ret"] = trades["fwd_ret"] - cost
trades = trades.set_index("exit_date")

gross_eq = (1 + trades["fwd_ret"]).cumprod()
net_eq = (1 + trades["net_ret"]).cumprod()
max_dd = (net_eq / net_eq.cummax() - 1).min()

first_entry = df.loc[df.index > get_events(df, cfg).index[0], "Open"].iloc[0]
bh = df.loc[get_events(df, cfg).index[0] :, "Close"]
bh_ret = bh.iloc[-1] / first_entry - 1
bh_dd = (bh / bh.cummax() - 1).min()

print("Number of trades:", len(trades))
print("Win rate (net) %:", round((trades["net_ret"] > 0).mean() * 100, 1))
print("Avg trade net %:", round(trades["net_ret"].mean() * 100, 3))
print("Total return gross %:", round((gross_eq.iloc[-1] - 1) * 100, 1))
print("Total return net %:", round((net_eq.iloc[-1] - 1) * 100, 1))
print("Max drawdown (net, trade-level) %:", round(max_dd * 100, 1))
print("Buy & hold total return %:", round(bh_ret * 100, 1), "| max drawdown %:", round(bh_dd * 100, 1))
print("Time in market %:", round(len(trades) * cfg.hold / len(df) * 100, 1))

plt.figure(figsize=(9, 4))
gross_eq.plot(label="gross")
net_eq.plot(label="net of costs")
plt.title("Demonstration only: buy after a -2% day, hold 5 days")
plt.legend()
plt.show()
```
Markdown: "Demonstration only. The research found no evidence of an edge, so this is not a proposed strategy. Rules: signal = close-to-close return <= -2%; buy at next open; sell at close of day 5; one position at a time; 0.05% cost per side; 100% of capital per trade. Limitation: drawdown is measured on trade-level equity, so it understates intra-trade drawdown. It also covers the full sample, including the OOS period, so it is not an out-of-sample test."

**How the backtest works, in words:** take every declustered event, buy at the next open, sell at the close of day 5, subtract 0.10% costs, chain the returns into an equity curve, and measure the worst peak-to-trough drop. Because events are declustered, there is never more than one position at a time. "Time in market" is `trades x hold / total days` = 14%.

---

## Part 11: All results, with numbers and how to read them

### 11.1 Development period (2007-09 to 2017-12), primary test (-2%, hold 5)

| Statistic | Events | Baseline |
|---|---|---|
| n | 92 | 2,364 |
| Mean % | 0.070 | 0.118 |
| Median % | 0.037 | 0.241 |
| Win rate % | 50.0 | 54.5 |
| Std % | 4.726 | 3.083 |
| Skew | -0.436 | -0.020 |
| Worst % | -19.220 | -19.236 |
| Best % | 12.116 | 21.620 |
| Net mean after 0.10% costs | -0.030 | (costs not applied to baseline) |

- Event mean 95% bootstrap CI: [-0.904%, +1.037%].
- Difference (event minus baseline): **-0.049%**, 95% CI **[-1.016%, +0.931%]**.
- Welch t = -0.098, one-sided p = 0.539. Bootstrap share of differences <= 0: 0.529.
- Raw events 145, declustered 92.

**Reading:** events did not do better than normal days. The interval is wide and centered near zero. No evidence for the hypothesis. Event trades are also *riskier* (std 4.7% vs 3.1%).

### 11.2 Robustness grid (dev only, 12 tests, Bonferroni cutoff 0.0042)

| thr % | hold | n events | event mean % | base mean % | diff % | CI low % | CI high % | p (one-sided) | net event mean % |
|---|---|---|---|---|---|---|---|---|---|
| -1.5 | 1 | 245 | -0.105 | -0.035 | -0.071 | -0.351 | 0.214 | 0.691 | -0.205 |
| -1.5 | 3 | 177 | 0.116 | 0.037 | 0.079 | -0.455 | 0.612 | 0.388 | 0.016 |
| -1.5 | 5 | 146 | 0.325 | 0.103 | 0.223 | -0.428 | 0.914 | 0.246 | 0.225 |
| -1.5 | 10 | 103 | 0.202 | 0.312 | -0.110 | -1.257 | 1.018 | 0.581 | 0.102 |
| -2.0 | 1 | 145 | -0.178 | -0.033 | -0.144 | -0.557 | 0.265 | 0.752 | -0.278 |
| -2.0 | 3 | 111 | 0.192 | 0.041 | 0.151 | -0.581 | 0.875 | 0.348 | 0.092 |
| -2.0 | 5 | 92 | 0.070 | 0.118 | -0.049 | -0.984 | 0.934 | 0.539 | -0.030 |
| -2.0 | 10 | 70 | 0.709 | 0.315 | 0.394 | -1.029 | 1.964 | 0.299 | 0.609 |
| -3.0 | 1 | 60 | -0.245 | -0.037 | -0.209 | -1.096 | 0.638 | 0.685 | -0.345 |
| -3.0 | 3 | 46 | 0.019 | 0.042 | -0.023 | -1.498 | 1.321 | 0.513 | -0.081 |
| -3.0 | 5 | 41 | 0.694 | 0.113 | 0.581 | -1.038 | 2.278 | 0.254 | 0.594 |
| -3.0 | 10 | 31 | 0.455 | 0.322 | 0.133 | -2.591 | 2.716 | 0.463 | 0.355 |

**Reading:**
- All 12 CIs include 0. Smallest p = 0.246, far above 0.0042.
- Signs mixed: 6 positive, 6 negative differences.
- Hold = 1 is negative at all three thresholds in development, but not significantly, and it does not repeat from 2018 on, so I do not read it as a pattern.
- The prettiest cells (-3%/5 days: +0.58%; -2%/10 days: +0.39%) rest on 41 and 70 events with CIs about 3 percentage points wide ([-1.04, +2.28] and [-1.03, +1.96]). **Don't pick them**; that is data snooping.
- Note: slightly different bootstrap settings (`n_boot=2000` in the grid vs 5,000 in `04_stats`) make the -2%/5 CI look a bit different, which is normal simulation noise.

### 11.3 Out-of-sample (2018-01 to 2026-09), run once, frozen -2% and 5 days

| Statistic | Events | Baseline |
|---|---|---|
| n | 39 | 2,089 |
| Mean % | -0.107 | 0.116 |
| Median % | -0.007 | 0.176 |
| Win rate % | 48.7 | 53.4 |
| Std % | 4.712 | 2.100 |
| Skew | -1.980 | -0.331 |
| Worst % | -18.041 | -15.649 |
| Best % | 7.135 | 11.152 |
| Net mean after costs | -0.207 | n/a |

- Event mean CI: [-1.73%, +1.231%].
- Difference: **-0.224%**, CI **[-1.814%, +1.113%]**. Welch t = -0.296, p = 0.615, bootstrap share <= 0: 0.594.
- Events per year: 2018: 3, 2019: 2, **2020: 14**, 2021: 4, 2022: 8, 2023: 0, 2024: 4, 2025: 1, 2026: 3.

**Pre-set rule check:**

| Condition | Result | Pass? |
|---|---|---|
| Event mean > baseline mean | -0.107 vs +0.116 | No |
| CI for difference excludes 0 | [-1.81, 1.11] | No |
| Net mean > 0 after costs | -0.207% | No |

**Development vs OOS:** both differences are negative (-0.05% then -0.22%), both CIs include 0. There was no detectable relationship in development, so there was nothing to persist. What changed: fewer events (92 to 39, so less power), 36% of OOS events sit in 2020 (March 2020 trades lost -14.4% and -18.0% over 5 days), which makes the skew very negative.

### 11.4 Falsification diagnostics (full sample, run after seeing OOS)

| Sample | n | Event mean % | Baseline mean % | Diff % | CI |
|---|---|---|---|---|---|
| Full | 131 | 0.017 | 0.117 | -0.100 | [-0.88, 0.71] |
| Excl. 2008 | 104 | 0.477 | 0.188 | 0.290 | [-0.51, 1.10] |
| Excl. 2020 | 117 | 0.170 | 0.104 | 0.067 | [-0.74, 0.91] |
| Excl. 2008 and 2020 | 90 | 0.748 | 0.178 | **0.571** | [-0.16, 1.31] |

- Win rate: events 49.6% vs baseline 54.0%, sign-test p = 0.861.

**Reading:** the outcome depends on the crash years. In calmer markets, dips may bounce; in crashes, falls keep coming. But this was found **after** seeing results and its CI still includes 0, so it is a hypothesis to test on new data, not a finding. Do not present it as the result.

**What counts against the hypothesis:** CIs that include 0 in both periods, a negative net mean after costs and mixed signs across neighbouring settings (all observed) mean "not supported". They do not disprove it: for that, the upper end of the CI would have to be below the smallest bounce worth trading, and ours are +0.9% and +1.1%.

### 11.5 Backtest (demonstration only; full sample including OOS)

| Metric | Value |
|---|---|
| Trades | 131 |
| Net win rate | 49.6% |
| Average net trade | -0.083% |
| Total return, gross | -11.9% |
| Total return, net of costs | -22.7% |
| Max drawdown (net, trade-level) | -52.7% |
| Buy and hold total return | +336.8% |
| Buy and hold max drawdown (daily) | -59.9% |
| Time in market | 14.0% |

**Reading:** costs alone took about 11 points off. The average trade was flat before costs (+0.02%); compounding volatile returns turned that into -11.9%. The max drawdown is set in 2008 (equity peak after the last trade of December 2007, trough in November 2008), and the equity curve never gets back to that peak; the 2020 crash pushed it down again, to -46.6% below the same peak. Buy-and-hold did far better, but it is always invested, while the strategy is invested 14% of the time with idle cash earning nothing; random 5-day trades with the same costs do about as badly (5-95%: -41% to +60%). Do not compare the two drawdown numbers (different measurement). This matches the research: no tradable edge.

---

## Part 12: Mistakes we hit and how they were fixed

| # | What happened | Cause | Fix / lesson |
|---|---|---|---|
| 1 | `mkdir data notebooks src docs` failed | PowerShell needs commas | `mkdir data, notebooks, src, docs` |
| 2 | `pip freeze > requirements.txt` | PowerShell writes UTF-16 | `pip freeze \| Out-File -Encoding utf8 requirements.txt` |
| 3 | Ran `git remote add origin ...YOUR_USERNAME...` | Copied the placeholder | `git remote set-url origin https://github.com/Pankaj837/nifty-fall-recovery.git` (a copy mistake, not an AI error) |
| 4 | "remote origin already exists" | Second attempt after the first | Use `set-url`, not `add`, to change it |
| 5 | A stray `git remote add` line asked "name:" | Malformed command | Press Ctrl+C |
| 6 | Notebooks saved without `.ipynb` | Rename dialog | Rename in Jupyter to `01_data.ipynb` etc. |
| 7 | Exit definition was ambiguous | Wording | Rewrote: entry day counts as day 1 |
| 8 | Copied the AI note PDF over the Research Note PDF | Wrong file name in `copy` | Re-copied with the right names and `-Force` |
| 9 | Second `copy` had a doubled quote `""` | Typo | Copy the command exactly |
| 10 | `git push` rejected ("fetch first") | GitHub had a commit the laptop lacked (web edit) | `git pull --rebase origin main`, then `git push` |
| 11 | "nothing to commit" after editing | The change had been committed via GitHub Desktop | Check with `Select-String "text" README.md` |
| 12 | LF/CRLF warnings | Windows line endings | Harmless, ignore |
| 13 | Last data row had Volume 0 | Probably an incomplete bar | Dropped it (AI flagged, you agreed) |

**Lesson:** read every command before you run it; check output after each step; don't blindly paste.

**AI mistakes worth naming in interviews** (genuine): the `mkdir` command that fails in PowerShell, and the `>` UTF-16 `pip freeze`. Also: one of the AI's early statements on folder-page checks was wrong (it said the README section was missing when it was already committed via GitHub Desktop).

---

## Part 13: Honest limitations and open issues

**Research limitations**
1. Small samples (92 dev, 39 OOS). CIs are about +-1 to 2% wide, so a small true effect can't be detected. "No evidence" is not "no effect".
2. Events cluster in 2008 and 2020, so results depend on those regimes.
3. Single data source (Yahoo), unaudited.
4. Price index only, no dividends. NIFTY is not directly tradable (real trades use a future/ETF; basis, carry and tracking error ignored).
5. Flat cost assumption. Crash-time slippage would be worse.
6. Baseline days overlap and can sit inside event windows. Block bootstrap helps but doesn't fully fix it. The Welch p-value is optimistic.
7. Bootstrap numbers vary slightly with seed and `n_boot`.
8. The backtest uses the whole sample (including OOS), trade-level drawdown, and is a demonstration only.
9. The falsification result (+0.57% excluding crashes) was found post-hoc.
10. Open date question: **2026-09-22 is missing and was never verified** (holiday or data gap). Disclosed.

**Process notes (for honesty)**
- The definitions, code, and commands were proposed by the AI. You ran, tested, and understood them. In the AI Usage Note the wording was corrected so it does not overclaim: for example, the pass/fail rule idea was the AI's suggestion, which you adopted.
- While this guide was first written, the AI assistant could only open the GitHub repo root, the README and `requirements.txt`, so it never directly verified `docs/`, `notebooks/`, `src/` and `data/`. That gap is now closed: a later audit re-ran notebooks 03 to 08 on the committed data (identical outputs) and the tests in `tests/` recompute the reported numbers on every push. It found the two issues listed under "Known issues" in the README (stale pre-2011 opens, and two minus signs lost in `Research_Note.pdf`).

---

## Part 14: Deliverables and submission status

| Deliverable | Where | Status |
|---|---|---|
| GitHub repo | https://github.com/Pankaj837/nifty-fall-recovery | Public, pushed |
| Research Note (max 2 pages) | `docs/Research_Note.pdf` | Made from Google Doc |
| README | `README.md` (has video link and the "Why these statistics" section, added via GitHub Desktop) | Verify with `Select-String "Why these statistics" README.md` |
| AI Usage Note (max 1 page) | `docs/AI_Usage_Note.pdf` | Edited for honesty and re-uploaded |
| Video (2 to 3 min) | Google Drive link at top of this file | Recorded; make sure sharing is "Anyone with the link: Viewer" |
| Submission email | to the address in the assignment email | Send the GitHub link, video link, and PDFs |

**Final checklist before sending**
1. Open the GitHub repo in an incognito window: README loads, video link works.
2. `docs/` shows both PDFs; open each; Research Note is at most 2 pages, AI note is 1 page.
3. `notebooks/` shows 8 `.ipynb` files with outputs visible.
4. `src/` shows both `.py` files; `data/` shows both CSVs.
5. Drive link opens in incognito.
6. Deadline: 3 days from receiving the assignment.

**Email draft**
```
Subject: AlgoChowk Quant Engineer Intern - Assignment Submission - Pankaj Gurjar

Hi,

Please find my submission for the Quantitative Research & Event-Driven Backtesting challenge.

GitHub repository: https://github.com/Pankaj837/nifty-fall-recovery
Video (2-3 min): https://drive.google.com/file/d/1bPec_e7YnrYV135RkV16kavYnTllTXiq/view?usp=sharing

The repository contains the README (methodology, assumptions, setup, results, limitations), the notebooks, the research engine in src/, and both PDFs in docs/ (Research Note, AI Usage Note). The two PDFs are also attached.

Summary: I found no evidence that NIFTY tends to recover after a fall of 2% or more in one day, in the development period, out-of-sample, or across a 12-cell robustness grid.

Thanks,
Pankaj Gurjar
IIT Bombay, Chemical Engineering (3rd year)
<phone number>
```

---

## Part 15: Cheat sheets

### PowerShell
```powershell
cd nifty-fall-recovery      # go to the repo
venv\Scripts\activate                       # turn on the environment
dir                                         # list files (dir docs, dir src ...)
notepad README.md                           # edit a file
New-Item file.txt -ItemType File            # create an empty file
copy source dest -Force                     # copy (overwrite)
Get-Content README.md -Tail 10              # show the last 10 lines
Select-String "text" README.md              # search inside a file
jupyter notebook                            # start Jupyter (leave this window open)
```
Ctrl+C in a window running Jupyter **stops** Jupyter. Use a second PowerShell window for git.

### Git
```powershell
git status                        # what changed
git add .                         # stage everything
git commit -m "message"           # save a snapshot
git push                          # upload to GitHub
git pull --rebase origin main     # bring GitHub's changes in first (fix "fetch first")
git remote -v                     # show the GitHub URL
git remote set-url origin URL     # correct the URL
git log --oneline                 # history
```

### Jupyter
- Run a cell: Shift+Enter. Markdown cell: change the cell type dropdown to Markdown.
- Kernel > Restart & Run All re-runs everything (**never for `06_oos` after changing settings**).
- If an import fails: check `sys.path.append("../src")` is in the first cell and you started from `notebooks/`.
- File must end in `.ipynb`.

### Pandas one-liners used
- `df["Close"].pct_change()`: daily returns
- `df["Open"].shift(-1)`: tomorrow's value on today's row
- `df.index.year`: year of each date
- `(1 + r).cumprod()`: equity curve
- `equity / equity.cummax() - 1`: drawdown

---

## Part 16: Interview Q&A (short, honest answers)

1. **What was the hypothesis?** After a one-day NIFTY fall of at least 2%, the average 5-day forward return is higher than on normal days.
2. **Why -2%?** A real shock that still happens often enough for a usable sample. I also tested -1.5% and -3%.
3. **Why enter at the next open?** The size of the fall is only known at the close. Buying that close would be look-ahead bias.
4. **What is look-ahead bias?** Using information that was not available at the time of the decision, which makes backtests look better than reality.
5. **Why compare to a baseline?** NIFTY drifts upward, so a positive return after a fall proves nothing unless it beats ordinary days.
6. **Why declustering?** Falls cluster in time, so nearby events aren't independent. Counting them separately would fake a bigger sample. It cut 145 events to 92.
7. **Why a block bootstrap for the baseline?** Baseline 5-day returns overlap, so they are dependent. Resampling in 20-day blocks preserves that dependence and gives honest uncertainty.
8. **What does the confidence interval tell you?** The range of differences compatible with the data. Mine included zero, so I can't tell "no effect" from a small one. It is "no evidence", not "proof of no effect".
9. **What does p = 0.246 mean?** If there were really no effect, a result at least this favourable would appear about 25% of the time in one cell chosen in advance. This is the smallest of 12, which will usually be this low by luck. So nothing surprising.
10. **Why Bonferroni and what is multiple testing?** With 12 tests, one lucky result is expected. Dividing 0.05 by 12 gives 0.0042 as the cutoff. Nothing came close.
11. **Why didn't you pick the best cell?** That would be data snooping. The -3%/5-day cell had only 41 events and a CI about +-2% wide.
12. **How did you avoid overfitting?** Two parameters only, the primary test fixed in advance, nothing tuned on OOS, and OOS run once with a pre-set rule.
13. **What did OOS show?** Difference -0.22%, CI [-1.81, +1.11], all three pass conditions failed. 14 of 39 events were in 2020.
14. **Why did 2020 matter?** In the February-March crash, falls kept coming after the signal (two March 2020 trades lost 14% and 18% over 5 days), giving strong negative skew. Across all of 2020, half the 14 trades still made money.
15. **Is the +0.57% ex-crash result a finding?** No. It was found after seeing OOS, its CI includes 0, and it is a hypothesis for new data.
16. **What does the backtest show?** 131 trades, -22.7% net. It shows costs and drawdown; it is not a strategy.
17. **Statistical vs economic significance?** Significant means unlikely to be luck; economic means big enough to matter after costs and risk. We found neither.
18. **What would make you reject the hypothesis?** An upper CI end below the smallest bounce worth trading. I did not get that (mine are +0.9% and +1.1%). What I observed (CIs including 0, negative net mean, mixed signs) means "not supported", not "disproved".
19. **What did AI do and what did you do?** AI proposed the definitions, code and commands. I ran everything, checked outputs, fixed errors (PowerShell commas, UTF-16, git remote), corrected the AI note to avoid overclaiming, and can explain each step. (Only claim what is true.)
20. **What would you do with more time?** See Part 17.

---

## Part 17: If you had more time (ideas, not results)

Anything below is a **new hypothesis** and must be tested on data you haven't already looked at.
- Use a **total return index** (dividends included) from niftyindices.com.
- Verify **2026-09-22** against the NSE holiday calendar; cross-check Yahoo data with NSE's official data.
- Define events in **volatility units** (a fall of X standard deviations) rather than fixed percentages.
- Test a **pre-registered regime filter** (e.g. only calm, non-crash markets) on new data.
- Use a **stationary bootstrap** or Newey-West standard errors for overlapping returns.
- Add a `run_all.py` that reproduces everything in one command. (Unit and regression tests with pytest were added after submission, in `tests/`.)
- Add a **permutation test** as another way to get a p-value: shift the whole event series in time by a random amount, which keeps the clustering of falls (shuffling single event labels would destroy it).
- Model **realistic costs** for futures (STT, brokerage, bid-ask spread, higher slippage in crashes).
- Repeat on other indices (Bank Nifty, S&P 500) for more events and more power.

---

## Part 18: Reproduce everything from scratch

```powershell
git clone https://github.com/Pankaj837/nifty-fall-recovery.git
cd nifty-fall-recovery
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook
```
Open `notebooks/` and run, in order: `01_data` (or skip; raw data is saved in `data/raw_nifty.csv`), `02_validation` (also produces `clean_nifty.csv`), `03_events`, `04_stats`, `05_robustness`, `06_oos` (run once), `07_falsification`, `08_backtest`.
Numbers can differ slightly in the third decimal if you change bootstrap seeds or `n_boot`. A fresh Yahoo download later could also differ (revisions, new days), which is why the raw file is saved in the repo.

---

## Part 19: The video script (about 3 minutes)

Record in one Chrome window with tabs: README, `02_validation`, `03_events`, `04_stats`, `05_robustness`, `06_oos`, `07_falsification`, `08_backtest`. Only point with the mouse; never run cells. Win+Alt+R starts and stops recording. (Never "Run All" on `06_oos`.)

**0:00 to 0:15. README top**
"Hi, I'm Pankaj Gurjar. I tested whether NIFTY tends to recover over the next few days after a fall of 2% or more in one day. I fixed the definitions before computing any returns, except for one clarification of the exit day, and my answer is that there is no evidence it does."
*Show: title, Hypothesis section, bold "Result: no evidence" line.*

**0:15 to 0:40. `02_validation`**
"The data is NIFTY 50 daily prices from Yahoo Finance, September 2007 to September 2026. I checked duplicates, missing values, invalid prices and gaps, and found no problems. I kept the 2008 and 2020 crashes because they are real events, and I dropped the last row because it looked like an incomplete day."
*Show: Cell 1 range and zero duplicates; Cell 2 zeros; Cell 3 gap table and big-moves list (2008-10-24, 2020-03-23); Cell 4 `(4664, 5)`.*

**0:40 to 1:00. `03_events`**
"An event is a close-to-close fall of at least 2%. The fall is only known at the close, so I enter at the next day's open and exit at the close of day 5, which avoids look-ahead. Overlapping events are skipped, which cuts 145 raw events to 92. Threshold and holding period are one line in the Config, so I don't rewrite any code."
*Show: `Config(threshold=-0.02, hold=5)`, `entry_price`/`exit_price` columns, 92 vs 145.*

**1:00 to 1:25. `04_stats`**
"In the development period, 2007 to 2017, the average 5-day return after a fall was 0.07%, against 0.118% on normal days. The bootstrap interval for the difference runs from about minus 1% to plus 0.9%, so it includes zero. I block-bootstrapped the baseline because 5-day windows overlap. This is no evidence of recovery."
*Show: `mean_%` row, `ci_lo_%` and `ci_hi_%`, `block=20`, the "Primary test" markdown.*

**1:25 to 1:50. `05_robustness`**
"I also tried three thresholds and four holding periods, 12 tests in total. Every interval includes zero. The smallest p-value is 0.246, and the corrected cutoff is 0.0042. The signs are mixed. The best-looking cells have only 30 to 70 events, and picking one after the fact would be data snooping, so I didn't."
*Show: whole table, CI columns, p column and the Bonferroni line, `diff_%` signs, the -3%/5 and -2%/10 rows.*

**1:50 to 2:15. `06_oos`**
"I froze the settings and the pass-fail rule first, then ran 2018 onward once. There were 39 events, the difference was minus 0.22%, and all three conditions failed. 14 of those events are in 2020, 6 of them in the February-March crash, where prices kept falling after the signal."
*Show: the rule markdown, `n = 39`, means, `diff_%`, the year counts (2020 = 14).*

**2:15 to 2:40. `07_falsification`, then `08_backtest`**
"To challenge my result, I excluded 2008 and 2020. The difference turns positive at plus 0.57%, but the interval still includes zero, and I found it after seeing the results, so it's only a hypothesis. A simple backtest with 0.1% costs lost 22.7% over 131 trades. I show it only as a demonstration, not a strategy."
*Show: "Excl. 2008 & 2020" row and the diagnostics note; then trades = 131, net = -22.7, the equity chart, the "Demonstration only" note.*

**2:40 to 3:00. README, Limitations**
"The limits are small samples, events clustered in crashes, one data source, and one missing date I couldn't verify. I used Claude for code and commands and checked every output, and my AI note lists what went wrong. My main learning is that a negative result is valid, and that a lucky cell in a big grid is quite likely by chance. Thank you."
*Show: Limitations section, then scroll to "Why these statistics".*

---

### One-paragraph memory refresher
You asked whether NIFTY bounces after a 2%+ one-day fall. You defined events and rules first, built a small engine that enters at the next open and never peeks ahead, compared events against normal days using bootstrap intervals, tested 12 variants against a strict multiple-testing cutoff, kept 2018 onward untouched and tested it once with a rule written in advance, tried to break your own result, and showed a backtest that loses money after costs. Nothing supported the hypothesis, and reporting that honestly is the whole point.
