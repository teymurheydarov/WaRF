# WaRF against one Jev: new ideas, measured on stored answers (2026-12-31)

The question of this round: what can several calls of Jev do that one call cannot, and how much is it worth?
No model call and no cost. Everything uses the stored answers to 8,400 changes of six projects, half of them defects.

**One Jev** means one question to `jev-1.16`. There are two of them here. BOUNDARY is the documented verdict question.
LOCATE is the best single question, but that is known only after labelling. **WaRF** is the panel of three questions.

## In short (the 20% that carries 80%)

1. **WaRF's lead over one Jev is real but small.** With labels 76.8% right decisions, against 75.4% (BOUNDARY) and 76.2%
   (LOCATE). Without labels 76.2%, against 73.6% and 74.3%.
2. **More questions to the same Jev cannot make it large.** The answers agree too much. Even an unlimited number of
   questions would end at about 77.5%.
3. **What WaRF does better is to know when it is sure.** With labels it decides 45% of the changes alone at 90% right
   decisions, one Jev 36 to 40%.
4. **Without labels WaRF throws this strength away,** and there one Jev is better: 2% against 28 to 38%. The answers do hold
   the information; a cap in the sum loses it. Without the cap it is 42%. The repair needs no model call.
5. **One idea is still open:** let Jev read each change next to other changes, in several groupings. The stored answers
   cannot settle it. A probe costs about \$0.18.
6. **Against one review by Haiku the first idea matters most.** Repaired, WaRF decides 42% of the changes alone, Haiku none, because
   it only says yes or no. Haiku can copy this idea: asked for a number, it decides 24%, WaRF 36% of the same 4,200 changes. This lead
   is gone once both are told the size of the change (Section 5, `../2026-12-31_haiku-sure`).

## The ideas

| | Idea: what one Jev cannot do | Result | WaRF with it, against one Jev | Price | Verdict |
|---|---|---|---|---|---|
| 1 | **Say how sure it is,** from the full answers of three seats | without labels WaRF does this worse than one Jev today; repaired, better | decides 42% alone at 90% right, one Jev 28 to 38% | none | 🟠 repair it |
| 2 | **Read a change in company:** four changes in one call, three groupings | not testable on stored answers | unknown | probe \$0.18 | 🟠 worth a probe |
| 3 | **Leave out CHECKLIST once there are labels** | $+0.54$ points, $p = 0.011$, exploratory | lead over LOCATE 1.13 instead of 0.60 points | 29% cheaper | 🟡 needs fresh changes |
| 4 | **Ask an older Jev as well** | $+0.85$ points, the rule asked for $+1.0$; the gain is gone once the size of the change is known | $+1.44$ over LOCATE | 2.2 to 2.4 times | 🟡 no |
| 5 | **Stop early** when the first seat is sure | $-0.50$ with labels, $-0.26$ without | $+0.10$ and $+1.69$ over LOCATE | saves at most \$0.15 per 1,000 changes | 🟢 not worth it |
| 6 | **Count the yes answers** of CHECKLIST | $+0.15$, $p = 0.3$ | none | none | 🟢 no |
| 7 | **Show both versions side by side** | tried on 2026-11-09 as input: AUC lower by 0.045; four papers find that models confuse the two versions | none expected | | 🟢 no |
| 8 | **Survive a broken seat** | already there: 70 to 76% right without labels, one Jev falls to 50% | insurance; such a fault was never observed | none | 🟢 keep |

## 1. The strength that WaRF loses without labels

**Question.** Let the tool decide only the changes it is surest about, and leave the rest to a person. How many changes
can it decide so that 90% of these decisions are right?

