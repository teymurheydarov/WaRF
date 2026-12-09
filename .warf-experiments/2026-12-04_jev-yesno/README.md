# Yes/no BOUNDARY: Jev's verdict asked as a yes/no question instead of a Choice

Written 2026-12-04, 23:20, before any Jev call for this test. It is not changed after the first call; later
additions go below with their date and reason and never enter the primary result. Teymur, 2026-12-04 (relayed by
the session "WaRF: non-ASCII paths and strict decoding fixes"): "Run the yes/no test first". His rules hold: Jev is
the only model; no tools; every reviewer of a comparison gets the same input; nothing is written into the repo's
`.warf/`; nothing is committed; on HTTP 402 the run stops and the stop is reported.

## Why this test

arXiv 2611.40528 (v1, 30 Nov 2026) asks 13 typed decision systems the same items as a Boolean (yes/no) and as a
Choice. On its synthetic bags with known probabilities, jev-1.13's Booleans follow the exact probability more
closely than its Choices (within-event rank correlation 0.98 against 0.84, Table 2) and, after a temperature fitted
on half of the bags, make fewer wrong threshold decisions on the other half (3.7% against 7.8%). On jev-1.14 the two
types are close (0.97 and 0.97; 3.1% against 3.4%). Asked per option, the Boolean was the more accurate form on
8 of the 9 OpenRouter systems, the two-way Choice on 1 (Section 3.3). Against it: those Choices are mostly four-way
and the tasks synthetic, and the paper cites Sharma et al. (2026): re-posing a Boolean as a two-option Choice gives
nearly the same probabilities on every model they test.

WaRF asks every Jev seat as a Choice. BOUNDARY, on jev-1.13, is a two-option Choice (APPROVE / REJECT, with
`warf/providers.py`'s DECISION_CRITERIA as the option texts). What only rescales an answer, WaRF's Platt fit per
seat removes, so a gain can come only from Jev ranking the changes differently when asked yes/no. Asking a seat as
a yes/no has not been tried in WaRF before (`../jev-headroom/README.md` section 7, `../jev-forms/README.md`).

## The set

The 6,000 frozen changes of `../big-test/`: per project 1,000 test defects and their 1,000 matched clean controls,
`items.jsonl` in `../big-krita/`, `../big-blender/`, `../big-cataclysm/`. Before the first call each folder's
`FROZEN.sha256` must pass `sha256sum -c` (checked 2026-12-04, 23:17: all pass). The set has been used once, to
compare MULTI with PANEL3 (2026-12-04, `../big-test/README.md` "Result"). The yes/no arm was not designed on it:
nothing below depends on its labels beyond the stored PANEL3 numbers the reproduction control must match.

The state of each change is built from the project's context files, unchanged since before the stored runs
(sha256, modified 2026-11-19/20; the stored runs are of 2026-12-03/04), and from WaRF's code, unchanged since
commit c4f7a7a (2026-11-18):

    big-krita/krita_context.md           5094ace855c8c2b6a87b4c160c8f8d9154a826ac53156ec6e826457348c9a7b3
    big-krita/defect_profile.md          588154d26beb6e2db3b0aef29f361c6f9468ef40dd23b6611a73736540e8c89e
    big-krita/panel3.json                7b818a9045158f6fc118f8f617841711926ec25eae54f21e550019f064843a5a
    big-blender/blender_context.md       75e648646f85339bb29b3127aec20e1bbabcffbc6d5b1df28cd802e4cdc35764
    big-blender/defect_profile.md        69fddba83366a17aea4d5ee495c180570b793c829c23d70c72ee9926d8153f29
    big-blender/panel3.json              9d93f1a40d352dc250e3e5d4792bcd1c29f9638fa865cb5fc9157fb0e82080c3
    big-cataclysm/cataclysm_context.md   1fc10c91b98dbf7de40c4af4119820028d49049bc9ac14a9c5538a91b8b84b17
    big-cataclysm/defect_profile.md      16d37d62b056756e5e27b5b1c79988c44482f50459422f31ecb1ce2766761a92
    big-cataclysm/panel3.json            e16a0a2556292405576888d91d36bf81de03546dfbf0420a8b57adee6172ef07

## The arm (frozen now)

- **BOUNDARY-YN:** BOUNDARY's request with one change, the question's type.
  - Same model name: `jev-1.13` (`resolve_model`), through the same endpoint (TYPESAFE_BASE_URL, OpenRouter).
  - Same state, byte for byte: the user message WaRF's own `orchestrator._call_agent` builds for BOUNDARY (domain,
    the project's context as `../big-test/run_jev.py` `context_of` makes it, input label "Patch under review
    (unified diff)", the stored change), captured from that function with a stub provider that records it.
  - Same instructions: BOUNDARY's persona as stored in the project's `panel3.json` (persona hash 500973c48f91).
  - Same question name, `verdict`.
  - The type is `"noul"`, TypeSafe's yes/no type (docs.typesafe.ai/api-reference: answers carry `noul`, the
    probability of yes), with criteria `{"true": <REJECT text>, "false": <APPROVE text>}`, the two texts of
    DECISION_CRITERIA. This is how the paper pairs a Boolean with its two-way Choice (Appendix A: the same
    question, the Choice's two option texts as the Boolean's criteria).
  - p(REJECT) = `noul`. It is rendered as the Choice answer is, with two decimals (`SystemOneProvider._rendered`),
    and read back by `warf.calibration.p_reject_from_text`, so both readings go through the same rounding. The
    unrounded value is stored too, for an exploratory line only.
