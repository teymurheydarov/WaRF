# Ready-made weights on RocksDB, DuckDB and PPSSPP: the test before any code

Written 2026-12-23, while the three projects were being cloned: before any clean change was screened or drawn and before
any review. Teymur: "Yes, run the test", in answer to: shall I run the test on RocksDB, DuckDB and PPSSPP? It is step 1
of `../2026-12-23_diff-fit-plan/README.md`; this file fixes the details. Later changes are added to the log with their
date and reason; they never enter the primary result.

**Result, 2026-12-23: no case.** All gates passed. SHIPPED and PANEL3 are equally good: 76.33% each, 148 against 148
changes, $p = 1$. SHIPPED against NO LABELS is not significant either (Holm $p = 0.17$). By the rule fixed below, WaRF
stays as it is and this line closes. Details under "Result" at the end.

**Closed, 2026-12-24.** Teymur: "Yes, close it", in answer to: close this line, as the rule says? WaRF is unchanged and
the repair without the test-file input is not tested.

## In short

- **Question:** do ready-made weights, which also use the size and file type of a change, beat WaRF's calibrated panel
  on projects that had no part in the weights, and without any label from those projects?
- **Set:** 2,400 changes. From each project 400 judged defects and 400 new clean changes of the natural mix.
- **Primary:** SHIPPED against PANEL3 on all 2,400 changes, exact McNemar test, $p < 0.05$.
- **Cost:** Jev only, about \$1.45 (the plan said \$1.24; these three projects have longer contexts). The run stops if
  the probe projects more than \$1.60.

## Weights

`weights.json`, fitted once by `freeze_weights.py` on the 6,000 natural-mix changes of Blender, Krita and Cataclysm-DDA
at 15:26, before the first clone, and frozen in `FROZEN_weights.sha256`. The rule is the plan's
($\Lambda = b(f) + \sum_s w_s(f)\, r_s$, approve if $\Lambda \ge \tau$).

## The set

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| Defective: all judged defects of | `../rdb-set` (400) | `../ddb-set` (400) | `../pp-set` (400) |
| Clean, to draw | 400 | 400 | 400 |
| Branch | `origin/main` | `origin/main` | `origin/master` |
| Made before | 2025-11-12 | 2025-11-14 | 2025-11-16 |
| Excluded paths (as in the November mining) | none | `third_party/` | `ext/` except `ext/native/` |

- **Clean:** a (commit, C++ file) pair is clean if no fix within 180 days blames any of its added lines, renames
  followed. No merge, no revert, no reverted commit, no commit of `candidates.jsonl`; input of at most 20,000 characters
  with at least one added non-blank line; one file per commit; seeded order `random.Random(20261220)` until 400 are
  clean. The code is `../2026-12-20_mos-unmatched/screen.py`, as in the two earlier natural-mix tests.
- **Pinned history:** the newest first-parent commit whose fix list equals November's. RocksDB's list was not stored:
  there the list must have the logged length (3,272) and hold every fix named in `candidates.jsonl`.

## The reviews

- PANEL3's three seats (BOUNDARY jev-1.13; LOCATE and CHECKLIST jev-1.14) read every change once, with the project's
  November context and checks. Earlier answers are not used.
- One queue per project, defects and clean changes shuffled together (`random.Random(20261223)`).
- **Probe:** each queue's first 50 reviews. Stop if a review fails, a Jev build differs from the one the weights were
  fitted on, or the projected cost exceeds \$1.60.

## The arms

