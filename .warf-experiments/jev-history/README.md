# The changed file's history as part of Jev's input (development)

Written 2026-11-18 before any history was computed and before any Jev call. Jev is the only model (Teymur,
2026-11-18: "No, Jev only"); the WaRF session proposed this lever and Teymur asked to continue ("Continute trainig
it"). Development on the three stored sets (RocksDB, DuckDB, PPSSPP), all seen before.

## Why

`../jev-headroom/` and `../jev-regions/`: a Jev view on a different input shares far less with Jev's other
readings (old code: within-class correlation 0.38) than a different wording does (0.80-0.88). The history of the
changed file is information about the process, not the code, and no Jev seat has seen it. Studies of defect
prediction at commit level find it predictive.

## The catch, and how the design handles it

The clean controls are survival-screened (every added line still at HEAD), which favours files that are rarely
changed, while the defects come from files that later get fixed. On the stored sets, history therefore separates
the classes partly by construction, as the size seat did. So history alone is measured first (step 0), and the
lever is judged only on defects and clean changes matched on the file's earlier history (step 1), where history
by itself no longer separates them. Clean changes to the same files (the other way to match) would need new
controls and new judging; they are not built here.

## Step 0, no Jev call: the history of each change and how well it separates alone (`history.py`)

For every change, from a blobless clone of its project (`--filter=blob:none --no-checkout`; RocksDB and DuckDB
`origin/main`, PPSSPP `origin/master`), the commits that touch the changed file's path and are ancestors of the
change's parent: `git log --no-merges <commit>^ -- <path>`, without `--follow`.
- n_all: how many; n_fix: how many of them are fixes by the sets' subject rule (`../rdb-set/build_rdb.py` BUG
  expression, not a revert, at most 5 files; the rule's "not reverted later" part is left out because it looks at
  later commits);
- n_365, fix_365: the same within the 365 days before the change's date;
- days_since_last: days from the latest such commit to the change; age_days: days since the earliest;
- n_authors: distinct author e-mail addresses; new_path: 1 if there is no such commit.

Reported per project: the AUC of each feature alone and of their 10-fold cross-validated logistic combination
(WaRF's `fit_logistic`, prior sd 1, the sets' folds, seed 300).

## Step 1, no Jev call: changes matched on history (`match.py`)

- Propensity: logistic regression of the label on log1p(n_all), log1p(n_fix), log1p(n_365), log1p(fix_365),
  log1p(n_authors), log1p(age_days), log1p(days_since_last) and new_path (days and age 0 for a new path), fitted
  on all 800 changes of the project; its logit.
- Greedy 1:1 matching without replacement: the defects in a seeded random order (random.Random(20261118)), each
  takes the unused clean change with the nearest logit within a caliper of 0.2 standard deviations of the logit
  (Austin 2011); a defect without one is left out with no partner.
- Balance reported: the AUC of the propensity and of each feature on the matched changes (near 0.5 if it worked),
  and their file types.
- **Feasibility rule:** step 2 runs only if every project keeps at least 150 matched pairs. Otherwise this folder
  ends after step 1.

## Step 2: Jev with the history (`run_history.py`)

PANEL3-H: PANEL3's three seats (BOUNDARY on jev-1.13, LOCATE and CHECKLIST on jev-1.14, each project's stored
profile and context exactly as its run), on all 800 changes of each set, with one block appended to the project
context:

    History of this file before this change (from git):
    - <n_all> earlier commits touched it (<n_authors> authors), the first on <date>; <n_fix> of them were bug fixes.
    - In the 365 days before this change: <n_365> commits, <fix_365> of them bug fixes; the latest <d> days before.
    - The most recent earlier bug fixes: <date> "<subject>"; ... (up to three)

and for a new path: "The file is new in this change; it has no earlier history." WaRF's `run_review`, `logodds`,
every seat asked, the stored input label. About 53 M input tokens, about $2.2.

## Analysis (`score_history.py`), fixed now

- **Primary:** on each project's matched changes, PANEL3-H against PANEL3, both calibrated and decided by
  stratified 10-fold cross-validation within the matched changes (seed 300 + repetition, WaRF's Platt fit and
  logodds rule as `../pooled-dev/cross-project/cross.py`); balanced accuracy, repetition 0 and the mean of 5;
  exact two-sided McNemar per project and summed over the three.
- **Promotion rule:** PANEL3-H goes to a fresh project only if its 5-repetition mean on the matched changes is above
  PANEL3's on all three projects and the gain averages at least 1.5 points.
