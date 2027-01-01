# Should labels change WaRF's answer with Jev 1.16? (2027-01-01)

**In short.** No: there is little to gain and much to lose. This test was to show whether the new rule for the confidence
([ADR 0005](../../docs/adr/0005-confidence-without-labels.md)) should stay in force once a project has ten labels of each class. For
the confidence it should: HIGH is then right in 91% instead of 85 to 87%. But ten labels of each class also start the
calibration of Jev's answers. With labels from a fair sample of the reviews it gains at most 0.6 points of right verdicts, counted with
half defects. If clean changes get a label only when WaRF has flagged them, it loses 1 to 38 points within 1,000 reviews, and
`--fail-on HIGH` then stops 0 to 5.5 of 20 defects instead of 8.6. **Proposal: where ADR 0005 holds (Jev 1.16 on the added lines of a
change), labels change neither verdict nor confidence.** Everywhere else WaRF stays as it is.

Stored answers only, no model call, no cost. WaRF's code is unchanged. [`PLAN.md`](PLAN.md) was written before the first number, and
its notes before the runs that they ask for. The fifth note was not blind: the independent check had already reported most of its
numbers.

## It depends on which reviews get a label

WaRF's policy (`warf/policy.md`, section 7) asks for a label whenever the truth becomes known. Its three examples are a HIGH REJECT that
was overridden (label APPROVE), a MEDIUM whose defect was confirmed, and a LOW that proved faulty (both REJECT).

| Reviews that get their true label | Right verdicts with ten labels of each class | Right verdicts after 1,000 reviews | REJECT then: of the defects, of the clean changes | `--fail-on HIGH` then stops, of 1,000 changes with 20 defects |
|---|---|---|---|---|
| none | 76.2% | 76.6% | 84%, 31% | 70, 8.6 of them defects |
| all | 76.5% | 76.9% | 84%, 30% | 124, 11.7 |
| as in this repository's log | 75.9% | 76.7% | 83%, 29% | 70, 8.7 |
| every REJECT | 71.7% | 73.5% | 59%, 12% | 10, 2.2 |
| every REJECT, and the other defects once found | 66.1% | 75.7% | 71%, 20% | 1, 0.3 |
| the stops (REJECT HIGH) | 63.2% | 68.9% | 82%, 44% | 47, 5.5 |
| the stops, and the other defects once found | 32.4% | 38.4% | 60%, 83% | 0 |
| the three examples of the policy | 28.1% | 42.6% | 64%, 79% | 79, 2.6 |

- **Ten labels of each class:** drawn at random from the reviews of the row; six projects, 200 draws.
- **1,000 reviews:** WaRF as it is today reviews 980 clean changes and 20 defects one after the other, and every label counts from the
  next review on. Three projects with 1,000 changes of each class, 60 histories each, measured on changes outside the history. The
  standard error of the difference to "none" is 0.1 to 1.4 points.
- **Right verdicts** are counted with half defects, as in all earlier tests.
- **This repository's log** (`.warf/sessions.jsonl`) has 252 early reviews by text agents, 62 of them labeled: 33 of 64 APPROVE, but
  only 12 of 115 REJECT HIGH. At these shares 1,000 reviews with 20 defects give about five labeled defects. That is too few for a
  calibration in 99% of the histories, partly because defects are rare here: in the log itself 26 of the 62 labels are on defects. With ten
  labels of each class HIGH is right in 83%, and the gate stops 180 changes instead of 62.
- **The rows "the stops" and "the three examples" mix two states.** Only 33 and 76% of these histories had ten labels of each class by
  then. In these alone 55 and 32% of the verdicts are right, and the gate stops 0 and 0.5 of the 20 defects.

**The cause.** A calibrated answer says how a change compares with the labeled ones. In the last five rows all labeled clean changes are
ones that WaRF had flagged. Two things follow:

- **The zero point moves.** Being flagged is then the normal case and no longer counts against a change. With every REJECT labeled,
  WaRF rejects fewer clean changes, but it also lets 41% of the defects pass instead of 16%.
- **The direction can turn** once the defects that WaRF had not stopped get a label too, as in the last two rows. On average Jev gives the
  clean changes that WaRF stopped a 96% chance of a defect, and the defects that it left at MEDIUM or LOW 62%. From these two groups the
  fit learns: the surer Jev is of a defect, the more likely the change is clean. Its slope falls below zero, and WaRF says the opposite of
  Jev. `fit_platt` has no guard against that.

What follows from the same runs:

- **WaRF does not repair itself** within the 1,000 reviews under any of the last five habits of the table.
- **No rule for the confidence repairs the verdict.** The new rule, the lower of two levels and `--aggregate learned` take it from the
  same labels.
- **The weights $\omega$ gain little too.** Without any calibration they change the right verdicts by $-1.2$ to $+0.4$ points.
- **The older versions of Jev behave alike:** 74.1% without labels, 75.2% with ten random labels of each class, and 70.0 and 63.1% in the
  two rows with every REJECT.

## The confidence, with labels from a fair sample

This was the planned test: 8,400 changes of six projects, half of them defects, labels drawn at random.

| Confidence from | Labels of each class | HIGH: share of the changes, right | `--fail-on HIGH` stops, of 1,000 changes with 20 defects |
|---|---|---|---|
| Jev's own numbers (ADR 0005) | none | 32%, 91% | 62, 8.0 of them defects |
| **today:** the sum of the calibrated answers | 10 | 62%, 85% | 124, 11.3 |
| | 360 to 900 | 60%, 87% | 109, 11.0 |
| **new rule:** Jev's own numbers, in spite of the labels | 10 to 900 | 32%, 91% | 62, 8.0 |

