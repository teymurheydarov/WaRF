# Why Jev-based WaRF gains so little, and where the headroom is

Written 2026-11-18. Analysis of the stored answers (no Jev call in this folder) plus the record of
`../pp-set/`, `../ddb-set/`, `../rdb-set/`, `../pooled-dev/` and `../real-set/DEV.md`. Everything here is
development: the three sets have all been seen.

Scripts and logs: `headroom.py` (`headroom.log`), `strata.py` (`strata.log`), `power.py` (`power.log`),
`lint_check.py` (`lint_check.log`), `misses.py` (`misses.log`), `probe_order.py` (`probe_order.log`, the only
Jev calls here: 40). The first test of a lever proposed here is `../jev-regions/`.

## 1. One reader, asked many ways

Jev is a System One decision model: it reads a state and a typed question and returns a probability for each
option in one pass. It writes no reasoning and cannot look anything up. A WaRF seat on Jev is a question, so every
seat of a Jev panel is the same reader with the same weights; the persona changes the readout, not the reading.

Measured on the three 800-change sets (400 + 400 each, the eight stored seats with each project's context,
`headroom.log`): inside each class the seats' log-odds correlate

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| mean within-class correlation, all 8 seats | 0.85 | 0.85 | 0.80 |
| PANEL3's three seats | 0.80 | 0.80 | 0.81 |
| effective number of seats K / (1 + (K - 1) rho), all 8 | 1.15 | 1.15 | 1.21 |

(The record's 0.84-0.97 are item-score correlations over both classes, which include the label's own share.)
Eight Jev seats are worth about 1.2 independent readers.

## 2. What pooling Jev seats can reach

If the seats' log-odds are Gaussian with a shared within-class covariance S, the best linear pooling (Fisher's
discriminant) separates the classes by d'^2 = dmu' S^-1 dmu, and balanced accuracy at the equal-prior threshold is
Phi(d' / 2). Every rule WaRF has (vote, `logodds`, `learned`) is such a pooling or a coarser one. The Gaussian
model is only approximate (on RocksDB WaRF's own rule does better than the model's in-sample figure), so the rows
below are estimates, not hard bounds; the cross-validated row is an empirical check.

| balanced accuracy | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| best single seat, Gaussian | 71.3% | 77.0% | 71.2% |
| best linear pooling of all 8 seats, Gaussian, in-sample | 72.9% | 78.7% | 73.2% |
| the same pooling fitted on 9 folds, 10-fold CV | 72.2% | 77.8% | 71.1% |
| PANEL3 under WaRF's `logodds` (as tested) | 73.6% | 76.5% | 70.8% |

The eight seats together hold about 1.6-2 points more than the best single seat in the Gaussian model, and
PANEL3 already has most of it: it lies within about one point (either side) of the cross-validated pooling of all
eight, as `../pooled-dev/` found by search. The size of the gain follows from section 1: with n_eff about 1.15, a
panel separates better than its best seat by a factor of about sqrt(1.15) = 1.07 in d', worth 1-2 points of
balanced accuracy at Jev's level. PANEL3's gain over LO-ctx (five persona seats, within-class correlation 0.88,
themselves worth about one seat) is of that size on every project: +3.4 RocksDB where it was built, +1.5 DuckDB,
+1.8 PPSSPP.

## 3. The errors are Jev's own, not the panel's

PANEL3's errors (`headroom.log`, repetition 0):

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| errors (missed + false alarms) | 211 (98 + 113) | 188 (91 + 97) | 234 (115 + 119) |
| every one of the 8 seats wrong too | 45% | 51% | 43% |
| confidently wrong, distance from tau >= 2 | 80 | 89 | 84 |
| caught: defects visible from the diff | 83% | 84% | 77% |
| caught: defects needing another file | 63% | 64% | 57% |
| false alarms on clean source files | 44% | 31% | 36% |
| false alarms on clean headers | 17% | 15% | 21% |

Half the errors are made by every seat; no weighting of the seats reaches them. A sample of the confident misses
(DuckDB, PPSSPP) shows what they need: the project's types and namespaces (`int128_t` where DuckDB has
`hugeint_t`; an enum that lives in another namespace), another file (a pure virtual that breaks extensions; a map
the rest of the code still uses), the build system (an angle-bracket include the amalgamation cannot inline), a
second language's rules (a GLSL vec4 assigned to a vec3), or plain C++ a compiler rejects (`"text" + ex.what()`).
A one-pass reader of the diff does not have, or does not compute, these.

