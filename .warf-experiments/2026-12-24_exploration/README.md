# Other ways to improve WaRF: free checks on stored answers (2026-12-24)

Teymur, 2026-12-24: "Then start exploring some other ways to improve WaRF. Your answer must include summary f your
findings."

**No model call and no download in this folder.** Everything below uses stored Jev answers, stored diffs and stored
verdicts of the Claude judges. All six natural-mix sets have been scored before, so every result here is
**exploratory**: it can choose what to test next, and it confirms nothing.

## In short (written after the checks)

1. **Most promising: Jev 1.16.** TypeSafe released it on 2026-12-16. It costs \$0.021 instead of \$0.042 per million input
   tokens; the price list shows this as a 50% discount without an end date. WaRF has never been measured with it, and
   the public pages make no claim about its quality. All 8,400 changes can be reviewed again without a clone for about
   \$2.18.
2. **Second: labels from git history instead of judged labels.** In a simulation, a recalibration on filtered git labels
   gains 2.0 points over WaRF without labels and equals WaRF today, which needs judged labels. The result depends on how the
   wrongly blamed changes look to Jev, which nobody has measured: it lies between $-1.4$ and $+3.1$ points.
3. **Useful now, without a better model: sort instead of reject.** By our estimate only about 2% of all changes carry a
   defect (check 5). At that rate a REJECT is right 6 to 7 times in 100, for every rule and for Haiku. As a sorted list
   WaRF does better: the riskiest 10% of the changes hold 48% of the defects today, 54% recalibrated, and 35% with Haiku.
4. **No gain:** the words of the diff, and the earlier fixes of the file.
5. **The panel still pays, but little:** in the recalibrated last step three seats beat the best single seat by 0.4 points
   ($p = 0.048$).
6. **A defect in WaRF, found on the way:** its default Jev model is the moving name `jev-latest`. WaRF logs that name, not
   the version that answered, so answers of 1.14 and 1.16 end up in one calibration history. Our tests name their versions
   and are not affected.

## Plan (written 2026-12-24 22:07, before any script)

**Already ruled out or closed, not repeated here:** more seats or personas, other aggregation of the three seats,
per-hunk review, reversed or old code, other-file seats, planted-defect self-test, history as prose, tools as voters,
ready-made weights, a Haiku seat ("Not yet").

**Data.** The natural mixes of six projects, 8,400 changes, half of them defects: Blender, Krita and Cataclysm-DDA
(2,000 each), RocksDB, DuckDB and PPSSPP (800 each). Ten stored folds per project. The references are the stored
rules: NO LABELS (the panel without labels of the project), PANEL3 (WaRF today) and MOS (recalibrated panel).
They must reproduce the known counts, caught / false alarms 3,211 / 1,037 and 3,286 / 927, before anything is read.

### Check 1: can WaRF get its labels from git history, without judges?

The recalibration needs labels of the project itself. Git history gives them for free: a later fix blames the change.
The judges confirmed only part of these. Their 10,069 verdicts are stored, so a filter can be tested.

