# Jev WaRF exploration (2026-12-15): operating points, a cascade, per-hunk review, other-file code in the diff

Written 2026-12-15, 14:41, before any number of this folder was computed and before any Jev call. Later changes are
added below with their date and reason.

Teymur reopened the Jev line on 2026-12-15 (his words, relayed by the parent session): "Proceed with the exploration.
How can we improve the WaRF?" The parent session set this round's parts and go rules.

**Rules:**
- Jev is the only model in WaRF ("No, Jev only").
- No compiler, build, tests or static analysis as a voter or as input.
- Code from other files of the repository is fair only if every reviewer of a comparison gets it.
- Nothing is written to the repo's `.warf/`, and `WARF_HOME` is a scratch folder. Nothing is committed.
- No credit top-up: on HTTP 402 the run stops, and the stop is reported.
- Exactly the arms written here.
- Before a null result is reported, a positive control is run.

## Part 1: stored data only, no calls (descriptive, no claim)

**Data.**
- The big test: Cataclysm-DDA, Blender and Krita, each with 1,000 defects and 1,000 matched clean changes, so
  6,000 changes.
- Jev's stored answers, repetition 0 of `../big-test/score.py`'s folds (seed 300).
- In each fold, every seat's Platt fit comes from the nine training folds, as `score.py` fits it.

**Arms and quantities.**
- **B (one-seat WaRF):** BOUNDARY's evidence $e_B$.
- **PANEL3:** $\lambda = e_B + e_L + e_C$.
- **Decision:** both are decided at the change's $\tau$ (`logodds_tau` of its domain). With the margin
  $m = e - \tau$, a change is flagged (REJECT) when $m < t$; WaRF's own decision uses $t = 0$.
- **H:** the Haiku answers of `../2026-12-08_haiku-vs-jev/`. H flags 2,391 changes: 858 / 619 / 914 per project.
- **BOUNDARY plain:** the stored $p(\text{REJECT}) > 0.5$, that is its log-odds $r < 0$.
- **Pooled metrics,** as `price_precision.py` computes them:
  - precision = caught / (caught + false alarms);
  - recall = caught / 3,000;
  - balanced accuracy (BA).
- **Prices:** the stored Jev input tokens at $0.042 per million; Jev's answers are not billed. H costs $0.001267
  per change (measured).

### K. Operating points

- **K1, at H's flag count.** The threshold $t$ is chosen in each project and fold on the nine training folds, as
  the calibration is:
  - the fold's training margins are sorted;
  - $t$ lies midway between the $q$-th and the $(q+1)$-th, where $q$ is the number of training changes H flags;
  - the test fold is decided with that $t$.

  Reported for B and PANEL3, next to H: flagged, precision, recall and BA, pooled over the projects.
- **K2, at H's recall.** As K1, but $t$ comes from the training defects' margins, with
  $q = \mathrm{round}(0.610 \times \text{training defects})$. Reported for B and PANEL3: the pooled precision and
  the recall reached, next to H's 0.765 at 0.610.
- **K3, "only sure" mode.** In each project, the 2,000 out-of-fold margins are ranked by $|m|$; ties are put in an
  order shuffled by `random.Random(20261215)`.
  - The top 10, 20, 30, 50 and 100% are decided (flagged when $m < 0$); the rest stay undecided.
  - BOUNDARY plain is ranked the same way, by $|r|$, and flagged when $r < 0$.
  - For B, PANEL3 and BOUNDARY plain, pooled over the projects: changes decided, flagged, precision, and accuracy
    on the decided changes.

### L. Cascade

- **Routing:** BOUNDARY is asked first. LOCATE and CHECKLIST are asked only when $|e_B - \tau| \le m$.
- **Decision:** a change sent to them is decided by PANEL3's rule ($\lambda \ge \tau$); any other change by B's
  ($e_B \ge \tau$).
- **Grid:** $m$ from 0 in steps of 0.25 up to 3, then in steps of 0.5, up to the first $m$ that sends all 6,000
  changes.
- **Reported for each $m$:** the share sent, BA, precision, recall, and the price per change. The price is
  BOUNDARY's stored tokens for every change, plus LOCATE's and CHECKLIST's for the changes sent.

