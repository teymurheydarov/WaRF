# WaRF without the function context: nothing lost overall

Done 2026-12-29. Teymur: "Plan the test", then "Yes, run it". The rule was fixed before the first call, in
[PLAN.md](PLAN.md).

## In short

- **Question:** for each changed file WaRF sends Jev the diff and, below it, the whole functions around the changes
  (the "function context"). Does it judge at least as well with the diff alone?
- **Answer by the rule: yes, the function context may go.** The panel judges 76.94% of the changes correctly instead
  of 76.65%. That is no proven gain, but a loss of more than 0.16 points is ruled out.
- **The list sorted by risk** has 52.4% of the defects in its riskiest tenth instead of 51.5%.
- **One reservation, found afterwards:** where the function context adds lines that the diff does not show, the panel
  without labels was 0.95 points worse without them. This is a hint, not a proof.
- **Recommendation:** drop the function context only where it merely repeats the diff. Jev then loses only second
  copies of lines, and on the stored answers all main numbers are at least as good as today.
- **Built the same day,** as recommended: see [below](#built-the-last-column).
- **Price of the test:** \$1.60 of the approved \$1.80. \$3.52 are left.

## Result by the rule

| | With the context | Diff alone | Difference and 95% interval | Loss that had to be ruled out |
|---|---|---|---|---|
| Panel with labels, correct verdicts | 76.65% | 76.94% | $+0.29$ ($-0.16$ to $+0.73$) | more than 0.75: ruled out |
| Defects in the riskiest tenth of the list | 51.5% | 52.4% | $+1.0$ ($-0.6$ to $+2.5$) | more than 2.5: ruled out |

- Of the 4,200 changes with a defect the panel finds 3,213 instead of 3,191. Of the 4,200 without one it rejects 950
  instead of 952.
- 364 verdicts differ. In 194 only the diff alone is right, in 170 only the ordinary input ($p = 0.23$).

## Looked at afterwards: does the function context say anything new?

The panel without labels, which is the one for projects that have no calibration:

| Function context | Changes | With it | Diff alone | Difference and 95% interval |
|---|---|---|---|---|
| all changes, also those without one | 8,400 | 76.12% | 75.88% | $-0.24$ ($-0.70$ to $+0.22$) |
| only repeats lines of the diff | 3,473 | 76.82% | 77.08% | $+0.26$ ($-0.52$ to $+1.04$) |
| adds lines | 3,063 | 76.07% | 75.12% | $-0.95$ ($-1.84$ to $-0.05$) |
| adds lines and is at least half of the input | 767 | 74.19% | 71.71% | $-2.48$ ($-4.68$ to $-0.27$) |

- **Only a hint:** I looked at ten overlapping kinds of changes, so one or two such results can be chance. With labels
  the effect does not appear ($+0.26$ points where lines are added).
- **Still plausible:** a second copy tells Jev nothing. A line it has not seen may.

## Three ways to go on

| | Today | Dropped everywhere | Dropped where it only repeats the diff |
|---|---|---|---|
| Panel with labels | 76.65% | 76.94% | 76.76% |
| Panel without labels | 76.12% | 75.88% | 76.23% |
| Defects in the riskiest tenth of the list | 51.5% | 52.4% | 52.8% |
| Cost of the 8,400 changes | \$2.29 | 15.5% less | 6.7% less |
| Text for large new work in a header-only module, 49 files | | 61% less | 56% less |
| Text for the ordinary commits of that module, 54 files | | 54% less | 23% less |
| What Jev no longer sees | | the added lines, too | only second copies |

- **I recommend the last column.** It goes less far than the rule allows. What the middle column saves on top is a few
  cents, paid for with lines that Jev no longer sees.
- **It needs no new answers,** because each of its inputs was measured in this test. But I chose it after seeing the
  answers, so its numbers are a little too favourable. With labels, a loss of more than 0.23 points is ruled out.
- None of the three is proven to be better than another. The clearest difference is the last column against the middle
  one without labels: $+0.35$ points ($+0.02$ to $+0.67$, $p = 0.045$, not corrected for the number of looks).
- **Not measured:** sending only the added lines. It would save almost as much as the middle column. A test would cost
  about \$0.76. I do not recommend it now, because at most a few tenths of a point are at stake.

## Built: the last column

Teymur decided the same day: "Yes, change it". `enrich_patch` in `warf/context_extractor.py` now leaves the function
context out if the diff shows every one of these functions in one piece. If one of them is cut, all follow as before,
because that is what was measured.

- **On the 8,400 changes** the context goes in 3,451 and stays in 3,085. No dropped text has a line that the diff does
  not show. Of the 3,473 repetitions 22 stay: one to five of their lines stand in the diff, but at another place.
- **Quality on the stored answers:** 76.76% with labels, 76.24% without, 52.7% of the defects in the riskiest tenth of
  the list.
- **Price:** 6.7% less on these changes. Code with large headers saves more: the last 100 changes of gismo6 would cost
  \$0.84 instead of \$1.78, estimated as in `.warf-experiments/2026-12-26_risk-list/cost.py`.
- **For every model, not only Jev.** The plan wanted a removal for Jev panels only, because the test says nothing about
  other models. That was meant for the middle column. Here every line is still in the diff, so WaRF does it for all
  panels. How other models judge without the second copy is not measured.
- **Old labels stay valid.** After a full removal the plan asked for a new calibration. Here the panel judges 76.92%
  correctly even if it is calibrated on answers from before the change.
- **Some changes are reviewed once more:** WaRF recognizes a reviewed change by its input, and that is shorter now
  where the diff shows the functions whole.

## What this does not show

- It holds for Jev 1.16 and C++.
- For code with much added function text, dropping it everywhere could cost up to 4.7 points without labels.
- The older hint is mostly gone: BOUNDARY alone gains 0.004 in AUC, not the 0.016 measured on 300 changes.
- By seat, calibrated: BOUNDARY $+0.60$ points, CHECKLIST $+0.11$, LOCATE $-0.48$. None is proven once three seats are
  taken into account.

## Checks

| Check | Result |
|---|---|
| Part 1, gates P1 to P5 | all passed; Jev answers the ordinary input as on 2026-12-25 (correlations 0.990 to 0.992) |
| Completeness | 6,536 of 6,536 reviews, no errors, all 19,608 answers from one build |
| Was the input really shorter? | yes, in all 19,608 answers |
| Before the result was read | the stored answers give their known numbers; same changes, labels and folds on both sides; shuffled labels give 50.11% |
| Would the evaluation notice a difference? | yes: before the run, answers moved slightly towards or away from the truth gave $+1.25$ and $-1.08$ points |
| Second program | the same counts; twelve other fold splits give $+0.10$ to $+0.24$ points |
| Last column of the table above | recomputed by a separate program: the same three numbers |
| Is it really repetition there? | every line stands in the diff in all 3,473 changes, and every function in one piece in 3,451 |
| Does the built code do the same? | `built.py` rebuilds each file from the stored input and runs the old and the new code on it. The old code gives exactly the stored input for all 3,473 repetitions and 2,860 other changes. For the last 203 a line stands nowhere in the diff, so their text stays in any case |

## Files

| File | |
|---|---|
| `PLAN.md`, `FROZEN` | the plan as sent before the first call; its checksum (listed there as `README.md`) and those of the programs |
| `new.jsonl`, `again.jsonl`, `usage.jsonl`, `FROZEN_answers` | the 6,536 new reviews, the 60 control reviews, the cost, and their checksums before the evaluation |
| `gates.log`, `score.log`, `recompute.log` | part 1; the evaluation by the rule with all breakdowns; the second program |
| `after.py`, `mixed_second.py`, `blocks.py` and their logs | what was looked at afterwards, and the two checks of the last column |
| `built.py`, `built.log` | the built code on the 8,400 changes |
| `rows_alone.jsonl`, `score.json`, `gates.json` | rows and numbers for the evaluation |
| the other programs, `checks.log` | described in the plan |