| | at 85% right | at 90% right | at 95% right |
|---|---|---|---|
| **With labels:** WaRF | **67%** | **45%** | **18%** |
| BOUNDARY / LOCATE / CHECKLIST | 63 / 63 / 59% | 40 / 39 / 36% | 13 / 12 / 9% |
| **Without labels:** WaRF today | 60% | **2%** | 0% |
| BOUNDARY / LOCATE / CHECKLIST | 55 / 51 / 54% | 38 / 28 / 30% | 15 / 0 / 0% |
| WaRF, the same decisions ordered by the full answers | **64%** | **42%** | **17%** |

- **With labels** the lead at 90% is 5 points over BOUNDARY (95% interval 1 to 8) and 6 over LOCATE (1 to 10). The rule fixed
  beforehand (test C, surest half) passes: $+1.04$ points [0.23, 1.62] over LOCATE, also after Holm's correction.
- **Without labels, repaired,** the lead at 90% is 14 points over LOCATE [8, 17] and 4 over BOUNDARY [0, 8]. At 85% it is 13
  and 9.

**The cause.** Without labels WaRF limits the evidence of each seat to $[-0.63, +0.49]$ before it adds the three. On half of all
changes all three seats are at the limit on the same side, so these changes look equally sure. This limit is a deliberate rule
(ADR 0001): a reviewer without a track record must not weigh more than its vote. For the verdict it makes no clear difference
(76.2%; without the limit 76.5%, $p = 0.18$). For the confidence it does harm.

**What follows for users.** `policy.md` recommends a gate only on HIGH and calls APPROVE at HIGH "safe to proceed without human
review". The documented Jev panel without labels never prints HIGH: the evidence reaches at most 1.88, and 2.25 is needed. So
the recommended gate `--fail-on HIGH` never stops anything, and no change is ever cleared. The specification implies it (§4 of
`logodds-aggregation.md`); the README and the policy do not mention it. The flag is orange, not red, because the limit is intended.

**The repair.** Leave the verdict as it is and take the level from the mean of the three full log-odds, the number that
already sorts the list of `review-commit A..B`:

$$m=\frac13\sum_{s=1}^{3}\ln\frac{1-p_s}{p_s}.$$

| Level | Limit | Share of the changes | Right, half defects | Per 1,000 changes with 20 defects |
|---|---|---|---|---|
| LOW | $\lvert m\rvert<\ln 2$, or $m$ points to the other verdict | 23% | 57% | |
| MEDIUM | between | 44% | 76% | |
| HIGH | WaRF's own bounds, $m\ge 2.89$ or $m\le-2.25$ | 32% | 91% (projects 87 to 95%) | APPROVE: 182 clean, 0.1 defects. REJECT: 8 defects, 54 clean |

- **APPROVE at HIGH would be trustworthy:** 18% of all changes could go unread, with 0.6% of the defects among them.
- **REJECT at HIGH is a reason to look, not proof:** at 2% defects one in eight is right. With labels it is one in ten, at more
  such verdicts.
- **What has to be decided:** the repair lifts the rule "no HIGH without a track record". The track record would then be the
  panel's own on these six projects, not that of the project under review. **Decided and built the same day:**
  [ADR 0005](../../docs/adr/0005-confidence-without-labels.md), checked in `../2026-12-31_level-without-labels`.
- **Honest limit:** on its surest third WaRF is level with BOUNDARY alone (both 91%). It leads from there on.

**In the list** the full answers are already in use. With 2% defects, 44.4% of the changes can go unread at a loss of 5% of the
defects. With one Jev it is 40.6 to 41.6%, sorted by size alone 26.1%.

## 2. Why a further question to the same Jev does not help

Two readers of strengths $d_1\ge d_2$, whose errors correlate by $\rho$, together have

$$d^2=\frac{d_1^2+d_2^2-2\rho\,d_1d_2}{1-\rho^2},\qquad\text{and the second one helps only if}\quad \rho<\frac{d_2}{d_1}.$$

The share of right decisions is $\Phi(d/2)$. For $k$ equally strong seats it becomes $d_k=d\sqrt{k/(1+(k-1)\rho)}$. That
reproduces the panel (three seats: 76.75% computed, 76.76% measured) and ends at $d/\sqrt{\rho}$, which is 77.5%.