## Part 2: two development probes with go rules

**The sample.**
- The 300-change probe sample of `../jev-forms/`: 50 defects and 50 clean changes from each of RocksDB, DuckDB and
  PPSSPP (`random.Random(20261119)`).
- **The seat:** BOUNDARY (`jev-1.13`, the verdict question).
  - Each project's context is as in its stored run.
  - The message has WaRF's format for a decision seat (`../jev-forms/run_probe.py`'s `message`), with the stored
    input label.
- **V0:** BOUNDARY's stored answer on the unchanged input.
- **Log-odds:** $r$ = `approve_logodds(p)`, with $p$ clamped to [0.01, 0.99].
- **PANEL3's evidence $\lambda$:** out of fold, repetition 0, as `../jev-forms/score_probe.py` takes it
  (`headroom.panel3_pred`).
- **$d'$:** the Fisher separation, with the pooled within-class standard deviation.
- **$\rho$:** the within-class correlation, the mean over the two classes.

**Repositories.** Bare clones of facebook/rocksdb, duckdb/duckdb and hrydgard/ppsspp, made 2026-12-15 in
`C:\workdir\warf\repos`. They are read with git only. Checked before this was written:
- every sample commit exists and has one parent;
- WaRF's `enrich_patch` on each stored diff rebuilds the stored input for 297 of the 300 changes;
- the other 3 stored inputs are prefixes of the rebuilt one, cut to the stored run's length limit.

### I. Per-hunk review

- **Changes:** the sample changes whose stored diff has 2 or more hunks: 39 / 30 / 33 of 100 per project. Of the 800
  stored changes per project, 281 / 191 / 286 have 2 or more hunks.
- **Input per hunk:**
  - the stored diff's file header lines and that one hunk, as stored;
  - then WaRF's function context for that hunk alone: `warf.context_extractor.enrich_patch(<clone>, commit, file,
    header + hunk)`, with the file at the change's commit. This is the code that built the stored inputs, given one
    hunk.
- **Calls:** one BOUNDARY call per hunk.
- **Aggregates over a change's hunks:**
  - **MAX:** the hunk most likely to be rejected, $\min_h r_h$;
  - **MEAN:** the mean, $\frac{1}{n}\sum_h r_h$.
- **Measured per project:**
  - the share of multi-hunk changes, of the 800 and of the sample;
  - on the sample's multi-hunk changes: the AUC of MAX, MEAN and V0, the $d'$ of MAX and MEAN, and their $\rho$ with
    $\lambda$ and with V0.
- **Predicted gain**, for each aggregate (`../jev-headroom/` section 4), first on the project's multi-hunk changes:
  - $d_1$: PANEL3's Fisher $d'$ on all the project's multi-hunk changes (800-change set, stored);
  - $d_2$ and $\rho$: the aggregate's $d'$ and its $\rho$ with $\lambda$, on the sample's multi-hunk changes.

  $$g = 100\,\left[\Phi(d'/2) - \Phi(d_1/2)\right], \qquad d'^2 = \frac{d_1^2 + d_2^2 - 2\rho d_1 d_2}{1 - \rho^2}$$

  The project's predicted gain is $s \cdot g$, with $s$ the share of multi-hunk changes among its 800: a single-hunk
  change gets nothing new. $g$ is reported as well.
- **Go rule:** the predicted gain is at least +1.5 points on average over the three projects, for MAX or for MEAN.
  If both pass, the better one goes into the full plan.

### J. Other-file code inside the diff

- **Names:** the identifiers on the change's added lines, after comments and string and character literals are
  removed. Left out:
  - C++ keywords and names shorter than 3 characters;
  - the common names of `../real-set/jev-narrow/context/build_context.py`;
  - for RocksDB and DuckDB, the project lists of `../pooled-dev/decl/build_decl.py` and
    `../ddb-set/decl/build_decl_ddb.py`. PPSSPP has none.
- **Lookup:** plain text, at the change's parent commit (`commit^`). One `git grep -n -w -I` searches all the names
  in the project's C/C++ files:
  - RocksDB: `*.h *.cc *.cpp *.hpp`, as `pooled-dev/decl`;
  - DuckDB: `*.hpp *.cpp *.h *.cc` outside `third_party/`, as `ddb-set/decl`;
  - PPSSPP: `*.h *.hpp *.c *.cc *.cpp` outside `ext/` except `ext/native/`, the set's rule for vendored code.
- **Kept**, following `build_context.py`:
  - only hits in files other than the changed file;
  - only hits that its `decl_score` marks as a type (class, struct, enum, union, typedef, using, namespace,
    `#define`) or as a function declaration or definition;
  - a name hit in more than 60 files is dropped as very common;
  - names in order, most specific first (fewest files, then the longer name);
  - per name, up to two hits, from the changed file's siblings (same stem) first, then the rest, highest score
    (headers) first.
