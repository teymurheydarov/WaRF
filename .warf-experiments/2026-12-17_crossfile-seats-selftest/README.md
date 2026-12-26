# Other-file evidence seats and a planted-defect self-test: two Jev probes (2026-12-17)

**Preregistration**, written 2026-12-17 at 13:54 (times from `date` and file times), before any Jev call.
- **Approval:** Teymur approved both probes ("Yes, run both"), relayed by the WaRF session.
- **Design:** the two 🟠 probes of `../2026-12-17_independent-faults/README.md`, which also gives the metrics (§1)
  and the seat design (§3.2).
- **Before this text:** the inputs were built (`build_a.py`, `build_b.py`) and the go rules dry-run on synthetic
  answers (`score.py --dry`). None of this made a call.

## Rules (from the WaRF session's message)

- Jev is the only model.
- No compiler, build, tests or static analysis, as a voter or as an input.
- Code from other files only if every compared reviewer gets it. Here ONE gets everything USE and DEF get.
- Nothing written to the repo's `.warf/`; `WARF_HOME` is a temporary folder.
- Commit nothing.
- No credit top-up: stop on HTTP 402 and report.
- Run exactly the arms below.
- Run a positive control before reporting any null.
- Dry-run every go rule with the view set to V0.
- Budget about \$0.15-0.30; stop and report if the round would pass \$0.40.

## Probe A: other-file evidence seats without the diff anchor

**Sample:** the 300-change probe sample of `../jev-forms/` (RocksDB, DuckDB, PPSSPP; 50 defective and 50 clean
each). It reuses:
- V0, BOUNDARY's stored answer;
- PANEL3's stored seats;
- the judges' `needs_other_file` labels.

**Retrieval, reused as stored.** No lookup is redone, so this round needs no clone.
- **Use sites:** `../jev-forms/callers.jsonl` (`callers.py`, 2026-11-19).
  - Lookup: `git grep -w -C 2` at the change's commit for the names the change touches. These are the names on
    removed lines that the added lines no longer use, and the functions declared, defined or called at a line
    start on changed lines.
  - Limits: up to 8 hits from distinct files, at most 3,000 characters.
- **Definitions:** `../2026-12-15_jev-exploration/inputs.jsonl`, field `J_text` (`build_inputs.py`, 2026-12-15).
  - Content: the declarations and definitions, in other files at the parent commit, of the functions and types the
    added lines use.
  - Lookup and limits: plain text, at most 6,000 characters.

**Arms** (`build_a.py`, `a_inputs.jsonl`). Each is asked with BOUNDARY's persona and model (jev-1.13), the
project's stored context and WaRF's message for a decision seat. The separator is WaRF's function-context separator.

| Arm | Input | Label | Exists when |
|---|---|---|---|
| USE | the changed functions' new signatures, then the use sites; no other part of the diff | "Code under review" | use sites were found |
| DEF | the added lines, then the definitions; no surrounding diff, no function context | "Code under review" | definitions were found |
| ONE | the stored input as V0 (diff and function context), then the same definitions block, then the same use-site block | "Patch under review (unified diff)", as V0 | either was found; otherwise ONE keeps V0, with no call |

- **USE's first part:** `# The change edits <path>.` and, where found, the signatures. They are taken from the
  diff's new side (the code after the change):
  - every added line that declares or defines a function;
  - for every changed line, the header of the function it sits in. That is the nearest earlier new-side line of
    its hunk that starts a function or a test macro (`TEST_F`, ...) and is indented less. If there is none, git's
    hunk-header text, when it starts one.
  - Each signature runs until its parameter list closes. Duplicates are dropped.
- **DEF's first part:** `# Lines this change adds to <path>`, then the added lines, with `// ...` between runs that
  are not adjacent.
- **Labels:** "Code under review" is WaRF's label for code that is not a diff. The NEW and OLD views used it too.

