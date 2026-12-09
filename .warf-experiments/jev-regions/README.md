# Before and after: Jev's view of the old code as a control (development)

Written 2026-11-18 before any call of this folder. Development on the three stored sets (RocksDB, DuckDB,
PPSSPP; all three have been seen), so nothing here is evidence: an arm that passes the promotion rule below
goes to a fresh project with its own preregistration.

## Why

`../jev-headroom/headroom.log`: within each class Jev's eight seats correlate 0.80-0.88 (effective number of
seats 1.10-1.21), and no linear pooling of them reaches more than about one point above PANEL3. In the Gaussian
picture a new view helps most when it shares Jev's noise but not the label (a control variate): with no label
signal of its own and within-class correlation 0.5 with the current score it would add about 3 points, with 0.7
about 7. Jev flags 36-44% of the clean changes to source files (headers 15-21%), and about half of PANEL3's errors
are made by all eight seats: the seats react to the code they are shown, not only to what the change does to it.
The same region before the change carries that reaction but not the change. The difference of Jev's view of the
code after and before the change is a view of what the change did.

## Calls (`run_regions.py`)

For each of the 2,400 changes, from its stored WaRF input (`regions.py`: the hunks of the diff part, context and
removed lines for OLD, context and added lines for NEW, as plain code, hunks joined by `// ...`; WaRF's function
context is post-change only and is used by neither):
- BOUNDARY's persona (`../pooled-dev/history/profiles/uniform.json`) on jev-1.13, the verdict question, each
  project's context exactly as its run (RocksDB `../pooled-dev/history/run_lo_ctx.py`, DuckDB
  `../ddb-set/run_ddb.py`, PPSSPP `../pp-set/run_pp.py`), the item's domain, WaRF's message format with WaRF's
  input label for a file, "Code under review";
- once on NEW and once on OLD; no OLD call for a new file (RocksDB 73, DuckDB 81, PPSSPP 63 changes).
About 19.5 M characters of regions, about $0.30.

## Analysis (`score_regions.py`), fixed now

r = ln((1 - p) / p) as WaRF (p clamped to [0.01, 0.99]); r_new, r_old, and DELTA = r_new - r_old (a new file
takes the mean r_old of the training folds). Calibration as in the fresh tests: stratified 10-fold within each
set, seed 300 + repetition, WaRF's Platt fit and logodds rule as `../pooled-dev/cross-project/cross.py`.

1. AUC and d' of r_new, r_old and DELTA; within-class correlation of each with PANEL3's pooled evidence and with
   BOUNDARY's answer on the diff.
