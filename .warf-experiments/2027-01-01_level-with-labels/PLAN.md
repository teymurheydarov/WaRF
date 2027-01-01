# Does the new confidence rule also help once a project has labels?

Written 2027-01-01, before any number of this folder was computed. Teymur: "Yes, test it". Stored answers only, no model call,
no cost. WaRF's code is not touched.

## The question

Without labels the confidence of the three seats comes from the mean of their full log-odds
([ADR 0005](../../docs/adr/0005-confidence-without-labels.md)). From ten labels of each class on, the older rule of ADR 0001
takes over: every seat is calibrated, and the sum of the three gives the confidence. Its HIGH is right in 85 to 87%, without
labels it is 91%. Should the new rule stay in force when the labels come?

## The rules

For seat $s$ let $r_s=\ln\frac{1-p_s}{p_s}$ be Jev's own log-odds for APPROVE, and $e_s$ the same after the calibration on the
project's labels. In every rule the verdict comes from $\Lambda=\sum_s e_s$ against $\tau$, as today. The limits are WaRF's own:
$A=+2.890$, $B=-2.251$, $\ln 2$.

| Rule | The confidence comes from | Seats asked |
|---|---|---|
| **TODAY** | the sum $\Lambda$: HIGH beyond $A$ or $B$, LOW within $\ln 2$ of $\tau$ or when two seats contradict each other | stops as soon as $\Lambda$ is beyond $A$ or $B$ |
| **NEW** | the rule of ADR 0005 unchanged: the mean of the $r_s$. The labels change only the verdict | all |
| **NEW, calibrated** | the same rule on the calibrated answers: the mean of the $e_s$ | all |
| LEARNED | WaRF's other mode for projects with labels (`--aggregate learned`, from 20 labels of each class on): one joint fit | all |

NEW is the rule under test. "Calibrated" is the other way to read "the full log-odds" once there are labels. LEARNED is only a
reference: it exists already, and it shows what the labels can do for the confidence at best.

## Data

The 8,400 changes of `../2026-12-31_warf-vs-one-jev/data.npz`: six projects, half defects, three seats on Jev 1.16.

- **Labels:** in each project, $n$ changes of each class drawn at random are the labelled ones, and the rules are measured on the
  other changes of that project. $n$ = 10, 20, 50, 100, 200, with 200 draws each.
- **Most labels:** nine tenths of the project, ten folds (360 to 900 of each class).
- **Skewed labels,** as real ones are: 10 defects and 190 clean changes, 200 draws.

## What is measured

- **HIGH:** how often, and how often right (half defects, half clean).
- **The gate `--fail-on HIGH`:** of 1,000 changes with 20 defects, how many it stops and how many of these are defects.
- **APPROVE HIGH:** how many clean changes and how many defects of the 1,000 it lets through unread.
- **Right verdicts,** because without the early stop a few verdicts can change.
- **Spread:** the gate's stops from the 5th to the 95th percentile of the draws.

Intervals: 2,000 bootstrap draws of the changes within project and class, both rules on the same draws. They are 97.5% intervals,
because two versions of the new rule are tested.

## When the new rule helps

With 10 labels of each class **and** with nine tenths of the project:

1. HIGH is right in at least 90%, and at least 3 points more often than TODAY, with the interval of the difference above 0;
2. the gate stops fewer clean changes for each defect that it catches, with the interval of the difference below 0;
3. HIGH is said for at least 16% of the changes, half as often as without labels, so that a rule that never says HIGH cannot pass;
4. right verdicts are at most 0.2 points fewer.

And at every other number of labels, the skewed ones included, HIGH is right in at least 90%.

If both versions pass, the better one is the one that says HIGH for more changes. Within 3 points it is the simpler one, NEW.
If LEARNED meets the same four points, the report says so, because then WaRF needs no change.

## What is already known

- TODAY was measured yesterday (85.3% and 86.7% right), and so was the mean of the $r_s$ without labels (90.6%). So NEW will
  probably pass point 1. Open is whether it holds with the verdict from the labels, at every number of labels and with
  skewed ones, and whether the labels can make the confidence better than it is without them.
- The sum and the mean of the same calibrated answers put the changes in the same order. "NEW, calibrated" therefore knows
  nothing more than TODAY: it only draws the line elsewhere. A stricter line also catches fewer defects; this price is reported.
