# The form of what Jev reads: probes with go rules (development)

Written 2026-11-19 before any number of this folder was computed and before any call. Teymur (2026-11-19, after the
history result): "Try different way. I'm not buying that improving WaRF further is not possible. Keep trying".
Jev is the only model; tools as separate voters wait for his answer. The WaRF session proposed five directions;
this folder takes four of them. Its fifth part, declarations of the symbols the added lines use, is already
covered on RocksDB (`../pooled-dev/decl/`, `../pooled-dev/cross-project/`: no gain as context, about +0.3 as a
fourth seat) and is not repeated. Every probe below has its rule fixed here; a probe that passes gets its own
full plan before its full run.

## A. Power of larger fresh tests (`power2.py`, no calls)

The exact McNemar power of `../jev-headroom/power.py` for 400 + 400 and 1,000 + 1,000 changes per project, one to
four projects pooled, true gains of 0.5 to 2 points, and changes decided differently by 5% or 10% of all changes
(the levers of `../jev-regions/` and `../jev-combined/` moved 4-6%, PANEL3 against LO-ctx 6-10%). Next to it the
judging that 1,000 defects per project would take, at the rates of `../ddb-set/` and `../pp-set/`.

## B. Does the prose project context move Jev? (`context_check.py`, no calls)

`../pooled-dev/context/answers.jsonl` holds one jev-1.14 verdict per RocksDB change without and with the build
rules as context (states `plain`, `ctx`). Measured: the within-class correlation of the two log-odds, the mean shift
of p(REJECT), and the AUCs. **Rule:** if the within-class correlation is at least 0.95, the prose context barely
moves Jev, as the history block did (0.98), and probe E runs.

## The probe sample (C, D, E)

From each of RocksDB, DuckDB and PPSSPP, 50 defects and 50 clean changes (random.Random(20261119) on the sorted
ids): 300 changes. The seat is BOUNDARY (jev-1.13, the verdict question, PANEL3's verdict seat), with each
project's context exactly as its stored run. Its stored answer on the unchanged input is V0.

## C. Rewrites that keep the meaning (`variants.py`, `run_probe.py`)

Four rewrites of WaRF's input (the diff and its function context), each keeping what the code does:
- **V1 context 10:** each hunk's context cut to at most 10 lines on each side of a change (hunks split and their
  headers recomputed); the function context unchanged;
- **V2 hunks reversed:** the hunks in reverse order;
- **V3 no comments, plain spacing:** comments removed (`//` to the end of the line and `/* ... */`, outside string
  and character literals), tabs replaced by four spaces, trailing spaces removed; lines left empty by this are
  dropped from the hunks and the headers recomputed;
- **V4 locals renamed:** names declared as locals in the input (a type, then the name, then `=`, `;`, `(`, `{`,
  `[` or `:` in a declaration at the start of a statement) get the suffix `_v` everywhere in the input, unless
  the name is also used after `.`, `->` or `::`.
Measured per project, from V0-V4: each variant's AUC, the within-class correlation of every pair, and its mean rho.
**Go rule:** averaging the five variants is predicted to add at least +1.5 points to PANEL3 on average over the
three projects, by d' sqrt(K / (1 + (K - 1) rho)) with K = 5, d' = PANEL3's Fisher separation of each project
(`../jev-headroom/headroom.log`: 1.176 / 1.523 / 1.162) and rho = that project's mean pairwise correlation;
**and** no variant's AUC is more than 0.03 below V0's on average (a rewrite must keep the information).

## D. A placebo view (`variants.py`, `run_probe.py`)

The same diff shape at the same place without the change: each hunk keeps its context; its removed lines are shown
removed and added back as V4 renames them (locals suffixed `_v`, spacing normalised); a hunk with no removed line
shows up to three context lines after its insertion point removed and added back the same way. A line whose
rewrite equals it stays context. A change whose placebo has no changed line has no placebo (counted).
Measured: the placebo's d' and AUC, and its within-class correlation rho with V0 and with PANEL3's pooled evidence.
**Go rule (`../jev-headroom/` section 4):** the predicted gain of PANEL3 + placebo, d'^2 = (d1^2 + d2^2 -
2 rho d1 d2) / (1 - rho^2) with d1 = PANEL3's Fisher d', d2 the placebo's d' and rho its correlation with PANEL3's
evidence, is at least +1.5 points on average over the three projects.

