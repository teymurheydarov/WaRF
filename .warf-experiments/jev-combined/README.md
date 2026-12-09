# The two input-diverse Jev views together (development)

Written 2026-11-18 before any RocksDB commit context was built and before any call of this folder. Development:
all three sets have been seen, and on DuckDB and PPSSPP the LOCATE-with-commit-context answers were looked at
before (`../pooled-dev/commit-context/`, its exploratory "LOCATE only" result), so the arm below was chosen after
seeing them. Only RocksDB's LOCATE-with-commit-context answers are new. Jev is the only model (Teymur,
2026-11-18: "No, Jev only").

## Why

`../jev-headroom/`: a Jev view adds in proportion to how little it shares Jev's other readings, and views on a
different input share least. Two such views each added about half a point:
- LOCATE shown the commit's other files (`../pooled-dev/commit-context/`, exploratory): DuckDB 77.4% vs 76.5%,
  PPSSPP 71.1% vs 70.8%, 32 vs 22 changes over both;
- Jev's reading of the code before the change (`../jev-regions/`): +0.5 / +0.7 / +0.3 points.
They draw on different information (other files of the commit; the old code of this file), so their gains may add.

## Arms (WaRF's Calibrator and logodds rule as `../pooled-dev/cross-project/cross.py`; stratified 10-fold within
each set, seed 300 + repetition; 5 repetitions)

- **PANEL3** (reference): BOUNDARY, LOCATE, CHECKLIST as stored.
- **PANEL3-CC**: the same, with LOCATE's answer replaced by LOCATE-with-commit-context on every change whose
  commit has other files (the other changes have the same input in both, so they keep the stored answer).
- **COMBINED** (primary): logistic regression of the label on [PANEL3-CC's pooled evidence, r_old] fitted on the
  nine training folds (WaRF's `fit_logistic`, prior sd 1), decided at the change's tau; r_old as in
  `../jev-regions/` (a new file takes the training folds' mean).

## Calls

RocksDB only: each change's commit context built with WaRF's current code (`warf.vcs.get_diff` with 3 lines,
`warf.cli._parse_diff`, `warf.commit_context.commit_context`, as `review-commit --commit-context`; this is the rule
after the 2026-11-17 cold review, while DuckDB's and PPSSPP's stored contexts used the earlier one, which differs
only in the closing "Also changed" line of contexts above the budget), from the blobless clone of
`../jev-build/`. Then RocksDB's LOCATE seat (`../pooled-dev/five-seats/panel3_rocksdb.json`, jev-1.14) with RocksDB's
context (`../pooled-dev/history/run_lo_ctx.py`) and the commit context, through WaRF's `run_review`, on every
change with other files. About $0.15.

## Analysis (`score_combined.py`), fixed now

Balanced accuracy of the three arms per project (repetition 0 and the mean of 5); exact two-sided McNemar of
COMBINED and of PANEL3-CC against PANEL3, per project and summed over the three; the median weight on r_old.

**Promotion rule (as `../jev-regions/`):** COMBINED goes to a fresh project only if its 5-repetition mean is above
PANEL3's on all three projects and the gain averages at least 1.5 points. Nothing else is tried on these answers
before that decision.

## Status

- 2026-11-18: plan written; `score_combined.py` dry-run on DuckDB and PPSSPP before any RocksDB call: its
  PANEL3-CC arm reproduces the stored exploratory result exactly (DuckDB 77.4%, 13 vs 6; PPSSPP 71.1%, 19 vs 16,
  repetition 0; `../pooled-dev/commit-context/explore_locate.log`).
- 2026-11-18: RocksDB commit contexts (`run_rdb_cc.py`, `cc_rdb.jsonl`, `run_rdb_cc.log`): 356 of 400 defects and
  360 of 400 clean changes have other files; context median 7,612 / 7,649 characters (budget 8,000). LOCATE with
  them: 716 reviews, no errors, 9.0 M input tokens, about $0.38 (`sessions_cc_rdb.jsonl`).

## Result (2026-11-18, `score_combined.py`, `score_combined.log`, `score_combined.json`)

| balanced accuracy (mean of 5; rep. 0 in brackets) | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| PANEL3 | 73.6% (73.6) | 76.6% (76.5) | 70.8% (70.8) |
| PANEL3-CC | 72.9% (72.6) | 77.5% (77.4) | 71.0% (71.1) |
| COMBINED | 73.2% (72.9) | 77.9% (78.1) | 71.7% (71.9) |
| COMBINED vs PANEL3, rep. 0 | 22 vs 28 | 23 vs 10 | 27 vs 18 |

- **Promotion rule: not promoted.** COMBINED -0.4 / +1.3 / +0.9 points; summed over the three projects 72 vs 56
  changes, p 0.19. PANEL3-CC 48 vs 46 summed (p 0.92).
- The commit context helps LOCATE on DuckDB, does little on PPSSPP (+0.2) and hurts it on RocksDB (16 vs 24), whose
  commits are large: its contexts sit at the 8,000-character budget. The old code adds about +0.3 to +0.7 on top
  on every project (weight +0.14 to +0.19), as in `../jev-regions/`.
- With both input-diverse views, Jev-only WaRF gains about +0.6 points on average over PANEL3 in development, below
  what a fresh test can detect (`../jev-headroom/power.log`). No fresh test is preregistered.