- The rule was found on these changes. Nothing here is a test on a new project.

## Controls, before any result is read

1. Yesterday's numbers for TODAY and for the rule without labels come out again.
2. WaRF's own code, given session logs with these labels, returns the same verdict, $\Lambda$ and level as the program, for TODAY and
   LEARNED. The levels of both new versions follow from the votes WaRF logs.
3. With the labels shuffled, TODAY, "calibrated" and LEARNED must lose their HIGH: the labels then say that Jev knows nothing.
4. With perfect answers every HIGH is right.

## Described only, no pass mark

- **The cause:** TODAY's HIGH with one, two and three seats. If the sum counts one opinion three times, HIGH gets worse with every
  further seat.
- **Is it only a stricter line?** TODAY with its limits moved until it says HIGH as often as NEW.
- **Each project,** and the same rules on the older versions of Jev (`r_old`), as a stand-in for a future version.
- **Price:** tokens with and without the early stop.
- **When Jev misjudges itself:** all answers shifted by $\pm 1$, stretched by 1.5, or exchanged between the changes of a project, in
  the labelled and the tested changes alike. Only a rule that uses the labels can notice this.

## Amendment, 2027-01-01, after the first run (everything below is exploratory)

What the first run showed: NEW passes at every number of labels. "NEW, calibrated" fails point 3 with nine tenths of the project
(HIGH for 14% of the changes). But NEW has a weakness, as expected: it never listens to the labels. When every change gets the
answers to another change, so that Jev knows nothing, NEW goes on saying HIGH for 18 to 20% of the changes, half of them wrong.
TODAY stops that within 50 labels of each class.

One more rule, without a new limit:

- **BOTH:** HIGH only if the mean of the $r_s$ is beyond $A$ or $B$, as in NEW, **and** the sum $\Lambda$ of the calibrated answers is
  beyond the same limit, as today. Without the second condition the change is MEDIUM. LOW is the same as in NEW, and every seat is
  asked. So the labels can take a HIGH away, but never give one.

It is measured on the same draws, by the same four points, and on the same changed answers. One case is added, **a weaker Jev:** a
random half of the changes of each project gets the answers to another change.