## E. The project's types as code (`code_context.py`, `run_probe.py`), only if B says so

Per project, the project headers #included most often in the 800 stored inputs, top ten; from them, at the
project's current main branch, the declaration lines (typedef, using X =, enum, struct, class and #define names,
with their one-line bodies) up to 4,000 characters, as a code block. BOUNDARY gets it after the prose context.
**Go rule:** BOUNDARY's AUC with it is at least +0.02 above V0's on average over the three projects.

## Costs and stops

About 2,000 BOUNDARY calls in all, about $0.35. On HTTP 402 the runs stop and the stop is reported.

## Status and results

- **A (2026-11-19, `power2.py`, `power2.log`):** with 1,000 + 1,000 changes per project and 5% of the changes
  decided differently, a true +1.0-point gain is detected with 46% power on one project, 79% on two, 93% on three
  (10% discordant: 26 / 48 / 68%); +1.5 points with 83% on one project. At 400 + 400 the same +1.0 needs four
  projects for 72% (5% discordant). At the rates of DuckDB and PPSSPP, 1,000 test defects take about 2,700-3,100
  judged candidates per project: 66-77 judge-A and 27-28 judge-B batches, about twice each earlier fresh set.
- **B (2026-11-19, `context_check.py`, `context_check.log`):** on RocksDB, jev-1.14's verdict without and with the
  build rules correlates 0.952 within class (defective 0.952, clean 0.952); the context shifts p(REJECT) by +0.026
  and AUC from 0.740 to 0.758. Rule met (>= 0.95): the prose context barely moves Jev; probe E runs.
- 2026-11-19: `variants.py` self-checks pass; `sample.py`: every rewritten diff parses; the rewrites apply to V1
  90 / 87 / 91, V2 39 / 30 / 33, V3 99 / 99 / 100, V4 94 / 81 / 88 and PLACEBO 45 / 80 / 83 of the 100 changes per
  project (RocksDB / DuckDB / PPSSPP). `code_context.py` (`code_context.log`): blocks of 3,942 / 3,986 / 3,907
  characters from each project's ten most included headers (DuckDB's is mostly forward declarations of
  `client_context.hpp`; its type aliases sit in a header outside the ten).

## Result of probes C, D, E (2026-11-19, `run_probe.py`, `score_probe.py`, `score_probe.log`; 1,439 calls, $0.22)

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| C: mean within-class rho of V0-V4 | 0.967 | 0.972 | 0.945 |
| C: predicted PANEL3 gain from averaging them | +0.3 | +0.3 | +0.4 |
| D: placebo changes / AUC / d' | 45 / 0.619 / 0.436 | 80 / 0.603 / 0.355 | 83 / 0.635 / 0.420 |
| D: within-class rho with PANEL3's evidence | -0.22 | 0.37 | 0.17 |
| D: predicted gain | +3.2 | +0.2 | +0.4 |
| E: AUC V0 -> with the types as code | 0.733 -> 0.731 | 0.850 -> 0.845 | 0.796 -> 0.814 |
| E: within-class rho with V0 | 0.986 | 0.985 | 0.982 |

- **C: no go** (+0.3 predicted, +1.5 needed). Rewrites that keep the meaning move Jev as little as paraphrases do
  (0.92-0.99 for every pair); averaging them has nothing to cancel. They keep the information (AUC drop +0.001).
- **D: no go** (+1.3 on average, +1.5 needed). RocksDB's +3.2 rests on 45 changes and a negative correlation
  (-0.22) that DuckDB and PPSSPP do not show (0.37, 0.17); there the placebo is another weak view of the region
  (AUC 0.60-0.64), as the old code was.
- **E: no go** (+0.004 AUC, +0.02 needed). Code in the context block moves Jev no more than prose: 0.98-0.99.
- Reading: Jev reads the diff under review. Context blocks, prose or code, barely move it (B, E, and the history
  block); rewrites of the diff barely move it (C); only other code put under review (old code, placebo) gives a
  partly independent reading, and that reading is mostly about the region.

## F. The same diff reversed (added 2026-11-19 after C, D, E, before any call of it)