| Second reader | Correlation $\rho$ with the panel | Gain by the formula |
|---|---|---|
| another question to 1.16 | 0.82 to 0.86 between questions | all further questions together $+0.7$ |
| one question to 1.13 or 1.14 | 0.75 to 0.76 | $+0.1$ to $+1.0$ |
| the older panel, among changes of equal size | 0.75, needed: below 0.82 | $+0.1$ (AUC) |
| needed for $+1.5$ points, as strong as BOUNDARY | **below 0.65** | |

- **The older version is the most different reader within Jev,** but what it adds is mostly the size of the change. Its answers
  follow the size more closely, so the mix rejects fewer changes of up to 5 lines (17.6 instead of 20.5%) and more of 21 to 60
  (76.4 instead of 70.9%). Once size and file type are known, the best mix gains nothing ($-0.24$, $p = 0.27$) instead of 0.95.
- **Size is worth more than further seats, if there are labels.** LOCATE alone with size and file type reaches 78.9%, WaRF with
  them 79.3% ($+0.44$, $p = 0.029$), WaRF today 76.8%. With ready-made weights this brought nothing on other projects; the
  way was closed on 24 December.
- **Among changes of equal size, type and project** the panel ranks a defect above a clean change in 75.1% of the pairs,
  LOCATE in 74.3%, BOUNDARY in 73.3%, and the panel with two older seats in 75.1%.
- **Where the lead over BOUNDARY comes from:** changes up to 20 lines. Above that WaRF with labels is level with it (69.1 against
  69.2% for 21 to 60 lines, 62.5 against 62.9% above).

## 3. The open idea: changes read in company

**Why it could work.** Others found that the other items in a call change 11 to 22% of a judge's decisions, far more than a new
wording does, at nearly the same accuracy. BOUNDARY and LOCATE decide differently on 13% of the changes, an older seat and the
panel on 17 to 18%. By a rough calculation 22% means a correlation of 0.66, almost low enough, and 11% means 0.91, which is
useless. One Jev reads one grouping; only a panel can average over several.

**Probe.** Built and counted offline (`company.py`); nothing has been sent.

- **Set:** 200 defects and 200 clean changes from the six projects, each read in three groups. The three companions are clean
  changes of the same project, drawn from the twelve closest in size. In practice 98% of the companions are clean as well.
- **Each call:** the verdict question on the change, the question which of the four is most likely to introduce a defect, and one
  question with a known answer (which change edits file X), to see whether Jev follows the letters.
- **Price:** 1,200 calls, 8.7 million tokens, about \$0.18; it stops at \$0.25. The longest call has 19,900 tokens, Jev takes 32,000.
- **Rule:** go on only if the formula above predicts at least $+1.5$ points for the panel with the new reading. A reading worth
  $+2.25$ points passes in 88% of the draws, one worth $+0.9$ in 15%, the older versions in 2 to 3%.
- **After a pass:** a full test with its own plan, about \$1.20 on half of the changes or \$2.40 on all. \$3.52 are left.
- **In use** it would add about \$0.11 to the \$0.25 per 1,000 changes, because one call serves four changes.
- **My expectation:** more likely below the rule than above it. The published work saw no gain in accuracy from company itself.

## 4. The other results in brief

- **Two seats instead of three, with labels.** BOUNDARY and LOCATE reach 77.30%. On all four stored sets of answers they are
  ahead of the three (by 0.21 to 0.54 points), but these are the same changes each time. Without labels three seats are better
  (76.24 against 75.63%).
- **Older versions (test A).** The control, the same seats asked twice on 1.16, gains 0.49; the mix is only 0.36 ahead of it
  ($p = 0.19$). The best choice of up to five seats, made on the other five projects, gains 1.10 [0.52, 1.67].
