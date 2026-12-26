# Claude Haiku 5.5 on the natural mix

Written 2026-12-24, before any call. Teymur: "Measure Haiku on a realistic mix". Later changes are added to the log with
their date and reason; they never change the comparisons fixed here.

## In short

- **Question:** how accurate is one Haiku 5.5 review on the natural mix, where the clean changes are drawn at random from
  the history, compared with one Jev seat, WaRF today and the recalibrated panel?
- **What is missing:** Haiku has read the 4,200 defects (2026-12-09 and 2026-12-17) but none of the 4,200 new clean
  changes. Only its false alarms on them are unknown.
- **Calls:** 4,620 reviews: the 4,200 clean changes and, in the same shuffled queue, 420 defects a second time, to see
  whether Haiku still answers as it did.
- **Cost:** no money (Teymur's Claude subscription, as in both earlier runs), about 2 hours.
- **No change in WaRF.** Haiku is a competitor here, not a seat; "Haiku seat: Not yet" stands.

## The set

| | Blender | Krita | Cataclysm-DDA | RocksDB | DuckDB | PPSSPP |
|---|---|---|---|---|---|---|
| Defects, stored Haiku answers | 1,000 | 1,000 | 1,000 | 400 | 400 | 400 |
| New clean changes, to review | 1,000 | 1,000 | 1,000 | 400 | 400 | 400 |
| Of the defects, reviewed again | 70 | 70 | 70 | 70 | 70 | 70 |

These are the 8,400 changes on which the three Jev arms were scored (`rows*.jsonl` of `../2026-12-20_mos-unmatched`,
`../2026-12-22_mos-krita`, `../2026-12-22_mos-pooled`, `../2026-12-23_shipped-test`).

## The review

One review per change, exactly as on 2026-12-09 and 2026-12-17 (`../2026-12-08_haiku-vs-jev/README.md`, "The arms"):
model `claude-haiku-5-5`, effort medium, BOUNDARY's persona as system prompt, the user message WaRF builds for a text
model with the project's context, no tools, an empty working folder, the Claude Code binary on the subscription. The
decision is the first word of the reply. The binary is the one installed today; the earlier ones are gone.

`run_haiku_nat.py` uses the runner of 2026-12-17 and replaces only the list of changes. Order:
`random.Random(20261224)`. A change is asked at most twice; after that it has no answer.

## The arms

| Arm | Decision | Labels of the project |
|---|---|---|
| **Haiku** | its verdict | none |
| Jev alone | BOUNDARY, Platt-calibrated, ten folds | its other judged changes |
| WaRF today (PANEL3) | three calibrated seats, summed | its other judged changes |
| Recalibrated panel (MOS) | joint fit with the diff features, ten folds | its other judged changes |

The defects count with their stored first answer, not with the second one.

## Analysis (fixed now)

- **Measure:** balanced accuracy on all 8,400 changes, with defects found and false alarms.
- **Comparisons:** Haiku against each of the other three. Exact two-sided McNemar test on the changes Haiku answered, Holm
  over the three, 0.05.
- **Descriptive:** each project; the three large and the three small sets; classes of added lines; Haiku's price per change
  at list price, from its own tokens as on 2026-12-09.

**Known in advance.** The other three arms are known: 74.63%, 75.88% and 78.08%. Haiku finds 2,609 of the 4,200 defects
(62.1%). It is therefore level with WaRF today at 435 false alarms (10.4%) and with the recalibrated panel at 250 (6.0%).
On the size-matched clean changes it raised 718 (17.1%). With no false alarm at all it would reach 81.1%.

**Power:** with 28% discordant changes, as on the size-matched set, the test detects 1.6 points with 80%.

## Gates (all before Haiku's result is printed)

- **G1, inputs:** for all 4,200 defects the rebuilt message has the hash stored with the earlier answer, so context, code
  and format are the same.
- **G2, probe:** the setup probes of 2026-12-17 (no tools, no servers, the right model), then the first 40 reviews. Go if
  the whole run is projected at most 4 hours and \$10 at list price, and every sent message equals a fresh capture.
- **G3, answers:** at most 1% without an answer; no other model.
- **G4, drift:** on the 420 repeated defects the second answers are compared with the first. If one direction of change
  prevails with $p < 0.05$ (exact McNemar test), the stored answers are not used, nothing is scored, and Teymur decides
  whether the defects are reviewed again.
- **G5, scorer:** it reproduces Haiku's stored counts on the size-matched sets (1,830 / 561 and 779 / 157) and the counts of
  the three Jev arms on the natural mix (3,177 / 1,108, 3,211 / 1,037 and 3,286 / 927); PANEL3 in Haiku's place gives
  0 : 0 against PANEL3; with permuted labels Haiku scores $50 \pm 1.7\%$.

## Known limits

- The three Jev arms learn from the project's judged labels, Haiku does not. That is part of what WaRF is.
- Haiku gives no probability, so its threshold cannot be moved to the natural mix.
- The recalibration on RocksDB, DuckDB and PPSSPP was computed after their results were known; it was not a planned test
  there.
- Half of the changes are defective, far more than in a repository.

## Rules kept

No payment or top-up. A usage limit stops the run; it resumes after the reset. Nothing is written to the repo's `.warf/`,
nothing is committed, no WaRF code is changed.

## Log
- 2026-12-24, 14:54: G1 PASS (4,200 of 4,200 stored hashes equal, `check.log`); the scorer rehearsed with made-up answers.
  Programs frozen in `FROZEN.sha256`. No call yet.
- 14:54 to 14:55: **G2 PASS** (`probes.json`, `run.log`): Claude Code 2.1.355, no tools, no servers, only
  `claude-haiku-5-5`, a fixed addition of 650 input tokens (606 in the earlier runs). First 40 reviews: none failed, 40 of
  40 messages as captured, \$4.60 at list price and 1.6 hours projected for all 4,620. These answers count.
- 14:55: plan sent to Teymur, then the full run started with 8 parallel calls.
- 16:08: run finished: 4,620 of 4,620 answers, none missing, 73 minutes with 8 parallel calls. Answers frozen in
  `FROZEN_answers.sha256`, then scored once (`score.log`, `score.json`, frozen in `FROZEN_results.sha256`).

## Result (2026-12-24)

All gates passed. G4: of the 420 repeated defects 354 got the same verdict, 29 moved to REJECT, 37 to APPROVE ($p = 0.39$).

| Arm | Balanced accuracy | Defects found | False alarms | Haiku against it, right alone | Holm $p$ |
|---|---|---|---|---|---|
| **Haiku** | **72.65%** | 2,609 | 706 | | |
| Jev alone | 74.63% | 3,177 | 1,108 | 1,036 : 1,202 | $5 \cdot 10^{-4}$ |
| WaRF today (PANEL3) | 75.88% | 3,211 | 1,037 | 960 : 1,231 | $2 \cdot 10^{-8}$ |
| Recalibrated panel (MOS) | 78.08% | 3,286 | 927 | 918 : 1,374 | $4 \cdot 10^{-21}$ |

**Haiku is worse than each of the three on the natural mix.** On the size-matched changes it had been level with PANEL3
(72.51% each, 1,166 : 1,166). Price: \$0.00123 per change at list price, against \$0.00056 for the three Jev seats.

A second program (`reports/2026-12-22_warf-recalibration/compare_data.py`) counts the same pairs from the raw answers.

**Exploratory, after the result** (`why.py`, `why.log`, `sizes.py`, `sizes.log`; $p$ values uncorrected):

- **Labels explain part of the lead.** Without labels of the project the Jev panel has 74.06% and is 1.40 points ahead of
  Haiku (1,241 : 1,123, $p = 0.016$) instead of 3.23. Jev's own verdict, one seat without labels, has 70.95% and is 1.70
  points behind Haiku (934 : 1,077, $p = 0.0015$).
- **At Haiku's number of false alarms** PANEL3 finds 2,710 defects and MOS 2,963, Haiku 2,609.
- **Why Haiku's false alarms do not fall** (718 size-matched, 706 here): the new clean changes are smaller, but at equal
  size they draw more false alarms, from Haiku and from PANEL3. For Haiku the two effects cancel.
- **Smallest changes** (at most 3 added lines): Haiku 312 of 622 defects with 272 false alarms, PANEL3 287 with 304.