| Project | USE (with a signature) | DEF | both | ONE calls | ONE keeps V0 |
|---|---|---|---|---|---|
| RocksDB | 86 (83) | 82 | 76 | 92 | 8 |
| DuckDB | 81 (80) | 77 | 69 | 89 | 11 |
| PPSSPP | 75 (75) | 75 | 61 | 89 | 11 |

**Decisions** (`score.py`):
- **A seat decides** by its out-of-fold Platt evidence against $\tau$ (APPROVE iff evidence $\ge \tau$).
- **PANEL3's seats** use the 800 development changes: repetition 0, 10 folds, seed 300.
- **USE, DEF and ONE** are fitted per project on the sample changes of the other nine folds of the same split, about
  90 changes per fit.
- **The floor:** changes on which all three PANEL3 seats are wrong. "All right": none of them is wrong.
- **On the sample:** the floor has 49 changes (26 misses, 23 false alarms), 15 of them `needs_other_file` defects.
  176 changes are all right.

**Measures, per project and pooled:**
- each arm's AUC and $d'$ on its own changes;
- the within-class correlation with V0 and with $\lambda$ (PANEL3's out-of-fold evidence sum);
- the rescue rate $P(\text{arm right} \mid \text{floor})$, overall and on the `needs_other_file` defects of the floor,
  among floor changes where the arm has a seat (as `view_overlap.py` counts), with the no-seat count;
- the damage rate $P(\text{arm wrong} \mid \text{all right})$;
- Brown and Kuncheva's good and bad diversity of the majority of BOUNDARY, USE and DEF. They are computed on the
  changes with both seats, against the persona triple on the same changes, with the all-three-wrong rate against
  the product;
- the panel $E = \lambda - w \cdot \text{cover}$:
  - $\text{cover}$ is the larger REJECT evidence (minus the Platt evidence) of USE and DEF, of whichever is present,
    and 0 with neither;
  - $w \ge 0$ is fitted by maximum likelihood with $\lambda - \tau$ as an offset, on the training folds pooled over
    the projects, in each of the 10 folds;
  - E approves iff $\lambda - w \cdot \text{cover} \ge \tau$;
- E against ONE and against PANEL3: balanced accuracy over the 300 changes, and exact McNemar.

**Go rule (from the WaRF session, fixed before any call):** the pooled rescue rate of USE or DEF on the PANEL3
floor is at least 0.30, with its 95% interval excluding 0.10 (Clopper-Pearson), and E's balanced accuracy is not
below ONE's. On a go, the full plan goes to Teymur before any larger run.

**Dry runs (13:47-13:53, no call; `dry.log`):**

| USE and DEF set to | Rule as written | Amended rule (below) |
|---|---|---|
| V0, with ONE := V0 (the required dry run) | no go (rescue 0/39 and 1/34) | no go |
| pure noise, $N(0, 1)$, 100 draws | **passes in 98 of 100** | passes in 1 of 100 |
| an informative, independent seat: $N(0,1) + 0.37\,y$ (AUC about 0.70), 100 draws | passes in 100 of 100 | passes in 100 of 100 |

**Amendment (13:54, before any call): the seat must also carry information.**
- **The flaw:** the rule as written passes a seat that reads nothing.
  - The floor is about half misses and half false alarms, so a random seat is right on about half of it (rescue
    about 0.5).
  - E contains PANEL3, which is above V0 on this sample (73.0% vs 71.7%), so E is not below ONE whatever the cover
    term holds.
- **The fix:** the seat that meets the rescue clause must also have an AUC of at least 0.60, as the mean of its three
  per-project AUCs on its own changes.
  - This is the risk the review names for these seats: "without the diff, Jev may see too little, so $d \approx 0$".
  - 0.60 is probe B's AUROC bar.
- **Both verdicts are reported;** the amended one decides.

## Probe B: planted-defect self-test for confident APPROVE

**The slice** (`build_b.py`, `b_inputs.jsonl`): per project, the surest 30% of BOUNDARY's APPROVE decisions among the
800 development changes.
- **Order:** by out-of-fold margin (Platt evidence minus $\tau$, repetition 0), largest first, ties by id.
- **Error:** a change in the slice is wrong exactly when it is defective (a miss).

| Project | APPROVE | slice | misses | no applicable operator | operator 1 | operator 2 | operator 3 |
|---|---|---|---|---|---|---|---|
| RocksDB | 395 | 118 | 20 | 79 | 15 | 24 | 0 |
| DuckDB | 384 | 115 | 7 | 86 | 9 | 20 | 0 |
| PPSSPP | 406 | 122 | 19 | 88 | 14 | 20 | 0 |
| all | 1,185 | 355 | 46 | 253 | 38 | 64 | 0 |

**The mutant:** one per change, in one added code line. Comments, strings, preprocessor lines and debug-only
assertions (`assert`, `D_ASSERT`, `DCHECK`, ...) do not count. It uses the first operator that applies anywhere in
the change:
1. **A flipped comparison:** `==`, `!=`, `<=`, `>=`, and `<`, `>` with a space on both sides. Negated: `<` to `>=`,
   `>` to `<=`, `==` to `!=`, and back.
2. **An off-by-one in a bound or index:**
   - a subscript `x[e]` becomes `x[e + 1]`;
   - a decimal integer literal becomes literal + 1, for example `i - 1` to `i - 2`, `Flush(0)` to `Flush(1)`,
     `= 5000` to `= 5001`.
   - Excluded: an array declaration's size and a pure virtual's `= 0`.
3. **A removed null or bounds check:** an added guard `if (c) return | throw | continue | break ...;` is deleted,
   whether on one line or as `if (c) {`, statement, `}`. The condition must test a pointer or flag (`!x`,
   `nullptr`, `NULL`) or a size (`empty()`, `size()`, `length()`). The hunk headers are adjusted.

Further construction rules:
- **Seed:** the line, and the site within it, are drawn with `random.Random("20261217:<id>")`.
- **Consistency:** where the mutated line also appears in WaRF's function context (the code after the change), it
  is changed there too, so that the input stays one consistent change. That was so for 29 mutants; 70 have no copy
  there. On 3 the copy is ambiguous and was left unchanged.
- **Control:** every mutant parses and differs from the stored input only in the mutated line, its copy, and (for
  operator 3) the hunk headers. This is asserted for every change.
- **Coverage:** 253 of the 355 changes have no applicable operator. 48 of them add no code line at all. The rest add
  tests, declarations, overrides, includes or license text without a comparison or a number.

**Operator 2 read broadly.**
- **Why:** with only subscripts and literals after a binary `+` or `-` as "a bound or index", 50 changes would get a
  mutant, 10 of them misses. That is too few for the test.
- **What the broad reading adds:** every decimal integer literal, read as a size, count, index or limit. It gives
  102 mutants with 20 misses.
- **Record:** each change records whether the narrow reading would have applied (field `narrow`). The narrow subset
  is reported as well, as a description.

**Reading check of 20 mutants** (drawn with `random.Random(20261217)`, read between 13:41 and 13:44):
- **Changes behaviour: 18.**
  - Flipped loop bounds (`i < 2` to `i >= 2`) and flipped test checks (`REQUIRE(... ==` to `!=`).
  - `== FramePart::LEFT` to `!=`.
  - `union_sets[i]` to `union_sets[i + 1]`.
  - Enum values that now collide (`OFF = 0` to `1`, `GEDBG_STATE = 7` to `8`).
  - A default argument `tn = 0` to `1` that walks a null array.
  - A wrong power-of-ten table entry, `CHECK_COLUMN(result, 3` to `4`, `FilesPerLevel(0)` to `(1)`, `XLEN = 64` to
    `65`.
- **Close to equivalent: 2.** Both are operator-2 literals outside the narrow reading:
  - the sequence number of the limit key in a `Shorten()` test, where the user keys decide the result;
  - `kDefaultStackBufferSize = 5000` to `5001`.

**Arm MUT:** BOUNDARY on the mutated input, with everything else as for V0 (label, context, persona, model).

**The measures:**
- $\Delta = $ REJECT log-odds(mutant) $-$ REJECT log-odds(V0), both from the clamped two-decimal readout (WaRF's
  `r_of`), against V0's stored answer;
- the AUROC of $-\Delta$ for misses in the slice;
- a likelihood-ratio test of error $\sim |\text{margin}| + \Delta$ against error $\sim |\text{margin}|$ (logistic,
  pooled);
- the miss rate where $\Delta$ is below its median, against at or above it.

Descriptive only:
- per-project AUROCs;
- the narrow subset;
- the same test with project indicators in both models;
- the planted control on top of the measured $\Delta$.

**Go rule (from the WaRF session):** LR $p < 0.05$ and AUROC $\ge 0.60$.

**Positive control (from the WaRF session):** a planted mutant must pass, and a copy of V0 must not.
- **The planted mutant:** "V0 plus 0.5 times the error indicator", read in WaRF's approve log-odds $r$ as in the
  2026-12-15 control $V0 + 0.5\,y$: $r_{\text{mut}} = r_{V0} + 0.5\,e$, so $\Delta = -0.5$ on the misses.
- **Why that reading:** with the opposite sign the planted mutant would point away from the hypothesis and could
  not pass.

**Dry runs** (no call; `dry.log`):

| Mutant answer | Result |
|---|---|
| a copy of V0 (the required dry run) | AUROC 0.500, LR 0, no go |
| planted: $\Delta = -0.5\,e$ | AUROC 1.000, $p < 10^{-19}$, go |
| noise: $\Delta \sim N(1, 1)$ | passes in 3 of 100 draws |
| planted amid noise: $\Delta \sim N(1, 1) - 0.5\,e$ | passes in 55 of 100 draws |
| planted amid noise: $\Delta \sim N(1, 1) - 1.0\,e$ | passes in 93 of 100 draws |

## Costs and stops

- **Calls:** 242 USE + 234 DEF + 270 ONE + 102 MUT = 848.
- **Estimated cost:** about 2.7 million input tokens, about \$0.11. The estimate scales each input's characters by
  the 2.77 characters per token of the 2026-12-15 reproduction.
- **The longest input:** a ONE of 28,840 characters. The longest earlier input was 25,690, which took 11,011
  tokens.
- **Stops:** `run_jev.py` stops at the first HTTP 402, and before any call once the round's input tokens pass
  \$0.40.
- **Smoke test first:** one change per arm.

## Files

- `build_a.py`, `a_inputs.jsonl`, `build_a.log`: probe A's inputs and counts.
- `build_b.py`, `b_inputs.jsonl`, `build_b.log`: probe B's slice, mutants and counts.
- `run_jev.py`, `answers.jsonl`: the calls; resumable.
- `score.py`: the measures and go rules.
  - `--dry` writes `dry.log`.
  - Without it, `score.log` and `score.json`.

## Status

- 13:27: work started (reading the review and the stored data).
- 13:37: this folder created.
- 13:41: probe B's inputs built (`b_inputs.jsonl`), then the reading check.
- 13:44: probe A's inputs built (`a_inputs.jsonl`).
- 13:47-13:53: dry runs.
- 13:54: this preregistration and the amendment. No call before this line.
- 13:56: smoke test, 4 calls, 11,526 tokens (`run_smoke.log`).
  - **Finding:** the runner printed `WARF_HOME` as `.warf-experiments/laya-five`. Importing `run_learned` (for V0's
    label) imports `../laya-five/run_five.py`, which sets `WARF_HOME` to its own folder and overrides the runner's
    temporary folder.
  - **Earlier rounds:** the same import sits in `../jev-forms/run_probe.py` and so in the 2026-12-15 runner. Those
    calls ran with that `WARF_HOME` too.
  - **Nothing was written there:** every file in `laya-five` is dated 2026-11-12, and `git status` shows only the
    untracked experiment folders.
  - **Fix:** the runner now sets `WARF_HOME` to its temporary folder again after the imports.
- 13:56:51: the full run started (`run_all.log`), 844 calls, `WARF_HOME` a temporary folder.
- 13:57:41: the run ended with 848 answers in all and no error.
- 13:57:50: scored (`score.py`, `score.log`, `score.json`).
- 13:59-14:01: post hoc checks (`score_extra.py`, `score_extra.log`).
- No clone was made, since both lookups were reused, so none had to be deleted.
- Nothing was committed; the repo has no tracked change and nothing in `.warf/`.

## Abstract (20/80)

**Probe A is a go by its preregistered rule, but only in form.** The use-site seat, USE (signatures plus their use
sites, no diff), is the first Jev seat that gets part of the shared-error floor right while still carrying
information:
- rescue 15 of 39 floor changes, 0.38 [0.23, 0.55];
- mean AUC 0.66, within-class correlation with V0 0.24-0.48.

The floor is the 49 changes on which all three persona seats fail. One Jev given the diff plus all the same code
(ONE) gets 6% of it right. But USE is weak:
- the preregistered panel E gave it weight 0 in all ten folds, so E is PANEL3;
- E meets "not below ONE" (73.0% vs 72.0%, McNemar $p = 0.72$) only because PANEL3 does.

**Probe B is no go.** Jev reads its confident APPROVEs:
- a planted defect raises its REJECT log-odds by 2.9 on average;
- 44 of 102 mutants cross to REJECT.

The rise does not flag Jev's own misses beyond the margin (AUROC 0.599, LR $p = 0.74$).

Both probes' controls pass. Spend: \$0.116 for 848 calls.

## Probe A result (`score.log`)

**The seats** (300 changes; AUC and $d'$ per project RocksDB / DuckDB / PPSSPP; V0's AUC on the same changes):

| Arm | Changes | AUC | V0 there | $d'$ | Corr. with V0 | Corr. with $\lambda$ | Error |
|---|---|---|---|---|---|---|---|
| USE | 86 / 81 / 75 | 0.735 / 0.658 / 0.583 (mean 0.659) | mean 0.787 | 0.71 / 0.66 / 0.34 | 0.24 / 0.28 / 0.48 | 0.20 / 0.28 / 0.47 | 0.30 / 0.46 / 0.44 |
| DEF | 82 / 77 / 75 | 0.693 / 0.803 / 0.657 (mean 0.718) | mean 0.818 | 0.78 / 1.21 / 0.61 | 0.66 / 0.64 / 0.63 | 0.74 / 0.64 / 0.58 | 0.33 / 0.26 / 0.40 |
| ONE | 100 each (92 / 89 / 89 calls) | 0.776 / 0.830 / 0.739 (mean 0.782) | mean 0.792 | 1.03 / 1.34 / 0.96 | 0.96 / 0.95 / 0.95 | 0.89 / 0.92 / 0.88 | 0.28 / 0.25 / 0.31 |

**Against PANEL3's floor** (pooled; the floor is 49 changes, the all-right set 176):

| Arm | Rescue on the floor [95%] | No seat on the floor | Rescue on `needs_other_file` | Damage on the all-right changes |
|---|---|---|---|---|
| USE | **15/39 = 0.38** [0.23, 0.55] | 10 | 4/11 | 43/141 = 0.30 |
| DEF | 6/34 = 0.18 [0.07, 0.35] | 15 | 2/9 | 20/140 = 0.14 |
| ONE | 3/49 = 0.06 [0.01, 0.17] | 0 | 1/15 | 5/176 = 0.03 |

**Diversity** (Brown and Kuncheva; the 206 changes with both cross-file seats, each seat deciding alone):

| Triple | Seat errors | All three wrong (independent) | Majority error = mean error $-$ good + bad diversity |
|---|---|---|---|
| evidence: BOUNDARY, USE, DEF | 0.277 / 0.379 / 0.335 | 0.121 (0.035) | 0.291 = 0.330 $-$ 0.095 + 0.057 |
| persona: BOUNDARY, LOCATE, CHECKLIST | 0.277 / 0.277 / 0.243 | 0.141 (0.019) | 0.262 = 0.265 $-$ 0.044 + 0.040 |

**The panel:**
- **Balanced accuracy:** E 73.0%, ONE 72.0%, PANEL3 73.0%.
- **$w$ = 0 in all ten folds,** so E decided every change as PANEL3 did.
- **McNemar:** E vs ONE 17 vs 14 ($p = 0.72$); E vs PANEL3 0 vs 0.

**Go rule:**
- **As written: GO,** through USE. Its rescue is 0.38 with the interval above 0.10, and E (73.0%) is not below ONE
  (72.0%). DEF fails the rescue clause.
- **Amended, the deciding one: GO.** USE's mean AUC is 0.659, at least 0.60. PPSSPP alone is at 0.583.
- **Positive control** (amended rule, measured answers): USE and DEF plus $1.0\,y$ pass; USE and DEF set to V0 do
  not. **PASS.**

**Post hoc checks** (`score_extra.py`; descriptive, after the result):
- **The best linear use of the seat** (section 4's formula of `../jev-headroom/`): USE could add +2.47 / +0.19 /
  +0.33 points over PANEL3, mean +0.99. DEF could add +0.81 / +0.09 / +0.02, mean +0.31.
- **E with an intercept** (the larger of two REJECT evidences is positive on average): $w$ is still 0, 73.0%.
- **A linear term** $\lambda + w \cdot e_{\text{USE}}$ in place of the cover term: $w$ 0.00-0.28, 73.3% (+0.3).
  For DEF, $w$ = 0.

**Reading:**
- **Separate evidence buys independence:** USE's errors overlap PANEL3's much less than ONE's do.
  - It gets 38% of the floor right where ONE, which keeps the diff, gets 6%, and 4 of the 11 floor defects that need
    another file.
  - That is about as much as the OLD and REV views did (37-38% of the floor of the 2,400 development changes).
- **But USE is weak,** with AUC 0.66 against V0's 0.79 on the same changes. It is like the OLD and REV views (29-38%
  of the floor, 7-8 points weaker). The panel gains about nothing:
  - 0 in the preregistered form;
  - +0.3 points with a linear term;
  - at most about +1 point by the Gaussian formula, most of it from RocksDB.
- **DEF (added lines plus definitions)** is stronger but reads like V0 (correlation 0.63-0.66), so it reaches little
  of the floor.
- **One Jev given all the same code (ONE) reads it as it read probes G and J:** correlation 0.95 with V0, AUC
  $-0.010$.
- **The go is the letter of the rule:**
  - Clause 1 shows the seat reaches the floor with information, which the amendment made sure of.
  - Clause 2 cannot fail while E contains PANEL3, which is above V0 on this sample.

## Plan for a larger run of probe A (for Teymur's decision; not started)

The rule says a go sends the full plan to Teymur before any larger run.
- **Question:** does a WaRF panel with the use-site seat beat both PANEL3 and one Jev given the same evidence (ONE),
  on fresh changes?
- **Arms:**
  - PANEL3, stored;
  - ONE, new calls;
  - P+USE $= \lambda + w \cdot e_{\text{USE}}$. The preregistered cover term had weight 0, so only a linear term
    predicts any gain. Its $w$ is fixed from these 300 changes (mean of the folds) before the run.
- **Data:** the big test's 6,000 labelled changes (Cataclysm-DDA, Blender, Krita). V0 and PANEL3 are stored. New:
  `callers.py` lookups at each change's commit (three full clones, Blender's a large one), then USE and ONE calls.