The build breaks that are visible as a pattern in the diff Jev already sees: the never-run regex lint seat of
`../pooled-dev/history/lint_seat.py` (written from RocksDB's history) fires on 37 RocksDB defects and 18 clean
changes; PANEL3 already catches 33 of those 37 defects (`lint_check.log`). Its format rule is perfectly precise
(23 defects, 0 clean) and adds 2 catches.

## 4. Information, not wording

Every Jev seat is a function of one input x (the diff, its function context, the project context). By the data
processing inequality no function of x, and so no panel of Jev seats, carries more information about the label
than x does, and in practice the seats carry what Jev extracts from x in one pass. This is why 14 ways of asking
(`../real-set/DEV.md`), seven narrow checks, paraphrases, repeats, JSON states, few-shot examples, two Jev versions
and learned weights all stayed within about +-0.02 AUC. A gain of more than a point needs one of:

1. **new information in the input** that Jev can use (another file, the old code, compiler output, history);
2. **a different reader** whose errors are not Jev's (another model family, a compiler, a test run);
3. **a view that measures Jev's own noise** and can be subtracted (a control variate).

How much a new view adds depends on two numbers, its own separation d'2 and its within-class correlation rho with
the current score: d'^2 = (d1^2 + d2^2 - 2 rho d1 d2) / (1 - rho^2) (`headroom.log`, last block; PANEL3 d1 =
1.18 / 1.52 / 1.16):