Control 2 (WaRF's own code) was not ready when the first numbers were read. It follows, and it also covers BOTH.

**Second note, after the first numbers of BOTH.** In BOTH the labels can only take HIGH away. If they say that Jev knows nothing, a
MEDIUM stays a MEDIUM, although it is then a coin toss. The simpler sentence covers that as well:

- **LOWER:** the lower of two levels, the one of ADR 0005 from Jev's own numbers and the one of ADR 0001 from $\Lambda$ with every
  seat asked. Its HIGH is that of BOTH; its LOW holds the LOW of both rules. (Corrected after the run: a HIGH of BOTH also falls
  when two calibrated seats contradict each other by $\ln 2$ each, because ADR 0001 calls that LOW.)

Reported for LOWER: the three levels, and the gate `--fail-on MEDIUM`. It is the rule that would be built.

## Third note, 2027-01-01 12:08, after the independent check, before any number of `habits.py`

The check confirmed the numbers and rejected the conclusion. Its main point: all label sets above are drawn at random, but nobody
labels at random. WaRF's own policy (`warf/policy.md`, section 7) names three occasions: a HIGH REJECT that was overridden is
labelled APPROVE, a MEDIUM whose defect was confirmed and a LOW that proved faulty are labelled REJECT. So the clean labels come from
the changes that look worst. The check found that the gate then stops almost nothing. This part measures it, for the verdict too.

**Habits.** What the labeller sees is WaRF without labels (ADR 0005). "Stop" is a REJECT HIGH. Ten labels of each class, drawn at
random from the named groups of a project, 200 draws:

| Habit | Clean labels from | Defect labels from |
|---|---|---|
| random | all changes | all changes |
| stops | stops | stops |
| every REJECT | REJECT at any level | REJECT at any level |
| stops, defects found later | stops | all changes |
| every REJECT, defects found later | REJECT at any level | all changes |
| the examples of the policy | stops | MEDIUM and LOW |

**After 1,000 reviews with 20 defects,** in the three projects with 1,000 changes of each class: the labels that such a history gives
under the same habits, and if every review gets its true label. Without 10 labels of each class nothing is calibrated.

**Rules:** TODAY, NEW, LOWER, "NEW, calibrated", and one more that follows from the question:

- **NO LABELS:** a panel on Jev 1.16 stays with ADR 0005 altogether. The verdict comes from the capped answers too, and labels change
  neither verdict nor confidence. Variant "with weights": the labels still move the weight $\omega$ of each seat in its domain, as
  WaRF does today until a seat is calibrated.

**Reading.** A rule for projects with labels must do no harm: under every habit its right verdicts are at most 0.2 points fewer than
without labels (76.2%), HIGH is right in at least 90%, and HIGH is said at least half as often as without labels. Of the rules that
meet this, the simplest is the one to build. If today's rule does not meet it, that is the main result, whatever the rest says.

Each change counts once, as the mean over the draws in which it was not labelled. So a group that is used up by the labels does not
drop out of the measure.

## Fourth note, 2027-01-01 12:12, after the first numbers of `habits.py`, before any number of `loop.py`

`habits.py` shows that the habits turn the calibration: its slope falls and can become negative, and then Jev's answers count the
wrong way round. Two questions stay open.

1. **Does WaRF's own code do this too?** It has no guard against a negative slope (`warf/calibration.py`, `fit_platt`).
2. **Does WaRF repair itself?** In `habits.py` WaRF without labels decides which changes get a label. In use, WaRF changes with every
   label: a calibration that is the wrong way round stops other changes, these get labels too, and the next fit sees them.

**The loop.** 1,000 reviews in random order, 980 clean and 20 defects, in the three projects with 1,000 changes of each class. After
each review the habit decides, from the verdict and level that WaRF has just given, whether the change gets its true label. The next
review uses it. Until ten labels of each class ADR 0005 holds, then TODAY, NEW or LOWER. The weights $\omega$ move with the
labels and give the order of the seats, as in WaRF; a seat that was not asked gets no label. No decay over the weeks. At the end the
rule is measured on the changes that were not in the history. 60 histories per habit, rule and project.

**Control.** One history per habit and project also runs through WaRF's own code, with its own log, its own weights and its own label
function: every verdict, level and asked seat must be the same. With a true label for every review the loop must end where `habits.py`
ends.

**Reading.** WaRF repairs itself under a habit if after the 1,000 reviews its right verdicts are at most 0.2 points fewer than
without labels. In `habits.py` the limit of 90% for HIGH is missed in these three projects even without labels (89.8%). It stays as it
is, and the README says so; harm is judged there by the verdicts.

## Fifth note, 2027-01-01 12:58, after the second independent check, before the numbers that it asks for

The check confirmed `habits.py` and `loop.py` with its own programs and found wrong or missing things around them:

- **There is a log with real labels:** `.warf/sessions.jsonl` of this repository, 252 early reviews by text agents, 62 of them labelled.
  The stops were rarely labelled there: 33 of 64 APPROVE have a label, but only 12 of 115 REJECT HIGH. So a seventh habit, **as in this
  repository's log:** a review gets its label with the share that its verdict and level have in that log (APPROVE LOW 11 of 17, APPROVE
  MEDIUM 22 of 47, REJECT LOW 4 of 30, REJECT MEDIUM 13 of 43, REJECT HIGH 12 of 115; APPROVE HIGH does not occur in it and gets the share
  of all APPROVE, 33 of 64). For ten labels of each class the draws have these weights.
- **`habits.py` left out the examples of the policy after 1,000 reviews,** against the third note. They are added.
- **Right verdicts at half defects hide which way WaRF leans.** `loop.py` now also gives the share of the defects and of the clean changes
  that get a REJECT, the standard error of the difference to "without labels", the calibrated histories alone, and how many of the
  labelled reviews were right (that is what WaRF's own page on its reliability counts).
- **The older versions of Jev,** for which the calibration would stay: right verdicts with ten labels of each class at random, from every
  REJECT, and from every REJECT with the defects found later. They have no HIGH without labels, so there are no stops to label.

All earlier numbers must come out again. "Labels change nothing" cannot fail the reading of the third note, because it is what the others
are measured against. What the numbers can show is only whether today's rule does harm.

Added after the run: this note was not blind, because the check had already reported most of these numbers from its own programs. Its
second sentence first read "Nobody labelled the stops there", which was wrong. A third look at the report asked for two more numbers, now at
the end of `habits.log`: how often a test by hand with 20 HIGH verdicts passes, and the price of asking every seat.