- **Cost:** about 6,000 $\times$ (1,900 + 5,200) tokens, about 43 million tokens, about \$1.8.
- **Go rule:** P+USE's balanced accuracy above both PANEL3's and ONE's, exact McNemar $p < 0.05$ for each,
  preregistered.
- **What this probe predicts:** +0.3 points (the fitted linear term) to about +1 point (the formula, best case).
  - The big test could not resolve a gain of that size: MULTI against PANEL3 was 216 vs 184 discordant, $p = 0.12$.
  - A +0.3-point gain needs far more labelled changes than exist.
- **Recommendation: do not run it.** The probe already shows that the seat adds about nothing to the panel. What
  it does show, partial independence through separate evidence, is the lever. The open problem is the strength of
  such a seat, not its independence.
- **Decision (Teymur, 2026-12-17):** not run ("Yes, skip it").

## Probe B result (`score.log`, `score_extra.log`)

**Mutants:** 102 of the 355 slice changes, 20 of them misses. 38 are operator 1 and 64 operator 2; 253 changes
had no operator. 18 of the 20 read ones change behaviour.

**How Jev reacts to the planted defect:**
- $\Delta$ has mean +2.88 and sd 2.27.
- 88% of the mutants move toward REJECT, and 44 of 102 cross to REJECT ($p > 0.5$).
- By operator: +3.57 for flipped comparisons, +2.46 for off-by-ones.