| new view | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| another Jev seat (d' 1.2, rho 0.7-0.9), in theory | +0.7 to +1.9 | +0.2 to +0.7 | +0.9 to +2.0 |
| an independent reader as weak as AUC 0.66 (d' 0.6, rho 0) | +2.4 | +1.7 | +2.4 |
| an independent reader as good as Jev (d' 1.2, rho 0) | +7.8 | +5.7 | +7.9 |
| a pure noise measure (d' 0, rho 0.5) | +3.0 | +3.4 | +2.9 |
| a pure noise measure (d' 0, rho 0.7) | +7.3 | +8.0 | +7.3 |

A weak but independent reader is worth more than any further Jev seat, and a view of Jev's own noise is worth
more still, if one exists.

## 5. What the tests can show

`power.log`: exact McNemar at alpha 0.05 on one 400 + 400 project detects a true gain of +1.5 points with 16-26%
probability, +2.5 points with 39-66%, +3 points with 54-84% (depending on how many changes the arms decide
differently, 60-120). Pooled over two projects: +1.5 points 33-54%, +2.5 points 72-95%. PANEL3's history (not
shown on DuckDB, not shown on PPSSPP, shown pooled) is what a true gain of about 1.5-2 points looks like at this
power. A lever expected to give one point or less cannot be confirmed with sets of this size and is not worth a
fresh project.

## 6. How much of the level is the file type

`strata.log`: the survival-screened clean controls are matched on added lines but not on file type, and are far
more often headers (RocksDB: 32% of clean vs 16% of defects; DuckDB 43% vs 13%; PPSSPP 37% vs 8%). The file type
alone separates the classes with AUC 0.65 / 0.69 / 0.66. Within source files every seat loses 0.01-0.04 AUC
(PANEL3 0.802 -> 0.759, 0.853 -> 0.840, 0.784 -> 0.759). The comparisons between arms are fair (both see the same
changes), but a lever that reacts to the file type gains from the set's construction, as the size seat did.
Fresh sets should match controls on file type (source / header / test) as well as added lines.

## 7. Tried today (2026-11-18)

- **Jev on the code before and after the change** (`../jev-regions/`, plan written before the calls, $0.46):
  the idea was section 4's third kind, a view of Jev's noise. It is not one: Jev's reading of the old code
  separates the classes by itself (AUC 0.67-0.71) and adds with a positive weight. As a fourth view it gives
  +0.5 / +0.7 / +0.3 points (development, 57 vs 44 changes summed, p 0.23), not promoted. It is the least
  correlated Jev view found (0.37-0.39 within class), because its input differs, and it adds what section 4
  predicts for that. About 30% of PANEL3's separation is already in Jev's reading of the old code: part of what
  Jev-based WaRF measures is how risky the changed code looks. Positive controls with synthetic views
  (`../jev-regions/positive_controls.log`) show the same scorer finding +1.1 to +2.4 points for an independent
  view of d' 0.6 and +6.6 to +7.8 for a pure noise measure, as section 4 predicts: the small real gain is real.
- **Option order** (`probe_order.py`, 20 PPSSPP changes, 40 calls): swapping APPROVE and REJECT shifts p(REJECT)
  by -0.03 on every change alike (orders correlate 0.995); there is no change-dependent bias to average out.
- **Long changes** (`misses.log`): Jev separates small changes worst (the smallest third, up to 10-17 added
  lines: AUC 0.78-0.81, BA 68-72%) and long ones best (largest third AUC 0.82-0.89); no gain to expect from
  cutting long inputs into pieces.
- **Build breaks** (`misses.log`, by the judges' wording): 157 / 52 / 42 of the 400 defects; PANEL3 misses 32% /
  40% / 31% of them, 51% / 23% / 11% of all its misses.
- **Newer Jev**: the endpoint serves jev-1.13 and jev-1.14 only (`jev-latest` = 1.14; 1.15, 1.16, 2, 2.0, pro do
  not exist; the model list shows `typesafe/jev-router` only).
- **Compiler diagnostics as Jev's input** (`../jev-build/`, after Teymur's "No, Jev only"; plan and go rule written
  before any compile): GCC 13 (MSYS2) on RocksDB's changed file before and after, 48 seeded changes. A new
  diagnostic on an added line for 3 of 12 build breaks PANEL3 misses (4 needed), 6 of 12 it catches, 0 of 12 other
  defects, 0 of 12 clean changes: **no go**. The compiler sees the breaks Jev already sees; the ones Jev misses are
  mostly other configurations (32-bit, MSVC, clang, old GCC, Linux-only format types). With the probe's three
  rule flaws fixed (a header compiled alone, gtest's template warnings, an empty jni.h stub) about a third of the
  missed breaks would show, about +2 points on RocksDB and under +1 elsewhere.
- **Both input-diverse views together** (`../jev-combined/`, plan before the RocksDB calls, $0.38): PANEL3 with
  LOCATE shown the commit context, plus Jev's reading of the old code (learned weight): -0.4 / +1.3 / +0.9 points
  (RocksDB / DuckDB / PPSSPP), 72 vs 56 changes summed, p 0.19: **not promoted**. The commit context hurts LOCATE
  on RocksDB (16 vs 24), whose commits are large.
- **The changed file's history in Jev's input** (`../jev-history/`, 2026-11-19, the WaRF session's idea, plan and
  rules before any call, $1.56): history alone separates the stored sets (AUC 0.730 / 0.649 / 0.752) partly by
  construction, so the lever was judged on 253 / 303 / 251 pairs matched on history (there AUC 0.50). PANEL3
  with a history block: +0.1 / -0.5 / +0.4 points, 23 vs 24 changes summed, p 1.0: **not promoted**; on all 800
  changes -1.1 / -0.4 / +0.6. Jev hardly reads the block: its answers with and without it correlate 0.980-0.988
  within class, and the block shifts p(REJECT) by the same -0.01 to -0.03 whatever the history says. A positive
  control finds +4.2 to +5.9 points on the same matched changes.
- **The form of what Jev reads** (`../jev-forms/`, 2026-11-19, after Teymur's "Try different way"; every probe
  with its go rule before its calls, $0.57 in all). Prose context barely moves Jev (RocksDB, with/without build
  rules 0.952 within class). No go for: four rewrites that keep the meaning (they correlate 0.95-0.97 with the
  original, averaging predicts +0.3); a placebo edit of the old lines (+1.3 predicted, +1.5 needed); the
  project's types as code in the context (AUC +0.004); the reversed diff alone (+1.2 predicted); code elsewhere
  that uses the changed names, inside the input (AUC -0.003). **Jev reacts to which code lines appear in the
  diff, not to the change's direction** (undoing a defective change still looks defective, AUC 0.61-0.78), and
  hardly to anything around them. Together, PANEL3 + Jev's readings of the old code and of the reversed diff
  (MULTI, learned weights): +0.3 / +1.9 / +1.0, not promoted (+1.5 needed), but ahead on all three projects,
  92 vs 57 changes summed (p 0.005, development), and ahead within file types and on history-matched pairs.

## 8. Suggestions, ranked by what a fresh test could show

Expected effects are for one 400 + 400 project; the test that settles each is the fresh-set protocol of
`../pp-set/` (preregistration before any data, balanced accuracy, exact McNemar, a claim only after a fresh
project), after development on the three stored sets with a promotion rule as `../jev-regions/`.

| # | Suggestion | Expected effect | Cost | What settles it |
|---|---|---|---|---|
| 1 | **A seat on a second model family** (ADR 0002's "second family"; SPECIFICATION 3.1.2 asks for two families). A cheap text model through the same OpenRouter endpoint, as a fourth seat next to PANEL3. **Declined by Teymur on 2026-11-18 ("No, Jev only"), even for models lighter than Jev.** | If its errors are independent of Jev's: +1.7 to +2.4 (as weak as AUC 0.66) up to +5.7 to +7.9 (as good as Jev), section 4. The only lever with a theoretical reason to reach the +2.5 points a fresh project can detect. | About 3.4 M input tokens per seat per 800 changes (`../pp-set/` run), $1-4 per set at $0.3-1 per million; development needs no new judging. | Development: its within-class correlation with PANEL3 and PANEL3+X on the three stored sets; then one fresh project, PANEL3+X vs PANEL3. |
| 2 | **A build seat** (ADR 0002's "build"): compile the file before and after the change with the project's warning flags; a diagnostic that is new and points at an added line is a REJECT. | Errors independent of Jev's, on the class it misses most where builds are strict. Upper bound if it caught every build-break miss: +6.3 / +2.6 / +1.6 points (RocksDB / DuckDB / PPSSPP); realistic about half. | High: a checkout per change, include paths and defines per project, MinGW against the projects' own platforms; days of work. | Probed as Jev's input (`../jev-build/`): no go, GCC on MinGW sees 3 of 12 missed breaks; about +2 on RocksDB at best. **Ruled out by Teymur on 2026-11-19** for voters and for Jev's input: a plain review gets no tools, so the comparison would be unfair. |
| 3 | **Fresh sets matched on file type** as well as added lines (source / header / test). | None on Jev; removes a separation worth AUC 0.65-0.69 by itself (section 6), so later gains are not set artefacts. | Larger clean pools for header-poor bins; no extra judging. | Build the next fresh set this way. |
| 4 | **The old code as a fourth Jev view** (`../jev-regions/`), also together with 5 (`../jev-combined/`). | +0.3 to +0.7 alone; with 5: -0.4 / +1.3 / +0.9 (development). | 2 calls per change, about $0.15 per 800. | Not testable at this scale (power below 15% for +0.5); keep, do not spend a fresh project on it. |
| 5 | **LOCATE with the commit context** (`../pooled-dev/commit-context/`, exploratory; RocksDB added in `../jev-combined/`). | About +0.5 on DuckDB and PPSSPP (32 vs 22); -0.8 on RocksDB (16 vs 24): it depends on the project. | Already in WaRF (`--commit-context`, opt-in). | Same: below what these tests detect. |
| 6 | **Concrete alternatives as LOCATE's options** (speculative): instead of bare lines, candidate faults built from the added lines (a neighbouring variable, a flipped comparison, +-1), so Jev chooses among explicit alternatives, the kind of question it answers best. | Small: it targets the "X used instead of Y" kind, and PANEL3 misses only 6 / 9 / 21 such diff-visible defects (`misses.log`); catching every one without a new false alarm would add +0.8 / +1.1 / +2.6 points. | A mutation generator for C++ lines, about a day; calls as LOCATE. | Development on PPSSPP first (the largest share), with a promotion rule; likely below what a fresh test detects. |
| 6b | **The changed file's history in Jev's input** (`../jev-history/`). | +0.1 / -0.5 / +0.4 on history-matched changes (not promoted); Jev barely reads it (answers correlate 0.98-0.99 with and without). | $1.56 for 2,400 changes. | Settled in development. |
| 6c | **MULTI: PANEL3 + Jev's readings of the old code and of the reversed diff** (`../jev-forms/` H). | +0.3 / +1.9 / +1.0 in development; 92 vs 57 summed (p 0.005, optimistic: views chosen on these sets). | About $0.001 per change. | A large fresh test: 2-3 projects of 1,000 + 1,000 (power 48-93% for +1 point, `../jev-forms/power2.log`), about 95-105 judge batches per project. Needs Teymur's go-ahead. |
| 7 | **Stop Jev-only wording, seat and pooling levers.** | At most about one point left in all eight seats plus both code readings (section 2, `../jev-regions/addendum.log`). | | Already settled by the bound and the record. |

Suggestions 1 and 2 add a reader that is not Jev. Teymur declined 1 on 2026-11-18 ("No, Jev only"); 2 was then
probed only as Jev's input (no go). Everything left inside Jev is in rows 4-7: about +0.6 points on average in
development with both input-diverse views together, below what a fresh project can detect.

Fairness rules (Teymur, 2026-11-19, through the WaRF session): no tools of any kind; code from other files of
the repository is fair input when every reviewer of a comparison gets it, each panel arm and any single-model
baseline alike ("Yes, for all reviewers").
