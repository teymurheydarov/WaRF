# Size and file type in WaRF's last step: plan

Written 2026-12-23. Teymur: "Yes, plan it", in answer to: may WaRF's last step also use the size and file type of a
change? It follows the confirmed test in `../2026-12-22_mos-pooled/`. **Nothing here is built or run yet.** The numbers
below come from free checks on stored Jev answers (`design_checks.py`, `shipped_weights.py`, `confidence.py`,
`check_structure.py`); they are exploratory and only choose the design.

**Status, 2026-12-23: step 1 is done, result "no case"** (`../2026-12-23_shipped-test/README.md`). The ready-made weights
and the calibrated panel are equally good on RocksDB, DuckDB and PPSSPP (148 : 148). By the reading table below, WaRF
stays as it is; step 2 is not built. **Closed by Teymur on 2026-12-24** ("Yes, close it"). The rest of this file is the plan as approved.

## In short

- **What changes in WaRF:** a new mode, `--aggregate shipped`. The three Jev seats stay as they are. The last step weighs
  their answers with ready-made weights that come with WaRF and that also use the size and file type of the change.
- **What differs from the first idea:** no fit per repository. One fit on our 6,000 judged changes works almost as well
  as a project's own 1,800 judged labels, and labels taken from git history are too often wrong to help.
- **Smallest defects:** no extra rule is planned. Fewer of them are rejected, but far fewer are approved as safe (11
  instead of 103 of 488); the rest goes to a person. The price is that fewer clean changes are approved as safe too.
- **Before any code:** one test on three projects that had no part in the weights (RocksDB, DuckDB, PPSSPP), about
  \$1.24 of Jev.
- **Unchanged:** `vote` stays the default, and `logodds` and `learned` behave as today.

## What the free checks show

Balanced accuracy on the natural mixes of Blender, Krita and Cataclysm-DDA, 2,000 changes each.

| Last step | Labels it needs from the project | Blender | Krita | Cataclysm-DDA | Mean |
|---|---|---|---|---|---|
| WaRF `logodds`, no labels yet | none | 73.85 | 73.25 | 74.05 | 73.72 |
| WaRF `logodds`, calibrated (PANEL3) | 1,800 judged | 76.45 | 75.50 | 75.15 | 75.70 |
| **Shipped weights** (fitted on the other two projects) | **none** | **78.85** | **76.00** | **78.05** | **77.63** |
| Fit on the project itself, size and file type | 1,800 judged | 78.85 | 76.95 | 78.45 | 78.08 |
| Fit on the project itself, with token counts (the tested MOS) | 1,800 judged | 79.70 | 77.40 | 77.60 | 78.23 |

1. **The token counts can go.** Without them the fit is right on 118 changes that MOS misses and misses 127 that MOS gets
   ($p = 0.61$). What remains is what Teymur was asked about: size and file type. It is also free of C++ keywords.
2. **The weights carry over.** Shipped weights beat the calibrated panel by 1.9 points (417 against 301 changes) and the
   panel without labels by 3.9 points (561 against 326). The weights that did not carry over on 20 December had been
   fitted on size-matched changes; these are fitted on natural mixes.
3. **Labels from git history do not help.** The judges confirmed only 44 to 49% of the changes that history blames. With
   half of the defect labels wrong (a simulation), 400 own labels turn 77.6% into 75.3%, or into 76.1% if the fit is held
   close to the shipped weights. With 400 judged labels the same two fits reach 77.6% and 77.9%.

So a repository's own labels add at most about half a point, and only if a person has judged them. The first version
does not use them.

### The smallest defects

`warf/policy.md` treats only APPROVE HIGH as safe; MEDIUM and LOW go to a person. Counted with WaRF's own decision
functions (`confidence.py`), over the three projects:

| Changes | Last step | REJECT | APPROVE, to a person (MEDIUM or LOW) | APPROVE HIGH, "safe" |
|---|---|---|---|---|
| 488 defects of 1-3 lines | calibrated panel | 225 | 160 | **103** |
| | shipped weights | 150 | 327 | **11** |
| all 3,000 defects | calibrated panel | 2,285 | 535 | **180** |
| | shipped weights | 2,350 | 638 | **12** |
| all 3,000 clean | calibrated panel | 743 | 910 | 1,347 |
| | shipped weights | 692 | 1,958 | 350 |

- **Whoever follows the policy loses fewer defects,** small ones included. The calibrated panel adds up three seats that
  largely repeat each other and is therefore too sure of itself: its HIGH verdicts are right in 85%, those of the
  shipped weights in 93%.
- **Whoever only looks at the exit code loses small defects:** 338 of the 488 pass instead of 263. The output has to show
  that an approval is not HIGH (step 2).
- **The price is work for people.** Only 12% of the clean changes are approved as safe, instead of 45%, and 25% of all
  verdicts are LOW instead of 13%.

The alternative, letting the seats alone decide changes of 1-3 lines, costs 0.6 points overall and is not planned.

## The rule

For a change with $a$ added lines, $d$ removed lines and $h$ hunks, let $f_1 = \ln(1+a)$, $f_2 = \ln(1+d)$,
$f_3 = \ln(1+h)$, and let $f_4$, $f_5$ be 1 for a header and a test file, else 0. With the seat log-odds $r_s$ that WaRF
already computes,