**Against the go rule:**

| Measure | Value | Needed |
|---|---|---|
| AUROC of $-\Delta$ for misses | 0.599 | $\ge 0.60$ |
| LR test, error $\sim |\text{margin}| + \Delta$ vs error $\sim |\text{margin}|$ | 0.11, $p = 0.74$ ($\Delta$ coefficient $-0.04$) | $p < 0.05$ |
| miss rate, $\Delta$ below / at or above its median (+2.82) | 13/51 / 7/51 | |
| mean $\Delta$, misses / others | +2.16 / +3.05 | |

**Verdict: NO GO.**

**Why the AUROC is near 0.60 and still says nothing:**
- $\Delta$ correlates +0.36 with $|\text{margin}|$, since a surer V0 starts from a lower REJECT log-odds.
- Within the slice the margin alone has AUROC 0.775 for misses, and the mutant's own score 0.484.
- Beyond the margin, $\Delta$ carries nothing ($p = 0.74$).

**Descriptive:**
- per project: RocksDB 0.510; DuckDB 0.964 (1 miss); PPSSPP 0.439;
- the narrow operator reading (50 mutants, 10 misses): 0.520, $p = 0.35$;
- with project indicators: $p = 0.74$.

**Controls:** a copy of V0 does not pass and the planted mutant ($\Delta = -0.5\,e$) passes, so **PASS**.

**Power on the measured $\Delta$:** an extra planted shift on the misses of 1.0 would pass ($p = 0.035$, AUROC 0.74),
and one of 0.5 would not. So the test would have caught a miss effect of about half $\Delta$'s spread, not a
smaller one.

**Reading:**
- **Jev reads the code of its confident APPROVEs:** a planted defect moves it strongly.
- **Its confident misses are not changes where it fails to read:** on them it reacts to the planted defect as on
  correct approvals, once the margin is accounted for.
- **So a self-test of this kind cannot flag them,** and voting cannot either. They are changes where Jev reads the
  code and still judges it wrong.

## Spend

| Arm | Calls | Input tokens | Cost |
|---|---|---|---|
| USE | 242 | 461,961 | \$0.019 |
| DEF | 234 | 617,958 | \$0.026 |
| ONE | 270 | 1,392,520 | \$0.058 |
| MUT | 102 | 285,004 | \$0.012 |
| all (smoke test included) | 848 | 2,757,443 | **\$0.116** |
