# Two open ideas again, on the stored answers of Jev 1.16

2026-12-26. Teymur: "Yes, recheck them", in answer to: shall I recheck the two remaining ideas for WaRF on the stored Jev 1.16
answers? The plan with its rules was fixed at 06:49, before any number was computed: [`PLAN.md`](PLAN.md) (checksum in
`PLAN.sha256`). **No model call.** Both ideas come from `../2026-12-24_exploration/README.md`, where they were measured on the
old versions. All sets have been scored before, so every result here is **exploratory**.

## In short

1. **A list sorted by risk: the rule is met, so it is worth a plan.** Without any labels, the riskiest 10% of the changes hold 51%
   of the defects on 1.16 (46% on the old versions, 40% if the largest changes come first, 35% with Haiku). Sorted by risk per
   changed line, the first 10% of the changed lines hold 37% of the defects (size, file type and token counts without Jev: 22%).
   Both parts of the rule hold in all six projects.
2. **Labels from git history: the rule is not met, so I recommend to drop them. It is close.** On 1.16 the simulated gain over WaRF
   without labels is 1.21 points instead of 1.96; the rule asked for 1.5. With the real sizes of the wrongly blamed changes it is
   1.61.
3. **The list needs no labels.** Calibration on judged labels brings nothing measurable (52.3% against 51.5%).

**What the list does not do:** it finds no more defects than REJECT for the same number of changes. WaRF without labels rejects 30% of
the changes and finds 81.4% of the defects; the first 30% of the list hold 81.5%. The list puts the likely defects first, so a
person can stop at any point.

## The list sorted by risk (idea 2 of the plan)

All shares are for an estimated defect rate of 2%. A change is one file of one commit. The risk of the first two rows is the mean
log-odds of the three seats, $\frac{1}{3}\sum_s \ln\frac{1-p_s}{p_s} - \tau$, lowest first. The last column is a second order of the
same risks: by risk per changed line. The row "size, file type and token counts" was called "size and file type" until 2026-12-30, and
still is in `PLAN.md`. Its token counts say how often eight kinds of code elements, such as conditions, loops and calls, occur in the
added lines.

| Rule | Needs labels | Riskiest 5% | 10% | 20% | 10% of the lines |
|---|---|---|---|---|---|
| **WaRF without labels, mean log-odds, 1.16** | no | **35.0%** | **51.5%** | **70.5%** | **37.4%** |
| the same on the old versions | no | 30.3% | 46.5% | 67.0% | 32.1% |
| WaRF without labels, by its $\Lambda$, 1.16 | no | 27.2% | 51.7% | 70.4% | 34.3% |
| WaRF with labels (PANEL3), 1.16 | yes | 36.0% | 52.3% | 71.0% | 35.4% |
| recalibrated (MOS), 1.16 | yes | 40.4% | 56.7% | 76.9% | 38.8% |
| size, file type and token counts, no Jev | yes | 31.8% | 46.9% | 66.8% | 22.4% |
| largest change first | no | 26.4% | 40.1% | 58.5% | |
| smallest change first | no | 0.9% | 1.9% | 3.8% | 16.4% |
| Haiku (only yes or no) | no | 17.5% | 35.1% | 63.2% | 30.2% |

**In plain numbers:** of 1,000 changes, 20 carry a defect. WaRF without labels rejects about 300 of them and finds 16 of the 20. In
its sorted list, the first 50 changes already hold 7 of the 20, the first 100 hold 10, the first 200 hold 14.

**The rule** (list without labels, mean log-odds, 1.16; 95% bootstrap intervals):

| Comparison | Gain in points | Ahead in |
|---|---|---|
| riskiest 10% of the changes, against largest first | $+11.4$ $[+8.0, +14.9]$ | 6 of 6 projects |
| 10% of the lines, against size, file type and token counts | $+15.0$ $[+10.0, +19.2]$ | 6 of 6 |
| 10% of the lines, against smallest first | $+21.0$ $[+17.7, +24.4]$ | 6 of 6 |

`PLAN.md` words the second row without the token counts: against size and file type alone the gain is $+14.5$ $[+10.7, +18.0]$, ahead
in 6 of 6 projects, so the rule is met that way too (`size116.py`, added on 2026-12-30).

**Further findings (descriptive):**

- **1.16 sorts better than the old versions:** $+5.0$ points $[+2.6, +7.8]$ in the riskiest 10%, $+5.3$ $[+2.6, +8.2]$ by lines, ahead in
  all six projects.
- **Counted per change, much of it needs no Jev:** against size, file type and token counts (a fit that needs labels) the gain is
  $+4.5$ $[+1.1, +8.1]$, and only in four of six projects: in Blender that fit sorts better (7 points), in DuckDB about equally
  well. Counted per line, Jev adds clearly more.
- **Labels:** PANEL3 $+0.8$ $[-1.0, +2.2]$. Only the recalibrated panel sorts better by change, $+5.3$ $[+2.6, +7.9]$, in four of
  six projects; by lines this is not shown, $+1.4$ $[-2.5, +5.2]$.
- **Sort by the seats' answers, not by $\Lambda$.** Without labels the evidence of a seat is capped. 7.2% of all changes, with 39% of
  the defects, therefore share one and the same $\Lambda$ near the top, and $\Lambda$ cannot order them. In the first 5% the mean log-odds
  holds 35.0% of the defects, $\Lambda$ only 27.2%.