- Secondary, not for promotion: the same on all 800 changes (history is expected to look good there by
  construction); within the bins 0, 1-2, 3-5, 6-12 and 13+ of n_365 on all changes; each seat's AUC with and
  without the history on the matched changes.

## Status

- 2026-11-18: plan written; clones (blobless, no checkout: RocksDB 25 MB, DuckDB 127 MB, PPSSPP 41 MB).
- 2026-11-18, step 0 (`history.py`, `history.log`): history alone separates the stored sets, 10-fold logistic AUC
  RocksDB 0.730, DuckDB 0.649, PPSSPP 0.752 (RocksDB's defects sit in younger, recently touched files, age AUC
  0.309; PPSSPP's in files with many changes and fixes in the past year, n_365 0.703, fix_365 0.727).
- 2026-11-18, step 1 (`match.py`, `match.log`): 253 / 303 / 251 matched pairs; on them the propensity's AUC is
  0.505 / 0.501 / 0.505 and every feature's 0.46-0.53. File types are not matched (as planned). Feasibility rule
  met: step 2 runs.
- 2026-11-18: `score_history.py` dry run with the history answers replaced by the stored ones: PANEL3 on all 800
  reproduces 73.6 / 76.5 / 70.8% (rep 0), the two arms agree on every change; PANEL3 on the matched changes 74.7 /
  76.2 / 68.9%.
- 2026-11-18, step 2 (`run_history.py`, `run_history.log`): stopped by the API: after 565 complete RocksDB
  reviews (9.9 M input tokens, about $0.41) every call returned HTTP 402 "Insufficient credits" (OpenRouter). The
  written records are complete (all three seats each); nothing has been scored. `python run_history.py` resumes
  the remaining 1,835 reviews (about $1.45) once the account has credit.
- 2026-11-19: Teymur topped up the account ("Topped up"); one test call answered, then `run_history.py` resumed
  (`run_history_resume.log`): the remaining 1,835 reviews, no errors, 27.3 M input tokens, about $1.15. In all
  2,400 reviews, 37.1 M input tokens, about $1.56.

## Result (2026-11-19, `score_history.py`, `score_history.log`, `score_history.json`)

| balanced accuracy, mean of 5 (rep. 0) | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| matched changes (pairs) | 253 | 303 | 251 |
| PANEL3 on the matched changes | 74.8% (74.7) | 76.0% (76.2) | 69.1% (68.9) |
| PANEL3-H on the matched changes | 74.9% (74.9) | 75.5% (75.6) | 69.5% (69.3) |
| right only with / only without history, rep. 0 | 7 / 6 | 5 / 9 | 11 / 9 |
| all 800, PANEL3 -> PANEL3-H (secondary) | 73.6 -> 72.5% (6 vs 15, p 0.078) | 76.6 -> 76.2% (8 vs 10) | 70.8 -> 71.4% (18 vs 12) |

- **Primary: not promoted.** On the matched changes +0.1 / -0.5 / +0.4 points; summed over the three projects 23
  vs 24 changes, p 1.0.
- **Secondary:** even on all 800 changes, where history alone separates the classes (AUC 0.65-0.75), giving it to
  Jev does not help (-1.1 / -0.4 / +0.6). Within bins of n_365 the arms differ by -2.4 to +3.5 points, in both
  directions. Each seat's AUC on the matched changes moves by at most 0.01.

## Addendum, written after the result (`addendum.py`, `addendum.log`; no calls)

- **Jev hardly reads the block.** Within class, each seat's log-odds with and without the history correlate 0.980
  to 0.988, near what repeating the same call gives (for scale, over both classes: two identical runs of jev-1.14
  ranked the real-set items with Spearman 0.995, paraphrased questions 0.89-0.97, `../real-set/DEV.md`). The
  block lowers p(REJECT)
  by about the same 0.01-0.03 whether the file had no fix in the past year, one, two or more, or is new: Jev treats
  it as text of a constant kind, not as evidence.
- **Positive control:** with BOUNDARY's log-odds given extra label information (r + 0.5 y), the same primary
  analysis finds +5.0 / +4.2 / +5.9 points on the matched changes. The null is not the scorer's.
- Reading: Jev reads code; prose about the process barely moves it, as the project context and defect profile
  moved it little before (AUC +0.015 on RocksDB, `../pooled-dev/README.md`). Whether a file's history helps a
  review cannot be told from these sets: history separates them by construction (step 0), and on the matched
  changes it carries nothing by design. Using it outside Jev (a process-metric seat) would need controls that are
  not survival-screened, and a seat that is not Jev.
- The three clones were deleted after scoring.