- **Shown:** each kept hit with 3 lines above and 6 below, from `git show <parent>:<path>`. Overlapping windows of a
  file are merged. Windows are added in name order until the next would pass 6,000 characters (`build_context.py`'s
  cap).
- **Rendered inside the diff**, after the change's own file and before WaRF's function context, which stays after
  its separator:
  - each other file gets the lines `diff --git a/<path> b/<path>`, `--- a/<path>`, `+++ b/<path>`;
  - each window becomes a hunk `@@ -a,n +a,n @@` of context lines only (each line with a leading space);
  - files appear in the order of their first window.
- **No hit:** a change with no kept hit keeps V0 (counted).
- **Measured per project:**
  - the changes with J;
  - BOUNDARY's AUC with J (V0 where there is none) against V0's;
  - the $\rho$ of J with V0, on the changes that have J;
  - on the defects whose judges marked `needs_other_file` (18 / 15 / 13 in the sample): the mean $p(\text{REJECT})$
    with J and with V0, on those that have J; and the AUC of those defects against the project's clean sample
    changes, with J and with V0.
- **Go rule (as E):** BOUNDARY's AUC with J is at least +0.02 above V0's, on average over the three projects.

### Controls

1. **Inputs, checked before any call.**
   - **I:**
     - every per-hunk input parses;
     - every hunk of a change appears, as stored, in exactly one of its inputs;
     - every function block of a per-hunk input is one of the change's stored function blocks.
   - **J:**
     - the change's own diff and its function context are byte-identical to the stored input;
     - every added file section parses and holds context lines only;
     - every context line equals that file's line at the parent commit.
2. **Reproduction (R, calls).** BOUNDARY is asked on the unchanged stored input of all 300 sample changes. Reported:
   R's $\rho$ with V0, and R's AUC against V0's. If the mean $\rho$ is below 0.90, or the mean AUC differs by more
   than 0.02, Jev has changed since the stored run. I and J are then reported as not comparable with the stored
   answers, and no go is declared.
3. **Scorer, positive controls (synthetic views, no calls).**
   - **Identity** (each view := V0): J's AUC gain must be 0. For I, the formula's prediction for a copy of V0 is
     reported.
   - **Planted information**, as `../jev-history/`: $r_{V0} + 0.5\,y$ ($y = +1$ for clean, $-1$ for a defect) is
     used as I's aggregate on the multi-hunk changes, and as J on the changes that have J. The scorer must then find
     a predicted gain of at least +1.5 points (I) and an AUC gain of at least +0.02 (J).

## Costs and stops

- **Calls:** about 250 per-hunk calls, about 280 J calls and 300 R calls; about 830 calls and $0.15 in all.
- **HTTP 402:** stops the run, and the stop is reported.
- **Unreadable answer:** asked again on a second pass. A change still without an answer keeps V0 (J), or is left out
  of I (counted).
- **A probe that passes** gets its own full plan, which goes to Teymur before its full run.

## Files (this folder)

- `README.md`: this file.
- `part1.py`: K and L. Writes `part1.log` and `part1.json`.
- `build_inputs.py`: I's and J's inputs and control 1. Writes `inputs.jsonl` and `build_inputs.log`.
- `run_jev.py`: the calls (views HUNK, J, R). Writes `answers.jsonl` and `run_*.log`.
- `score_probes.py`: controls 2 and 3 and the go rules. Writes `score_probes.log` and `score_probes.json`.

## Status