- **Filter:** scores a blamed change from git data alone (size of change and fix, days between them, blamed lines, words
  of the fix's message and diff). Fitted on five projects, tested on the sixth.
- **Measures:** AUC, and the share of real defects among the best-scored 25% and 50%.
- **Useful if:** at least 70% are real among the best-scored 25%, on average over the projects, and at least 60% in each.
- **Then the real question:** a recalibration on labels as clean as the filter makes them, against NO LABELS and against
  PANEL3 with judged labels. The wrong labels are stood in for by the size-matched clean changes, whose Jev answers are
  stored; a real test would need Jev answers on the rejected changes.
- **Useful if:** it beats NO LABELS by at least 1.5 points and is not below PANEL3.

### Checks 2 and 3: does the diff's text, or the file's past, know something Jev does not?

- **WORDS:** a linear text score over the words of the added and removed lines (no path), fitted per project inside the
  training folds, as one more input of MOS.
- **PAST:** the number of earlier fixes in the same file and folder and the time since the last one, as numbers in the last
  step. The stored pool holds a random sample of each project's fixes, so this is a weakened version of the full
  history. Only fixes dated before the change count.
- **Worth a plan if:** at least +1.0 point over MOS on the 8,400 changes, Holm-corrected $p < 0.05$ over the three
  comparisons (WORDS, PAST, both), ahead in at least five of six projects, still ahead when the fit uses only
  the older 60% of the changes and is tested on the newer 40%, and no gain with the inputs shuffled.

### Check 4: does the last step still need three seats?

MOS with one seat instead of three, for each seat. The panel is justified if MOS beats the best single seat with the same
diff numbers, $p < 0.05$.

### Check 5: how useful is WaRF at a real defect rate?

All tests use half defects, half clean changes. In the drawn commits only about 2% carry a defect by the same rule.
Descriptive: precision of a REJECT at rates of 2, 5, 10, 20 and 50%, and the share of defects found when a person can look at
the riskiest 5, 10 and 20% of all changes, for one seat, PANEL3, MOS and Haiku.

### Check 6: Jev 1.16

Public information only. A test needs calls, so it needs Teymur's yes.

## Results (2026-12-24)

PANEL3 and MOS reproduce the known counts in every script. Scripts: `check1_filter.py`, `check1_learn.py`,
`check23_inputs.py`, `check45_use.py`, `controls.py`; each writes a `.log` of the same name.

### Check 1: labels from git history

**The filter misses its rule.** It asked for 70% real defects among the best-scored quarter and at least 60% in each project.

| Blamed changes, share that is a real defect | Blender | Krita | Cataclysm-DDA | RocksDB | DuckDB | PPSSPP | Mean |
|---|---|---|---|---|---|---|---|
| all | 49% | 44% | 49% | 50% | 34% | 39% | 44% |
| best-scored half | 68% | 57% | 64% | 71% | 45% | 54% | 60% |
| best-scored quarter | 76% | 64% | 69% | 82% | 53% | 58% | 67% |

The filter ranks real above wrong with AUC 0.72 on unseen projects; with shuffled verdicts 0.48.

**The recalibration meets its rule in the simulation.** Balanced accuracy on the 8,400 changes; the mean of five draws of the
wrong labels, and the comparisons for the draw in the middle.

| Labels of the project | Last step | Accuracy | Against no labels | Against WaRF today |
|---|---|---|---|---|
| none | WaRF without labels | 74.06 | | $-1.82$ |
| judged | WaRF today (PANEL3) | 75.88 | $+1.82$ | |
| judged | seats, size and file type | 77.95 | $+3.89$ | $+2.07$ |
| git, all blamed changes | seats, size and file type | 75.14 | $+1.05$ ($p = 0.05$) | $-0.77$ ($p = 0.13$) |
| git, best-scored half | seats, size and file type | 76.02 | $+1.96$ ($p = 9 \cdot 10^{-5}$) | $+0.14$ ($p = 0.78$) |
| git, best-scored quarter | seats, size and file type | 76.11 | $+2.08$ ($p = 2 \cdot 10^{-5}$) | $+0.26$ ($p = 0.59$) |

**But the simulation cannot settle it.** Jev never reviewed the wrongly blamed changes, so size-matched clean changes stand in
for them. The choice of stand-ins decides the result (best-scored half, separate draws):

| The wrong labels look to Jev like | Against no labels | Against WaRF today |
|---|---|---|
| any size-matched clean change | $+1.89$ | $+0.07$ |
| the more suspicious half of them | $+3.12$ | $+1.30$ |
| the less suspicious half | $-0.21$ | $-2.04$ |
| the least suspicious third | $-1.42$ | $-3.24$ |

The real test is to let Jev review the 2,002 wrongly blamed changes of the best-scored half: about \$1.04 at the price of
the current seats. A probe of 300 of them (about \$0.16) already shows which row of the table is the true one. The
inputs are stored; no clone is needed.

### Checks 2 and 3: words and past

| Further input of MOS (78.08) | Accuracy | Gain | $p$ (Holm) | Projects ahead | Newer 40% |
|---|---|---|---|---|---|
| WORDS | 78.44 | $+0.36$ | 0.35 | 4 of 6 | $+0.18$ |
| PAST | 78.06 | $-0.02$ | 0.96 | 1 of 6 | $-0.45$ |
| both | 78.36 | $+0.27$ | 0.61 | 3 of 6 | $-0.54$ |

Neither is worth a plan. Shuffled inputs give $-0.15$ and $-0.18$.

- **Would the test have seen a useful input?** Yes for the words: an invented input of the same strength (AUC 0.73) that is
  independent of Jev gains 2.8 points. So the words mostly repeat what WaRF already uses.
- **For the past only in part:** at its strength here (AUC 0.60) even an independent input gains only 0.3 points. The
  stored pool holds only a sample of the fixes. The full history was not tested and might be stronger.

### Check 4: one seat or three

| Last step with size, file type and token counts | Accuracy | Three seats against it |
|---|---|---|
| three seats (MOS) | 78.08 | |
| LOCATE alone | 77.68 | $+0.40$ (157 : 123, $p = 0.048$) |
| BOUNDARY alone | 77.44 | $+0.64$ (231 : 177, $p = 0.009$) |
| CHECKLIST alone | 77.01 | $+1.07$ (287 : 197, $p = 5 \cdot 10^{-5}$) |

By the rule the panel is justified, just. The other side of it: BOUNDARY alone with the diff numbers beats WaRF today by 1.56
points ($p = 10^{-4}$) at a quarter of the price.

### Check 5: a real defect rate

The rate of 2% is an estimate, not a measurement. Of 4,341 randomly drawn changes, 85 (2.0%) are blamed by a fix within
180 days, but 15,683 commits already known to be blamed had been set aside before the draw (`candidates.jsonl` of the six
defect sets). Counted with them, about 4% of all changes are blamed. The judges confirmed 44% of the blamed changes they
read (check 1), which leaves a little less than 2%, and some defects are never repaired. (Corrected on 2026-12-30: until
then the 2.0% stood here as the rate itself.)

| At 2% defects | One seat | WaRF today | Recalibrated | Size, file type and token counts only | Haiku |
|---|---|---|---|---|---|
| REJECT is right | 6% | 6% | 7% | 6% | 7% |
| defects among the riskiest 5% of the changes | 29% | 31% | 37% | 32% | 18% |
| among the riskiest 10% | 45% | 48% | 54% | 47% | 35% |
| among the riskiest 20% | 67% | 69% | 74% | 67% | 63% |
| defects found in 10% of the changed lines, best risk per line first | 31% | 30% | 34% | 22% | 30% |

- **Counted per change, much of this needs no Jev:** sorting by size, file type and token counts alone comes close to WaRF
  today. Counted per line read, Jev adds clearly more. Token counts say how often eight kinds of code elements, such as
  conditions, loops and calls, occur in the added lines. (Name corrected on 2026-12-30: until then the table said "size and
  type only".)
- **Haiku gives only yes or no,** so its list is in random order inside each group. Asked for a score it might do better.

### Check 6: Jev 1.16

- Source: OpenRouter's public model list and endpoint data, read 2026-12-24. Version 1.16, build 20261216, same context
  length as 1.14. No published accuracy, no retirement date for 1.13 or 1.14.
- The three seats need 12,352 input tokens per change on average. The 8,400 changes cost \$2.18 at today's price of
  1.16, or \$4.36 if the discount ends. The balance is \$7.74.

### The version name

With an offline stand-in for the service, answers from `jev-1.14-20261014` and from `jev-1.16-20261216` were both logged as
`jev-latest`. `warf/calibration.py` keys a seat's history by that name.

## Limits

Everything is exploratory, on sets scored before, and all six projects are C++. Nothing in WaRF was changed.