| Arm | Last step | Labels of the project |
|---|---|---|
| **SHIPPED** | the frozen weights: three seats, size, file type | none |
| PANEL3 | each seat Platt-calibrated, summed (WaRF's `logodds`) | its other 720 judged changes (ten folds) |
| NO LABELS | each seat capped, summed (WaRF's `logodds` before any label) | none |
| SEATS | frozen weights of the three seats alone | none |
| DIFF | frozen weights of size and file type alone, no Jev | none |
| SHUF | SHIPPED with size and file type permuted between the changes of the project (control) | none |

## Analysis (fixed now)

- **Measure:** balanced accuracy on the 2,400 changes; every project is 1:1, so it equals accuracy.
- **Primary:** $u$ changes on which only SHIPPED is right, $v$ on which only PANEL3 is right, over the three projects.
  Exact two-sided McNemar test. **Confirmed:** $u > v$ and $p < 0.05$; **not shown:** $u > v$ and $p \ge 0.05$;
  **no case:** otherwise.
- **Secondary, Holm over the three at 0.05:** SHIPPED against NO LABELS, against SEATS, against DIFF.
- **Descriptive, no claim:** each project alone; classes of added lines and file types; the confidence levels, with
  WaRF's own decision functions (`confidence.py`, a copy of the plan's).

| SHIPPED against PANEL3 | SHIPPED against NO LABELS | Then |
|---|---|---|
| confirmed | any | Step 2, the change in WaRF |
| not shown or no case | significant | Step 2, recommended only for repositories without judged labels |
| not shown or no case | otherwise | WaRF stays as it is, and this line closes |

No fourth project is added to rescue a "not shown".

## Gates (all must pass before any arm is computed)

- **K1, K2, inputs (per project):** the screen blames all of 50 sampled defects; at least 48 of 50 sampled matched clean
  changes pass it; the rebuilt inputs of these 100 changes are byte-identical to the stored ones.
- **K3:** 800 reviews per project, one Jev build per seat, the same builds as in the 6,000 reviews behind the weights.
- **K4:** on the 6,000 known changes the scorer reproduces the plan's table (right of 2,000 per project):

  | Arm | Blender | Krita | Cataclysm-DDA |
  |---|---|---|---|
  | PANEL3 | 1,529 | 1,510 | 1,503 |
  | NO LABELS | 1,477 | 1,465 | 1,481 |
  | SHIPPED (fitted without the project) | 1,577 | 1,520 | 1,561 |

  On the new changes two programs must give PANEL3 the same verdicts.
- **K5:** SHUF must not beat SEATS with $p < 0.05$.
- **K6 (per project):** with permuted labels PANEL3 and SHIPPED must score $50 \pm 5.3\%$ (three standard deviations).

The scorer stops at the first failure without printing any arm. If one project fails a gate, nothing is scored.

## Known in advance

- **Power:** 81% if the true gain is 2 points, 56% at 1.5 points (from the plan).
- **The weights never saw these projects, but the design did.** The 1,200 defects, with size-matched clean changes, were
  part of the exploration of 18 December that suggested size and file type, and the three seats were chosen on RocksDB
  and DuckDB in November. The 1,200 clean changes are new.

## Rules kept

Jev is the only model. No compiler, build, tests or static analysis as voter or input. Every arm gets the same input.
`WARF_HOME` points to a temporary folder. The run stops on HTTP 402. The clones are deleted after the scoring. No WaRF
code is changed. Nothing is committed: Teymur commits.

## Log

- 2026-12-23, 15:26: weights fitted and frozen. The same program, leaving one project out, gives the plan's counts.
- 15:27: clones started (no checkout, one branch each).
- 15:29: `rows_set.py --check`: 2,400 of 2,400 stored rows equal. `score_shipped.py --rehearse` on the 6,000 known
  changes: all gates pass, 417 : 301 against PANEL3 and 561 : 326 against NO LABELS, as in the plan. With the control
  replaced by SHIPPED, K5 stops it before any arm. Programs frozen in `FROZEN_programs.sha256`.
- 15:32: all three clones done (RocksDB 200 MB, DuckDB 644 MB, PPSSPP 381 MB). Pins: RocksDB 5d150fae79 (3,272 fixes),
  DuckDB b678afa97b (its stored list; also the commit named in `../ddb-set/README.md`), PPSSPP 06b51c8bf7 (its stored
  list).
- 15:35 to 15:37: **K1 PASS, K2 PASS** on all three (50 of 50 defects blamed, 0 of 50 matched clean changes blamed),
  inputs 100 of 100 byte-identical each.
- 15:40: 400 clean changes per project drawn, frozen in `FROZEN_sets.sha256` (`sizes.log`):

  | | RocksDB | DuckDB | PPSSPP |
  |---|---|---|---|
  | Screened pairs, of these blamed | 455, 11 | 436, 12 | 426, 9 |
  | Median added lines, defects against clean | 33.5, 4 | 22, 4 | 18.5, 3 |
  | AUC of added lines | 0.811 | 0.795 | 0.811 |
  | Header files, defects against clean | 16%, 30% | 13%, 34% | 8%, 28% |
  | Test files, defects against clean | **27%**, 22% | 2%, 5% | 0%, 1% |

- 15:40: **probe PASS**: 150 reviews, no error, the builds behind the weights, \$1.50 projected for the whole test.
- 15:41, noted before any answer was scored: 27% of RocksDB's defects are in test files, against 0.6% (18 of 3,000) in
  the training projects. The weights push test files towards approval, so SHIPPED may lose there. Nothing is changed.
- 15:41 to 15:47: the remaining 2,250 reviews. One failed (connection closed by the server), so K3 stopped the scoring;
  that review was asked again. **K3 PASS**: 2,400 reviews, one build per seat, the builds behind the weights. \$1.40 of
  Jev in all, balance \$7.74.
- 15:47: `score_shipped.py` run once. **K4, K5, K6 PASS**, then the arms (`score.log`, `score.json`), frozen in
  `FROZEN_results.sha256`.
- 15:48: checks of the null result. `recompute.py` (own line counter, WaRF's own `fit_platt`, other folds for PANEL3)
  gives SHIPPED the same 580, 627 and 625 right and 146 : 147 against PANEL3. The new answers match November's on the
  1,200 defects (correlation 0.98 to 0.99 per seat). `where.py` and `confidence.py` are exploratory.
- 15:49: the three clones deleted, as planned.
- 2026-12-24, correction: the power is 79% at 2 points and 54% at 1.5 points (exact), not 81% and 56%. The plan's values
  came from a simulation with 4,000 draws. Nothing else depends on them. The test is now Chapter 7 of the report
  `reports/2026-12-22_warf-recalibration/` in the claudeVersuch workspace.

## Result

Balanced accuracy in percent, 1,200 defects and 1,200 clean changes:

| Arm | RocksDB | DuckDB | PPSSPP | All | Defects found | False alarms |
|---|---|---|---|---|---|---|
| PANEL3 (own labels) | 77.62 | 75.75 | 75.62 | **76.33** | 926 | 294 |
| NO LABELS | 76.62 | 73.12 | 75.00 | 74.92 | 875 | 277 |
| SEATS | 76.25 | 75.25 | 74.63 | 75.38 | 918 | 309 |
| DIFF (no Jev) | 67.12 | 73.88 | 74.25 | 71.75 | 849 | 327 |
| SHUF (control) | 65.75 | 67.75 | 69.00 | 67.50 | 799 | 379 |
| **SHIPPED** | 72.50 | 78.38 | 78.12 | **76.33** | 891 | 259 |

| Comparison | Points | $u : v$ | $p$ | Holm | Reading |
|---|---|---|---|---|---|
| **Primary: SHIPPED against PANEL3** | 0.00 | 148 : 148 | 1 | | **no case** |
| SHIPPED against NO LABELS | +1.42 | 200 : 166 | 0.084 | 0.17 | not significant |
| SHIPPED against SEATS | +0.96 | 147 : 124 | 0.18 | 0.18 | not significant |
| SHIPPED against DIFF | +4.58 | 211 : 101 | $4.5 \cdot 10^{-10}$ | $1.4 \cdot 10^{-9}$ | significant |

**The projects point in opposite directions.** Against PANEL3: RocksDB -5.12 points (46 : 87), DuckDB +2.62 (53 : 32),
PPSSPP +2.50 (49 : 29).

**Row of the reading table:** no case, and SHIPPED against NO LABELS not significant. WaRF stays as it is; step 2 of the
plan is not built.

### Why RocksDB loses (exploratory, after the scoring)

One input is responsible, the one for test files. Its weight was learned from 144 test changes of the training projects,
of which 18 were defective, so it says "a test file is almost surely fine". In RocksDB 109 of 197 test changes are
defective.

| Changes | Defective, clean | SHIPPED against PANEL3 | The same weights fitted without the test input |
|---|---|---|---|
| Test files | 119, 110 | 23 : 54 | 18 : 16 |
| All other files | 1,081, 1,090 | 125 : 94 | 118 : 86 |
| All | 1,200, 1,200 | 148 : 148 | 136 : 102 (+1.42 points, $p = 0.032$) |

Without the test input the weights reach 77.75% on each of the three projects, and lose almost nothing on the training
projects (79.00, 75.75, 77.95 instead of 78.85, 76.00, 78.05). **This is no confirmation:** the repair was chosen after seeing
where the loss is, on the same changes. Only new projects could confirm it.

The confidence levels (`confidence.log`) move as in the plan: 10 instead of 63 of the 1,200 defects get APPROVE HIGH,
and 134 instead of 539 of the clean changes.

### What this teaches

- A weight learned from a rare kind of change does not carry over. The accuracy in the free checks could not show it,
  because all three training projects have few test files.
- The imbalance was visible in the training data (18 defects among 144 test changes) before the weights were frozen, and
  was not checked. The size summary showed it after the freeze, when it was too late to change anything.