- **By lines** the reader opens more changes: 10% of the lines are spread over about 158 of 1,000 changes.

**What building it needs:** WaRF already logs every seat's `p_reject` in `logodds` mode. The list is a new view on that log,
without a new model call. Today's summary prints the rejected files in the order of the review.

## Labels from git history (idea 1 of the plan)

Balanced accuracy on the 8,400 changes; git labels are the best-scored half of the blamed changes, 60% of them right on average.

| Labels of the project | Last step | Old versions | Over no labels | Jev 1.16 | Over no labels |
|---|---|---|---|---|---|
| none | WaRF without labels | 74.06 | | 76.12 | |
| judged | WaRF with labels (PANEL3) | 75.88 | $+1.82$ | 76.65 | $+0.54$ |
| judged | seats, size and file type | 77.95 | $+3.89$ | 79.25 | $+3.13$ |
| **git, stand-ins A (main)** | seats, size and file type | 76.02 | $+1.96$ | 77.33 | $\mathbf{+1.21}$ |
| git, stand-ins B | seats, size and file type | 76.48 | $+2.42$ | 77.73 | $+1.61$ |
| git, if no label were wrong | seats, size and file type | 77.50 | $+3.44$ | 78.65 | $+2.54$ |

- **Rule: not met.** $+1.21$ points where 1.5 were asked. The other half of the rule holds: $+0.67$ against WaRF with judged labels
  ($p = 0.18$).
- **It is close.** Stand-ins B use the true sizes of the wrongly blamed changes and give $+1.61$. The plan named A as the main result, so
  this does not change the outcome, but it says that the idea is not dead.
- **Why the gain shrank:** WaRF without labels improved by 2.06 points on 1.16, the panel with git labels only by 1.31.
- **How the wrong labels look to Jev still decides:** as suspicious as the more suspicious half of the clean changes $+2.67$, any
  clean change $+1.19$, the less suspicious half $-0.75$, the least suspicious third $-1.94$.
- **What would settle it:** Jev 1.16 reviews 300 of the wrongly blamed changes (about \$0.08), then the other 1,702 (about \$0.44).

**What the stored answers did not contain.** I had told Teymur that both ideas could be rechecked on the answers we have. For the
labels this was only partly true: the changes that stood in for wrong labels on 24 December were never reviewed on 1.16.
Their answers were therefore predicted from similar clean changes that have answers of both versions (stand-ins A and B in
`PLAN.md`). On changes whose answers are known, predicted and true answers give the same accuracy within 0.27 points.

## Controls

| Control | Result |
|---|---|
| Reproduction | the table of 24 December comes out exactly, and so do its four cases of wrong labels and the counts of 25 December |
| Predicted answers | at most 0.27 points from the true ones (limit 0.5) |
| Permuted labels | 200 shuffles: 49.92% on average, standard error 0.09, so no leak (see below) |
| Random order | 5.0, 10.0 and 20.0% of the defects in 5, 10 and 20% of the changes |
| Ties | the program of 24 December sorted ties in the order of the file; in random order its table stays the same to 0.1 points |
| Second program (`second.py`) | labels within 0.11 points (limit 0.3), list within 0.5 points (limit 1) |

**The limit for permuted labels was too tight.** The plan asked for $50\% \pm 1.6$ points. The first run had five shuffles: their mean of
50.6% is inside, but the highest one, 53.3%, is not. The limit was three standard errors of random guesses. A last step fitted on
shuffled labels does not guess; it points in some random direction and is right or wrong on many changes at once. One shuffle
therefore scatters with a standard deviation of 1.22 points, and 20% of them fall outside the limit. The 200 shuffles
(`shuffles116.py`) were added for this reason; the first five of them repeat the recorded ones exactly.

## Limits

- **Exploratory:** these 8,400 changes have been scored several times, and all six projects are C++.
- **Jev 1.16 may know later fixes** of these projects from its training. This would help the list as well.
- **The defect rate of 2%** is an estimate, not a measurement. Check 5 of `../2026-12-24_exploration/README.md` says how it
  comes about (corrected on 2026-12-30).
- **The defects are sampled apart from the clean changes** and weighted down to 2%. No list was made of a project's real sequence of commits.

## Files

| Program | What it computes | Time |
|---|---|---|
| `labels116.py` | labels from git history, both versions | 1 min |
| `list116.py` | the sorted lists, both versions | 40 s |
| `second.py` | the main numbers again with other code | 50 s |
| `ties116.py` | changes with equal risk; the list against REJECT at the same length | 2 s |
| `shuffles116.py` | permuted labels, 200 shuffles | 80 s |
| `size116.py` | the second row of the rule against size and file type alone | 8 s |

Each writes a `.log`, the first two also a `.json`. Run with `py` (Python 3.9 with numpy).

## Log

- 06:49 plan fixed. 06:51 `labels116.py`, 06:52 `list116.py`, 06:54 `second.py`: each ran once, and nothing in them was changed
  after a result.
- Added after these results, while writing them up: `ties116.py` (two statements of this file had no program behind them) and
  `shuffles116.py` (reason above). Neither changes a result.
- Added on 2026-12-30: `size116.py`, because the fit without Jev in `list116.py` has the token counts too. It changes no result.
