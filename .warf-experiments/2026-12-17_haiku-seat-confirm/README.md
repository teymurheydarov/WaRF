# Plan: confirm a Haiku seat in WaRF on changes Haiku has not seen (2026-12-17)

**Status: approved by Teymur on 2026-12-17 ("Yes, run it").** Written at 16:24 after
`../2026-12-17_haiku-jev-overlap/`, before any call. The amendment at the end was written at 16:36, before the first
Haiku call. This file is frozen at the first Haiku call (the first setup probe); later changes are added below with
their date and reason and never enter the primary result.

## Why

On the big test (6,000 changes), Haiku 5.5 added to the three Jev seats (PANEL3+H) beat PANEL3: 73.9% against 72.1%,
+1.8 points, 95% interval +1.1 to +2.6, $p = 3 \times 10^{-6}$. That was a secondary test on the changes of the 12-08
Haiku test. Before a second model family is considered as a WaRF seat, the gain must hold on changes Haiku has never
seen.

## Data (option A, recommended)

- **The sets:** RocksDB, DuckDB and PPSSPP, 800 changes each (400 defective, 400 clean), 2,400 in all.
- **Stored Jev answers:** PANEL3's three Jev answers (BOUNDARY, LOCATE, CHECKLIST, each with the project's context)
  are stored, so no Jev call is needed.
- **Why they count as fresh:** Haiku has never seen these changes, and the PANEL3+H question was never asked on them.
- **Caveat:** PANEL3 was developed on RocksDB, which favours PANEL3 there, so the test leans against H.
- **Stored PANEL3 results** (`../2026-12-17_independent-faults/evidence_panel.log`): BA 73.6% pooled; RocksDB 73.6,
  DuckDB 76.5, PPSSPP 70.8.

## The Haiku seat (the big test's, unchanged)

**The call:** `run_haiku.py`'s route.
- `claude-haiku-5-5` through the Claude Code binary, one turn.
- No tools, MCP servers, skills, setting sources or session persistence; effort medium.
- An empty working folder, and an environment without `CLAUDE*` / `ANTHROPIC*`.
- `WARF_HOME` points at a temporary folder again after every import.

**The input:** BOUNDARY's persona (hash `500973c48f91`, the same in every set) and the user message WaRF's
`_call_agent` builds with the project's context.
- **Context files:** `pooled-dev/context/rocksdb_context.md`, `ddb-set/ddb_context.md`, `pp-set/pp_context.md`.
- **Capture:** the recording stub of `run_haiku.py`.
- **Runner checks:** the persona hash, that each context file is the one the stored Jev run used, and WaRF's
  reply-format line.

**In WaRF:** a vote-only seat, as in `../2026-12-17_haiku-jev-overlap/overlap.py`.
- **Evidence:** the "rates" evidence $\log\big(P(\text{vote} \mid \text{clean}) / P(\text{vote} \mid
  \text{defective})\big)$, counted on the nine training folds of the change's project.
- **Decision:** the evidence is added to PANEL3's summed evidence and decided at the change's $\tau$.

**Folds:** each project's ten folds of the stored PANEL3 replay (seed 300, repetition 0), as
`../jev-headroom/headroom.py` builds them.

## Primary test

**PANEL3+H against PANEL3, pooled over the 2,400 changes, exact McNemar on correctness.**
- **Confirmed** if PANEL3+H is higher and $p < 0.05$; otherwise **not confirmed**.
- **Power,** with the big test's discordance (9.0%, so about 216 discordant changes):

