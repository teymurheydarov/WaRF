# Recalibration on two natural mixes, Krita and Cataclysm-DDA: plan of the pooled confirmation

Written 2026-12-22, before any accuracy on Krita was computed, before Cataclysm-DDA was screened or drawn (its clone
was running), and with 100 of Krita's 2,000 reviews done (the probe, no accuracy). Teymur, 2026-12-22: "Krita +
Cataclysm", in answer to: test Krita and Cataclysm-DDA together, or Krita only? This plan replaces the analysis of
`../2026-12-22_mos-krita/README.md`; that plan's set, queue and reviews of Krita stay as they are. Later changes are
added below with their date and reason; they never enter the primary result.

**Result, 2026-12-23: confirmed.** All gates passed. MOS 77.50% against LIN3 75.80% balanced accuracy, 226 against 158
changes, $p = 0.00061$. Details under "Result" at the end; everything between here and the log is the plan as fixed.

## In short

- **Question:** does the recalibration found on Blender hold on two further projects, taken together?
  1. A joint fit of the three Jev seats (LIN3) beats WaRF's current sum of separately calibrated seats (PANEL3).
  2. The diff features add accuracy beyond that joint fit (MOS against LIN3).
- **Set:** 4,000 changes. From each project 1,000 judged test defects and 1,000 new clean changes of the natural mix.
- **Primary:** MOS against LIN3 on all 4,000 changes, exact McNemar test.
- **Why two projects:** at Blender's exploratory gain of 1.5 points, Krita alone confirms the effect in 53% of the
  cases, both together in 82%.
- **Cost:** Jev only, about \$2.0 in all. No Claude calls.

## The set

| | Krita | Cataclysm-DDA |
|---|---|---|
| Defective | 1,000 test defects of `../big-krita/items.jsonl` | 1,000 test defects of `../big-cataclysm/items.jsonl` |
| Clean | `../2026-12-22_mos-krita/clean_items.jsonl` (drawn, frozen) | 1,000 to draw by the same rule |
| Branch, excluded paths | `origin/master`, `3rdparty/` | `origin/master`, `src/third-party/` |
| Known fixes | 15,713 | 12,478 |
| Blamed candidates kept out of the clean pool | 4,000 | 3,614 (all that exist) |

- **Defective:** confirmed by both judges, unchanged from the test of 4 December.
- **Clean:** a (commit, C++ file) pair is clean if no fix within 180 days blames any of its added lines, renames
  followed. Before the cutoff 2025-11-19; no merge, no revert, no reverted commit; input of at most 20,000 characters
  with at least one added non-blank line; one file per commit; seeded order `random.Random(20261220)` until 1,000 are
  clean. The code is `../2026-12-20_mos-unmatched/screen.py`, as for Krita.
- **Pinned history:** the newest first-parent commit of `origin/master` whose fix list equals `fix_commits.txt`.

## The reviews

- PANEL3's three seats (BOUNDARY jev-1.13; LOCATE and CHECKLIST jev-1.14) read every change once, with the project's
  own context and checks of 4 December. Earlier answers are not used.
- Each project has one queue in which defects and clean changes are shuffled together (`random.Random(20261222)`).

## The arms (definitions unchanged from the Blender test)

- **PANEL3:** each seat Platt-calibrated, the evidence summed, decided at the change's $\tau$.
- **LIN3:** one logistic fit of the three seats' raw log-odds.
- **MOS:** LIN3 plus the 13 diff features and 4 interactions.
- **FEAT:** the 13 diff features alone, no Jev.
- **MOS-SHUF:** MOS with the features permuted between the changes of the project (control).

**Every arm is fitted per project**, on that project's stratified 10 folds (seed 300, repetition 0). No fit sees a
label of the change it decides, nor any change of the other project. Only the counts of right and wrong decisions are
pooled.

## Analysis (fixed now)

- **Measure:** balanced accuracy on the 4,000 changes. Each project is 1:1, so it equals accuracy.
- **Primary:** let $u$ be the number of changes on which only MOS is right and $v$ the number on which only LIN3 is
  right, both summed over the two projects. Exact two-sided McNemar test, $p < 0.05$.
  - **confirmed:** $u > v$ and $p < 0.05$;
  - **not shown:** $u > v$ and $p \ge 0.05$;
  - **no case:** otherwise.
- **Secondary, pooled in the same way, corrected together by Holm's procedure at 0.05:**
  1. LIN3 against PANEL3: does the joint fit beat WaRF's current rule?
  2. MOS against PANEL3: does the whole recalibration beat it?
  3. MOS against FEAT: does Jev add to the diff statistics?
- **Descriptive, no claim:**
  - Every comparison for each project alone. If the projects point in opposite directions, the result says so next to
    the verdict.
  - Decisions by number of added lines (1-3, 4-10, 11-30, 31-100, more), because MOS missed most of the smallest
    defects on Blender.
  - MOS-B: MOS fitted once on Blender's 2,000 natural-mix changes and applied unchanged.
  - MOS fitted on 100, 200 and 400 labelled changes of the project, 5 draws each.
  - AUC of the added lines and of each seat; all arms per file type.