- **Stop early (test B).** With labels the loss is 0.50 points at 51% of the tokens. The whole panel costs \$0.25 per 1,000 changes.
- **Which single question is best is not known in advance.** In 18 cases LOCATE was best 13 times, BOUNDARY 3, CHECKLIST 4 (two
  ties). A fixed choice of BOUNDARY is on average 1.4 points behind the best, at worst 3.9; without labels 2.7 and 12.0.
  WaRF is on average 0.2 and 0.7 points ahead of the best single question.
- **A broken seat (test D).** A seat that returns the answers of other changes is noticed within ten reviews in 97 to 99% of the
  cases, because it no longer agrees with the other two. One Jev has nothing to compare with.

## 5. The first three ideas against one review by Haiku

Teymur's objection: the very same ideas can be applied to Haiku. So both sides get them here. Haiku's stored answers are one review of each of
the same 8,400 changes; no new call was made for this section. Later the same day Haiku was asked for a number as well, on 4,200 of the changes
(`../2026-12-31_haiku-sure`). Its results are entered below and marked "measured".

| | Idea | Against one Jev | Against Haiku as it is | If Haiku gets the same idea |
|---|---|---|---|---|
| 1 | **Say how sure it is** | 42% decided alone at 90% right, one Jev 28 to 38% | 42% against 0%: Haiku only says yes or no | measured: 24% against WaRF's 36%, $+12$ points [+6, +22]; level once both are told the size |
| 2 | **Read a change in company** | not measured | not measured; a passed probe would predict a lead of at least 5.6 points instead of 4.1 (with labels) | possible, and it may help Haiku more than Jev, but for about \$3.20 per 1,000 changes instead of \$0.11 |
| 3 | **Leave out CHECKLIST once there are labels** | $+0.54$ points, exploratory | the lead grows from 4.11 to 4.64 points, the price from 4.8 to 6.8 times cheaper | nothing to leave out: one review asks one question |

**The objection holds for the first two ideas, not for the third.** One thing remains on WaRF's side for certain, the price: \$0.25 per 1,000
changes, Haiku \$1.23. The number costs Haiku nothing extra either (measured: \$1.24).

**Idea 1.** In this set Haiku's REJECT is right in 79% of the cases, its APPROVE in 69%; nothing in the answer says which ones are safe.

| Decided alone at 90% right | Haiku | WaRF |
|---|---|---|
| the answers as they are, no labels | 0% | 42% repaired, 2% today |
| with the size and type of the change, weights from the other five projects | 30% | 50% |
| changes of equal size, defects and clean ones read in the same run, no labels (WaRF with the older Jev) | 0%, with the length of its text 4% | 25% |
| **measured, 4,200 changes:** Haiku with a number, no labels | 24% | 36% repaired, 0% today |
| **measured, 4,200 changes:** the same with size and type told to both | 46% | 43% |

- **My estimate before the measurement was 30%** (26 to 35), with the size told 42 to 44%. It asked how a reader of Haiku's strength would do if
  it knew as well as Jev how sure it is: two normal distributions gave 30%, WaRF's own evidence with added noise 29%, BOUNDARY's 32%.
  Measured are 24 and 46%.
- **Correction: against a Haiku with a number this strength is a matter of size.** Against its bare verdict it did not look so: on changes of
  equal size WaRF without labels is behind Haiku in the verdict (70.9 against 72.5%), and it still knew better when it was sure. With
  the number both are level on pairs of equal size (measured: 72.5 and 72.2%).
- **What Haiku writes today hardly helps.** Its text length and thinking tokens raise its share from 0 to 4% there. Its hedging words were
  dropped: they differ between the two runs of Haiku and could therefore tell the run instead of the defect.

**Idea 2.** Asked the same question a second time, Haiku changed its verdict on 66 of 420 defects (16%; correlation of the two readings 0.86).
Jev's answers correlate at 0.99. An average over three readings therefore already gains Haiku about one point by the formula of Section 2, Jev
almost nothing. For Haiku reading alone would cost \$0.79 per 1,000 changes, writing \$2.41 if it writes as much as today.