- 2026-12-15 14:41: this preregistration written.
- 14:42: `part1.py` run; its self-checks pass. See "Part 1 result".
- 14:56, before any call: two implementation notes on J.
  - **Faster search:** `build_inputs.py` searches all the names with one PCRE pattern, `\b(?:a|b|...)\b`. The
    one-`-e`-per-name `git grep -n -w -I` took minutes for changes with many names. The PCRE form returns the same
    lines; the build checks this on the first 10 changes of each project.
  - **15:21, the same check capped at 60 s:** on one DuckDB change with very common names (`str`, `lower`, `last`),
    the `-w` form was still running after 20 minutes. Such a check now counts as timed out instead of compared.
- 15:29: `build_inputs.py` done (`build_inputs.log`); control 1 passes for every change.
  - **I:** 39 / 30 / 33 multi-hunk changes, with 100 / 67 / 82 hunks.
  - **J:** 82 / 77 / 75 changes have other-file code, 3,667 / 2,936 / 2,552 characters on average. 18 / 23 / 25 have
    none.
  - **The two grep forms** agree on 10 / 7 / 10 of the first 10 changes. On 3 DuckDB changes the `-w` form passed
    60 s.
- **Amendment (2026-12-15 15:31, before any call): I's go rule.**
  - **Why:** a dry run of `score_probes.py` on synthetic answers (every view := V0) showed that the rule as written
    passes a view that adds nothing. A copy of V0 predicts +1.63 points on average: RocksDB +0.05, DuckDB +3.66,
    PPSSPP +1.18.
  - **First cause:** $d_1$ came from all multi-hunk changes, while $d_2$ and $\rho$ came from the 30 to 39 sample
    ones. On DuckDB's 30, V0's $d'$ is 2.20, against PANEL3's 1.74 on the same 30 and 1.46 on all 191.
  - **Second cause:** with $d_1$ from the same changes, the copy still predicts +0.73, and DuckDB +1.81. At
    $\rho = 0.94$ the formula turns a small difference in $d'$ into a large predicted gain.
  - **The rule now:**
    - $d_1$, $d_2$ and $\rho$ are all taken on the sample's multi-hunk changes;
    - the per-hunk view is compared with a second BOUNDARY reading of the whole change, R (control 2's calls; no new
      call). The predicted gain is $s\,[g(\text{view}) - g(R)]$, and the probe goes if its mean over the three
      projects is at least +1.5 points, for MAX or for MEAN;
    - also reported: the gain as first written, and $g$ for a copy of V0.
  - **Control 3 for I is now:** a copy of V0 must not pass the amended rule, and $r_{V0} + 0.5\,y$ must pass it.
- 15:32:44: one smoke call (`run_smoke.log`). 15:32:52 to 15:33:42: the other 782 calls (`run_all.log`), with no error
  and no unreadable answer. 15:33:51: scored once (`score_probes.log`). See "Part 2 result".
- 15:35: no probe passed, so the three bare clones were deleted (1.3 GB). Their clone logs stay in
  `C:\workdir\warf\repos`.
  - **The 6,000-character cap,** as `build_context.py` applies it: a window that would pass the cap is skipped, and
    later, smaller windows are still added.

## Part 1 result (2026-12-15, `part1.py`, `part1.log`, `part1.json`; no call)

### K1 and K2: WaRF on Jev at Haiku's operating point

Pooled over Cataclysm-DDA, Blender and Krita (6,000 changes).

| Arm | Flagged | Precision | Recall | BA | Price per change |
|---|---|---|---|---|---|
| H, one Haiku 5.5 review | 2,391 | 0.765 | 0.610 | 71.2% | $0.001267 |
| B at WaRF's own threshold | 3,069 | 0.713 | 0.729 | 71.8% | $0.000138 |
| B, K1 at H's flag count | 2,376 | 0.756 | 0.599 | 70.3% | $0.000138 |
| B, K2 at H's recall | 2,390 | 0.763 | 0.608 | 70.9% | $0.000138 |
| PANEL3 at WaRF's own threshold | 3,024 | 0.719 | 0.725 | 72.1% | $0.000561 |
| PANEL3, K1 at H's flag count | 2,391 | 0.764 | 0.609 | 71.0% | $0.000561 |
| PANEL3, K2 at H's recall | 2,364 | 0.773 | 0.609 | 71.5% | $0.000561 |
| BOUNDARY plain (descriptive) | 2,336 | 0.748 | 0.583 | 69.3% | $0.000138 |

