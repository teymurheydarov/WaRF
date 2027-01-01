# Spec: log-odds aggregation (`--aggregate logodds`)

Decision records: [`docs/adr/0001-pool-calibrated-log-odds.md`](../adr/0001-pool-calibrated-log-odds.md), and for the
confidence without labels [`docs/adr/0005-confidence-without-labels.md`](../adr/0005-confidence-without-labels.md).
Status: implemented on branch `probability-pooling`, revised after an independent review (2026-11-03);
confidence without labels since 2026-12-31.
`vote` mode (SPECIFICATION.md §2) is unchanged and remains the default.

## 1. Scope

- **Applies to:** `run_review(..., aggregate="logodds")`, and `warf review` and `warf review-commit`
  with `--aggregate logodds`.
- **Not in scope:** the MCP server keeps `vote` mode, and there is no profile-level setting.
- **Unchanged:** the weight update (`apply_oracle`, ω). ω is still learned and still ranks the
  agents (§4).

## 2. Notation

- Sign convention as in WaRF: positive evidence favours APPROVE.
- `y` is the developer's label of a past session: `+1` APPROVE (clean), `−1` REJECT (defective).
- `logit(q) = ln(q / (1 − q))`.
- `p` is a decision agent's p(REJECT) for the change under review, read as described in §7 and
  clamped to `[0.01, 0.99]`.