## Reading the result (fixed now)

| Primary | LIN3 against PANEL3 | Meaning | Next |
|---|---|---|---|
| confirmed | significant | Both effects hold beyond Blender | Plan the change in WaRF: a joint fit with diff features per repository |
| confirmed | otherwise | The diff features help; the joint fit alone is not shown | The same plan, resting on MOS against PANEL3 |
| not shown or no case | significant | Only the joint fit holds | Plan the smaller change: a joint fit of the seats, no features |
| not shown or no case | otherwise | Neither holds | The recalibration line closes |

Whether a fitted step over diff features counts as "Jev only" is Teymur's decision in every row that uses them. No
third project is added to rescue a "not shown".

## Gates (all must pass before any arm's result is computed)

- **K1, K2, inputs (per project):** the screen blames all of 50 sampled defects; at least 48 of 50 sampled matched
  clean changes pass it; the rebuilt inputs of these 100 changes are byte-identical to the stored ones. Krita passed.
- **K3 (per project):** one Jev build per seat, and the same builds in both projects. If a build changes during the
  run, the answers of the older build are asked again.
- **K4:** the scorer reproduces stored results, compared as right counts of 2,000.

  | Set | PANEL3 | LIN3 | MOS | FEAT | MOS-SHUF |
  |---|---|---|---|---|---|
  | Krita, matched | 1,398 | 1,389 | 1,482 | 1,263 | 1,389 |
  | Cataclysm-DDA, matched | 1,440 | 1,443 | 1,502 | 1,305 | 1,441 |
  | Blender, natural mix | 1,529 | 1,563 | 1,594 | 1,515 | 1,557 |

- **K5 (pooled):** MOS-SHUF must not beat LIN3 with $p < 0.05$.
- **K6 (per project):** with the labels permuted (seed 20261222), LIN3 and MOS must score between 46.6% and 53.4%
  (chance, plus or minus three standard deviations).

The scorer prints the gates only, and stops at the first failure without printing any arm. If Cataclysm-DDA fails a
gate, nothing is scored, Krita included; what happens then is Teymur's decision.

## Steps

1. Clone, pin, K1, K2 and the draw on Cataclysm-DDA (git only, free).
2. Krita's remaining 1,900 reviews. They may run while the clone does; they print no accuracy.
3. The probe on Cataclysm-DDA: its queue's first 100 reviews. The run stops here if a review fails, a build differs or
   the projected cost of the whole test exceeds \$2.5.
4. Cataclysm-DDA's remaining 1,900 reviews.
5. The gates and one scoring. Then both clones are deleted (they can be cloned again; `ref.txt` pins the history).

| Part | Jev | Basis |
|---|---|---|
| Krita | about \$1.03 | the probe's means (\$0.05 already spent) |
| Cataclysm-DDA, defects | about \$0.57 | 13,581 input tokens per stored review |
| Cataclysm-DDA, clean | about \$0.33-0.42 | 10,067 tokens per stored matched clean change |
| In all | about \$2.0 | \$0.042 per million input tokens |

## Power

Simulated for the exact test on 4,000 changes (20,000 draws per cell). The column is the share of changes on which
exactly one arm is right; Blender had 10.5% for MOS against LIN3.

| True gain | 9% | 10.5% | 12% | 14% |
|---|---|---|---|---|
| +1.0 | 0.54 | 0.47 | 0.42 | 0.37 |
| +1.5 | 0.88 | 0.82 | 0.77 | 0.71 |
| +2.0 | 0.99 | 0.97 | 0.95 | 0.92 |

Blender's +1.55 was seen after the fact and is therefore probably optimistic.

**Known in advance:** both projects' size-matched results, where MOS led LIN3 by 4.65 points on Krita and by 2.95 on
Cataclysm-DDA. On Blender the matched set showed +2.90 and the natural mix +1.55.

## Rules kept

Jev is the only model. No compiler, build, tests or static analysis as voter or input. Every arm gets the same input.
`WARF_HOME` points to a temporary folder. The run stops on HTTP 402. Nothing is committed: Teymur commits.

## Log

- 2026-12-22, 15:36: clone of `CleverRaven/Cataclysm-DDA` started (no checkout,
  `../../../repos/clone_cataclysm_20261222.log`).
- 15:39: Krita's remaining 1,900 reviews started.
- 15:40: `score_pooled.py` rehearsed on the two stored size-matched sets: K4 to K6 pass, the pooled counts are the sums
  of the projects' counts (MOS against LIN3: 364 = 214 + 150 and 212 = 121 + 91); with the control replaced by MOS,
  K5 stops it before any arm. `rows_cataclysm.py --check`: 2,000 of 2,000 stored rows equal. The programs are frozen in
  `FROZEN_programs.sha256`, before any row of the new sets existed.
