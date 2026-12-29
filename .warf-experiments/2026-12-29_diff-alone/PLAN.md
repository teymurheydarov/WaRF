# Does WaRF judge as well without the function context?

Plan, written 2026-12-29 before any call. Teymur: "Plan the test". The run needs his yes.

## In short

- **Question:** for each changed file WaRF sends Jev the diff and, below it, the whole functions around the changes.
  Does the panel judge at least as well with the diff alone?
- **Why ask:** the appended functions cost 15% of the bill on the 8,400 measured changes and about 60% on a
  header-only module, and mostly they repeat the diff. An older, smaller measurement points to slightly better answers
  without them, but does not show it.
- **Price:** \$1.61 expected, at most \$1.80. The balance is \$5.12.
- **Time:** about 20 minutes of answers from Jev, then the evaluation.
- **Outcome:** one of two, by a rule fixed here: leave the function context out, or keep it.

## What changes and what stays

| | With the context (stored) | Diff alone (new) |
|---|---|---|
| Input | the diff and the functions around the changes | the diff |
| Model | `jev-1.16`, build 20261216, in all three seats | the same |
| Questions, windows of LOCATE, project contexts | as measured on 2026-12-25 | the same |
| WaRF's code | the frozen copy of 2026-12-25 | the same copy |
| Calibration | ten folds per project, one fit per seat | the same folds, fitted on the new answers |

The set is the one of 2026-12-25: 4,200 changes with a defect and 4,200 without, from six C++ projects. Not all of
them need new answers:

| Function context of the change | Changes | New answers |
|---|---|---|
| none: the input is the diff alone already | 1,864 | no, the stored ones count for both sides |
| only repeats lines of the diff | 3,473 | yes |
| adds lines that the diff does not show | 3,063 | yes |

That leaves 6,536 changes. All of them are needed: with half of them, a loss of 0.75 points could be excluded only
every second time, even if there is none.

## Part 1: 660 reviews, \$0.16

- 600 changes with the diff alone, 50 with and 50 without a defect per project. They belong to the 6,536.
- 60 of these changes also with the ordinary input, to see whether Jev still answers as on 2026-12-25.
- Nobody looks at accuracy here. Five gates decide whether part 2 starts:

| Gate | Passes if |
|---|---|
| P1 | at least 594 of the 600 and 59 of the 60 reviews are complete |
| P2 | all answers come from the build of the stored ones |
| P3 | the 60 use exactly the stored number of tokens, and the whole test comes to \$1.75 or less at the price really charged |
| P4 | Jev has not drifted: for each seat, new against stored answers to the ordinary input, a correlation of at least 0.95, a mean difference of $p$ of at most 0.05, and a sign test with Holm-corrected $p \ge 0.05$ |
| P5 | the two inputs are judged so alike that the main result will be known to $\pm 0.70$ points or better |

If a gate fails, the test ends there and has cost \$0.20 at most.

## Part 2: the other 5,936 changes, \$1.45

It starts by itself when all five gates pass. It stops when the balance is empty, when another build of Jev answers,
or at \$1.60 for this part. A stopped run can be continued; no answer is paid twice.

## The rule

- **Main number:** the balanced accuracy of WaRF's panel with labels on all 8,400 changes, now 76.65%. Compared change
  by change with the exact McNemar test and a 95% interval.
- **Second number:** the list sorted by risk, which needs no labels. If 2% of the changes have a defect, its riskiest
  tenth now holds 51.5% of the defects. The 95% interval comes from 2,000 bootstrap draws.

**The function context is left out if both conditions hold:**

1. The panel is better ($p < 0.05$), or no difference is shown and a loss of more than 0.75 points is excluded.
2. For the list, a loss of more than 2.5 points is excluded.

**In every other case it stays**, also when the result is unclear.

The limit is stricter than the 1.0 point of the test of Jev 1.16. That switch halved the price; this one saves less.

## What the test can show

From 100 simulated tests per row. The simulated answers correlate by 0.94 with the stored ones, as in the older
measurement.

| True effect of the diff alone on the panel | Context left out by the rule |
|---|---|
| $+0.8$ points | 100% |
| $+0.4$ points | 100% |
| none | 82% |
| $-0.4$ points | 20% |
| $-0.8$ points | 1% |

- If the two inputs are answered more alike (0.97) or less alike (0.90), "none" gives 96% or 68%.
- A true gain of 0.8 points would also be *shown* as a gain in 87% of the tests, one of 0.4 points in 25%.
- A real loss of about 0.4 points can slip through in one of five tests. A loss of 0.8 points practically cannot.

## What follows

| Result | Then |
|---|---|
| Leave it out | I recommend the change and prepare it after a separate yes. It is one call in `warf/cli.py`. It should apply to panels on Jev only, because this test says nothing about other models. Projects with labels need a new calibration; for these six the new answers are enough. |
| Keep it | Nothing changes. Sending only the lines that the diff does not show would be a different idea and a new test. |

## Limits

- **The older measurement is weak.** One seat, Jev 1.13, 300 changes: AUC $+0.016$, 95% interval $-0.004$ to $+0.036$.
  Half of those changes, the 150 defects, are in this set too. So the result is also given without them, and for the
  three projects that measurement never saw.
- **A handicap for the diff alone:** the questions of LOCATE and CHECKLIST were chosen while the context was there.
- **Code with much more context than these projects:** the test only gives breakdowns, for the 1,408 header files with
  a function context and the 980 changes where it is at least half of the text. They are too few for a verdict of
  their own.
- **C++ only.** The set has also been scored before, though never for this question.

Breakdowns without a verdict: the panel without labels, each seat, each project, five size classes, the three kinds of
context in the table above.

## Checked before, without a call

| Check | Result |
|---|---|
| Requests of all 8,400 changes in both forms | 6,536 differ by exactly the missing text, 1,864 are the same |
| Today's WaRF against the frozen copy | the same requests for all 660 reviews of part 1 |
| Price | on 128 changes with measured tokens the estimate of the saving is off by 1.8% |
| Gates | pass on the stored answers; each of six planted faults fails exactly its gate |
| The whole test against a stand-in for Jev on this PC, giving the stored answers | ends at 0 : 0 in both programs; it stops at an empty balance, another build and a fourfold price, and after a stop or failed requests it continues without a double answer |
| Answers moved towards or away from the truth | the rule says "leave out" and "keep"; a second program gets the same counts |
| The rule on eight made-up results | as written above |

These checks found two mistakes, both corrected before this plan: a fit that could run away on shuffled labels, and a
rule that would have removed the context after a small but proven loss.

## Files

| File | |
|---|---|
| `run_alone.py` | dry run, part 1, part 2 |
| `gates_alone.py` | the five gates, with a self-test |
| `rows_alone.py`, `score_alone.py` | rows for the evaluation; the evaluation by the rule |
| `recompute_alone.py` | the main numbers again by a second program, with twelve other fold splits |
| `power_alone.py`, `price.py` | the simulated tests; the price |
| `same_today.py`, `rehearse.py` | the comparison with today's WaRF; the rehearsal |
| `checks.log`, `dry.json`, `price.json`, `probe_ids.json` | output of the checks, sizes of all requests, price, the changes of part 1 |
| `FROZEN` | SHA-256 of this plan and of the programs, before the first call |
