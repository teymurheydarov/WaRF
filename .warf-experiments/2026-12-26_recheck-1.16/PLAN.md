# Two open ideas again, on the stored answers of Jev 1.16

Written 2026-12-26 06:49, before any number of this folder was computed. Teymur: "Yes, recheck them", in answer to: shall I
recheck the two remaining ideas for WaRF on the stored Jev 1.16 answers? Later changes are added to the log with their date
and reason.

**No model call.** The ideas come from `../2026-12-24_exploration/README.md` (its checks 1 and 5), where they were measured on
the old versions (BOUNDARY on 1.13, LOCATE and CHECKLIST on 1.14). Since then the panel moved to 1.16
(`../2026-12-25_jev-1.16/README.md`). All sets have been scored before, so every result here is **exploratory**.

## In short

- **Labels from git history:** does WaRF's recalibrated last step, fitted on labels that a later fix gives for free, still gain
  enough over WaRF without labels? On 1.16, WaRF without labels is already 2.06 points better than before.
- **A list sorted by risk instead of REJECT:** how many of the defects are in its first changes, with and without labels, and
  is it better than a list sorted by size?
- **Data:** the 8,400 changes of the natural mix, six projects, half defects, with the answers of both versions.

## What the stored answers do not contain

The simulation of 24 December needs changes with a wrong label: a later fix blames them, but the judges found no defect.
It used the 4,200 size-matched clean changes as stand-ins. **Jev 1.16 has never reviewed these.** Two replacements, neither
with a new call:

| Stand-ins for the wrong labels | Diff numbers | Answers of the three seats on 1.16 |
|---|---|---|
| **A**, the changes of 24 December | their own | predicted: those of one of the 5 most similar clean changes with answers of both versions; similar in the three old answers and in $\ln(1 + \text{changed lines})$, same file type |
| **B**, the changes the judges really rejected | their own, from their stored diffs | predicted: the same, but similar in lines added, lines removed and hunks only, because these changes were never reviewed by any version |

- The change that lends its answers always comes from the training folds of the same project, never from the tested fold.
- A changes only the version against 24 December, so **A is the main result**. B removes one assumption of 24 December (that
  wrongly blamed changes are as large as the size-matched clean ones) and shows how much depends on it.

## Idea 1: labels from git history

Everything else as in `check1_learn.py`: ten folds, only the training labels change, five draws, the labels are all blamed
changes or the best-scored 50% or 25%, last step PANEL3, "size and type" or MOS. Tested on the judged labels.

- **Main number:** best-scored 50%, "size and type", stand-ins A, on 1.16.
- **Rule, the same as on 24 December:** the idea stays useful if it gains at least 1.5 points over WaRF without labels (76.12% on
  1.16) and is not below WaRF with judged labels (76.65%).
  - Met: the paid test stays worth proposing (2,002 reviews, about \$0.52; its probe of 300, about \$0.08).
  - Not met: I recommend to drop it. The favorable case below is reported, but does not change this.
- **How the wrong labels look to Jev** decided the result on 24 December. The same four cases again: any stand-in, the more
  suspicious half, the less suspicious half, the least suspicious third.
- **Ceiling:** the same labels without any wrong one.

## Idea 2: a list sorted by risk

One list per rule; the changes are weighted so that 2% of them carry a defect, the measured rate.

| Rule | Needs labels of the project |
|---|---|
| WaRF without labels, by its $\Lambda - \tau$ | no |
| WaRF without labels, by the mean log-odds of its seats, $\frac{1}{3}\sum_s \ln\frac{1-p_s}{p_s} - \tau$ | no |
| PANEL3 (WaRF with labels) | yes |
| MOS (recalibrated) | yes |
| size and file type, no Jev | yes |
| largest change first, no Jev | no |
| Haiku (stored, only yes or no) | no |

- **Why two rules without labels:** without labels every seat's evidence is capped, so many changes get exactly the same
  $\Lambda$. A list cannot order these; the uncapped mean can.
- **Measures:** share of all defects among the riskiest 5, 10 and 20% of the changes; share found when a person reads 10% of all
  changed lines, best risk per line first; how often a REJECT is right.
- **Ties:** changes with the same risk count as randomly ordered (the exact expected value). The program of 24 December sorted
  ties in the order of the file, where the defects of a fold stand first. That favors rules with many ties, so its table is
  computed again both ways.
- **Rule:** a list is worth a plan if the list **without labels, by the mean log-odds** on 1.16
  1. holds more defects in its riskiest 10% than the list "largest change first", and
  2. finds more defects in 10% of the changed lines than each order without Jev (size and file type; smallest change first),

  each with a 95% bootstrap interval above 0 and ahead in at least five of the six projects.

## Controls

| Control | Passes if |
|---|---|
| Reproduction | the recorded numbers of 24 December (old versions) and the counts of 25 December (1.16) come out exactly |
| Predicted answers | wrong labels taken from clean changes whose 1.16 answers are known: true and predicted answers give the same accuracy within 0.5 points, for A and for B |
| Permuted labels | 50% $\pm$ 1.6 points |
| Random order | 5, 10 and 20% of the defects in 5, 10 and 20% of the changes |
| Second program | own reader, own fit, no shared code: the main numbers within 0.3 points (labels) and 1 point (list) |