2. Arms, balanced accuracy (repetition 0, and the mean of 5):
   - PANEL3 (reference);
   - **PANEL3+DELTA**: DELTA as a fourth seat with its own Platt fit and its own group;
   - **PANEL3+OLD**: logistic regression of the label on [PANEL3's pooled evidence, r_old] on the nine training
     folds (WaRF's `fit_logistic`, prior sd 1), decided at the item's tau; the weight on r_old reported
     (negative: a control, positive: the old code itself predicts the label).
3. Exact two-sided McNemar of each arm against PANEL3, per project and summed over the three.

**Promotion rule:** an arm goes to a fresh project only if its 5-repetition mean is above PANEL3's on all three
projects and the summed gain is at least 1.5 points per project on average. Nothing else is tried on these
answers before that decision; if an arm passes, the fresh test is preregistered before any new data exists.

## Status

- 2026-11-18: plan written; `regions.py` (self-check in its `__main__`) splits all 2,400 stored inputs, none
  unparsable. `score_regions.py` dry-run on synthetic answers (r_new = BOUNDARY's diff answer, r_old = noise):
  PANEL3 reproduces the stored results exactly (73.6 / 76.5 / 70.8%), a noise r_old moves the arms by -0.6 to
  +0.3 points (the noise floor of these comparisons).
- 2026-11-18: Jev run (`run_regions.py`, `run_regions.log`): 4,579 calls (RocksDB 1,527, DuckDB 1,519, PPSSPP
  1,533), no errors, 10.9 M input tokens, about $0.46.

## Result (2026-11-18, `score_regions.py`, `score_regions.log`, `score_regions.json`)

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| AUC: Jev on the new code / the old code / their difference | 0.724 / 0.686 / 0.574 | 0.779 / 0.710 / 0.611 | 0.759 / 0.673 / 0.627 |
| within-class corr. with PANEL3's evidence: new / old / difference | 0.60 / 0.39 / 0.32 | 0.59 / 0.38 / 0.24 | 0.61 / 0.37 / 0.35 |
| PANEL3 (mean of 5) | 73.6% | 76.6% | 70.8% |
| PANEL3+DELTA | 72.9% | 76.9% | 70.2% |
| PANEL3+OLD | 74.2% | 77.3% | 71.1% |
| PANEL3+OLD vs PANEL3, rep. 0 | 23 vs 18 | 16 vs 10 | 18 vs 16 |
| weight on r_old in PANEL3+OLD (median of 50 fits) | +0.21 | +0.18 | +0.17 |

- **Promotion rule: neither arm passes.** PANEL3+DELTA -0.7 / +0.3 / -0.6 points; PANEL3+OLD +0.5 / +0.7 / +0.3
  (summed over the three projects 57 vs 44 changes, p 0.23), below the required 1.5 points.
- **The hypothesis is wrong.** Jev's reading of the old code is not a measure of its noise: it separates the
  classes by itself (AUC 0.67-0.71) and enters with a positive weight. Changes that will turn out defective are
  made in code that already looks risky to Jev before the change. Jev's view of what the change does (the
  difference) is weak, AUC 0.57-0.63.
- **What it shows instead.** The old code is the least correlated Jev view on record (0.37-0.39 within class,
  against 0.80-0.88 between seats), because its input differs, and it adds what the Gaussian picture of
  `../jev-headroom/` predicts for that correlation and strength (about half a point).

## Addendum, written after the result (`addendum.py`, `addendum.log`; development)

- Not only the file type: within source files the old code still separates (AUC 0.565 / 0.672 / 0.610), within
  headers 0.60 / 0.58 / 0.60.
- About 30% of PANEL3's separation is already in Jev's reading of the old code: given r_old, PANEL3 keeps 68% /
  72% / 70% of its d'^2. Part of what Jev-based WaRF measures is how risky the changed code looks, not what the
  change does to it. In these sets that is signal; how much of it is real (complex code breaks more often) and how
  much the survival screen (clean controls come from code that is not rewritten later) these sets cannot tell.
- The ceiling of the region views (Fisher, 10-fold, changes with an old region): PANEL3's seats 70.8 / 75.1 /
  68.5%, with r_new and r_old 71.1 / 76.3 / 69.6%, all eight seats with both 71.8 / 76.5 / 69.5%. At most about
  one point is left in Jev's readings of the diff and of the two code versions together.

## Positive controls (2026-11-18, after the result; `positive_controls.py`, `positive_controls.log`; no calls)

The same scorer with synthetic old-code readings, to check that the arms show a gain when one exists:

| synthetic view | Gaussian prediction | PANEL3+OLD gain (mean of 5): RocksDB / DuckDB / PPSSPP | weight learned |
|---|---|---|---|
| independent, d' 0.6 | +2.4 / +1.7 / +2.4 | +2.2 / +2.4 / +1.1 | +0.57 to +0.59 |
| pure measure of PANEL3's noise (within-class corr. 0.7, d' 0) | +7.3 / +8.0 / +7.3 | +7.4 / +7.8 / +6.6 | -1.69 to -2.10 |
| pure noise | 0 | -0.2 / -0.5 / +0.4 | about -0.05 to -0.08 |

The scorer finds both kinds of gain, with the learned weight's sign as expected, and the Gaussian picture
predicts their size. Jev's real reading of the old code (+0.5 / +0.7 / +0.3) is a small true effect, not a scorer
that cannot see one.
