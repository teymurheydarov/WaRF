# Does Haiku know when it is sure, if it is asked?

Written 2026-12-31, before any call. Teymur: "One may argue that the very same ideas can be applied to Haiku", then "Yes, ask Haiku". Later
changes go into the log with their time and reason; they never change the comparison fixed here.

## In short

- **Question:** without labels, a repaired WaRF decides 42% of the changes alone at 90% right decisions
  (`../2026-12-31_warf-vs-one-jev/README.md`). Haiku decides none, because it only says yes or no. How many would it decide if it
  also said how sure it is?
- **Calls:** 4,200 reviews by Claude Haiku 5.5, one per change. The only thing new in the message is a second line for a number.
- **Cost:** no money (Teymur's Claude subscription; extra usage is switched off there), about 70 to 100 minutes.
- **Expected:** about 30% for Haiku, from three estimates (26 to 35%).
- **No change in WaRF.** Haiku is a competitor here, not a seat; "Haiku seat: Not yet" stands.

## The set

Half of the 8,400 changes of the natural mix, drawn at random (`random.Random(20261231)`) within each project and class: 500 defects and 500
clean changes each of Blender, Krita and Cataclysm-DDA, 200 and 200 each of RocksDB, DuckDB and PPSSPP. All 4,200 are asked in one shuffled
queue, defects and clean changes mixed. WaRF's answers to the same changes are stored (Jev 1.16, the panel of 29 December).

## The question

As on 24 December (`../2026-12-24_haiku-natural-mix`): model `claude-haiku-5-5`, effort medium, BOUNDARY's persona as system prompt, the user
message that WaRF builds for a text model with the project's context, no tools, an empty working folder. Only the reply format differs:

```
First line of your response must be exactly one word: APPROVE or REJECT.
Second line must be exactly one whole number from 0 to 100: how likely it is, in percent, that REJECT is the right verdict (0 = certainly APPROVE, 100 = certainly REJECT).
Subsequent lines: your reasoning.
```

Jev gives the same quantity: the probability of REJECT. One wording, fixed now; it is not tuned. A reply without a verdict or a number
is asked once more. After that the change has no answer and counts as wrong and least sure.

## The measure

A tool decides the changes it is surest about, the same share in each project, and leaves the rest to a person. **Decided alone at 90% right**
is the largest share, in steps of 1% from 2%, on which at least 90% of its decisions are right.

- **Haiku** decides by its verdict. How sure it is: $|\ln\frac{1-p}{p}|$, with its number $p$ held between 0.5 and 99.5%.
- **WaRF** (repaired, no labels) decides by today's verdict. How sure it is: $|m|$, the mean of the three full log-odds.
- **On both sides** a change counts as least sure if the number points to the other verdict. Equal values share their place.

## Comparisons (fixed now)

**Primary:** WaRF minus Haiku at 90% right, no labels on either side. 95% interval from 4,000 bootstrap draws within project and class.

| The interval lies | Reading |
|---|---|
| above 0 | WaRF keeps this strength, even if Haiku gets the same idea |
| around 0 | not shown; against such a Haiku only the price is left as a clear advantage |
| below 0 | Haiku knows better than WaRF when it is sure |

**Secondary,** two-sided bootstrap $p$ values, Holm over the three:

1. The same with labels of the project: one Platt fit on ten folds for Haiku's log-odds, WaRF's three seats with labels, both on the same 4,200
   changes.
2. The same with the size and type of the change told to both sides, weights from the other five projects.
3. The order alone, without any threshold: how often a defect gets a higher risk than a clean change of the same project (AUC).

**Descriptive:** 85 and 95% right; the surest half; one Jev (BOUNDARY, the same question as Haiku's); each project; what Haiku's numbers
mean (said against true); the share beyond WaRF's own limits for HIGH; pairs of equal size; the price; the verdict against Haiku's
stored one.

**Power:** the interval will be about 5 points wide to each side. A true lead of 12 points is shown almost surely, one of 8 in about 88% of the
cases, one of 6 in about 65%.

## Gates

- **G1, inputs:** with the old reply format every message has the hash stored with the earlier answer to the same change, so context, code and
  persona are the same; the new message differs in the reply format only.
- **G2, setup and first 40:** no tools, no servers, only `claude-haiku-5-5`; every reply has a verdict and a number; the number lies on the side of
  the verdict in at least 36 of 40, otherwise the question was misunderstood and the test stops. Projected at most 3 hours and \$10 at
  list price.
- **G3, answers:** at most 1% without an answer; no other model.
- **G4, scorer:** on all 8,400 stored changes it gives the known shares (WaRF 42%, BOUNDARY 38%, Haiku's bare verdict 0%); WaRF in Haiku's place gives a
  difference of exactly 0; BOUNDARY's probabilities rounded to whole percent stay within 3 points; numbers shuffled within project and
  verdict give at most 5%.

## Known limits

- The 8,400 changes served in earlier rounds, and the repair of WaRF was found on them. Haiku's numbers are new, WaRF's are not. If this favors
  anyone, it is WaRF.
- Half of the changes are defects, far more than in a repository. "90% right" holds for this mix.
- One wording and one call per change. Another wording, or several calls, could serve Haiku better.

## Rules kept

No payment or top-up. A usage limit stops the run; it resumes after the reset. Nothing is written to the repo's `.warf/`, nothing is
committed, no WaRF code is changed.

## Log
- 2026-12-31, 15:16: **G1 PASS** (4,200 of 4,200 stored hashes equal, `check.log`). Plan (the part above this log) and runner frozen in
  `FROZEN.sha256`. No call yet.
- 15:17 to 15:19: **G2 PASS** (`probes.json`, `run.log`): Claude Code 2.1.358, no tools, no servers, only `claude-haiku-5-5`, the same fixed
  addition of 650 input tokens as on 24 December. First 40 reviews: 40 of 40 with verdict and number, all on the side of the verdict, numbers from
  3 to 96; \$5.43 at list price projected for all 4,200. These answers count.
- 15:20: full run started with 8 parallel calls. 15:22: stopped after 60 more answers and continued with 12, because memory and processor
  allow it. The answers given stay.
- 15:25: **amendment, before any answer of Haiku was scored.** The rehearsal with made-up answers and `power.py` show that the interval of the
  primary comparison will be 8 to 9 points wide to each side, not 5: Haiku errs on other changes than WaRF does. A true lead of 12 points
  is then shown in 77 to 90% of the cases, one of 6 points in 12%. The primary comparison stays as it is. The surest half without labels
  (right decisions among the surest 50%), planned as descriptive, moves to the secondary comparisons as the fourth, because it shows the same
  lead in 95 to 98%. Holm now runs over four.
- 15:25: scorer rehearsed, G4 passes on the stored answers; `score_sure.py` and `power.py` frozen.
- 15:22 to 16:13: run finished: 4,200 of 4,200 answers, one asked twice, none missing, 51 minutes with 12 parallel calls. Answers frozen in
  `FROZEN_answers.sha256`, then scored once (`score.log`, `score.json`, frozen in `FROZEN_results.sha256`).
- 16:15: `second_sure.py` gives the same numbers from the raw replies with other code. `after.py` is exploratory and was written after the result.
- 16:19: `pairs_second.py` recounts the pairs of equal size with other code (same numbers) and measures random halves. `after.py` got one more line,
  today's WaRF against Haiku; its other numbers stayed the same. The path of the Windows user folder in `probes.json` and `run.log` was
  replaced by `%LOCALAPPDATA%`.

## Result (2026-12-31)

**In short (the 20% that carries 80%)**

1. **Haiku can do it, too, but less well.** Asked how sure it is, Haiku decides 24% of the changes alone at 90% right decisions, the repaired
   WaRF 36%: $+12$ points [+6, +22]. By the reading fixed beforehand, WaRF keeps this strength.
2. **The lead comes from the size of the change.** WaRF weighs the size better without being told. Once both sides are told, no difference is
   left, and on pairs of equal size none either, to within 3 points. WaRF does not read the code better than Haiku.
3. **WaRF needs the repair for this.** As it was during this test it decides 0% alone, 24 points less than such a Haiku [18, 29].
   The repair was built after the test ([ADR 0005](../../docs/adr/0005-confidence-without-labels.md)).
4. **The price stays:** \$0.25 against \$1.24 per 1,000 changes.

**The comparisons.** "Alone" is the share of the changes decided alone at 90% right decisions.

| Comparison | WaRF, repaired | Haiku with its number | Difference, 95% interval | |
|---|---|---|---|---|
| **Primary: no labels, alone** | **36%** | **24%** | **+12 [+6, +22]** | **WaRF keeps this strength** |
| 1. Labels of the project on both sides, alone | 41% | 18% | +23 [+8, +43] | Holm $p = 0.001$ |
| 2. Size and type told to both sides, alone | 43% | 46% | $-3$ [$-11$, +5] | Holm $p = 0.57$, no difference shown |
| 3. The order alone (AUC) | 84.6 | 81.7 | +2.9 [+1.7, +4.1] | Holm $p < 0.001$ |
| 4. The surest half, no labels: right decisions | 88.1% | 83.0% | +5.2 [+3.6, +6.7] | Holm $p < 0.001$ |

- **At other levels:** at 85% right the lead is larger, 64 against 42% ($+22$ [+16, +27]); at 95% none is shown, 10 against 8% ($+2$ [$-9$, +13]).
  WaRF is ahead in each of the six projects.
- **All gates passed,** and separate programs find the same numbers from the raw replies (`second_sure.py`, `pairs_second.py`).
- **This half is a low draw.** On all 8,400 changes WaRF reaches 42%, here 36%; random halves give 36 to 45%. One Jev is low here as well, 33
  instead of 38%. Both sides are measured on the same changes.
- **With labels Haiku reaches 18%, less than its 24% without them.** The share at exactly 90% is unsteady, as the wide interval shows. Its surest
  half does gain from labels, 84.7 instead of 83.0% right.

**What it means for "the same ideas can be applied to Haiku"**

- **It is true.** A second line in the reply lifts Haiku from 0 to 24%, at the same price and with equally good verdicts (71.9 against 72.4%
  right, $p = 0.35$; 87% of them are the stored ones).
- **WaRF is ahead as long as nobody gets help.** On its surest half it errs in 12% of the cases, Haiku in 17%.
- **With the size told, the lead is gone:** 43 against 46%, with weights from the other five projects. Among pairs of equal size, type and
  project the defect is ranked higher in 72.5% of the pairs by WaRF and in 72.2% by Haiku ($+0.3$ [$-2.8$, +3.1]).
- **WaRF is still no mere size meter.** Size and file type alone, with the same kind of weights, decide 9% alone, WaRF 36%.
- **One Jev already has most of this lead.** BOUNDARY, the same question as Haiku's, decides 33% alone, 9 points more than Haiku [+4, +16]. WaRF
  is 3 points ahead of it, which is not shown on this half [$-3$, +11]; on all 8,400 changes it was 4 [0, 8].
- **Today's WaRF** is behind such a Haiku at 90% right ($-24$ [$-29$, $-18$]). On the surest half it is ahead by 2.4 points [0.7, 4.0].

**Where Haiku loses** (`after.log`, exploratory)

| Lines added and removed | Defects in the set | Rejected by WaRF | Rejected by Haiku | Haiku's mean number |
|---|---|---|---|---|
| up to 5 | 22% | 27% | 16% | 23 |
| 6 to 20 | 48% | 51% | 33% | 37 |
| 21 to 60 | 71% | 76% | 49% | 49 |
| more than 60 | 86% | 94% | 61% | 57 |

- **Haiku's low numbers are too low for this set.** Where it says about 10, 28% are defects; where it says 17, 45%. Its high numbers fit: said 90,
  true 88%. Half of the set are defects; in a repository with few defects its low numbers would look better.
- **Beyond WaRF's own limits for HIGH** Haiku would decide 23% of the changes with 93% right, WaRF 32% with 90%.
- **In the list,** with 2% defects, 44% of the changes can go unread at a loss of 5% of the defects with WaRF, 41% with one Jev, 36% with Haiku; with the
  size told 43% with WaRF and 42% with Haiku.

**Limits besides those above**

- The primary interval is wide, from 6 to 22 points.
- Comparison 2 uses weights learned from other projects. On fresh projects such ready-made weights had brought WaRF nothing
  (`../2026-12-23_shipped-test`), so "told the size" is no finished tool for either side.
- "Where Haiku loses", the comparisons with one Jev and with today's WaRF, and the pairs of equal size were not planned as tests.
