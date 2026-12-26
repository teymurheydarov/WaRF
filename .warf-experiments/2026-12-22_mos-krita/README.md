# Recalibration on Krita's natural mix of changes: plan of the confirmation

Written 2026-12-22, before any screen, draw or Jev call for this test (the clone was running). Teymur, 2026-12-22:
"start with Krita or Cacaclysm-DDA", in answer to: plan a confirmation on a second project, or close the
recalibration line. The probe runs now. The full run waits for his yes. Later changes are added below with their date
and reason; they never enter the primary result.

## In short

- **Question:** the Blender test (`../2026-12-20_mos-unmatched/`) gave no verdict, because its control failed. Its
  exploratory numbers name two effects. Do they hold on a second project, with the comparisons fixed in advance?
  1. A joint fit of the three Jev seats (LIN3) beats WaRF's current sum of separately calibrated seats (PANEL3).
  2. The diff features add accuracy beyond that joint fit (MOS against LIN3).
- **Set:** Krita's 1,000 judged test defects and 1,000 new clean changes, drawn as on Blender: the exact complement of
  the defect rule, no survival screen, no matching.
- **Primary:** MOS against LIN3, exact McNemar test.
- **Cost:** Jev only, about \$1.1 in all; the probe about \$0.06 of it. No Claude calls.
- **Power of the primary:** 53% at Blender's exploratory gain (+1.5 points), 76% at +2 points, 93% at +2.5 points.

## Why Krita

The rule is the one that picked Blender: the smaller clone (about 8 GB, against 12 GB for Cataclysm-DDA). It was not
chosen for its results, but they are known and favour the recalibration: on the size-matched sets Krita had the
largest gain of the three projects (MOS 74.10% against LIN3 69.45% and PANEL3 69.90%).

## The set

- **Defective:** the 1,000 test defects of `../big-krita/items.jsonl`, all confirmed by both judges.
- **Clean:** the rule and code of `../2026-12-20_mos-unmatched/screen.py`, with Krita's settings of
  `../big-test/mine.py` (branch `origin/master`; every path with a folder that starts with `3rdparty` excluded).
  A (commit, C++ file) pair is clean if no fix within 180 days blames any of its added lines, renames followed.
  - Before the cutoff 2025-11-19; no merge, no revert, no reverted commit.
  - Input of at most 20,000 characters with at least one added non-blank line.
  - None of the 4,000 candidate commits of `../big-krita/candidates.jsonl`; one file per commit.
  - Seeded order, `random.Random(20261220)`, until 1,000 are clean.
- **Pinned history:** `REF` is the newest first-parent commit of `origin/master` whose fix list equals
  `../big-krita/fix_commits.txt` (15,713 fixes).
- **Context, checks and seats:** `../big-krita/`, unchanged.

## The reviews

- PANEL3's three seats (BOUNDARY jev-1.13; LOCATE and CHECKLIST jev-1.14) read all 2,000 changes. The stored answers
  of 3 December are not used: Jev's answers scatter between calls, and both classes must come from the same period.
- **One queue:** defects and clean changes are shuffled together (`random.Random(20261222)`), so that no drift of Jev
  over the run can separate the classes. The probe is the queue's first 100 reviews.

## The arms (definitions unchanged from the Blender test)

- **PANEL3:** each seat Platt-calibrated, the evidence summed, decided at the change's $\tau$.
- **LIN3:** one logistic fit of the three seats' raw log-odds.
- **MOS:** LIN3 plus the 13 diff features and 4 interactions.
- **FEAT:** the 13 diff features alone, no Jev.
- **MOS-SHUF:** MOS with the features permuted between the changes (control).

All arms are fitted and decided on the same stratified 10 folds (seed 300, repetition 0), so every change is decided
by a fit that never saw its label.

## Analysis (fixed now)

- **Measure:** balanced accuracy on the 2,000 changes. The set is 1:1, so it equals accuracy.
- **Primary:** MOS against LIN3, exact two-sided McNemar test, $p < 0.05$.
  - **confirmed:** MOS ahead and $p < 0.05$;
  - **not shown:** MOS ahead and $p \ge 0.05$;
  - **no case:** otherwise.
- **Secondary, corrected together by Holm's procedure at 0.05:**
  1. LIN3 against PANEL3: does the joint fit beat WaRF's current rule?
  2. MOS against PANEL3: does the whole recalibration beat it?
  3. MOS against FEAT: does Jev add to the diff statistics?
- **Descriptive, no claim:**
  - MOS-B: MOS fitted once on Blender's 2,000 natural-mix changes and applied to Krita unchanged. It tells whether a
    fit travels between repositories that both have their natural mix.
  - MOS fitted on 100, 200 and 400 labelled changes, 5 draws each.
  - AUC of the added lines and of each seat; all arms per file type.

## Reading the result (fixed now)

| Primary | LIN3 against PANEL3 | Meaning | Next |
|---|---|---|---|
| confirmed | significant | Both effects hold on a second project | Plan the change in WaRF: a joint fit with diff features per repository |
| confirmed | otherwise | The diff features help; the joint fit alone is not shown | The same plan, resting on MOS against PANEL3 |
| not shown or no case | significant | Only the joint fit holds | Plan the smaller change: a joint fit of the seats, no features |
| not shown or no case | otherwise | Neither holds | The recalibration line closes |

Whether a fitted step over diff features counts as "Jev only" is Teymur's decision in every row that uses them.