The reversed diff (every `+` line removed and every `-` line added: the change undone) shares everything with the
change (the lines, the place, the size, the format) except its direction. If Jev's errors come from the region and
the diff's shape, the reversed view shares them, while what the change does to the code flips: a defect added
becomes a defect removed. Its separation d' may then be small or of the opposite sign at a high correlation, the
case in which section 4 of `../jev-headroom/` predicts a large gain.
- Construction (`variants.reverse`): tags `+`/`-` swapped, hunk headers' old and new ranges swapped, the file
  header's `---`/`+++` lines and new/deleted file mode swapped. WaRF's function context is post-change, so it would
  show the change in the reversed view; both views of this probe are therefore asked without it: FWD (the stored
  diff without its function context) and REV (its reverse), BOUNDARY as above, on the 300 sample changes.
- Measured: d' and AUC of FWD and REV, their within-class correlation, and REV's within-class correlation with
  PANEL3's evidence. **Go rule:** the predicted gain of PANEL3 + REV by section 4's formula (d1 = PANEL3's Fisher
  d', d2 = REV's d' with its sign, rho = REV's correlation with PANEL3's evidence) is at least +1.5 points on
  average over the three projects. Then the full lever gets its own plan.
- 600 calls, about $0.10.

## Result of probe F (2026-11-19, `score_reverse.py`, `score_reverse.log`; 600 calls, $0.07)

| | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| FWD (the diff, no function context): AUC / d' | 0.751 / 0.949 | 0.878 / 1.684 | 0.799 / 1.195 |
| REV (the change undone): AUC / d' | 0.613 / +0.472 | 0.784 / +1.059 | 0.734 / +0.874 |
| within-class rho FWD-REV; REV-PANEL3 evidence | 0.45; 0.39 | 0.50; 0.51 | 0.32; 0.17 |
| predicted gain of PANEL3 + REV | +0.0 | +0.5 | +3.1 |

- **No go** (+1.2 on average, +1.5 needed).
- **Jev does not read the change's direction.** Undoing a defective change (the defect removed) still looks
  defective to Jev: REV separates the classes in the same direction as the change (AUC 0.61-0.78). Jev reacts to
  which code appears in the diff, added or removed. REV is therefore another partly independent reading of the same
  lines (0.32-0.50 with FWD), not a control.
- Exploratory, after F (`explore_views.py`, `explore_views.log`, 300 changes, in-sample Fisher, rough): PANEL3 +
  Jev's reading of the old code + REV: +1.0 / +0.5 / +2.5 points over PANEL3 (OLD and REV correlate 0.31-0.37).
  Even in-sample below +1.5 on average, so REV is not run on all 2,400 changes.

## G. Code elsewhere that uses what the change touches, inside the input (added 2026-11-19, before any call of it)

B and E: Jev barely reads a context block, prose or code. WaRF's own function context, appended to the input after
its separator, is read (without it, AUC fell 0.855 -> 0.801 on G+Smo, `../real-set/DEV.md`). So G puts the other
code there, in the same form, as WaRF's function context does.
- Names the change touches: identifiers on removed lines that are not on added lines, and the names of functions
  declared or defined on changed lines (`name(` after a type or `Class::` at a declaration's start); C++ keywords and
  names shorter than 4 characters left out; at most 8 names.
- `git grep -n -w -C 2` for them at the change's commit, in the project's C/C++ files other than the changed one
  (full clones, deleted afterwards); up to 8 hits from distinct files, nearest to the changed file's directory
  first; up to 3,000 characters.
- Appended to the stored input after its function context, as `# Code elsewhere in the project that uses names
  this change touches (unchanged, at this commit)` with the hits as `path:line` blocks. A change with no hit keeps
  its stored answer (counted).
- **Go rule (as E):** BOUNDARY's AUC with it is at least +0.02 above V0's on average over the three projects.
- 300 calls at most, about $0.06.

## Result of probe G (2026-11-19, `callers.py`, `callers.log`, `score_g.py`, `score_g.log`; 242 calls, $0.04)

Code elsewhere was found for 86 / 81 / 75 of the 100 sample changes per project. BOUNDARY's AUC: RocksDB 0.733 ->
0.744, DuckDB 0.850 -> 0.825, PPSSPP 0.796 -> 0.800; mean -0.003. **No go** (+0.02 needed). Even inside the input,
other code barely moves Jev: within-class correlation with V0 0.967-0.977 on the changes that have it.

## H. All partly independent readings together (added 2026-11-19 after G, before any call of it; development)

Direction 4 of the WaRF session: the small views may add up to a point or more. The two Jev readings of code other
than the diff under review that correlate least with PANEL3 are Jev's reading of the old code (`../jev-regions/`,
all 2,400 changes stored) and of the reversed diff (probe F, 300 changes so far).
- Calls: BOUNDARY on REV (the reversed diff, as in F) for the remaining 2,100 changes of the three stored sets,
  about $0.30.
- Arms (10-fold within each set, seed 300 + repetition, 5 repetitions, as `../jev-combined/`): PANEL3; **MULTI**,
  logistic regression on [PANEL3's pooled evidence, r_old, r_rev] fitted on the nine training folds (WaRF's
  `fit_logistic`, prior sd 1; a new file's r_old the training folds' mean), decided at tau; PANEL3+REV the same
  without r_old (secondary).
- **Promotion rule (as before):** MULTI's 5-repetition mean above PANEL3's on all three projects and the gain at
  least 1.5 points on average. If it passes, a large fresh test (A: 2-3 projects of 1,000 + 1,000) is proposed to
  Teymur with its judging cost; nothing is mined or judged without his go-ahead.

## Result of H (2026-11-19, `run_rev_all.py`, `score_multi.py`, `score_multi.log`, `score_multi.json`; 2,100 calls, $0.24)

| balanced accuracy, mean of 5 (rep. 0) | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|
| PANEL3 | 73.6% (73.6) | 76.6% (76.5) | 70.8% (70.8) |
| PANEL3+REV | 74.0% (73.9) | 78.1% (78.2) | 71.9% (72.0) |
| MULTI (PANEL3 + old code + reversed diff) | 73.9% (74.6) | 78.5% (78.6) | 71.8% (72.0) |
| MULTI vs PANEL3, rep. 0 | 26 vs 18 | 30 vs 13 | 36 vs 26 |
| MULTI weights: PANEL3 / r_old / r_rev | +0.35 / +0.19 / +0.06 | +0.32 / +0.09 / +0.28 | +0.33 / +0.09 / +0.23 |

- **Promotion rule: not promoted.** +0.3 / +1.9 / +1.0 points, +1.07 on average (+1.5 needed).
- Summed over the 2,400 changes MULTI is right on 92 that PANEL3 gets wrong and wrong on 57 it gets right (exact
  McNemar p 0.005); PANEL3+REV 82 vs 56 (p 0.033). These are development sets, and the two views were chosen on
  them, so the p is optimistic; it is the first Jev-only combination ahead on all three projects at once.
- After the result (`multi_strata.py`, `multi_strata.log`): the gain is not the file type's or the history's.
  Summed over the projects MULTI stays ahead within source files (55 vs 36), headers (23 vs 13), test files (11 vs
  6), and on the history-matched pairs of `../jev-history/` (58 vs 42). Within single projects the balanced accuracy
  in a stratum moves either way (RocksDB source -0.8, DuckDB source +2.1, PPSSPP headers -2.3 on 30 defects).
- What a confirmation would take (A): a true gain of about +1 point needs two or three fresh projects of 1,000 +
  1,000 changes (power 48-79% or 68-93%, by how many changes the arms decide differently), about 95-105 judge
  batches per project; MULTI's Jev calls about $0.0011 per change. Not started: it needs Teymur's go-ahead.
- 2026-11-19: the three bare clones were deleted (repos folder empty).

## Fairness (2026-11-19)

Teymur's rulings, through the WaRF session: no tools; code from other files is fair when every reviewer of a
comparison gets it. B-H use no tool. MULTI's two extra readings (the old code and the reversed diff) are derived
from the change itself, so any reviewer of the change has them. G (callers' code inside the input) and the
record's DECL seat (`../pooled-dev/cross-project/run_decl_seat.py`, declarations inside the input as "Related
code from the same revision": AUC 0.762 against DEFAULT's 0.765 on RocksDB, about +0.3 as a fourth seat) already
cover the cross-file inputs in the form Jev reads; neither is repeated.