| True gain | Power |
|---|---|
| +1.8 points (the big test's estimate) | 84% |
| +1.4 points | 62% |
| +1.1 points (the big test's lower 95% bound) | 43% |

A "not confirmed" therefore does not rule out a gain near +1 point; option B below would.

## Secondary (fixed now)

- **B+H against PANEL3:** exact McNemar. This is the cheaper panel, one Jev seat and Haiku.
- **Cascade at $t = 0.25$ against PANEL3:**
  - **Rule:** Haiku is asked only where $|m_B| < 0.25$; B+H decides there and B elsewhere.
  - **Status:** $t$ was read off the big test's grid; fixed now, it is tested fairly here.
  - **On the big test:** 72.7% at 60% of PANEL3's price.
- **Independence (descriptive):** Yule's $Q$ of H's and BOUNDARY's errors, H's rescue rate on the PANEL3 floor, its
  damage rate, and all four wrong against the product.
- **Per project (descriptive):** each test per project.

## Controls (before any result is read)

- **Reproduction:** PANEL3's out-of-fold decisions give the stored 73.6% pooled (73.6 / 76.5 / 70.8).
- **Negative:** H's votes shuffled within each project; PANEL3+H-shuffled must not beat PANEL3.
- **Positive:** a synthetic seat with H's per-project miss and false-alarm rates and independent errors;
  PANEL3+synthetic must beat PANEL3 at $p < 0.05$.
- **Answers:** a reply without APPROVE or REJECT is asked once more. If more than 1% of the changes still have no
  answer, nothing is scored.

## Cost, time, stops

- **Calls:** 2,400 Haiku calls and no Jev call.
  - **Input size:** BOUNDARY's stored inputs average 3,162 / 3,726 / 3,484 Jev tokens (DuckDB / PPSSPP / RocksDB),
    against 3,094-3,425 on the big test.
  - **Price:** about \$0.0013 per change at list price, about \$3.2 in all.
  - **Billing:** on 12-08 the same route ran on Teymur's subscription and billed nothing.
- **Time:** about 1 hour at 6 parallel calls (12-08: 5,940 calls in 2.6 hours). The PC is kept awake.
- **Order:**
  1. **Setup probes:** `run_haiku.py`'s probes 1-3 (fixed input, context, model).
  2. **Cost sample:** 20 calls; go if the projection is at most \$6 and 3 hours.
  3. **The full run.**
- **Stops:**
  - **Limit:** a usage or rate limit stops the run, to resume later. No top-up.
  - **Model:** a reply from another model stops the run.
  - **Missing answers:** more than 1% missing means no score.
- **Files:**
  - `run_haiku_dev.py`: `run_haiku.py` with the three sets' inputs.
  - `score_confirm.py`: `overlap.py`'s rules on the dev folds.
  - `haiku_answers_dev.jsonl`, `run.log`, `score_confirm.log`.

## Option B (not recommended now)

A new big test, three new projects with 2,000 changes each:
- **Power:** 81% even at +1.1 points.
- **Effort:** the last one took two weeks of mining and Opus judging (2026-11-19 to 12-03), plus about \$3.4 of Jev
  calls for PANEL3 and \$7.6 of Haiku at list price.
- **When:** worth it only if option A confirms the gain and its size must be pinned down.

## What a result changes

Only the evidence. Making a second model family a WaRF seat (code, configuration, documentation) is a separate
decision of Teymur's; until then WaRF stays Jev only.

## Amendment (2026-12-17 16:36, before the first Haiku call)

Choices the plan above does not fix, made while writing the two scripts. No arm is added; nothing here changes the
primary test.

- **Binary:** `run_haiku.py`'s binary (Claude Code 2.1.335) is no longer installed. The run uses the installed one,
  `claude-code\2.1.345\a93061786b48\claude.exe`, which reports `2.1.345 (Claude Code)`. The flags, the empty working
  folder (`%TEMP%\warf-haiku-cwd`, the one of 12-08) and the environment stripping are unchanged.
- **Context:** each set's context is the `CONTEXT` constant of its stored Jev run, imported from
  `../pooled-dev/history/run_lo_ctx.py`, `../ddb-set/run_ddb.py` and `../pp-set/run_pp.py`. It is the context file
  named above, then the line "Defects found in this project's past changes (from labelled reviews):" and the project's
  defect profile (`../pooled-dev/history/defect_profile.md`, `../ddb-set/defect_profile.md`,
  `../pp-set/defect_profile.md`), as the big test's `context_of` built it. Checks (`check.log`):
  - the constants equal the files;
  - the files were last changed before each set's first stored session and are unchanged in git since;
  - the 12-15 reproduction (R), built the same way, got the stored Jev input token count on 300 of 300 changes.
- **Persona:** BOUNDARY's text from each set's stored profile (`uniform.json`, `panel_all.json` twice): hash
  `500973c48f91` and one text in all three.
- **Order and cost sample:**
  - All 2,400 changes are shuffled by `random.Random(20261217)`.
  - The cost sample is the first 20 of that order; its answers are kept and count in the run, as on 12-08.
  - The run uses 6 parallel calls.
- **The cost-sample projection** is the list price of the review's own tokens, as `run_haiku.py`'s estimate: the
  input after the binary's fixed addition, plus the output. The projection with the fixed addition and the binary's
  reported cost are reported too. The wall time is the mean call time times 2,400, divided by 6.
  - **Go** if the projection is at most \$6 and the time at most 3 hours, and 12-08's input check holds: every sent
    message equals a fresh capture, and the own input grows with the message length.
- **Re-ask:** a change is asked at most twice in all, whatever the failure (no verdict, a timeout, an error without a
  limit word); after that it has no answer.
- **A change without an H answer** (if at most 1%) gets H evidence 0, as WaRF drops a seat that gave no answer. Every
  arm then keeps all 2,400 changes; H's rates are counted on its answered training changes, and the independence
  measures use the answered changes.
- **"Higher" in the primary test** means more changes right only with PANEL3+H than only with PANEL3. The sets are
  1:1, so this is the same as a higher balanced accuracy.
- **Controls:**
  - **Reproduction:** checked on the exact counts of `../jev-headroom/headroom.log`: 98 / 113, 91 / 97 and 115 / 119
    missed defects / false alarms. It also checks the balanced accuracies above.
  - **Shuffled and synthetic seats:** built as `overlap.py` builds them: one generator seeded 20261217, projects in the
    order RocksDB, DuckDB, PPSSPP, H's answered changes only.
  - **Order:** the controls are written to `controls.log` and read before `score_confirm.py score` prints the result.
- **Dry runs of the primary rule, before any call** (`dry.log`):

  | Synthetic H | Confirmed | Mean gain |
  |---|---|---|
  | PANEL3's own decision | no (0 vs 0) | |
  | Label-independent noise | 1 of 100 seeds | +0.06 pt |
  | Independent errors at H's big-test rates | 100 of 100 | +2.6 pt |
  | Independent errors, catches 0.55, false alarms 0.35 | 9 of 100 | +0.5 pt |

  An end-to-end test of `score_confirm.py` on a fake answers file in the session's scratchpad (independent votes at
  H's rates, 5 changes missing) ran through: the controls passed, and the reproduction gave the exact stored counts.
- **The cascade's price** is reported at the big test's per-change prices (B \$0.000138, PANEL3 \$0.000561, H
  \$0.001267). It is descriptive, not a test.
- **Files:**
  - the plan's three: `haiku_answers_dev.jsonl`, `run.log`, `score_confirm.log`;
  - `check.log`, `probes.json`, `dry.log`, `controls.log` and `score_confirm.json`.

## Result (2026-12-17 17:46, after the run; the plan above is unchanged)

**Summary.**
- **Primary: confirmed.** PANEL3+H was right alone on 155 changes and PANEL3 on 95, $p = 1.8 \times 10^{-4}$:
  +2.5 points, 95% interval +1.2 to +3.8 (BA 76.1% against 73.6%). The big test's +1.8 points lies inside it.
- **Secondary:** B+H beats PANEL3 too (+4.0 points, $p = 3.4 \times 10^{-5}$); the cascade at $t = 0.25$ does not
  (+0.4 points, $p = 0.61$).
- **Not in the plan (exploratory):** on these sets Haiku alone scores 75.9%, above PANEL3. PANEL3+H only ties it
  (+0.2 points, $p = 0.85$); B+H beats it (+1.7 points, $p = 0.0017$), as on the big test.
- **Run:** no answer missing, no re-ask, every reply from `claude-haiku-5-5`; \$3.36 at list price (\$4.80 by the
  binary's own figure), 66 minutes.

### Run

- **Freeze:** at 16:35:59 this file's sha256 was `9b16fe4c0e8b…1024844da21` (`run.log`); it was unchanged until this
  section. The amendment's heading says 16:36, but the file was last written at 16:35:40, before the freeze and the
  first call.
- **Setup probes (16:36:07):** binary `2.1.345 (Claude Code)`; the baseline probe's input was 606 tokens and the
  context probe's 625, both as on 12-08; init: no tools, no MCP servers, model `claude-haiku-5-5`, `apiKeySource`
  none. This time the context probe's reply declined to quote the instructions; the token counts are the check.
- **Cost sample (16:36:32-16:37:26):** 20 calls, none failed. Projection \$4.19 at list price (\$4.34 with the fixed
  addition, \$5.72 by the binary's figure) and 1.36 hours; all 20 sent messages equal a fresh capture, own input
  against message length $r = 0.96$: **go**.
- **Full run (16:37:42-17:41:39):** 2,380 calls, 6 parallel, 3,837 s. All 2,400 changes answered at the first
  attempt, so nothing is missing; every reply came from `claude-haiku-5-5`, and no limit was hit.

### Controls (`controls.log`, read before the score)

| Control | Result | Verdict |
|---|---|---|
| Reproduction | PANEL3 missed / false alarms 98 / 113, 91 / 97, 115 / 119; BA 73.6 / 76.5 / 70.8, pooled 73.6% | pass, exact |
| Negative: H shuffled | 73.7%; right alone 15 vs 13, $p = 0.85$ | pass |
| Positive: synthetic independent seat | 78.2%; right alone 202 vs 92, $p = 1.3 \times 10^{-10}$ | pass |

### Primary

PANEL3+H against PANEL3, pooled over the 2,400 changes, exact McNemar on correctness: right alone 155 vs 95,
$p = 1.8 \times 10^{-4}$, +2.5 points, 95% interval +1.2 to +3.8. **Confirmed.**

### Secondary

| Comparison | Right alone | $p$ | Difference, points [95%] |
|---|---|---|---|
| B+H vs PANEL3 | 306 vs 211 | $3.4 \times 10^{-5}$ | +4.0 [+2.1, +5.8] |
| Cascade ($t = 0.25$) vs PANEL3 | 128 vs 119 | 0.61 | +0.4 [-0.9, +1.7] |

The cascade asked Haiku on 15.1% of the changes. At the big test's per-change prices it costs \$0.000330, against
PANEL3's \$0.000561 (descriptive).

**Panels** (out-of-fold, decided at $\tau$):

| Arm | BA | Precision | Recall | Caught | False alarms | BA RocksDB / DuckDB / PPSSPP |
|---|---|---|---|---|---|---|
| B | 72.0% | 0.718 | 0.727 | 872 | 343 | 70.1 / 76.0 / 70.0 |
| PANEL3 | 73.6% | 0.731 | 0.747 | 896 | 329 | 73.6 / 76.5 / 70.8 |
| PANEL3+H | 76.1% | 0.766 | 0.752 | 903 | 276 | 75.9 / 78.2 / 74.2 |
| B+H | 77.6% | 0.811 | 0.720 | 864 | 202 | 75.9 / 79.0 / 77.9 |
| Cascade | 74.0% | 0.749 | 0.723 | 867 | 291 | 73.1 / 76.2 / 72.6 |

Haiku mainly removes false alarms: PANEL3+H raises 53 fewer than PANEL3 and catches 7 more defects.

**Per project** (descriptive; exact McNemar against PANEL3):

| Project | Arm | Right alone | $p$ | Difference, points |
|---|---|---|---|---|
| RocksDB | PANEL3+H | 51 vs 33 | 0.063 | +2.2 |
| RocksDB | B+H | 106 vs 88 | 0.22 | +2.2 |
| RocksDB | Cascade | 43 vs 47 | 0.75 | -0.5 |
| DuckDB | PANEL3+H | 37 vs 23 | 0.093 | +1.8 |
| DuckDB | B+H | 76 vs 56 | 0.098 | +2.5 |
| DuckDB | Cascade | 29 vs 31 | 0.90 | -0.2 |
| PPSSPP | PANEL3+H | 67 vs 39 | 0.0084 | +3.5 |
| PPSSPP | B+H | 124 vs 67 | $4.5 \times 10^{-5}$ | +7.1 |
| PPSSPP | Cascade | 56 vs 41 | 0.16 | +1.9 |

PANEL3+H gains in all three projects; alone, only PPSSPP's gain is significant. This includes RocksDB, where PANEL3
was developed.

**Independence** (descriptive; each seat alone, a Jev seat at its own evidence against $\tau$, H by its vote):

| Measure | Dev sets (2,400) | Big test (6,000) |
|---|---|---|
| Error rate H / BOUNDARY | 0.241 / 0.280 | 0.288 / 0.282 |
| Yule's $Q$ BOUNDARY-H (the two Jev pairs) | +0.58 (+0.88, +0.90) | +0.62 (+0.91, +0.93) |
| Floor: all three Jev seats wrong | 381 = 15.9% | 1,042 = 17.4% |
| Rescue: H right on the floor | 200 of 381 = 52% | 424 of 1,042 = 41% |
| Damage: H wrong where all three Jev seats are right | 205 of 1,399 = 15% | 611 of 3,515 = 17% |
| All four wrong (product of the rates) | 7.5% (0.6%) | 10.3% (0.7%) |

By class:

| Class | H's error rate | Rescue | Damage |
|---|---|---|---|
| Defective (H misses) | 35% | 36% | 23% |
| Clean (false alarms) | 13% | 70% | 6% |

H's rates evidence (fold mean) is $-1.49$ to $-1.67$ for a REJECT and $+0.86$ to $+0.94$ for an APPROVE.

### Not in the plan: Haiku alone (exploratory, 17:45)

The plan tests no panel against Haiku alone, but WaRF's own criterion, that a panel must beat its best single
reviewer, asks for it. `explore_h_alone.py` (output in `explore_h_alone.log`) computes it from the same answers and
folds. Its $p$ values are exploratory and do not change the verdict above.

| Arm | BA pooled | RocksDB / DuckDB / PPSSPP |
|---|---|---|
| H alone (the plain Haiku vote) | 75.9% | 74.9 / 76.4 / 76.5 |
| PANEL3 | 73.6% | 73.6 / 76.5 / 70.8 |
| PANEL3+H | 76.1% | 75.9 / 78.2 / 74.2 |
| B+H | 77.6% | 75.9 / 79.0 / 77.9 |

| Comparison | Right alone | $p$ | Difference, points [95%] |
|---|---|---|---|
| PANEL3 vs H | 309 vs 364 | 0.037 | -2.3 [-4.4, -0.2] |
| PANEL3+H vs H | 214 vs 209 | 0.85 | +0.2 [-1.5, +1.9] |
| B+H vs H | 98 vs 58 | 0.0017 | +1.7 [+0.6, +2.7] |

On the big test, Haiku alone scored 71.2%, below PANEL3's 72.1%, and B+H beat it by +1.9 points
($p = 2.4 \times 10^{-6}$). Here Haiku alone is the strongest single reviewer:
- **PANEL3+H:** it beats PANEL3 but only ties Haiku alone.
- **B+H:** it beats Haiku alone on both data sets.

A likely reason, not tested: PANEL3+H sums three Jev evidences against Haiku's one, although the Jev seats' errors
nearly coincide ($Q$ +0.88 to +0.90). B+H sums one of each.

### Cost and time

- **List price** (\$0.10 / \$0.50 per million input / output tokens): \$3.36 for the reviews' own tokens (\$0.00140 per
  change); \$3.50 with the binary's fixed addition. The plan estimated about \$3.2.
- **The binary's reported cost:** \$4.80 (\$0.00200 per change), plus \$0.0001 for the probes.
- **Tokens:** own input 11.5 million (4,798 per change); output 4.42 million (1,840 per change), 3.05 million of it
  thinking.
- **Billing:** the route ran as on 12-08 (`apiKeySource` none), on Teymur's subscription; the account's usage page was
  not checked.
- **Wall time:** 66 minutes from the freeze (16:35:59) to the last answer (17:41:39). The full run took 64 minutes for
  2,380 calls, 6 parallel, at 9.7 s per call on average.

### Files

- **Plan and scripts:** `README.md`, `run_haiku_dev.py`, `score_confirm.py`.
- **Run:** `haiku_answers_dev.jsonl` (2,400 rows), `run.log`, `run_full.out` (the background run's output),
  `probes.json`, `check.log`, `dry.log`.
- **Result:** `controls.log`, `score_confirm.log`, `score_confirm.json`.
- **Not in the plan:** `explore_h_alone.py`, `explore_h_alone.log`.
- **Repository:** nothing is committed, and nothing was written to the repository's `.warf/`.

As the plan says, this changes only the evidence. Whether a second model family becomes a WaRF seat is Teymur's
decision; until then WaRF stays Jev only.

### Decision

- **Teymur, 2026-12-17:** no Haiku seat for now ("Not yet"). WaRF stays Jev only. Reasons given with the result:
  Haiku's own accuracy moved by 4.7 points between the big test and these changes, B+H beat PANEL3 clearly on only
  one of the two sets, and B+H costs about 10 times BOUNDARY alone.