At H's operating point, WaRF on Jev matches one Haiku review but does not dominate it.
- **One-seat WaRF**, at a ninth of H's price: precision 0.763 at recall 0.608, against H's 0.765 at 0.610.
- **PANEL3**, at 44% of H's price: precision 0.773 at the same recall (+0.008).
- Every difference is within a point (descriptive, no test).
- **Why H's precision looked higher:** H's precision of 0.765 came from its stricter operating point. Moved to that
  point, WaRF on Jev has the same precision.
- **BA:** WaRF's own threshold has the highest BA (71.8% and 72.1%). H's operating point costs B 0.9 to 1.5 points
  of BA and PANEL3 0.6 to 1.1.

### K3: only-sure mode

Per project, only the top share of changes by $|m|$ is decided (for BOUNDARY plain by $|r|$). Pooled; each cell
gives flagged / precision / accuracy on the decided changes.

| Coverage (decided) | B | PANEL3 | BOUNDARY plain |
|---|---|---|---|
| 10% (600) | 249 / 0.944 / 0.932 | 280 / 0.943 / 0.947 | 146 / 0.952 / 0.933 |
| 20% (1,200) | 572 / 0.902 / 0.897 | 601 / 0.923 / 0.910 | 363 / 0.920 / 0.892 |
| 30% (1,800) | 904 / 0.869 / 0.866 | 906 / 0.882 / 0.878 | 588 / 0.910 / 0.860 |
| 50% (3,000) | 1,549 / 0.822 / 0.820 | 1,516 / 0.844 / 0.838 | 1,052 / 0.852 / 0.804 |
| 100% (6,000) | 3,069 / 0.713 / 0.718 | 3,024 / 0.719 / 0.721 | 2,336 / 0.748 / 0.693 |

- **Accuracy:** deciding only the surest changes raises accuracy steeply. PANEL3 is 91% right on its surest 20%,
  88% on 30% and 84% on 50%, against 72% on all.
- **Per arm:** at every coverage PANEL3 is the most accurate of the three. BOUNDARY plain has the highest precision
  but flags the fewest changes: its surest changes are mostly approvals.

### L: cascade

| $m$ | Sent to LOCATE and CHECKLIST | BA | Precision | Recall | Price per change |
|---|---|---|---|---|---|
| 0 (B alone) | 0% | 71.75% | 0.713 | 0.729 | $0.000138 |
| 0.25 | 15.7% | 71.48% | 0.710 | 0.727 | $0.000197 |
| 0.5 | 30.4% | 71.75% | 0.714 | 0.726 | $0.000254 |
| 0.75 | 43.9% | 71.90% | 0.716 | 0.725 | $0.000311 |
| 1.0 | 56.2% | 71.98% | 0.718 | 0.725 | $0.000360 |
| 1.25 | 65.4% | 72.05% | 0.719 | 0.725 | $0.000402 |
| 1.5 | 73.6% | 72.07% | 0.719 | 0.725 | $0.000438 |
| 2.0 | 85.3% | 72.07% | 0.719 | 0.725 | $0.000493 |
| 3.0 | 98.2% | 72.07% | 0.719 | 0.725 | $0.000550 |
| 4.5 (PANEL3) | 100% | 72.07% | 0.719 | 0.725 | $0.000561 |

- **From $m = 1.5$,** the cascade decides every one of the 6,000 changes as PANEL3 does, at 78% of PANEL3's price
  ($0.000438). Beyond a calibrated margin of 1.5, LOCATE and CHECKLIST never overturned BOUNDARY here.
- **At $m = 1.25$:** 0.02 points below PANEL3, at 72% of its price.
- **Scope:** the whole PANEL3-over-B difference (+0.3 points, not significant) comes from the changes near $\tau$.
- **Caveat:** $m = 1.5$ was read off this table, so a fresh set would have to confirm it.

## Part 2 result (2026-12-15, `run_jev.py`, `score_probes.py`, `score_probes.log`, `score_probes.json`)