- 15:50: Krita's 2,000 reviews done, no error, one Jev build per seat (K3 PASS), \$1.09 in all; `rows.jsonl` built. No
  accuracy computed.
- 16:10: Cataclysm-DDA cloned (exit 0). 16:11: pin, `REF` 2917d66620, its fix list equals `fix_commits.txt`.
- 16:18: **K1 PASS** (50 of 50 blamed), **K2 PASS** (0 of 50 blamed), inputs 100 of 100 byte-identical.
- 16:50: 1,000 clean changes from 1,109 screened pairs: 87 too long, 16 blamed, 6 without an added line. The set is
  frozen in `FROZEN_sets.sha256`.
- 16:50: **probe PASS** (100 reviews, no error, the builds of Krita, projected \$2.04 for the whole test). Sizes:

  | Group | Median added lines | At most 3 | Header files | AUC of added lines | Years (middle half) |
  |---|---|---|---|---|---|
  | defective | 14 | 17% | 4% | | 2014-2019 |
  | clean, size-matched | 11.5 | 17% | 4% | 0.573 | 2020-2024 |
  | clean, natural mix | 3 | 55% | 23% | 0.769 | 2015-2021 |

- 16:52: **stopped by HTTP 402** after 697 of 2,000 reviews (354 defects, 343 clean): the OpenRouter account has used
  \$20.22 of its \$20.00 credit. Remaining: 1,303 reviews, about \$0.63. `run_cataclysm.py 2000` resumes at the
  first missing review. No accuracy was computed on either project, and none is computed before all reviews are in.
- 2026-12-23, 12:59: Teymur: "Topped up, continue". Balance \$9.78, all 13 frozen files unchanged.
- 12:59 to 13:03: the remaining 1,303 reviews, no error, about \$0.64 (`run_2000_part1.log` is the log up to the stop,
  `run_2000_part2.log` the rest). In all 4,000 reviews and about \$2.06 of Jev.
- 13:03: **K3 PASS** (one build per seat, the same in both projects); `rows.jsonl` built. `score_pooled.py` run once:
  **K4, K5, K6 PASS**, then the arms (`score.log`, `score.json`).
- 13:04: `recompute.py`, written after the scoring, repeats the primary comparison from `rows.jsonl` with its own
  features and another optimizer: the same 226 against 158 (Krita 116 against 83, Cataclysm-DDA 110 against 75).
- 13:07: both clones deleted, as planned in step 5. The results are frozen in `FROZEN_results.sha256`.

## Result

Balanced accuracy, 2,000 defects and 2,000 clean changes:

| Arm | Krita | Cataclysm-DDA | Both | Defects found | False alarms |
|---|---|---|---|---|---|
| PANEL3 (WaRF now) | 75.50 | 75.15 | 75.33 | 1,501 | 488 |
| LIN3 | 75.75 | 75.85 | 75.80 | 1,531 | 499 |
| MOS-SHUF (control) | 75.65 | 76.10 | 75.88 | 1,527 | 492 |
| **MOS** | **77.40** | **77.60** | **77.50** | **1,574** | **474** |
| FEAT (no Jev) | 74.05 | 73.25 | 73.65 | 1,456 | 510 |

| Comparison | Points | $u : v$ | $p$ | Holm | Reading |
|---|---|---|---|---|---|
| **Primary: MOS against LIN3** | +1.70 | 226 : 158 | 0.00061 | | **confirmed** |
| LIN3 against PANEL3 | +0.47 | 108 : 89 | 0.20 | 0.20 | not shown |
| MOS against PANEL3 | +2.17 | 262 : 175 | $3.7 \cdot 10^{-5}$ | $7.4 \cdot 10^{-5}$ | significant |
| MOS against FEAT | +3.85 | 353 : 199 | $5.6 \cdot 10^{-11}$ | $1.7 \cdot 10^{-10}$ | significant |

Both projects point in the same direction in all four comparisons.

**Row of the reading table:** confirmed, and LIN3 against PANEL3 not significant. The diff features help; the joint fit
alone is not shown. Next is a plan for a joint fit with diff features per repository, resting on MOS against PANEL3.
Whether that counts as "Jev only" is Teymur's decision.

Descriptive, no claim:

- **The price is paid on the smallest changes.** With 1-3 added lines, MOS raises 69 false alarms instead of 143 on
  1,080 clean changes, but finds 125 of 337 defects instead of 157. With more than 10 lines it finds 1,131 of 1,214
  defects instead of 1,055, with 284 instead of 219 false alarms on 429 clean changes.
- **MOS-B**, fitted on Blender's natural mix and applied unchanged: 76.70%, against PANEL3 290 : 235, $p = 0.018$.
- **Fewer labels** (mean of 5 draws; 100, 200, 400): Krita 74.4, 75.6, 76.2%; Cataclysm-DDA 75.3, 76.1, 77.2%.
- **Limits:** the labels come from later fixes and favour large changes, so part of the size effect may belong to the
  labels; half of the set is defective, far more than in a repository; all projects are C++.