If the primary is "not shown", Cataclysm-DDA is **not** added afterwards to rescue it: extending a test because it
missed its threshold inflates the error rate. A pooled test of both projects (4,000 changes) has to be decided before
the first Krita score.

## Gates (all must pass before any arm's result is computed)

- **K1:** the clean screen blames all of 50 sampled defects within 180 days.
- **K2:** at least 48 of 50 sampled matched clean changes pass the screen.
- **Inputs:** the rebuilt inputs of these 100 changes are byte-identical to the stored ones.
- **K3:** all 6,000 seat answers come from one Jev build per seat. If a build changes during the run, the answers of
  the older build are asked again.
- **K4:** the scorer reproduces stored results, compared as right counts of 2,000.

  | Set | PANEL3 | LIN3 | MOS | FEAT | MOS-SHUF |
  |---|---|---|---|---|---|
  | Krita, matched | 1,398 | 1,389 | 1,482 | 1,263 | 1,389 |
  | Blender, natural mix | 1,529 | 1,563 | 1,594 | 1,515 | 1,557 |

- **K5:** MOS-SHUF must not beat **LIN3** with $p < 0.05$. On Blender this control was compared with PANEL3, the wrong
  reference: a joint fit can beat PANEL3 without any feature.
- **K6:** with the labels permuted (seed 20261222), LIN3 and MOS must score between 46.6% and 53.4% (chance, plus or
  minus three standard deviations).

The scorer prints the gates only, and stops at the first failure without printing any arm.

## Probe and full run

1. **Probe (now):** the pin, K1, K2, the full draw of 1,000 clean changes (git only, free), then the first 100 reviews
   of the queue. Reported: the screen's outcomes, the sizes and file types of the clean changes, the cost. No
   accuracy.
2. **Full run (his yes):** the other 1,900 reviews, the gates, one scoring. Then the clone is deleted.

| Step | Jev | Basis |
|---|---|---|
| 1,000 defects | about \$0.67 | 15,916 input tokens per stored review |
| 1,000 clean changes | about \$0.36-0.50 | 9,024 tokens on Blender's new clean changes; 11,812 on Krita's matched ones |
| In all | about \$1.0-1.2 | \$0.042 per million input tokens |

## Power

Simulated for the exact test on 2,000 changes (4,000 draws per cell). The column is the share of changes on which
exactly one arm is right; Blender had 10.5% for MOS against LIN3.

| True gain | 9% | 10.5% | 12% | 14% |
|---|---|---|---|---|
| +1.0 | 0.29 | 0.25 | 0.23 | 0.21 |
| +1.5 | 0.58 | 0.53 | 0.47 | 0.41 |
| +2.0 | 0.83 | 0.76 | 0.73 | 0.65 |
| +2.5 | 0.95 | 0.93 | 0.90 | 0.84 |

Blender's +1.5 was seen after the fact and is therefore probably optimistic. A "not shown" on Krita alone would be
weak evidence against the effect.

**Disclosure:** the script that computed these planning numbers also printed MOS against PANEL3 on Blender's natural
mix, the comparison the Blender plan forbids to read after its control failed: 181 against 116, $p = 0.00019$. It is
recorded there as exploratory and supports no claim.

## Rules kept

Jev is the only model. No compiler, build, tests or static analysis as voter or input. Every arm gets the same input.
`WARF_HOME` points to a temporary folder. The run stops on HTTP 402. Nothing is committed: Teymur commits.

## Log

- 2026-12-22, 14:56: clone of `KDE/krita` started (no checkout, `../../../repos/clone_krita_20261222.log`).
- 15:20: clone finished (exit 0, 8.1 GB). Pin: `REF` 38caaaa8b6, its fix list equals `fix_commits.txt` (`pin.log`).
- 15:22: **K1 PASS** (50 of 50 defects blamed), **K2 PASS** (0 of 50 clean blamed), inputs 100 of 100 byte-identical
  (`controls_git.log`).
- 15:27: draw of 1,000 clean changes from 1,060 screened pairs: 35 too long, 14 blamed, 7 without an added line, 4
  without input (`draw_1000.log`). The 4 commits also contain an `.odt` file, on which git's text conversion fails on
  this computer. The defects went through the same builder.
- 15:28: **probe done**, 100 reviews (50 defects, 50 clean), no error, one Jev build per seat, \$0.052
  (`run_100.log`). At these means the full 2,000 reviews cost \$1.03. No accuracy was computed.
- Sizes and types (`probe_summary.log`, from `probe_krita.py`, written before the draw ended):

  | Group | Median added lines | At most 3 | Header files | AUC of added lines | Years (middle half) |
  |---|---|---|---|---|---|
  | defective | 17.5 | 17% | 10% | | 2009-2018 |
  | clean, size-matched | 15 | 17% | 10% | 0.563 | 2018-2022 |
  | clean, natural mix | 3 | 53% | 35% | 0.755 | 2008-2018 |

  The size separates the classes less than on Blender (AUC 0.814 there).
- The drawn set, the pin and the programs are frozen in `FROZEN.sha256`. **Waiting for Teymur's yes to the full run.**
- **Replaced as an analysis, 2026-12-22, before any accuracy was computed:** Teymur chose "Krita + Cataclysm". The
  plan is now `../2026-12-22_mos-pooled/README.md`. Krita's set, queue and reviews stay as planned here;
  `score_krita.py` is not run on the new set.