- `r = logit(1 − p) = ln((1 − p) / p)` is the agent's raw log-odds for APPROVE.
- A **reviewer** is one agent name, persona text (`persona_hash`), model (`provider/model`),
  evidence source (`AgentProfile.evidence`, empty for the common input) and question
  (`AgentProfile.question`, empty for WaRF's verdict; ADR 0003). The same persona text on another
  model, shown other evidence or asked another question, is another reviewer. For a moving alias
  (`jev-latest`) the model is the version that answered (§5).

## 3. Evidence per vote

Each vote `i` contributes evidence `e_i` in natural log-likelihood-ratio units:

| Agent kind | Calibrated? | Evidence `e_i` | `calibration` tag |
|---|---|---|---|
| Decision (usable `p`) | yes | `a + b · r − logit(π)` | `platt` |
| Decision (usable `p`) | no | `clip(r, ω · LLR_REJECT, ω · LLR_APPROVE)` | `capped` |
| Text, or decision without a usable `p` | yes | `ln(P(vote │ clean) / P(vote │ defective))` | `rates` |
| Text, or decision without a usable `p` | no | `ω · LLR(vote)`, exactly the `vote`-mode step | `omega` |

- `ω` is the agent's decay-adjusted weight in the review's domain.
- `LLR_APPROVE ≈ +0.981` and `LLR_REJECT ≈ −1.253` are the existing constants.
- **A usable `p` agrees with the vote it came with.**
  - `p > 0.5` must come with REJECT and `p < 0.5` with APPROVE; `p = 0.5` goes with either.
  - Otherwise the vote is treated as if it had no `p`, so a REJECT can never count as APPROVE
    evidence.
- **Platt fit:** `(a, b)` is the MAP logistic regression of `y = clean` on `r` over the reviewer's
  labelled history (§5).
  - The prior is `a ~ N(0, 1)`, `b ~ N(1, 1)`.
  - It is solved by Newton's method with step halving: the log posterior never decreases, at
    most 50 iterations, and no convergence means uncalibrated.
  - `π = (n_clean + 1) / (n + 2)` is the smoothed clean share of that history. Subtracting
    `logit(π)` turns the fitted posterior log-odds into a likelihood ratio, so the base rate is not
    counted once per agent.
- **Rates**, with Laplace smoothing:
  - `P(APPROVE │ clean) = (approve_on_clean + 1) / (n_clean + 2)`;
  - `P(APPROVE │ defective) = (approve_on_defective + 1) / (n_defective + 2)`;
  - the REJECT rates are their complements.
- **Calibrated** means at least `MIN_PER_CLASS` labelled votes of each truth class: 10 for a Platt fit
  (counting only votes with a `p`), 5 for rates.
- **The SAST vote** (Bandit): `e = SAST_OMEGA · LLR(vote)`, tag `fixed`.

## 4. Pooling, stopping, decision and confidence

- **Groups:** a vote's group is its `provider/model`, with the model name the seat asked for, or the
  agent's name when it has no provider (SAST). A model's evidence is the mean of its seats' evidence.
  Different models' evidence is summed: `Λ = Σ_g mean_{i ∈ g} e_i`, logged as `sprt_lambda`.
- **Evidence sources (ADR 0002):** a seat whose profile sets `evidence` (for example
  `"whole-commit"`) forms its own group, `provider/model#evidence`.
  - Seats of one model shown the same input still count once; a seat shown other evidence counts
    separately.
  - **Input, in both modes:** such a seat reviews `seat_inputs[evidence]`, from
    `run_review(..., seat_inputs={evidence: input})`, instead of the common input.
  - **Refusals, in both modes:** a tagged seat without an input raises `ValueError` rather than
    reviewing the common input and, in this mode, counting it twice. The debate round, which shows
    every seat one input, refuses tagged seats.
  - **Python API only for now:** `warf review`, `warf review-commit` and the MCP server pass no
    `seat_inputs`, so a saved profile with a tagged seat is refused there.
  - **ω is not kept per source:** a seat's ω is learned from its votes whatever it was shown. Only
    the calibration of §5 keeps sources apart.
  - Every rule below (order, early stop on whole groups, disagreement) applies to these groups.
- **Questions (ADR 0003):** a seat asked another question than the verdict (`AgentProfile.question`:
  `check`, `locate`) forms its own group, `provider/model@question`, and is its own reviewer for
  calibration. See [`learned-aggregation.md`](learned-aggregation.md) §2.
- **Order:**
  - agents are ranked heaviest ω first, as in `vote` mode;
  - the seats of one model are then asked together;
  - models are asked in the order of their heaviest seat.
- **Early stop:**
  - **when it is tested:** only when every model that has voted has answered with all its seats
    (a timed-out seat counts as answered). A mean, unlike a sum, can be pulled back by the same
    model's later seats, so a partial model never decides.
  - **what it gives:** Λ ≥ A (+2.890) returns APPROVE [HIGH], and Λ ≤ B (−2.251) returns REJECT
    [HIGH].
  - **no HIGH while models disagree:** if any model's mean is `≥ +ln 2` and another's `≤ −ln 2`,
    there is no HIGH; the review goes on, or ends at LOW.
  - **one model alone** whose calibrated evidence passes a boundary does stop the review. The next
    model is not asked, so disagreement cannot be known.
  - **with `no_early_stop`,** every agent is asked and the first crossing is the verdict, as in
    `vote` mode.
  - **none while the seats' mean can still give the confidence** (below), because it takes every seat's answer: every vote
    so far counts in it, and every seat still to be asked can. The version of a seat to come is the one that already
    answered to its name in this review, else the one in the log (§5).
- **Threshold:** `τ_d = logit((1 + θ_d) / 2)`, which gives LOGIC 0, SECURITY +0.405 and PERFORMANCE
  −0.201.
  - τ is a threshold on evidence at prior odds 1:1. The base rate of clean changes is not added,
    just as `vote` mode's Λ starts at 0.
  - On a corpus that is mostly clean, a calibrated panel's decisions therefore lean toward REJECT
    compared with a full posterior. This is deliberate: developer-labelled sessions are not a fair
    sample of the base rate.
- **Pool exhausted:**
  - APPROVE if Λ ≥ τ, else REJECT;
  - LOW if `|Λ − τ| < ln 2` or the models disagree (as above), else MEDIUM.
- **Confidence without labels (ADR 0005):** the mean of the seats' uncapped log-odds, $m = \frac{1}{n}\sum_i r_i$, gives the
  confidence instead of $\Lambda$. The verdict and the score still come from $\Lambda$, which now holds every seat's vote.
  - **LOW** if $|m - \tau| < \ln 2$, or if $m$ lies on the other side of $\tau$ than the verdict; **HIGH** if $m \ge A$ or
    $m \le B$; **MEDIUM** otherwise. The disagreement rule is not used.
  - **When:** no crossing of $\Lambda$ has decided the review (above), every vote is `capped` (§3) and was cast by a
    measured version (`calibration.MEASURED_VERSION`: Jev 1.16, named or behind `jev-latest`), the input is a change with
    added lines, without `--commit-context`, and no seat was shown other evidence. One vote that does not fit, such as a
    calibrated seat, a text agent, Laya or SAST, and $\Lambda$ gives the confidence, with its early stop.
  - **Why the version counts:** another model may mean something else by its probabilities. Laya's would give HIGH
    verdicts of which 80% are right, Jev 1.16's 91%.
- **What this means for another uncalibrated agent at $\omega = 0.5$:** its evidence is at most `+0.490`
  (APPROVE) or `−0.627` (REJECT).
  - **LOGIC:** a single model stays at LOW. It reaches MEDIUM once ω > 0.553 (REJECT) or ω > 0.707
    (APPROVE).
  - **SECURITY:** a single model's unanimous REJECT is MEDIUM (`|−0.627 − 0.405| > ln 2`). Its
    unanimous APPROVE is at most LOW, and below ω ≈ 0.413 it becomes REJECT.
  - **PERFORMANCE:** REJECT stays LOW; APPROVE is LOW up to ω ≈ 0.501, then MEDIUM.
  - These follow from comparing weak, uncalibrated evidence with a non-zero τ and are intended: a
    reviewer without a track record cannot approve security code with confidence. For Jev 1.16 the 8,400 changes of
    ADR 0005 are that record.
- **`normalised_score`:** `2 · σ(Λ − τ) − 1`, in [−1, 1] with its threshold at **0**, not at θ. The
  record logs `tau` next to `theta` (§6).

## 5. Calibration data

- **Source:** the session log that `paths.sessions_path()` resolves, or the `log_path` passed to
  `run_review`. It is read once per review; invalid UTF-8 is replaced, and lines that are not JSON
  objects with an oracle object and a vote list are skipped.
- **Labels:** sessions whose oracle has type `DEVELOPER`; `y = oracle.x_star`.
- **Votes:** a vote counts for a reviewer when its agent name, persona fingerprint, `provider`,
  `model`, evidence source and question all equal the reviewer's (§2). The provider and model are the
  ones the vote was actually cast with.
  - **Moving aliases:** the service points a name ending in `-latest` to another version over time
    (`jev-latest`: from Jev 1.14 to 1.16 on 2026-12-16). **A seat on such an alias is treated as a seat
    on the version that answered.** Its vote's `model` is the version the service reports
    (`typesafe/jev-1.14-20261014`), and the alias is kept in `asked_model` (§6). The answers of two
    versions are therefore never fitted as one history. If the service names no version, the alias
    itself is logged. Any other name is logged as requested: a seat on `jev-1.14` keeps matching its
    votes logged as `jev-1.14`, although the service reports a longer name for them too.
  - **The fit of an alias seat in `logodds` mode:** the one of the version that answered. A vote's
    evidence is computed after the answer, when the version is known, so nothing has to be guessed.
  - **The fit of an alias seat in `learned` mode:** the weights are fitted before the review, because
    whether there is a fit decides whether every seat is asked. The version is not known then, so the
    fit assumes the one that last answered the alias in the log, by any seat and labelled or not:
    which version an alias points to does not depend on the seat.
    - When another version answers, the weights are fitted again as if the alias's seats had been on
      that version, those not asked yet included, and the votes already cast are weighed again. With
      too few labels for that panel the review is pooled as `logodds` from there on.
    - So the alias has no rule of its own: the review is the one a panel pinned to the answering
      versions gets, with weight 0 for a seat whose version has no labels yet
      ([`learned-aggregation.md`](learned-aggregation.md) §9). The one exception: if the assumed version
      has too few labels, the review runs as `logodds`, even when a version with enough then answers.
  - **Early stop:** the seats of an alias are one group under the alias (§4). The groups are counted
    before any seat has answered, and a version change within a review must not turn one alias into two
    models whose evidence is summed.
  - **Older logs:** votes logged as `jev-latest` without `asked_model` (before 2026-12-25) calibrate no
    answer that names its version. Their readout (§7) still names the version that cast them, so the
    history can be recovered by rewriting `model`; WaRF does not do that itself.
  - A vote with no `evidence_source` belongs to a seat on the common input, so a seat shown other
    evidence never calibrates from such votes. Likewise a vote with no `question` belongs to a verdict
    seat, so votes logged before question seats existed calibrate verdict seats only.
  - This is **stricter than `apply_oracle`**, which accepts votes without a fingerprint. Votes
    without one (WaRF's labelled corpus before persona fingerprints and provider fields existed)
    never calibrate. That corpus therefore starts uncalibrated: its votes do not record which model
    cast them.
- **Round 1 only:** only top-level `votes`, never debate rounds.
- **The decision agent's `p`:** the vote's `p_reject` field (clamped) if numeric, otherwise the
  readout in `reasoning` (§7).
- **Domains are pooled:** labels are too few to split them.

## 6. Logging

In `logodds` mode the session record gains:

- `"aggregate": "logodds"`;
- `"tau"`, the decision threshold of §4;
- `"mean_logodds"`, $m$ of §4 to 4 decimals, only when it gave the confidence. `sprt_fired` is then false, also at HIGH:
  every seat was asked, and the HIGH is not from $\Lambda$;
- on each vote:
  - `"p_reject"` (`null` without a usable readout);
  - `"evidence"` (`e_i`, rounded to 4 decimals);
  - `"calibration"` (the §3 tag).

`vote`-mode records are unchanged.

In every mode, a vote cast through a moving alias (§5) carries `"asked_model"`, the alias, next to
`"model"`, the version that answered. The groups of §4 use `asked_model` where it is present.

In both modes, a vote cast by a seat shown other evidence carries `"evidence_source"`. Votes of
seats on the common input omit it. The calibration of §5 reads it from the log.

## 7. Reading a decision agent's probability

The decision provider renders its answer as:

```
REJECT
p(APPROVE)=0.12  p(REJECT)=0.88  confidence=0.76  [jev-1.13.0: decision model, no reasoning]
```

- `p` is read only when the text carries the provider's tag `decision model, no reasoning`, and only
  when **both** `p(APPROVE)` and `p(REJECT)` are present and sum to within 0.05 of 1. The provider
  renders a missing probability as `0.00`, so such an answer is not read as a probability.
- Text agents are never read.
- The readout has two decimals, so `|r| ≤ logit(0.99) ≈ 4.60`.

## 8. Errors and edge cases

- **`aggregate` not in {`vote`, `logodds`, `learned`}:** `ValueError` (`learned`:
  [`learned-aggregation.md`](learned-aggregation.md)).
- **`aggregate="logodds"` or `"learned"` with `debate=True`:** `ValueError`. The CLI refuses the
  combination before reviewing anything: argparse error, exit 2.
- **No labelled history, or a missing or unreadable log:** every reviewer is uncalibrated
  (`capped` / `omega`), and the review runs.
- **Timeouts:** a timed-out agent contributes nothing, and its seat counts as answered for the
  early-stop test.
- **Retired personas and changed models:** a reviewer whose persona text or model changed starts
  uncalibrated. That includes an alias seat when its alias moves to a version without labelled votes.

## 9. Properties the tests check (`tools/test_logodds.py`)

1. **One model counts once.** Five uncalibrated REJECTs of one model at ω 0.5 pool to Λ ≈ −0.627:
   REJECT [LOW] in LOGIC. `vote` mode stops after 4 votes at Λ ≈ −2.51 with REJECT [HIGH].
2. **Models add up,** and agreeing models with a clear margin get MEDIUM.
3. **Uncalibrated decision evidence is capped** at the `vote`-mode step.
4. **The Platt fit learns the slope** (≈ 0.5) and **removes the base rate** (≈ 0 on an uninformative
   reviewer of an 80 %-clean history).
5. **Text rates** give exactly `ln 0.2` for a 9-of-10 rejector.
6. **Calibration is per reviewer:** retired persona votes and votes by another model are not used;
   only DEVELOPER labels count; `p_reject` from the vote field is used and clamped.
7. **Readouts:**
   - one without probabilities is not read;
   - prose is never read;
   - a `p` that contradicts the vote falls back to the vote.
8. **An unreadable log** (invalid bytes, non-object JSON lines) leaves agents uncalibrated.
9. **Decisions in all three domains:** τ, the SECURITY and PERFORMANCE cases of §4, and the
   normalised score measured from τ.
10. **Disagreement:**
    - it gives LOW even with a margin above ln 2;
    - a crossing reached while models disagree is not HIGH;
    - a single calibrated model beyond A stops alone.
11. **`run_review`:**
    - the boundary waits for whole models (seats +3, −1, −1 of one model are all asked, and the
      verdict does not depend on seat order);
    - two agreeing calibrated models reach HIGH;
    - the record carries the §6 fields;
    - `vote` mode is unchanged.
12. **Errors:** `logodds` with debate and an unknown mode raise `ValueError`; the CLI exits 2.
13. **Evidence sources (ADR 0002):**
    - two seats of one model with different evidence are summed, and the same two without a tag are
      averaged;
    - the tag survives save/load;
    - a tagged seat without an input is refused, and with one, each seat is shown its own input, in
      both modes;
    - debate refuses tagged seats, and still runs for untagged ones;
    - the log records the source of tagged seats only;
    - calibration keeps sources apart;
    - a file seat beyond B ends the review before the whole-commit seat is asked.
14. **Moving aliases** (§5; `tools/test_alias.py`, through the real provider with only its network
    method replaced):
    - answers of two versions are logged under two names, with the alias next to them, and neither
      calibrates the other; an answer that names no version is logged under the alias;
    - a seat that names its version matches votes logged under that short name;
    - two seats on an alias are one group for the early stop and the mean, also when two versions
      answer in one review;
    - a `learned` review on the alias equals the review of the same panel pinned to the versions that
      answer: after the alias has moved, when it moves between two seats, with a seat without labels,
      an abstaining seat or a SAST vote, and when the panel falls back to `logodds`;
    - the assumed version comes from the last logged answer through the alias, not from a vote of the
      same seat while it was pinned.

15. **Confidence without labels** (§4):
    - LOW, MEDIUM and HIGH on both sides and just inside each limit, with $\tau$ in SECURITY, and LOW when the mean
      contradicts the verdict;
    - verdict, $\Lambda$ and score unchanged on 300 random answers at $\omega = 0.5$;
    - every vote counts alike in the mean, whatever its weight and question, and two seats against the third are no LOW;
    - the mean is in the log and equals the risk list's number, and `sprt_fired` is false;
    - it holds for `jev-latest` answered by 1.16, for one seat alone, with `--no-early-stop`, after a seat or a text agent
      has timed out, and for `learned` mode without labels, also when the alias moves during the review;
    - it does not hold for another version, an alias whose version is not named, Laya, a text agent, a SAST vote,
      `--commit-context`, a whole file, a pure deletion or a calibrated seat, nor when only the first or only the last seat
      is on another version or shown other evidence;
    - no early stop at $\omega = 0.9$, where the capped evidence alone would cross $B$ after two seats;
    - but the early stop as before when a seat still to be asked cannot count, be it the last one or not: text agents, a
      calibrated seat, a seat shown other evidence, a seat on another version by the log;
    - `vote` mode as before;
    - `--fail-on HIGH` fails on a REJECT HIGH without labels (`tools/test_ranking.py`).

`.warf-experiments/logodds-replay/mutants.py` breaks the code eleven ways, one at a time, in a copy
of the package (calibration scope, the early-stop test, disagreement, readout check, contradiction
check, log decoding, mean versus sum, base rate, τ, persona filter, CLI check). The tests catch
11 of 11. `mutants_evidence.py` breaks the evidence-source change ten ways (pooling, early stop, refusal,
seat input, both again in vote mode only, debate refusing every seat, log write, a log key on
untagged votes, calibration); the tests catch all ten. `.warf-experiments/2026-12-31_level-without-labels/mutants.py`
breaks the confidence without labels 44 ways; the tests catch all 44.

## 10. Known limitations

- **An alias and the version behind it are two names:** in one panel, a seat on `jev-latest` and one on
  `jev-1.16` count as two models, and neither calibrates from the other's votes.
- **The confidence without labels was measured on changes of six C++ projects,** each with its own project context and
  checklist. Other questions, personas and languages use the same limits unmeasured.
- **A whole file that holds a patch,** such as a test with a diff in a string, counts as a change with added lines, for
  LOCATE and for the confidence without labels.
- **Only `jev` and `laya` report the version that answered.** A moving alias of a text provider
  (`claude-...-latest`) is still logged as requested.
- **Dashboards:** `dashboard.html` and `slide06` draw every session as a `vote`-mode ω·LLR trace,
  so a `logodds` session's detail trace does not match its logged Λ. Its verdict, confidence and
  `sprt_lambda` are right.
- **Directory review** skips a file already reviewed with the same input, profile and
  aggregation (since 2026-11-18; before, any earlier review of the path), so `--aggregate logodds`
  reviews a file that only has `vote` sessions again (policy.md §1).
- **Text agents state no probability,** so their evidence takes one of two values.
- **Out-of-fold replay on the 100 stored commits** (`.warf-experiments/logodds-replay/replay.log`,
  full pools, Claude's stored blinded probabilities standing in for a decision-style seat):
  - Jev + Laya + Claude: AUC 0.731, balanced accuracy 0.61;
  - Claude alone: AUC 0.737, balanced accuracy 0.65;
  - the same three in `vote` mode: AUC 0.616;
  - no gain over the best member.
