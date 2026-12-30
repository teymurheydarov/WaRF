# ADR 0004: A range ends with a list sorted by the seats' own probabilities

- Status: accepted (Teymur, 2026-12-26). The order is measured on stored answers only, not on a real sequence of commits.
- Date: 2026-12-26
- Builds on: [ADR 0001](0001-pool-calibrated-log-odds.md) (log-odds),
  [ADR 0003](0003-question-seats-and-learned-weights.md) (the three-seat panel on Jev 1.16)
- Spec: [`docs/spec/risk-list.md`](../spec/risk-list.md)

## Context

- **REJECT marks more than a person reads.** Without labels the recommended panel rejects about 30% of the changes. The
  summary names them in the order of the review.
- **The seats' probabilities order the changes well.** On the 8,400 stored reviews by Jev 1.16 the riskiest 10% of the
  changes hold 51.5% of the defects; with the largest change first it is 40.1%
  (`.warf-experiments/2026-12-26_recheck-1.16/README.md`, whose rule was fixed before any number was computed).
- **A list pays off only over many commits.** In gismo6 half of the commits that touch source files touch only one
  (1,939 of 3,865, merges left out). A range of commits did not work before (spec §2).

## Decision

1. **`review-commit A..B` reviews every commit of the range** and ends with the list of its changes.
2. **The order is the mean log-odds of the seats that stated a probability,** taken from the votes. $\Lambda$ is not used.
3. **Two orders:** by risk for a reader who counts changes, by risk per changed line (`--per-line`) for one who counts
   lines. Each is weak at the other's task (51.5% against 25.9%, and 37.4% against 24.7%).
4. **Verdicts, thresholds, exit codes and the session log stay as they are.**

## Evidence

Shares of the defects at 2% defective changes. Sources: the recheck above, and `checks.log` in
`.warf-experiments/2026-12-26_risk-list/`.

| Question | Result |
|---|---|
| Why not $\Lambda$? | Without labels the evidence of a seat is capped, and 39% of the defects share one value of $\Lambda$. The first 5% of the changes then hold 27.2% instead of 35.0% |
| Do labels help the order? | Not measurably: 52.3% against 51.5% in the first 10%, difference 95% $[-1.0, +2.2]$ points |
| May the early stop skip a seat? | Yes. It skips the third seat for 42% of the changes of a calibrated panel, and the first 10% then hold 51.0% |
| May sessions of an older Jev version be in the list? | Yes: half old and half new gives 49.0%, only old 46.5%. The output says so when it happens |
| Does the assumed defect rate of `--per-line` matter? | Hardly: from 0.2% to 10% it gives 36.0 to 37.4% in the first 10% of the lines |

## Alternatives considered

- **A separate command on the session log:** it would need new log fields (repository, full commit, size), and it could
  not name what was never reviewed.
- **Weights learned with size, file type and token counts:** the first 10% then hold 56.7%, but it needs labels of the
  project. Token counts say how often code elements such as conditions, loops and calls occur in the added lines.
- **Size alone, without a model:** 40.1% in the first 10% of the changes, but 4.7% in the first 10% of the lines.
- **Verdicts of text agents as a score:** a bare yes or no sorts worse than size (Haiku 35.1%). Such changes are named
  below the list.
- **Reviewing merges too:** a merge repeats the changes of its branch.

## Consequences

- **A person can stop reading at any row.** The list finds no more defects than REJECT for the same number of changes.
- **A range can be large.** WaRF asks before it starts more than 20 changes, except with `--json` or without a terminal.
  1,000 changes like those of the six C++ projects cost about \$0.27 on Jev 1.16 (three seats, price of December 2026) and
  take about 20 minutes, because they are reviewed one after the other.
- **Very large changes cost much more, and the question does not say so.** LOCATE sends the whole input once per 60 added
  lines, so the price of a change grows with its added lines times its length. In the last 100 changes of gismo6, four
  files with about 5,000 added lines each cost about \$1.66, the other 96 changes about \$0.12
  (`.warf-experiments/2026-12-26_risk-list/cost.log`).
- **Cheaper since 2026-12-29:** functions that the diff already shows whole no longer follow it a second time. By the
  same estimate the last 100 changes of gismo6 then cost about \$0.84, the four large files \$0.74 of it, and 1,000
  changes like those of the six projects about \$0.25.
- **Added 2026-12-27, where to look.** A trial on 54 real changes showed that a reader needs a place to start in each of
  them. A row now names LOCATE's line and the checklist questions answered yes; neither needs another request. LOCATE's
  line stands there only if LOCATE rejects (spec §5). For this the text of a checklist's vote names these questions, in
  the log and so in `--verbose` and `--json` of a single commit too. The rest of decision 4 stands.
- **Open:** a person's judgement of the first rows. In that trial Claude read them.
