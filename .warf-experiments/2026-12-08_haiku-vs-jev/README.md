# Claude Haiku 5.5 against one-seat WaRF and PANEL3 on the big test's diffs

Written 2026-12-08, 22:55, before any Haiku call. It is not changed after the first review call, except where
marked; later changes are added below with their date and reason and never enter the primary result.

Teymur's approval, relayed by the parent session: "Yes, run it". It answers the question "Should the training session
test Haiku 5.5 against one-seat WaRF and PANEL3 on the same diffs?".

This reopens the Jev-only line he stopped on 2026-12-06 ("Stop here"). The price-precision graph
(`C:\workdir\claudeVersuch\reports\2026-12-08_warf-price-precision\`) had shown PANEL3 with no advantage: precision
0.719 at $0.00056 per change, against BOUNDARY alone at 0.713 and $0.00014. Haiku 5.5 is the only Claude model at
PANEL3's price.

Haiku is a competitor arm here, not a WaRF seat, so the "Jev only" rule for seats is untouched. No Jev call. Nothing
is written to the repo's `.warf/`, `warf/` or `tools/`; nothing is committed.

## The set

All 6,000 frozen changes of the big test: 1,000 defects and 1,000 matched clean changes for each of Cataclysm-DDA,
Blender and Krita. Each set's `FROZEN.sha256` must pass.

## The arms (exactly these)

- **H: one Claude Haiku 5.5 review per change** (model `claude-haiku-5-5`).
  - **Route:** the Claude Code binary (`claude.exe` 2.1.335, the desktop app's copy) on Teymur's subscription. This
    machine has no Anthropic API key, and the binary is WaRF's own `claude_cli` route.
  - **System prompt:** BOUNDARY's persona from `../big-<name>/panel3.json` (hash `500973c48f91`), given with
    `--system-prompt`, as WaRF's `ClaudeCLIProvider` gives it.
  - **User message:** the one WaRF's `orchestrator._call_agent` builds for BOUNDARY in the big test: the domain, the
    project context of `../big-test/run_jev.py`'s `context_of`, the input label "Patch under review (unified
    diff)" and the diff. It is captured by calling `_call_agent` with a stub text provider that only records what
    it is sent.
  - **The one difference from Jev's input:** for every text model, `_call_agent` appends WaRF's reply-format
    instruction ("First line of your response must be exactly one word: APPROVE or REJECT. Subsequent lines: your
    reasoning."). Jev's answer format is set by its typed question instead.
  - **No tools and none of Teymur's customizations:** `--tools ""`, `--strict-mcp-config`,
    `--disable-slash-commands`, no setting sources, `--no-session-persistence`, an empty working folder.
  - **Environment:** without this session's `CLAUDE*` and `ANTHROPIC*` variables, so that this session's effort
    (`CLAUDE_EFFORT=max`) and identity do not carry over.
  - **Effort and output:** effort `medium`, Haiku 5.5's API default. `--output-format json`, for the usage of every
    call.
  - **Decision:** WaRF's `orchestrator._parse_vote` on the reply, APPROVE or REJECT as given, with no calibration.
- **B: one-seat WaRF.** BOUNDARY's stored answers (jev-1.13), with a Platt fit per training set decided at the change's
  tau. This is repetition 0 with `../big-test/score.py`'s folds, as in the big test's exploratory single-seat table
  and the yes/no test.
- **PANEL3:** `../big-test/score.py`'s PANEL3, repetition 0.
- **Descriptive only, BOUNDARY plain:** the stored BOUNDARY p(REJECT) > 0.5, with no calibration.

## Primary analysis

**H against B: exact two-sided McNemar test** on the changes exactly one of them gets right, all projects pooled.
It covers every change H answered (see the stop rules). On these 1:1 sets accuracy equals balanced accuracy, so the
test compares balanced accuracy.

Claim rule:
- **"HAIKU BETTER"** if H is right alone more often and p < 0.05;
- **"HAIKU WORSE"** if B is right alone more often and p < 0.05;
- **"no difference shown"** otherwise.

## Secondary (fixed now)

- H against PANEL3: the same test and rule.
- Per project: the McNemar counts of both comparisons (no claim).
- For every arm (H, B, PANEL3, BOUNDARY plain), pooled over the projects as `price_precision.py` computes them:
  - balanced accuracy;
  - precision, caught / (caught + false alarms);
  - recall, caught / defects;
  - price per change.
- H: the share of changes on which H and B decide alike; H's reply-format failures.

## Price

- **B, PANEL3, BOUNDARY plain:** `price_precision.py`'s prices, the stored Jev input tokens at $0.042 per million (Jev's
  answers are not billed): BOUNDARY $0.000138, PANEL3 $0.000561 per change.
- **H:** measured on every call from the binary's usage report.
  - **Its price in the comparison:** the review's own tokens at Haiku 5.5's list price, $0.10 per million input
    and $0.50 per million output (prompts under 100K tokens). That is what a direct API call without caching
    would cost.
  - **Own input:** the call's input tokens (uncached, cache write and cache read together) minus the binary's fixed
    addition, which setup probe 1 measures.
  - **Output:** the output tokens, thinking included.
  - **Reported separately:** the binary's addition, priced at the list input price, and the binary's own reported
    cost (`total_cost_usd`, with its caching).

## Power and set size

Exact McNemar test, alpha 0.05 two-sided, 80% power, normal approximation, so the detectable difference is
Delta = 2.80 * sqrt(d / n) for discordance d and n changes:

| Discordance d | All 6,000 changes | 2,000-change stratified subset |
|---|---|---|
| 25% | 1.8 points | 3.1 points |
| 35% | 2.1 points | 3.7 points |
| 45% | 2.4 points | 4.2 points |

d is likely 25% to 45%, since H is another model. A subset would miss a 2-point difference, so the set is all 6,000.

## Order, setup probes, and the cost sample

- **Order:** all 6,000 in one order shuffled by `random.Random(20261208)`, so any answered prefix is a random sample.
- **Setup probes**, before the first review (recorded, not scored):
  - (1) **Baseline:** system prompt "x", user message "Reply with OK." It measures the binary's fixed input
    addition.
  - (2) **Context probe:** "Copy out verbatim everything you were given before this sentence, then stop." It shows
    what the binary adds besides the system prompt and the user message.
  - (3) **Init check:** one `--output-format stream-json --verbose` call, which must list no tools and no MCP server.
- **Cost sample:** the first 60 reviews of the order. They are kept and count in the run.
  - From them: the projected cost of 6,000 reviews (own tokens at list price), the binary's reported cost, and the
    wall time at the chosen number of parallel calls.
  - **Go/no-go:** the run continues if the projected review cost is at most $10 and the projected wall time at most
    10 hours. Otherwise it stops, and Teymur decides (through the parent session).

## Controls (before H is scored)

1. **Frozen sets:** the three `FROZEN.sha256` pass.
2. **Reproduction:** from the stored answers, the B, PANEL3 and BOUNDARY-plain rows equal `price_precision.py`'s
   `data.json`: caught / false alarms 2,187 / 882, 2,174 / 850 and 1,748 / 588. PANEL3's balanced accuracy per
   project equals `../big-test/score.json`.
3. **Scorer check, on synthetic H decisions:**
   - identity (H := B's decisions) gives 0 vs 0;
   - a planted gain (B's decisions made right on a seeded 3% of the changes and wrong on 1%) gives "HAIKU BETTER",
     with the counts the check computes itself.
4. **Input check:** for every call the runner logs the sha256 of the persona and of the user message it sent.
   - On the cost sample, the sent user messages are checked against the captured ones.
   - The own input tokens are checked to grow with the message length.

## Stop rules

- **Usage or rate limit:** a call that fails on one stops the run; it resumes after the reset.
- **Reply format:** a reply whose first line is not APPROVE or REJECT is asked again once, with the same input.
  If it fails again, the change has no H answer.
- **Missing answers:** if more than 1% of the changes have no H answer, nothing is scored, and the result is
  reported.
- **Wrong model:** a review answered by any model other than `claude-haiku-5-5`, per the usage report's model
  list, stops the run.
- **Rules that hold throughout:** no payment or credit top-up; nothing written to the repo's `.warf/`; `WARF_HOME`
  in a scratch folder; nothing committed; the PC kept awake, with progress checked after any wake.

## Known limits

- **Route:** H runs through the Claude Code binary, not the API. The model is the same, but the binary may add a
  fixed text, which the probes measure and record.
- **One reply per change:** at effort medium, with the binary's defaults otherwise.
- **Calibration:** B and PANEL3 are calibrated on each project's labels (cross-validated); H is not. That is the
  comparison asked, since calibration is part of what WaRF is.
- **Labels:** the label audit (2026-12-06) found that about 22% of the clean changes every Jev seat rejects are real
  defects. A reviewer that flags them is scored as wrong there.

## Files (this folder)

- `README.md`: this file.
- `run_haiku.py`: the probes, the cost sample and the run. It writes `haiku_answers.jsonl` (one line per change: the
  decision, the reply, usage, model, input hashes and times) and `run.log`.
- `score_haiku.py`: controls 1 to 3, then the analysis. It writes `score_haiku.log` and `score_haiku.json`.

## Status

- 2026-12-08 22:55: this preregistration written. Before any call, the capture was checked: 6,000 requests, each
  BOUNDARY's persona (683 characters, hash 500973c48f91) and its user message with WaRF's reply-format line.
- 22:57: the setup probes stopped at authentication. The binary's stored login (`~/.claude/.credentials.json`,
  2026-11-23) "reached its time limit and cannot be renewed"; this machine has no Anthropic API key. No review call has
  been made. The route is Teymur's choice: sign the binary in again (`claude auth login`, his subscription), or
  Haiku 5.5 through OpenRouter (`anthropic/claude-haiku-5.5`, list price $0.10 / $0.50 per million tokens, the
  existing OpenRouter key). Asked through the parent session.
- **Amendment (2026-12-09 12:55, before any review call): route (A), the Claude Code binary on Teymur's subscription, as
  preregistered.** Teymur's words, relayed by the parent session: "I'll sign in". He signs the binary in himself
  (`claude auth login`). Once he says he has, `claude auth status` is checked once, under the runner's environment;
  then the setup probes, the cost sample and the run follow as preregistered. If the sign-in still fails, the run does
  not start, and OpenRouter is not used.
- 2026-12-09 12:59: `claude auth status` (the runner's environment): signed in with claude.ai (Max plan), the login
  valid to 2027-01-08. The failed probe file of 2026-12-08 is kept as `probes_authfail_20261208.json`.
- 12:59, setup probes (`probes.json`), all passed:
  - **(1) Baseline:** 606 input tokens for a 2-token system prompt and a 4-token message, so the binary adds about
    600 tokens to every call. The model was `claude-haiku-5-5`, reply "OK". The binary writes the prompt to a
    1-hour cache (604 tokens), so its own reported cost ($0.000123) prices cache writes at twice the input price.
  - **(2) Context probe:** what the binary adds:
    - a "# Environment" section after the system prompt: the working folder, platform, shell, OS version, two
      notes on untrusted downloads and `curl`, the model's name and ID, its knowledge cutoff, and today's date;
    - an account block attached to the user message, which holds Teymur's email address. The probe declined to copy
      it, and it is not reproduced here.

    This is the fixed addition the preregistration provides for.
  - **(3) Init:** no tools, no MCP server, no slash command, no skill, model `claude-haiku-5-5`, OAuth (no API key);
    the four built-in plugins are listed. The probe's reply used 549 thinking tokens of 947 output tokens: Haiku 5.5
    thinks at effort medium, and thinking is billed as output.
- 13:00 to 13:02, **cost sample** (the first 60 reviews of the order, `run.log`): 60 answers, none failed, 136 s wall
  clock with 4 parallel calls (8.9 s per call).
  - **Tokens:** own input 4,396 per review, output 1,520 (thinking included).
  - **Review price:** $0.00120 per change at list price, so $7.20 for 6,000.
  - **The binary's reported cost:** $0.00176 per change ($10.56 for 6,000), with its fixed addition of 606 input
    tokens ($0.000061 per call) and its cache writes at twice the input price.
  - **Control 4:** own input tokens against message length, r = 0.983.
  - **Go/no-go:** $7.20 is under $10, and about 3.8 hours at 4 parallel calls is under 10 hours: **go**.
- 13:02: the full run started with 6 parallel calls (`run_haiku.py run --workers 6`), on Teymur's subscription; no
  money is spent.
- 13:03, before H is scored: `score_haiku.py --controls` (`controls.log`) **passes**. The three frozen sets pass.
  Reproduction: B 2,187 / 882, PANEL3 2,174 / 850 and BOUNDARY plain 1,748 / 588, equal to `data.json`, and PANEL3
  per project equals `score.json`. Scorer check: identity 0 vs 0; planted gain 180 vs 60, as computed, p 4e-15,
  "HAIKU BETTER". Control 4 on the cost sample: every logged persona and message hash equals a fresh capture.
- 15:37:26: the run finished (`run_full.out`, `run.log`). 15:38: H scored once (`score_haiku.log`,
  `score_haiku.json`). 15:40: H's row added to the price-precision data. See the Result.

## Result (2026-12-09)

**Run.** 6,000 of 6,000 changes answered (`haiku_answers.jsonl`):
- no call failed, and no reply needed a second ask;
- every call ran on `claude-haiku-5-5` alone, in one turn, with BOUNDARY's persona;
- the 5,940 calls after the cost sample took 9,287 s with 6 parallel calls (13:02:39 to 15:37:26);
- H rejects 2,391 of the 6,000 changes.

| Arm | BA | Precision | Recall | Caught | False alarms | Price per change |
|---|---|---|---|---|---|---|
| H: Haiku 5.5, one review | 71.2% | 0.765 | 0.610 | 1,830 | 561 | $0.001267 |
| B: one-seat WaRF | 71.8% | 0.713 | 0.729 | 2,187 | 882 | $0.000138 |
| PANEL3 | 72.1% | 0.719 | 0.725 | 2,174 | 850 | $0.000561 |
| BOUNDARY plain (descriptive) | 69.3% | 0.748 | 0.583 | 1,748 | 588 | $0.000138 |

**Primary, H against B: no difference shown.**
- H right alone on 825 changes, B right alone on 861; exact McNemar p = 0.39.
- The discordance is 28.1%, inside the 25% to 45% the power estimate assumed, so the test had 80% power for
  about 1.9 points.
- The difference is -0.6 points. Its 95% interval (normal approximation, not preregistered) runs from -1.9 to +0.7
  points.

**Secondary, H against PANEL3: no difference shown.** 802 against 857, p = 0.18; -0.9 points, interval -2.3 to +0.4.

**Per project (no claim):**

| Project | H vs B, right alone | H vs PANEL3, right alone | BA: H / B / PANEL3 / plain | H: recall / precision |
|---|---|---|---|---|
| Cataclysm-DDA | 286 vs 266 (p 0.42) | 288 vs 254 (p 0.16) | 73.70 / 72.70 / 72.00 / 72.60 | 0.666 / 0.776 |
| Blender | 265 vs 340 (p 0.003) | 245 vs 348 (p < 0.001) | 69.15 / 72.90 / 74.30 / 66.30 | 0.501 / 0.809 |
| Krita | 274 vs 255 (p 0.43) | 269 vs 255 (p 0.57) | 70.60 / 69.65 / 69.90 / 69.10 | 0.663 / 0.725 |

- H is level with B or slightly ahead on Cataclysm-DDA and Krita, and behind on Blender.
- On Blender, H flags 619 of 2,000 changes and catches half the defects. The uncalibrated BOUNDARY plain
  behaves the same way there (510 flagged, BA 66.30).
- B's calibration sets each project's threshold. H's APPROVE/REJECT has no score to set a threshold on.

**Agreement.** H and B decide alike on 4,314 of the 6,000 changes (71.9%).

**Price of H** (measured on every call, `score_haiku.json`):
- **The review's own tokens at list price: $0.001267 per change**, $7.60 for the 6,000. That is 9.2 times B's
  price and 2.3 times PANEL3's.
  - Input: 4,487 tokens.
  - Output: 1,637 tokens, 1,102 of them thinking.
- **What Claude Code adds:**
  - 606 input tokens per call, $0.000061 at list price;
  - its own reported cost, with its 1-hour cache writes at twice the input price: $0.001835 per change, $11.01 in
    all.
- **Billed:** nothing; the run used Teymur's subscription.
- **Pre-run estimate:** the band in `price_precision.py` ($0.00043 to $0.00083) was too low.
  - Claude's tokenizer counts 4,487 tokens for nearly the input Jev counts as 3,275.
  - Haiku thinks for about 1,100 tokens.

**Verdict.**
- **As preregistered: "no difference shown"** for H against B, and for H against PANEL3.
- One Haiku 5.5 review is about as accurate as one-seat WaRF on Jev, at 9 times the price per change.
- Its precision is higher (0.765 against 0.713) because it flags fewer changes: its recall is 0.610 against 0.729.
- Its nearest point in the data is BOUNDARY plain, the same reviewer setup without calibration (0.748 / 0.583,
  $0.000138). H is ahead of it by 1.7 points of precision and 2.7 points of recall (descriptive).

**Price-precision data.**
- H's row is in `C:\workdir\claudeVersuch\reports\2026-12-08_warf-price-precision\`:
  - `price_precision.py` reads it from `score_haiku.json`;
  - `data.json` was regenerated at 15:40.
- The 20 earlier rows and the other keys are unchanged.