- **PANEL3-YN:** PANEL3 with BOUNDARY-YN in BOUNDARY's place; LOCATE and CHECKLIST keep their stored answers.
- **References:** the stored answers of 2026-12-03/04 in each project's `sessions.jsonl`: PANEL3, and BOUNDARY's
  Choice reading in it (all 6,000 from snapshot `typesafe/jev-1.13-20260917`).

One call per change, 6,000 calls. BOUNDARY's stored calls took 19.6 M input tokens, about $0.85 at the big-test
runs' rate.

## Fair-comparison rule

The two readings compared differ only in the question's type and in the keys of its two criteria. Same changes,
same model and snapshot, same state, same instructions, same option texts, same rounding, same scorer, same folds
and seeds. No tool, no added context, no other model. A change without an answer in either arm is not scored in
any arm (none is expected: the stored arm is complete).

## Primary analysis

PANEL3-YN against PANEL3: balanced accuracy on each project (repetition 0, the mean of 5 next to it), and the exact
two-sided McNemar test on the changes exactly one of the two gets right, **summed over the three projects**
(repetition 0). Scoring is `../big-test/score.py`'s, imported unchanged: within each project WaRF's Platt fit per
seat on the nine training folds (log-odds of p(REJECT) clipped to [0.01, 0.99]), the logodds rule (the seats'
summed evidence at or above the change's tau), stratified 10-fold, seed 300 + repetition.

**Claim rule.** **YES/NO WINS** if PANEL3-YN is ahead in the summed count and p < 0.05; **not shown** if it is
ahead with p >= 0.05; **no case** if it is not ahead (reported as **shown worse** if it is behind with p < 0.05).
Only "YES/NO WINS" supports a claim that asking BOUNDARY yes/no improves PANEL3, and the claim is the pooled one. A
win is a reason for Teymur to decide whether WaRF's provider should ask BOUNDARY yes/no; this test changes nothing
under `warf/`.

## Secondary, fixed now (no claim)

- BOUNDARY-YN alone against BOUNDARY alone, each with its own Platt fit and decided at tau (as "PANEL3 against its
  single seats" in `../big-test/README.md`): per project and summed, exact McNemar. This is the paper's question in
  WaRF's setting.
- Each reading's AUC per project, and the within-class Pearson correlation of the two readings' log-odds (how much
  the question type changes Jev's answer).
- Each project's own McNemar for the primary; 5-repetition means.
- Without calibration: each reading's balanced accuracy at p(REJECT) > 0.5 (the paper's decisions before fitting).
- Exploratory, labelled so: the AUC of the unrounded yes/no answers (the Choice's unrounded answers were not kept).

## Controls (from stored answers only; run before the first call)

1. Reproduction: the scorer's PANEL3 gives score.py's own decisions on all five repetitions and the stored
   balanced accuracies of `../big-test/score.log` (repetition 0: Cataclysm-DDA 72.0%, Blender 74.3%, Krita 69.9%).
2. Identity: PANEL3-YN with BOUNDARY's Choice reading in the yes/no slot gives 0 against 0.
3. Planted gain: BOUNDARY's Choice log-odds moved 2.0 toward the right answer on a seeded quarter of the changes
   (`random.Random(20261204)`) must come out ahead of PANEL3 with p < 0.05, summed.

If one fails, no call is made and the failure is reported.

## Stop rules

- HTTP 402: the run stops at once and the stop is reported; it resumes unchanged only after a top-up.
- The first call is a format check: if the endpoint refuses the `noul` type or answers without a `noul` in [0, 1],
  the run stops and this is reported. No other wording or type is tried without Teymur.
- Snapshot: every answer must report `typesafe/jev-1.13-20260917`, the snapshot of the stored answers. Another one
  stops the run, and it is reported before anything is scored.
- Same state: on the first 20 answers, the yes/no call's input tokens minus the stored Choice call's input tokens
  must be one constant (the state is the same, only the question part differs). If not, the run stops and the
  differences are reported.
- A transport error or an unreadable answer is retried once, on a resume. If more than 1% of a project's changes
  still have no answer, nothing is scored and that is reported.
- The analysis runs once, after all 6,000 answers are in.

## Known limits, stated before the result

- The Choice readings were made on 2026-12-03/04, the yes/no readings on 2026-12-04/05, so the arms also differ
  by a run. The paper's re-measurement of jev-1.13, 11 days apart, changed 0.9% of its threshold decisions
  (Table 4). That adds discordant changes in both directions, not a direction.
- The two-decimal rounding is WaRF's and applies to both arms. If the yes/no answers sit at 0.00 or 1.00 more often
  than the Choice's, the rounding costs the yes/no arm resolution; the exploratory unrounded AUC shows how much.
- Power: as for the MULTI test, about 93% for a true +1 point of balanced accuracy at 5% discordant changes,
  summed over three projects, 68% at 10% (`../jev-forms/README.md` A).

## Files

- `run_yesno.py <name> [--check]`: the calls. Writes `yesno_<name>.jsonl` (one line per change: id, p_reject as
  WaRF reads it, the unrounded `noul`, the reported model, tokens), log `run_<name>.log`. `--check` makes the format
  call only. WARF_HOME is a fresh temporary folder; nothing is written under the repo's `.warf/`.
- `score_yesno.py --controls`: the three controls. `score_yesno.py`: the analysis; writes `score_yesno.log` and
  `score_yesno.json`.

## Status

- 2026-12-04, 23:20: preregistration written. No Jev call made for this test.
- 2026-12-04, 23:24, before the first call: the three controls pass (`controls.log`): reproduction exact on all
  five repetitions (72.0 / 74.3 / 69.9%), identity 0 against 0, planted gain 231 against 12 (p 1e-53). Dry check,
  no call: Krita's 2,000 states captured from `_call_agent` equal `../big-test/run_jev.py`'s `message()`, model
  jev-1.13.
- Found before the first call: importing `../big-test/run_jev.py` reaches `../laya-five/run_five.py`, which sets
  WARF_HOME to the laya-five folder at import, so the big-test runs had WARF_HOME there (no file in it changed
  since 2026-11-13: they wrote nothing there). `run_yesno.py` points WARF_HOME at a fresh temporary folder again
  after its imports and clears `warf.paths`' cached resolution.
- 2026-12-04, 23:25: first call, the format check (`run_krita.log`): Krita's first change answered as a noul,
  0.88 (p_reject 0.88), snapshot typesafe/jev-1.13-20260917, 6,849 input tokens against the stored Choice call's
  6,869. 23:26: the full run started (`run_all.sh`: Krita, Blender, Cataclysm-DDA, then one resume pass).
- 2026-12-04, 23:27: token check passed (`run_krita.log`): on the run's first 20 Krita answers the yes/no call's
  input tokens minus the stored Choice call's are -20 for every one. (The times of the two lines above were
  corrected at 23:28 to the files' own times; they had been written from a guess.)
- 2026-12-04, 23:31: run done (`run_all.sh`, logs `run_<name>.log`): 6,000 answers in about 6 minutes, 0 errors,
  every answer from typesafe/jev-1.13-20260917, 19.53 M input tokens (about $0.82). The yes/no call's input tokens
  minus the stored Choice call's are -20 on all 6,000 changes, not only the first 20: the state was the same for
  every change. Scored once at 23:31 (`score_yesno.log`, `score_yesno.json`).

## Result (2026-12-04)

**Primary (preregistered): not shown.** Summed over the three projects (repetition 0), PANEL3-YN is right only on
46 changes and PANEL3 only on 42, exact two-sided McNemar p = 0.749. The two disagree on 88 of the 6,000 changes
(1.5%). Not preregistered: the summed difference is +0.07 points, 95% interval -0.24 to +0.37 points (paired
normal approximation). So asking BOUNDARY yes/no moves PANEL3 by less than half a point either way.

| | PANEL3 | PANEL3-YN | PANEL3-YN vs PANEL3 | BOUNDARY | BOUNDARY-YN | BOUNDARY-YN vs BOUNDARY |
|---|---|---|---|---|---|---|
| Cataclysm-DDA | 72.0% | 71.8% | 15 vs 19, p = 0.61 | 72.7% | 72.4% | 47 vs 53, p = 0.62 |
| Blender | 74.3% | 74.2% | 16 vs 17, p = 1.00 | 72.9% | 73.4% | 60 vs 50, p = 0.39 |
| Krita | 69.9% | 70.3% | 15 vs 6, p = 0.078 | 69.6% | 69.4% | 46 vs 51, p = 0.68 |
| summed | | | 46 vs 42, p = 0.75 | | | 153 vs 154, p = 1.00 |

Balanced accuracy, repetition 0; the means of 5 are within 0.1 points of these (`score_yesno.log`).

Secondary (preregistered, no claim):
- BOUNDARY-YN alone against BOUNDARY alone: 153 against 154 summed, p = 1.0 (table).
- AUC, Choice to yes/no: Cataclysm-DDA 0.801 to 0.802, Blender 0.803 to 0.810, Krita 0.763 to 0.764.
- Within-class correlation of the two readings' log-odds (defective / clean): 0.971 / 0.968, 0.964 / 0.951,
  0.975 / 0.968.
- Without calibration, rejecting at p(REJECT) > 0.5: yes/no 73.5 / 68.2 / 69.5% against Choice 72.6 / 66.3 /
  69.1%.
- Descriptive: the yes/no answers lie between 0.08 and 0.93 and never reach the clip (p <= 0.01 or >= 0.99); the
  Choice answers reach it on 2.7 / 7.1 / 3.1% of the changes.
- Exploratory: the endpoint returns `noul` with two decimals already (no answer has more), so the "unrounded" AUC
  equals the rounded one and WaRF's rounding cost the yes/no arm nothing.

Reading: asked yes/no, jev-1.13 answers less extremely (never 0.00 or 1.00) and decides slightly better at a fixed
0.5 threshold, in line with the paper's calibration result. It orders the changes the same way, though (within-class
r 0.95 to 0.98, AUC within 0.007), and WaRF's Platt fit per seat removes a difference of scale. In WaRF the two
question types give the same seat and the same panel. The controls pass (`controls.log`), and the yes/no reading
separates the classes in the intended direction (AUC 0.76 to 0.81), so the null is not a broken arm.

By the claim rule: **not shown**. BOUNDARY stays a Choice; nothing under `warf/` changes. What comes next is
Teymur's decision.