$$\Lambda = b(f) + \sum_{s} w_s(f)\, r_s, \qquad b(f) = b_0 + \sum_{j=1}^{5} \beta_j f_j, \qquad
w_s(f) = \alpha_s + \tfrac{1}{3}\left(\gamma_1 f_1 + \gamma_3 f_3 + \gamma_4 f_4 + \gamma_5 f_5\right),$$

and the change is approved if $\Lambda \ge \tau$, with the threshold $\tau$ of its domain as today. For one change this is
WaRF's existing `LearnedFit`: one bias and one weight per seat. `check_structure.py` confirms it: the same verdict on
6,000 of 6,000 changes, and WaRF's own hunk rule gives the test's line counts on all of them.

## Step 1: the test, before any code

**Why:** the choice "shipped, without token counts" was made after looking at the three projects. It needs projects that
had no part in it.

- **Set:** RocksDB, DuckDB and PPSSPP, a storage engine, a database and an emulator. From each the 400 judged defects we
  have and 400 new clean changes, drawn as before (the exact complement of the defect rule). 2,400 changes in all.
- **Weights:** fitted once on the 6,000 changes of Blender, Krita and Cataclysm-DDA, and frozen before the first clone.
- **Reviews:** all 2,400 by the three seats, each project's defects and clean changes in one shuffled queue.
- **Primary:** SHIPPED against PANEL3, where PANEL3 is calibrated on the project's own judged labels (ten folds). Exact
  McNemar test on all 2,400, $p < 0.05$.
- **Secondary, Holm-corrected:** SHIPPED against the panel without labels; against shipped weights of the seats alone;
  against shipped weights of size and file type alone (does Jev still matter?).
- **Descriptive:** each project alone, the size classes, and the table of confidence levels above.
- **Gates before any result:** the six controls K1 to K6 of the pooled test, adapted. K4 also has to reproduce the table
  above, and in K5 shuffled sizes and file types must not beat the seats alone.
- **Probe:** each queue's first 50 reviews. It stops if a review fails, a Jev build has changed, or the projected cost
  exceeds \$1.60.
- **Power:** 81% if the true gain is 2 points, 56% at 1.5 points.

| SHIPPED against PANEL3 | SHIPPED against no labels | Then |
|---|---|---|
| confirmed | any | Step 2 |
| not shown or no case | significant | Step 2, recommended only for repositories without judged labels |
| not shown or no case | otherwise | WaRF stays as it is, and this line closes |

**Cost:** \$1.24 of Jev (2,400 reviews at the 12,300 input tokens of the last test); the balance on 2026-12-23 is
\$9.14. No Claude calls. Three clones: DuckDB 605 MB and PPSSPP 390 MB in November,
RocksDB not recorded; 60 GB are free. They are deleted after the scoring.

## Step 2: the change in WaRF

Only after step 1 and a separate yes. Tests come first and must fail before the code exists.

| File | Change |
|---|---|
| `warf/diff_counts.py` (new) | $a$, $d$, $h$ and the file type from the patch, with the hunk rule of `mark_added_lines` |
| `warf/shipped_weights.json` (new) | the weights, the three seats they belong to (name, question, model), projects, number of changes, date |
| `warf/calibration.py` | `shipped_fit(reviewers, counts)`: returns the `LearnedFit` of this change, or none with a reason |
| `warf/orchestrator.py` | `"shipped"` in `AGGREGATE_MODES`; it takes the path of `learned`, so every seat is asked |
| `warf/logger.py` | logs the counts and the version of the weights |
| `warf/cli.py` | the option, and in the commit summary the approvals that need a person (not HIGH) |
| `pyproject.toml` | `shipped_weights.json` in the package data |
| `docs/adr/0004-…`, `docs/spec/`, `README.md`, `warf/policy.md` | the decision, the rule, the numbers and their price |

**When the weights do not apply,** the review runs as `logodds` and says why, as `learned` does today: another panel or
model than the three seats, a whole-file review without a diff, or a change without added lines (never tested).

**Tests** (`tools/test_shipped.py`):

1. counts on a patch with a header line, a removed line, an added line that itself starts with `++`, and the function
   context after the separator;
2. a hand-computed $\Lambda$, bias and weights for one change;
3. two changes with equal seat answers and different sizes get the verdicts the rule gives them;
4. each reason for falling back to `logodds`, with its message;
5. the log record, and an approval that is not HIGH listed in the summary;
6. `vote`, `logodds` and `learned` give the same results as before.

**Acceptance:** WaRF's own code, fed with the stored seat answers, gives the scorer's verdict on every one of the 8,400
changes. Then the existing test files, a mutation run as for `learned`, and a cold review by `fresh-reviewer`. The commit
is Teymur's.

## Limits

- All six projects are written in C++. Python or Java repositories are untested; `header` is always 0 there.
- The weights belong to these three seats on these two Jev models. If a model or a seat changes, they have to be fitted
  and tested again.
- Every tested project had its own context file and its own checklist questions, written from its past defects. A new
  repository has neither at first; how well the weights work then is not tested, in step 1 either.
- Inputs above 20,000 characters and the option `--commit-context` were not part of any test.
- The defect labels favor large changes, so part of the size effect may come from the labels.
- The threshold assumes that defects and clean changes are equally frequent. In a repository most changes are clean, so
  most rejections will still be false alarms: 23% of the clean changes are rejected (25% with the calibrated panel).

## Time

Step 1 about an hour, most of it git screening the clean changes. Step 2 under an hour, with the tests.