- **The rule fixed beforehand:** the new rule passes all four points. HIGH is right more often than today by 5.6 points with 10 labels
  [4.6, 6.5] and by 3.9 with 360 to 900 [2.9, 4.9] (97.5% intervals), in every project by 2 to 9.
- **The cause:** the three seats are one model and mostly agree, so their sum counts one opinion three times. One seat says HIGH for 15%
  of the changes and is right in 94%; the sum of three for 60%, right in 87%.
- **It is mostly a stricter line.** If today's rule said HIGH as rarely, it would be right 0.8 points less often with 10 labels and 1.2 to
  1.5 points more often from 50 on.

## What the proposal means

- **Given up:** 0.3 points of right verdicts with ten fair labels of each class, 0.6 with 50 or more; and 3 of the 11 defects that the
  gate catches today with fair labels, among 47 to 62 further stops.
- **Every seat is asked,** about \$0.04 more for 1,000 changes: a fifth of the \$0.19 that all seats cost.
- **WaRF itself does not notice when Jev does not know a project.** If every change gets the answers to another change, WaRF without
  labels says HIGH for 32% of them, and half of these are wrong. Fifty fair labels of each class would end that. None of the six projects
  is such a case. For a new one, a test by hand is quicker: take HIGH verdicts on ten known defects and on ten known clean changes. At
  least 15 of the 20 should be right. A Jev as good as here passes in 97% of the cases (90 to 100% by project), one with half of its
  answers exchanged in 35%, one that knows nothing in 1%.
- **What labels are still good for:** if every stop gets its label, the log shows how many stops were defects. WaRF's page on its
  own reliability (`warf/plot_reliability.py`) counts labeled reviews only. With chosen labels it misleads: with the examples of the policy
  10% of the labeled reviews were right, of all reviews 56%.
- **Where it does not apply,** WaRF stays as it is: whole files, `--commit-context`, pure deletions, other models and versions, text
  agents, seats that are shown evidence of their own (ADR 0002), mixed panels, and the default mode `vote`. There the three Jev seats need
  labels before they say HIGH. A panel of four agents, or of three with SAST, can reach a HIGH REJECT without any.
- **Where the calibration stays, its risk stays.** A guard could limit it: take only the slope from the labels, not the shift, and treat a
  seat with a slope of zero or less as not calibrated. The independent check got 76.0 to 76.6% right verdicts that way under six of the
  habits. It found the idea on the same data, so it needs a plan of its own. `--aggregate learned` stays as an option.
- **`warf label` goes on** storing labels and moving the weights. But where the proposal holds, every seat counts with the starting weight
  0.5. The stored weights would count again for a version of Jev to which ADR 0005 does not apply, because weights belong to the text of a
  seat, not to the model.

## The other rules

- **The lower of two levels,** Jev's own and the calibrated one, was the first proposal of this test. The independent check rejected
  it. With ten labels of each class from the stops its gate stops fewer than one of 1,000 changes. And it overlooks a Jev that is only
  weaker: with half of the answers exchanged it says HIGH for 20% of the changes, and about 28% of these are wrong.
- **The mean of the calibrated answers** notices a weaker Jev (HIGH for 3% of the changes or less). But with good answers it is too
  strict: HIGH for 14% of the changes; the plan asked for 16%.
- **`--aggregate learned`** passes the four points with 360 to 900 fair labels of each class (HIGH 20%, 94% right). With 20 or 50 it has
  1.0 or 0.4 points fewer right verdicts than today.

## Limits

- **Who labels what in use is not known.** One row comes from a real log, but its reviews were trials on chosen files. The other rows are
  assumptions. Real labels can also be wrong.
- **"Labels change nothing" could not fail this test,** because the others are measured against it. What the numbers show is that today's
  calibration can do harm.
- **The limit of 90% for HIGH** in the third note is missed in the three large projects even without labels (89.8%).
- **The same 8,400 changes** as in the earlier tests, six C++ projects. One change is one file of one commit.

## Checks

- **WaRF's own code** decides as these programs do: 2,520 reviews with random labels (`replay_labels.log`), and 18 whole histories with its
  own log, weights and label function (`loop.log`): 18,720 reviews, no difference in verdict, level, seats or calibration. The
  weights did not decay, because a history takes no time here.
- **An independent check** looked three times. It overturned the first conclusion, got the same numbers from its own programs, also for the
  loop, and corrected the text. It did not recompute the row of this repository's log with ten labels.
- **Fair to today's rule?** The order of the seats and the early stop change how often its HIGH is right by at most 0.4 points.
- **Controls:** with a true label for every review the loop ends like the simpler program `habits.py` (HIGH for 52 and 53%, 87% right).
  With 200 or more shuffled labels of each class today's rule, the calibrated mean and `learned` never say HIGH; with perfect answers every
  HIGH is right.

## Reproduce

```
py with_labels.py             # the planned test; about half a minute, Python 3.9 with numpy
py both.py                    # the first two notes of the plan; half a minute
py habits.py                  # the third and the fifth note: ten labels by habit, and the test by hand; half a minute
py loop.py PYTHON             # the fourth and the fifth note: 1,000 reviews one after the other; three minutes
py replay_labels.py PYTHON    # WaRF's own code with random labels; half a minute
```

PYTHON is the interpreter that WaRF runs on (3.10 or later). Every program writes its log next to itself.