**Calls:** 783 in all, 2.77 million input tokens, $0.116. R: 300 calls, $0.044. HUNK: 249 calls, $0.027. J: 234
calls, $0.046.

**Controls.**
- **Control 2, reproduction: pass.** R correlates 0.993 / 0.993 / 0.991 with V0 within class. R's AUC differs from
  V0's by +0.002 / -0.005 / -0.003. Jev today answers as the stored run did.
- **Control 3, scorer: pass.** I planted: +3.79 (needs +1.5). A copy of V0: -0.20 (must stay below +1.5). J planted:
  +0.086 (needs +0.02). J identity: 0. So the nulls below are not the scorer's.

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| I: multi-hunk changes in the sample (of the 800) | 39 (281) | 30 (191) | 33 (286) |
| I: AUC on them, V0 / R / MAX / MEAN | 0.788 / 0.792 / 0.806 / 0.796 | 0.950 / 0.950 / 0.916 / 0.923 | 0.647 / 0.627 / 0.601 / 0.635 |
| I: $\rho$ with $\lambda$, MAX / MEAN (R) | 0.83 / 0.66 (0.87) | 0.76 / 0.62 (0.96) | 0.87 / 0.68 (0.91) |
| I: rule $s\,[g - g(R)]$, MAX / MEAN | -0.14 / +0.02 | -1.47 / -1.03 | +0.45 / -0.34 |
| I: as first written, MAX / MEAN | +0.17 / +0.56 | +1.67 / +2.04 | +1.56 / +0.14 |
| J: changes with other-file code | 82 | 77 | 75 |
| J: AUC V0 to J | 0.733 to 0.740 (+0.007) | 0.850 to 0.819 (-0.031) | 0.796 to 0.800 (+0.004) |
| J: $\rho$ with V0, on the changes with J | 0.942 | 0.903 | 0.928 |
| J: `needs_other_file` defects with J, mean $p(\text{REJECT})$ V0 to J | 0.340 to 0.423 (15) | 0.524 to 0.507 (12) | 0.371 to 0.408 (10) |
| J: those defects against the clean changes, AUC V0 to J | 0.629 to 0.663 | 0.747 to 0.695 | 0.658 to 0.661 |

**I, per-hunk review: no go.**
- **The rule:** amended, MAX -0.39 and MEAN -0.45 (+1.5 needed). As first written, MAX +1.13 and MEAN +0.91, also no
  go. The amendment did not change the decision.
- **A different reading:** reading one hunk at a time is the most different Jev reading of the change itself so far.
  MEAN correlates 0.62 to 0.68 with PANEL3's evidence within class, while a second reading of the whole change
  correlates 0.87 to 0.96.
- **No better separation:** it gains a little on RocksDB (MAX AUC +0.018) and loses on DuckDB and PPSSPP (-0.01 to
  -0.05).
- **Noise:** the sample has only 30 to 39 multi-hunk changes per project. At high $\rho$ the formula is unstable: a
  second reading alone predicts $g(R)$ = +9.5 on DuckDB.

**J, other-file code inside the diff: no go.** The mean AUC gain is -0.007 (+0.02 needed).
- **Jev reads it:** code inside the diff moves Jev more than any context block did. J correlates 0.90 to 0.94 with
  V0 within class. For comparison:
  - the build rules as prose: 0.95;
  - the history block and the types block: 0.98 to 0.99;
  - probe G's callers after the function context: 0.97 to 0.98;
  - a second reading: 0.99.
- **The move carries no information:** the AUC changes by -0.031 to +0.007.
- **The defects that need another file:**
  - $p(\text{REJECT})$ rises on RocksDB (+0.08) and PPSSPP (+0.04), but not on DuckDB (-0.02);
  - their AUC against the clean changes moves +0.034 / -0.052 / +0.003.

**Reading.**
- Both probes give Jev a different view of the code: a narrower one (one hunk) and a wider one (other files'
  declarations).
- Both move its answers more than rewording or context blocks ever did, and neither adds separation.
- The declarations Jev would need for the defects that need another file do not reliably help it find them.
- The only lever with a clear effect this round is Part 1's cascade: PANEL3's decisions at 78% of its price.