**Idea 3.** Labels do not help Haiku either, because a yes or no has no threshold to move: 72.65% with and without them.

**The fair test** asks Haiku for its verdict and a probability. It was run the same day on 4,200 of the changes, with the comparison fixed
before the first call (`../2026-12-31_haiku-sure`).

## 6. What others found

| Paper | What it says for us |
|---|---|
| [Judged in Company](https://arxiv.org/abs/2610.40241) | the other items in a call change 11 to 22% of the decisions; ranking quality between $-0.033$ and $+0.010$ |
| [PairS](https://arxiv.org/abs/2403.16950), [relative confidence](https://arxiv.org/abs/2502.01126) | comparing two items beats scoring each alone on several tasks |
| [Pairwise against single scoring](https://arxiv.org/abs/2509.03116) | it does not, if single scores use the probabilities, as Jev does |
| [Nine judges](https://arxiv.org/abs/2605.29800), [agreement overstates evidence](https://arxiv.org/abs/2609.22512) | nine judges are worth about two votes, ten about 3.5; where all agree they are right far more often (91 against 63%) |
| [Taught alike](https://arxiv.org/abs/2612.02380), [correlated errors](https://arxiv.org/abs/2506.07962) | judges that vote alike should share one vote; different models still share many errors |
| [PrimeVul](https://arxiv.org/abs/2403.18624), [JitVul](https://arxiv.org/abs/2503.03586), [TrapEval](https://arxiv.org/abs/2601.22655), [ReDef](https://arxiv.org/abs/2509.09192) | models confuse the version with the defect and the repaired one (idea 7) |
| [TREAT](https://arxiv.org/abs/2510.17163), [CORRECT](https://arxiv.org/abs/2504.13474) | some large models do tell two versions apart when shown both, and context helps |

I found no paper that asks a model together with its own predecessor.

## 7. Limits

- **The same 8,400 changes** served in earlier rounds. Only tests A, B, C and E had rules fixed beforehand (`PLAN.md`). Everything
  else, the rows without labels in Section 1 included, was looked at after their results and is exploratory.
- **The plan has two amendments.** The first one, from 10:44, came after the first run: a correction of test C (equal margins had been taken
  in file order, defects first) and two follow-ups. The second one, from 14:39, holds the rules of Section 5. The part above both still has
  the hash in `PLAN.sha256`.
- **Half of the set are defects.** "90% right" holds for this mix. The figures per 1,000 changes assume 2% defects, an estimate.
- **One model family.** Of other models only Haiku's stored verdicts are used (Section 5); how sure Haiku is was measured afterwards, on half of
  the changes and with one wording.

## 8. Programs

| Program | What it computes |
|---|---|
| `collect.py` | `data.npz` from the stored sessions, 40 s |
| `tests.py A` to `E` | the tests of the plan with their controls |
| `more.py F`, `G` | the uncapped order; every choice of seats and versions |
| `robust.py` | seats on four sets of answers, size and file type known, shuffled labels, printed levels |
| `reliability.py`, `safe.py` | Section 1: decided alone at a fixed reliability, unread changes, levels |
| `beyond.py`, `theory.py` | Section 2: pairs of equal size, the formula |
| `company.py dry`, `power` | Section 3: requests, price and power of the probe |
| `haiku.py` | Section 5: the first three ideas on both sides, with their controls |
| `second.py`, `haiku_second.py` | the main numbers again from the raw answers with other code; all agree |

The others run in under 25 seconds each and write a `.log`. Run with `py` (Python 3.9 with numpy); `company.py dry` needs Python 3.14.

The controls of the tests passed: the known counts of 25 and 29 December came out again, a copied seat and a random seat gained
nothing ($+0.23$ and $+0.01$), a planted seat gained 1.05 to 1.38 points, and shuffled labels gave 49 to 50%.
