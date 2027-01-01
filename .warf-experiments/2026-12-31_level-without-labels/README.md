# The confidence without labels, repaired (2026-12-31)

**In short.** Without labels WaRF now says HIGH, and it is right in 91% of those cases. Before, its three seats never said
HIGH. The level comes from the full probabilities that Jev 1.16 states. All 8,400 verdicts stay the same. The price is a gate
that now fires: `--fail-on HIGH` stops 62 of 1,000 changes at 2% defects, and 8 of them are defects.

The decision, its limits and the alternatives are in [ADR 0005](../../docs/adr/0005-confidence-without-labels.md). The idea
and its first measurement are in [`../2026-12-31_warf-vs-one-jev/README.md`](../2026-12-31_warf-vs-one-jev/README.md),
Section 1. This folder holds the checks of the code. No model was called; every answer is a stored one.

## What was checked

| Program | Question | Answer |
|---|---|---|
| `scope.py` | For which seats and models does the rule hold? What does HIGH mean once there are labels? | Jev 1.16 with one, two or three seats: HIGH is right in 87 to 92%. Older Jev: 86 to 92%, and 92, 99 and 94% with five persona seats on three projects. Laya: 80%, so it is left out. With labels: below |
| `replay.py` | Does WaRF's own code do what was measured, and nothing else? | Yes: 8,400 of 8,400 levels as measured. Verdict, score and $\Lambda$ are the same as in the code before |
| `replay.py` | And after the first labels, which raise the weights? | The verdicts are those of the code before, at every weight. $\Lambda$ differs where the old code stopped early |
| `mutants.py` | Do the tests notice a mistake in the change? | Yes: 44 of 44 deliberate breaks |

An independent review of the first version found one error, now fixed: with a seat of another model at the end of the panel,
the early stop was switched off for nothing, and REJECT HIGH was lost. The tests hold its cases. A second look at the
corrected version found no further error, only gaps in the tests and the texts, which are closed.

## The levels, from `replay.log`

| Confidence | Before: share, right | Now: share, right | Of 1,000 changes with 20 defects, now |
|---|---|---|---|
| LOW | 19%, 59% | 23%, 57% | 2.7 defects and 119 clean rejected, 1.6 and 128 approved |
| MEDIUM | 81%, 80% | 44%, 76% | 5.7 defects and 116 clean rejected, 1.9 and 382 approved |
| HIGH | none | 32%, 91% | 8.0 defects and 54 clean rejected, 0.1 and 182 approved |

"Right" counts half defects, half clean changes.

**After the first labels** the old code did say HIGH, but only for REJECT, and too often:

| Weight of each seat | REJECT HIGH before, right | REJECT HIGH now, right | APPROVE HIGH now, right |
|---|---|---|---|
| 0.50, no label | 0 | 1,906, 88% | 807, 97% |
| 0.67, one right label | 2,362, 86% | 1,906, 88% | 807, 97% |
| 0.75, five right and one wrong | 2,558, 85% | 1,906, 88% | 807, 97% |
| 0.90, eight right | 2,900, 84% | 1,906, 88% | 807, 97% |

**From ten labels of each class on** the seats are calibrated and $\Lambda$ gives the level, as before (`scope.log`). HIGH is
then said more often and is less often right than without labels:

| Labels of each class | HIGH: share, right | `--fail-on HIGH` stops, of 1,000 changes with 20 defects |
|---|---|---|
| none | 32%, 91% | 62, 8 of them defects |
| 10 | 61%, 85% | 122, 11 of them defects; in nine draws out of ten between 43 and 219, depending on the project and the labels |
| 360 to 900 | 60%, 87% | 109, 11 of them defects |

## Limits

- **The rule was found on these changes.** Its limits are WaRF's own and were not fitted, but a new project may give other
  shares. Per project HIGH is right in 87 to 95%.
- **Laya's labels are weak.** They come from the later history of the files, so its 80% is a rough figure. Its MEDIUM, right in
  50%, tells the same.
- **Jev may have seen later fixes** of these projects in its training
  (`../2026-12-25_jev-1.16/README.md`). That would make its HIGH look better than it is on new code.

## Reproduce

```
py scope.py                 # numpy; scope.log, a few seconds
py replay.py PYTHON         # numpy; PYTHON is the interpreter WaRF runs on (3.10 or later); replay.log, half a minute
PYTHON mutants.py           # mutants.log, a quarter of a minute
```

`replay.py` compares the working folder with commit `4d6e733`, the last one without the change.
