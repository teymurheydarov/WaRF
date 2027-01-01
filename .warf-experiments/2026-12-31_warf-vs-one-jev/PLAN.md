# WaRF against one Jev: free tests of new ideas

Written 2026-12-31, before any number of this folder was computed. Teymur: "Explore more ideas on improving WaRF. Position them
from the view WaRF vs one Jev". No model call; stored answers only.

## What is compared

- **Set:** the 8,400 changes of the natural mix, six projects, 4,200 defects and 4,200 clean changes.
- **WaRF:** the panel of 2026-12-29, three seats on `jev-1.16`. The function text is left out where it only repeats the diff.
- **One Jev:** always two of them. BOUNDARY is the documented verdict seat. LOCATE is the strongest seat, but nobody knew that before
  the labels were there. Each with labels (its own Platt fit) and without (its own verdict).
- **A gain counts only over both,** and is given in points of balanced accuracy, the mean of defects found and clean changes passed.

## Tests and their rules

| | Idea: what one Jev cannot do | Test | Passes if |
|---|---|---|---|
| **A** | **Ask its own predecessor.** Jev 1.16 reads differently from 1.13 and 1.14 (correlation 0.85; a repeated question 0.99) | MIX5: the panel plus BOUNDARY on 1.13 and LOCATE on 1.14, five seats, WaRF's rule with labels | at least $+1.0$ point over the panel, exact McNemar $p < 0.05$, **and** at least 0.5 points over SAME5 |
| **B** | **Stop early.** Ask the other two seats only when the first one is unsure | the first seat's margin decides below which the others are asked; the limit is chosen on the other five projects, as the smallest one that costs at most 0.1 points there | at most 0.2 points below the panel at 75% of its tokens or less |
| **C** | **Know when it is unsure** | each arm decides only its surest half of each project's changes | the 95% interval of panel minus LOCATE lies above 0 at 50% (30% and 70% are secondary) |
| **D** | **Survive a broken reader** | one seat approves everything, rejects everything, or gives another change's answer | description only |
| **E** | **Count votes inside a seat** | the number of CHECKLIST's questions answered yes as an extra column of the joint fit | at least $+1.0$ point over the joint fit without it, $p < 0.05$ |

- **SAME5,** the control of A: the same five seats, but BOUNDARY and LOCATE are asked a second time on 1.16, with the other form of the
  input. If more answers alone helped, SAME5 would gain as much as MIX5.
- **Also reported for A:** MIX3 (BOUNDARY on 1.13 instead of 1.16, no more calls than today), PAIR (LOCATE on 1.16 and on 1.14), the
  same arms without labels, and the share of the defects in the riskiest tenth.
- **D also counts** in how many of 18 cases (six projects, three sets of answers: old versions, 1.16 with and without the function text)
  each single seat is the best one, and how far the panel and each seat fall behind the best.

## Controls, before any result is read

1. The counts of 2026-12-25 and 2026-12-29 come out again.
2. A fourth seat that is a copy of LOCATE, and one of pure noise, must not pass the rule of A.
3. A planted seat that knows a little and errs independently of the others ($d' = 0.6$) must pass it.
4. For C: with the margins shuffled, the accuracy must be the same at every coverage.

## Reading

- A, C and E are three tests: their $p$ values are corrected by Holm.
- All of it is exploratory: the same 8,400 changes were used in earlier rounds. A test that passes earns a plan of its own.

## Amendment, 2026-12-31 10:44, after the first run of A to E (exploratory from here on)

- **Correction of C:** changes with equal margins were first taken in file order, where defects come first. They now count in random
  order. The single Jev without labels now uses its own verdict and its own confidence, as written above; before it was the capped
  value WaRF adds.
- **What C showed:** without labels, WaRF's margin orders its surest decisions worse than one Jev's own confidence. Suspected cause:
  WaRF caps each seat's evidence before adding, so its surest changes all tie. **F** tests it: the same decisions, but ordered by the
  mean of the three uncapped log-odds.
- **What A showed:** the same question on two versions agrees less (0.75) than two questions on one version (0.82 to 0.86). **G** looks
  at every choice of up to five of the six stored seats (three questions on two versions), with the choice made on the other five projects.

## Second amendment, 2026-12-31 14:39, before any number of `haiku.py`

Teymur: "Add a column 'effects against Haiku' in a new table. One may argue that the very same ideas can be applied to Haiku". It concerns
the first three ideas of the summary: the confidence level, reading in company, two seats instead of three with labels. Stored answers only:
one review by Haiku 5.5 for each of the 8,400 changes (9, 17 and 24 December). Exploratory.

- **Two questions for each idea:** what does WaRF with the idea gain over Haiku as it is, and what if Haiku gets the same idea?
- **Confidence level.** Measure: the share of the changes decided alone at 85, 90 and 95% right decisions, as in `reliability.py`, with and
  without labels of the project. Haiku returned a verdict and a text, no number. Its arms are therefore: the verdict alone; the verdict with
  what its text shows (thinking tokens, length, a fixed list of hedging words); the verdict with the size and type of the change; all of it.
  Weights come from the other five projects, or from the project's own labels. WaRF gets the same help from the size, so that both sides are
  treated alike.
- **A Haiku that says how sure it is** was never asked. Two estimates: (1) two normal distributions with Haiku's strength
  $d=\Phi^{-1}(\text{found})+\Phi^{-1}(\text{passed})$; (2) WaRF's own evidence with noise added until it finds as many defects as Haiku at
  Haiku's number of false alarms. The first one is used only if it reproduces the measured shares of WaRF, BOUNDARY and LOCATE within 5 points.
- **Reading in company** cannot be measured on either side. Reported: the price for both, and how often Haiku changes its verdict when it is
  asked the same thing twice (420 defects), because an average over several readings also removes that.
- **Two seats:** the lead over Haiku and the price, with three seats and with two.
- **Controls:** Haiku's known counts (2,609 and 706); a random order gives 0%, a perfect one 100%; the fit gains nothing from a column of
  noise; the answers of the second run do not look different from those of the first run on the same defects, since Haiku read the defects
  and the clean changes on different days.
- **After the first run, 14:43:** the hedging words fail their control (the second run uses more of them on the same defects, $z = 3.4$),
  so they could tell the run instead of the defect. They are left out. Added: the same measure on the size-matched changes, where Haiku read
  defects and clean changes in one run, and the second estimate with the size of the change told as well.
