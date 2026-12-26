# MOS on an unmatched Blender sample: plan

Written 2026-12-20, 16:26, before any clone, draw or Jev call for this test. Teymur, 2026-12-20: "Yes, plan it"
(to: plan a test of the size recalibration on an unmatched sample of one repository's own changes). Nothing runs
until he says yes to the probe. The full run needs a second yes after the probe's result. Later changes are added
below with their date and reason; they never enter the primary result.

**Outcome (2026-12-20, added after the run):** no verdict. The negative control C5 failed, so the primary was not
read; see "Result and conclusion" at the end.

## In short

- **Question:** MOS raised accuracy by +3.1 / +1.9 points on the size-matched sets
  (`../2026-12-18_outside-literature/`). MOS recalibrates the three Jev seats per repository on diff size, file
  type and code tokens. Does it still beat PANEL3 when the clean changes are not chosen to match the defects in size?
- **Set:** Blender's 1,000 judged test defects, with their stored PANEL3 answers, and 1,000 new clean changes. The
  clean changes are drawn at random by the exact complement of the defect rule: no survival screen and no matching
  on size, file type or date.
- **Primary:** MOS against PANEL3, exact McNemar test.
- **Key secondary:** MOS against FEAT, the diff features without Jev. It tells whether a gain comes from Jev or
  only from the size prior of the labels.
- **Cost:** Jev only, about \$0.5 (at most \$1.3); no Claude calls. The git work takes a few hours.
- **Power:** 68% if the gain equals Blender's matched gain (+1.95 points); 96% at the pooled +3.1 points; 22% at
  +1 point.

## Why not simply drop the matching

The first sets (G+Smo, MFEM, KeePassXC, and RocksDB's first draw) took clean changes from the survival screen,
which keeps a change only if every added line is still at HEAD. That screen picks small changes. The added-line
count alone separated defects from clean changes with AUC 0.79-0.87 (RocksDB 0.859; `../rdb-set/README.md`,
2026-11-13).

On such a set, an arm that knows the size mostly measures how the set was built:
- the size seat alone beat one Jev on MFEM, 79.3% against 75.3% (`../size-seat/README.md`; those clean changes
  were matched on input size, not on added lines);
- on the matched RocksDB set, adding the size seat lost 4.2 points (LO+SIZE against LO).

Drawing new clean changes through the same screen without matching would repeat that artefact. This test
therefore changes the clean rule itself, not only the matching.

## The set

- **Project: Blender.** Chosen by clone size (1.4 GB, against 7.7 GB for Krita and 12 GB for Cataclysm-DDA) before
  any result on new data. On the matched sets Blender has the smallest MOS gain of the three:
  - Blender: PANEL3 74.3%, MOS 76.2%, +1.9 points;
  - Cataclysm-DDA: +3.1 points;
  - Krita: +4.2 points.

  So the choice does not favour MOS.
- **Defective (unchanged):** the 1,000 test defects of `../big-blender/items.jsonl`, all confirmed by both judges.
  Their PANEL3 answers are stored in `../big-blender/sessions.jsonl` (jev-1.13-20260917 and jev-1.14-20261014).
- **Clean (new).** A candidate is a (commit, C++ file) pair on Blender's `main` with these properties:
  - made before the cutoff 2025-11-19;
  - not a merge and not a revert;
  - not in the vendored `extern/`;
  - its WaRF input has at most 20,000 characters and at least one added non-blank line;
  - its commit is not one of the 4,000 candidates in `../big-blender/candidates.jsonl`;
  - one file per commit.

  A pair is **clean** if no fix by the defect rule blames any of its added lines within 180 days after the commit:
  - the fixes are `../big-test/mine.py`'s fix list: a BUG subject, not a revert, at most 5 files, not reverted;
  - a fix blames a line when that line is among the fix's deleted non-cosmetic lines, blamed in the fix's parent
    with `mine.py`'s `blamed_batched`;
  - fixes that touch the file under a later name (git's rename detection) count too.

  This is the defect rule's own complement. It differs from the old clean rule in three ways:
  - there is no survival screen;
  - the file need not exist at HEAD;
  - fix commits may be clean, as they may be defective on the defect side.

  Pairs are drawn in a seeded random order (`random.Random(20261220)`) until 1,000 are clean. Blamed pairs are
  excluded, whatever a judge might say about them; the matched sets did the same.
- **Context and checks:** `../big-blender/blender_context.md` and `checks.md`, unchanged.
- **Caveat on the labels:** B-SZZ labels are themselves biased by size, since a large change offers a fix more
  lines to blame. This set has the size relation of the label rule. A deployment that calibrates on git-history
  labels would see the same relation.

## The arms (frozen now)

- **PANEL3:** the three seats of `../big-test/README.md`. Each seat is Platt-calibrated, the evidence is summed,
  and the change is decided at its $\tau$.
  - The calibration is refitted on this set's training folds (stratified 10-fold, seed 300, repetition 0), as in
    `../big-test/score.py`.
  - The old matched calibration is not used, so PANEL3 and MOS learn from the same labels.
- **MOS:** the MOS design of `../2026-12-18_outside-literature/free_checks.py`, unchanged:
  - inputs: the three raw seat scores $r$, the 13 diff features, and the mean $r$ times [ln added, ln hunks,
    header, test];
  - a MAP logistic fit with prior sd 1, on the same folds.
- **FEAT:** the 13 diff features alone, without Jev (the same script's FEAT).

The features come from the diff text alone (`build_rows.py`'s `feats`): no tool, no compiler. Every arm sees the
same changes.

## Primary analysis

- **Measure:** balanced accuracy of MOS and PANEL3 on the 2,000 changes. The set is 1:1, so this equals accuracy.
- **Test:** exact two-sided McNemar test on the changes that exactly one arm gets right.
- **Verdict:**
  - **MOS wins:** MOS ahead and $p < 0.05$;
  - **not shown:** MOS ahead and $p \ge 0.05$;
  - **no case:** otherwise.

## Secondary (fixed now)

1. **Is the gain more than diff statistics?** MOS against FEAT, and PANEL3 against FEAT, each by McNemar.
2. **Does the matched-set fit transfer?** MOS-M is MOS fitted once on all 2,000 matched Blender rows
   (`../2026-12-18_outside-literature/rows.jsonl`) and applied unchanged to this set, compared with PANEL3. It tells
   whether the correction learned on matched data helps or hurts on an unmatched set.
3. **How many labels does a repository need?** MOS fitted on 100, 200 and 400 changes drawn from the nine training
   folds, with 5 draws each.
4. **Descriptive numbers:**
   - the added-line AUC (defective against clean);
   - each seat's AUC;
   - all arms per file type.

## Reading the result (fixed now)

| Primary | MOS against FEAT | Meaning | Next |
|---|---|---|---|
| MOS wins | MOS ahead, $p < 0.05$ | The recalibration carries to an unmatched set, and Jev adds to the diff features | A deployment plan (labels per repository, secondary 3); your call whether a learned diff-feature step counts as "Jev only" |
| MOS wins | otherwise | The gain is the size and type prior of the labels; on this set Jev is not shown to add anything beyond the diff features | No WaRF change from this line; recorded |
| not shown or no case | – | The matched-set gain does not carry to an unmatched set | The MOS line closes |

## Controls (all must pass before the primary is read)

- **C1, the screen finds blames:** the clean screen, run on 50 test defects (seeded), flags all 50 as blamed within
  180 days. A failure stops the run: the screen is fixed and C1 runs again.
- **C2, the screen passes old clean changes:** on 50 matched clean changes of `../big-blender/items.jsonl` (seeded),
  at least 48 pass. These passed the survival screen, so a fix cannot have deleted their lines. Every failure is
  explained here before the run goes on.
- **C3, Jev unchanged:** PANEL3 on 25 stored defects and 25 stored matched clean changes (seeded) must return the
  stored `p_reject` in all 150 seat answers. If not, the full run reviews the 1,000 defects again too (about \$0.75
  more), so every answer comes from one Jev build.
- **C4, the scorer reproduces:** before it reads the new set, the scoring script, run on the stored matched Blender
  set, gives PANEL3 74.3%, MOS 76.2% and FEAT 66.5%.
- **C5, negative control:** MOS-SHUF (features permuted, seed 20261218) must not beat PANEL3 with $p < 0.05$. If it
  does, the primary is not read.

## Probe (first yes)

- **Steps:**
  1. Clone Blender's `main` (about 1.4 GB; 62 GB free now, and at least 15 GB stays free).
  2. Run C1, C2 and C3.
  3. Draw the first 100 clean changes and run PANEL3 on them.
- **Report:**
  - the screen's pass rate and seconds per screened pair, which gives the full-run time;
  - the added-line median and AUC of the 100 against the 1,000 defects (descriptive only);
  - the Jev cost.

  No accuracy on the 100 is computed.
- **Jev:** about \$0.08.
- **Then:** the probe's result goes to Teymur, and the full run waits for his second yes.

## Full run (second yes)

1. Draw on until 1,000 changes are clean, and run PANEL3 on the 900 new ones.
2. Run C4 and C5, then score once.
3. Write the result here.
4. Delete the clone once the set is frozen; scoring needs no clone.

## Cost and time

| Step | Jev | Time |
|---|---|---|
| Probe | about \$0.08 | 1-2 h (clone and first screens) |
| Full run | about \$0.42 | about 1-4 h screening, then about 1 h of Jev |
| If C3 fails | +\$0.75 | +1 h |

- **Jev price:** Blender's stored PANEL3 reviews average 10,874 input tokens per clean change and 17,876 per defect,
  at \$0.042 per million input tokens.
- **Screening time:** extrapolated from the old screen's rate (19,343 pairs in about 6 waking hours on 8 threads).
  The probe measures the real rate.

## Rules kept

- Jev is the only model.
- No compiler, build, tests or static analysis as voter or input.
- Every arm gets the same input.
- `WARF_HOME` points to a temporary folder, never the repository's `.warf/`.
- The PC stays awake during runs.
- The run stops on HTTP 402.
- Nothing is committed: Teymur commits.

## Status

- 2026-12-20, 16:26: plan written. No clone, no draw, no Jev call.
- 2026-12-20: Teymur, "Yes, run the probe". Blender cloned again with no checkout, like the November clone, so the
  input builder's project-context lookup finds nothing, as it did for the stored items.

## Amendment (2026-12-20, before any screen result and before any Jev call): how the probe implements the rules

Written once the probe was approved and before any script ran. Nothing here changes an arm, the primary analysis
or a decision rule.

- **Pinned history:** `REF` is the newest first-parent commit of `origin/main` whose fix list equals
  `../big-blender/fix_commits.txt` (53,669 fixes, the November mining state). The fix list, the reverted set and the
  rename map are read at `REF`. If no such commit exists, the run stops and the reason is written here.
- **Fix files:** each fix's file list comes from one `git log --no-walk --name-only` pass. The script checks it
  against `git show --format= --name-only`, the miner's call, on 200 fixes.
- **Renames:** a pass of `git log -M --diff-filter=R` over C++ paths gives each rename with its date. The clean
  check follows a path through the renames made within the 180-day window and blames every qualifying fix on any of
  those names.
- **Clean pool, two details of the defect rule made explicit:**
  - a commit that was later reverted is excluded, since it cannot be a candidate either;
  - the author date must be before the cutoff, as for candidates.
- **Order of the draw:** pairs are screened in the seeded order and accepted in that order. A chunk never holds two
  files of one commit. The probe's 100 changes are the start of the full run's 1,000.
- **Added checks in C1 and C2:** the input builder must rebuild the stored WaRF input of every sampled defect and
  clean change byte for byte. A difference stops the run. These checks can only stop the run, never change a result.
- **Seeds:**
  - C1 takes `random.Random(20261220).sample` of the 1,000 defects;
  - C2 takes `random.Random(20261221).sample` of the 1,000 matched clean changes;
  - C3 takes 25 defects and 25 clean changes with `random.Random(20261222)`.
- **Scripts:** `screen.py` (pin, controls, draw; git only) and `run_panel3.py` (C3 and the new reviews: the PANEL3
  jobs of `../big-test/run_jev.py` through the same imports, with no OLD or REV readings).

## Probe log

- 2026-12-20, 16:36: clone done (1.5 GB, no checkout; `../../../repos/clone_blender_20261220.log`).
- 2026-12-20, 16:37, `screen.py pin` (`pin.log`): `REF` = 1697eab3ad6b (first-parent commit of 2026-11-19, 12:25).
  Its fix list equals `fix_commits.txt` (53,669). The commit before it has 53,667 fixes, the one after it 53,670.
- 2026-12-20, 16:37, **C3 FAIL as written** (`c3.log`, `c3_sessions.jsonl`; 50 reviews, 628,782 input tokens,
  about \$0.026):
  - only 21 of 150 seat answers equal the stored `p_reject`;
  - the builds are the stored ones (jev-1.13-20260917, jev-1.14-20261014), and `panel3.json` is byte-identical;
  - the differences are scatter, not drift: 64 answers rose and 65 fell (sign test $p = 1.0$); mean signed
    $\Delta p$ is $+0.0009$, mean $|\Delta p|$ is 0.025, the largest 0.26; 7 of 150 seat votes flip.
  - This is Jev's known call-to-call noise: `../real-set/jev-narrow/repeat/README.md` (2026-11-09) measured a mean
    $|\Delta p|$ of 0.009-0.023, with 25-64% of answers repeating exactly.
  - The plan's criterion (exact equality) rested on my wrong belief that Jev repeats itself exactly. The
    criterion's own rule still applies: the full run reviews the 1,000 defects again too, so the defects and the
    new clean changes are reviewed in the same period.
- 2026-12-20, 16:40, `screen.py controls` (`controls_git.log`, `controls_git.json`; 2 min 47 s): **all pass.**
  - Index at `REF`: 53,669 fixes (776 reverted commits), C++ paths of qualifying fixes 5,285, C++ renames 3,371; the
    one-pass file lists equal `git show --name-only` on 200 fixes.
  - **C1:** all 50 defects blamed (46 first found by their recorded fix, 4 by another qualifying fix).
  - **C2:** 0 of 50 matched clean changes blamed.
  - **Inputs:** all 100 rebuilt inputs byte-identical to the stored ones.
- 2026-12-20, 16:45, `screen.py draw 100` (`draw_100.log`, `screened.jsonl`, `clean_items.jsonl`): the pool holds
  242,213 (commit, C++ file) pairs. 100 clean after 109 screened pairs:
  - outcomes: 100 clean, 7 inputs too long, 2 with no added line, 0 blamed;
  - speed: 0.36 s per pair wall clock on 8 threads, plus 2.5 min of indexing. The full draw takes about 10 min.
  - The last chunk screened 5 more pairs, which are not in the set; `clean_items.jsonl` keeps the 4 clean ones
    for the full run, in order.
- 2026-12-20, check of the "0 blamed" (scratch `blame_reach.py`, not part of the plan):
  - 43 of the 114 screened pairs had a qualifying fix on their path within 180 days (165 fix-paths); none of
    those fixes blamed them;
  - in 400 other random pool pairs (seed 7), 158 had a fix in reach and 4 were blamed;
  - 100 random candidates (seed 8) were all blamed.

  The blamed rate in the pool is low because the 4,000 candidate commits, which hold most blamed pairs, are
  excluded from the pool before the screen.
- 2026-12-20, 16:45, `probe_summary.py 100` (`probe_summary.log`; descriptive only, no Jev answer read):

  | Group | n | Added lines, median | At most 3 added lines | Header files | Commit years (quartiles) |
  |---|---|---|---|---|---|
  | Test defects | 1,000 | 21 | 15% | 19% | 2017-2024 |
  | Matched clean (November) | 1,000 | 12 | 15% | 19% | 2023-2025 |
  | New clean (probe) | 100 | 3 | 62% | 45% | 2012-2023 |

  - **Added-line AUC, defective against clean:** 0.633 for the matched clean changes, 0.802 for the new ones.
  - **What this shows:** the size gap is not mainly an artefact of the survival screen. The defect rule's own
    complement also gives mostly small changes and many headers. On this mix, size and file type alone separate
    the classes strongly, so the secondary MOS-against-FEAT comparison carries the interpretation.
- 2026-12-20, 16:46, `run_panel3.py new 100` (`run_new_100.log`, `sessions_new.jsonl`): 100 reviews, 0 errors,
  959,903 input tokens (mean 9,599 per change), about \$0.040. No accuracy computed.
- **Probe cost:** about \$0.066 of Jev (C3 \$0.026, new reviews \$0.040). No Claude calls.
- **Full run, estimated from the probe:**
  - the draw to 1,000: about 10 min;
  - PANEL3 on 900 more clean changes: about \$0.36;
  - the 1,000 defects again, by C3's rule: about \$0.75;
  - in all about \$1.11, and about 30 min of Jev at the probe's pace (100 reviews took about 1 min).
- The clone stays in place until the full run is decided (1.5 GB).

## Full run log

- 2026-12-20, 16:58: Teymur, "Yes, run it". `screen.py draw 1000` and `run_panel3.py defects` (C3's rule) started.
- 2026-12-20, scorer written before any new answer was read:
  - `rows_new.py` builds the rows; its self-check (`--check`) reproduces all 2,000 stored Blender rows of
    `../2026-12-18_outside-literature/rows.jsonl` (folds, seat log-odds, Platt evidence, tau, features);
  - `score_new.py` uses `free_checks.py`'s own functions.
- 2026-12-20, C4's first run failed on my comparison, not on the data. FEAT is right on 1,331 of 2,000 (66.55%):
  `free_checks.log` printed that as 66.5 (Python's `.1f`), while numpy's `round` gives 66.6. C4 now compares the
  printed values and the right counts (1,486 / 1,525 / 1,331), and passes. The new set had not been read.
- 2026-12-20, 17:01, `run_panel3.py defects` (`run_defects.log`, `sessions_defects.jsonl`): the 1,000 test defects
  reviewed again, 0 errors, 17,875,646 input tokens, about \$0.751.
- 2026-12-20, 17:05, `screen.py draw 1000` (`draw_1000.out`, `draw_1000.log`): 1,000 clean, 1,000 distinct
  commits.
  - The 1,000th clean change is screened pair 1,081. Up to it: 1,000 clean, 53 inputs too long, 21 blamed, 7 with
    no added line.
  - 1,106 pairs were screened in all (the probe's 114 replayed); 21 clean changes after the 1,000th are on disk but
    not in the set.
  - Speed: 0.28 s per pair on 8 threads.
- 2026-12-20, 17:09, `run_panel3.py new 1000` (`run_new_1000.out`): 900 more reviews, 0 errors, 8,060,583 input
  tokens, about \$0.339. **Jev in all:** about \$1.16 (probe \$0.066, defects \$0.751, clean \$0.339).
- 2026-12-20, 17:09, `rows_new.py`: self-check 2,000 of 2,000 stored rows equal; `rows_new.jsonl` 2,000 rows
  (1,000 defective, 1,000 clean).
- 2026-12-20, 17:10, `score_new.py` (`score_new.log`), run once:
  - **C4 PASS.**
  - **C5 FAIL:** MOS-SHUF beats PANEL3, 77.8% against 76.4%; right alone 106 against 78; exact McNemar $p = 0.046$.
  - **By the rule fixed before the run, the primary is not read: this test gives no verdict.**
  - The script printed each arm's accuracy before it checked the gate, so they are on record. They are descriptive
    only, not a result: PANEL3 76.4% (caught 784, false alarms 255), MOS 79.7% (776, 182), FEAT 75.8% (713, 198),
    MOS-SHUF 77.8% (796, 239).
  - A shuffled-feature model is a joint logistic fit of the three seats plus noise columns. Its win means that on
    this set a joint fit of the seats beats PANEL3's sum of separately calibrated seats. PANEL3 is then the wrong
    reference for "do the features add?".

## Exploratory, after C5 failed (not part of the plan; no verdict can come from it)

Written before `explore.py` ran. It reports the planned secondaries (2-4) and four comparisons that locate C5's
failure:
- LIN3 against PANEL3: the joint seat fit alone, from `free_checks.py`;
- MOS-SHUF against LIN3: do noise columns change the joint fit?
- MOS against LIN3 and MOS against MOS-SHUF: do the real diff features add beyond the joint seat fit?
- MOS against FEAT and LIN3 against FEAT.

None of them can turn into a claim. They only inform whether a new test, on new data, is worth planning.

### Exploratory results (`explore.py`, `explore.log`)

| Arm on the new set (2,000 Blender changes) | BA | Caught | False alarms |
|---|---|---|---|
| PANEL3 (the reference) | 76.4% | 784 | 255 |
| LIN3: joint logistic fit of the three seats | 78.2% | 799 | 236 |
| MOS-SHUF: LIN3 plus shuffled feature columns | 77.8% | 796 | 239 |
| **MOS**: joint fit plus the real diff features | **79.7%** | 776 | 182 |
| FEAT: diff features alone, no Jev | 75.8% | 713 | 198 |
| MOS-M: MOS fitted on the matched set, applied here | 70.2% | 765 | 360 |

| Comparison (exploratory) | Right alone | Exact McNemar $p$ |
|---|---|---|
| LIN3 against PANEL3 (+1.7 points) | 104 vs 70 | 0.012 |
| MOS-SHUF against LIN3 (−0.3) | 18 vs 24 | 0.44 |
| MOS against LIN3 (+1.5) | 120 vs 89 | 0.038 |
| MOS against MOS-SHUF (+1.8) | 127 vs 90 | 0.014 |
| MOS against FEAT (+3.9) | 158 vs 79 | $3 \times 10^{-7}$ |
| LIN3 against FEAT (+2.4) | 238 vs 190 | 0.023 |
| MOS-M against PANEL3 (−6.2) | 88 vs 212 | $6 \times 10^{-13}$ |

- **Labels needed (secondary 3):** MOS fitted on 100 labelled changes reaches 76.7% (draws 76.0-78.2), about
  PANEL3's level; 200 reach 78.0%, 400 reach 79.0%, and all 1,800 reach 79.7%. PANEL3's own calibration used all
  1,800.
- **AUC, defective scored more defect-like:**
  - added lines 0.814;
  - BOUNDARY 0.833, LOCATE 0.838, CHECKLIST 0.777;
  - PANEL3's summed evidence 0.837.
- **Headers:** 192 defective, 429 clean. MOS catches fewer header defects than PANEL3 (88 against 126) and passes
  more clean headers (391 against 313).
- **Matched against unmatched:** on the matched set LIN3 was 0.4 points below PANEL3 (p 0.054); here it is 1.7
  above. Which seat combination is best depends on the mix of changes.

### Added 2026-12-22, while planning the Krita test

- **MOS against PANEL3 on this set was computed**, for the power of the next test: right alone 181 against 116,
  exact McNemar $p = 0.00019$. This is the primary that C5 closed. The number is exploratory and changes nothing:
  this test still gives no verdict.
- **Where the gain sits** (`reports/2026-12-22_warf-recalibration/report_data.py`): mostly in changes with at most 3
  added lines (151 defects, 584 clean). There MOS raises 24 false alarms against PANEL3's 97, but finds only 28 of the
  defects against 68.
- **Next test:** `../2026-12-22_mos-krita/`.

## Result and conclusion (2026-12-20)

**Preregistered result: no verdict.** The negative control C5 failed, so by the rule fixed before the run the
primary comparison (MOS against PANEL3) is not read. The test cannot support a claim that MOS improves on PANEL3 on
an unmatched set.

What the exploratory numbers suggest. None of it is a claim; each would need a new test on new data.
1. **The matched-set correction does not carry over.** Fitted on the size-matched set and applied to Blender's
   natural mix, MOS loses 6.2 points to PANEL3: it learned "large means clean", and here large changes are the
   defective ones. A recalibration helps only when it is fitted on the repository's own mix of changes.
2. **Refitted on that mix, two parts appear.** A joint fit of the three Jev seats adds about 1.7 points over
   PANEL3's sum. The diff features add about 1.5 more. Together, MOS is 3.3 points above PANEL3 (descriptive).
3. **Jev adds to the diff statistics.** MOS beats the features alone by 3.9 points. Yet each Jev seat ranks
   changes only a little better than the added-line count (AUC 0.83 against 0.81).
4. **Cost of labels:** about 200-400 labelled changes from the repository's own history to get most of the gain.

What a confirmation would need, if wanted:
- a second project (Krita or Cataclysm-DDA), drawn the same way;
- the primary fixed in advance as MOS against LIN3 (do the features add beyond the joint seat fit?);
- LIN3 against PANEL3 as a second fixed comparison;
- about \$1.1 of Jev and a clone of 7.7 or 12 GB.

Whether a fitted step over diff features counts as "Jev only" stays Teymur's call.

**Cost:** \$1.16 of Jev, no Claude calls. **Files:** `FROZEN.sha256` holds the hashes of the set files. The set is
the 1,000 defects of `../big-blender/items.jsonl` plus the first 1,000 lines of `clean_items.jsonl`. The Blender
clone was deleted after scoring, as planned (2026-12-20).
