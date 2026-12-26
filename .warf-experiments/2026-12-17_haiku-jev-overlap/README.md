# Are Haiku's faults independent of the Jev seats'? (2026-12-17)

Stored answers only, no call, nothing billed. Rules written at 16:18, before the script was written or run.

## Question

The Jev seats share their faults: all three are wrong on 17.4% of the big test, where independent seats would be on
2.4%. Reliability theory says a panel gains only from seats with independent faults. Do Haiku 5.5's faults overlap
less, and would a WaRF panel with a Haiku seat gain from that?

This is evidence for Teymur's decision on a second model family. It changes nothing in WaRF, which stays Jev only.

## Data

- The big test's 6,000 changes (Cataclysm-DDA, Blender, Krita; 1,000 defective and 1,000 clean each).
- The Jev seats: BOUNDARY (B), LOCATE, CHECKLIST, out-of-fold Platt evidence of repetition 0, exactly as
  `../2026-12-15_jev-exploration/part1.py` computes it (its loader is imported, not copied).
- H: one Haiku 5.5 review per change with BOUNDARY's persona, `../2026-12-08_haiku-vs-jev/haiku_answers.jsonl`.
  APPROVE or REJECT, no probability.

## Measures

**Independence** (each seat decides alone; a Jev seat at its own evidence against $\tau$, H by its vote):
- error rates;
- per pair with B: $P(\text{both wrong})$ against the product, $P(\cdot \text{ wrong} \mid B \text{ wrong})$, Yule's
  $Q$ on errors;
- **rescue rate:** $P(H \text{ right} \mid \text{all three Jev seats wrong})$, overall, on defective and on clean
  changes;
- **damage rate:** $P(H \text{ wrong} \mid \text{all three Jev seats right})$;
- all wrong for $\{B, H\}$ and for $\{B, \text{LOCATE}, \text{CHECKLIST}, H\}$, against the products.

**Panels** (out-of-fold, the same ten folds; decided at the change's domain $\tau$, as WaRF does):
- B and PANEL3, as stored;
- **B+H** and **PANEL3+H:** H enters as WaRF's own vote-only seat (`calibration.py`, the "rates" branch): evidence
  $\log\big(P(\text{vote} \mid \text{clean}) / P(\text{vote} \mid \text{defective})\big)$, the rates counted with
  $+1/+2$ smoothing on the nine training folds of the change's project. It is added to the Jev seats' summed
  evidence.
- Secondary, descriptive: a learned weight (`fit_logistic` on $[1, \lambda, e_H]$, prior sd 1, as `score.py`'s MULTI)
  and a cascade that asks H only where $|m_B| < t$.

**Primary test:** B+H against PANEL3, exact McNemar on correctness, $p < 0.05$, pooled over the three projects.
Secondary: PANEL3+H against PANEL3 and B+H against H. Prices are the stored ones: B \$0.000138, PANEL3 \$0.000561, H
\$0.001267 per change.

**Controls** (must behave before any result is read):
- **Negative:** H's votes shuffled within each project. B+H must not beat B (expected gain about 0).
- **Positive:** a synthetic seat with H's miss and false-alarm rates per project, its errors drawn independently of
  everything (seed 20261217). B+synthetic must beat B clearly; it shows what a seat as strong as H but with
  independent faults would give.
- **Reproduction:** B and PANEL3 must give 2,187 / 882 and 2,174 / 850 caught / false alarms, as `part1.py`.

## Result (16:19, `overlap.log`; the label check 16:20, `label_check.log`)

**Summary.**
- **Faults:** Haiku's are far less tied to the Jev seats' than the Jev seats' are to each other ($Q = +0.62$ against
  $+0.91$ to $+0.93$). On the 17.4% of changes all three Jev seats get wrong, Haiku is right on 41%.
- **Primary test, B+H against PANEL3:** not shown, +1.0 point, $p = 0.082$.
- **Secondary test, Haiku as a fourth seat:** PANEL3+H is ahead of PANEL3 by 1.8 points, $p = 3 \times 10^{-6}$. This
  is the first significant gain over PANEL3 on the big test. It costs 3.3 times PANEL3's price.

**Controls: all pass.**
- **Reproduction:** B 2,187 / 882 and PANEL3 2,174 / 850.
- **Negative:** H shuffled scores 71.6% against B's 71.8% (25 vs 36 right alone, $p = 0.20$).
- **Positive:** the independent synthetic seat adds +5.5 points to B (77.2%, $p = 2 \times 10^{-19}$) and +4.3 to
  PANEL3 (76.3%).

**Independence** (each seat alone, 6,000 changes):

| Pair with BOUNDARY | Both wrong (if independent) | $P(\text{wrong} \mid B \text{ wrong})$ | Yule's $Q$ |
|---|---|---|---|
| LOCATE (Jev) | 0.207 (0.082) | 0.73 | +0.91 |
| CHECKLIST (Jev) | 0.218 (0.083) | 0.77 | +0.93 |
| H (Haiku 5.5) | 0.145 (0.082) | 0.51 | +0.62 |

- **Error rates:** BOUNDARY 0.282, LOCATE 0.292, CHECKLIST 0.294, H 0.288. H misses more defects (0.390 against
  0.271) and raises fewer false alarms (0.187 against 0.294).
- **The floor:** all three Jev seats are wrong on 1,042 changes (17.4%; 2.4% if independent).
- **Rescue:** H is right on 424 of the 1,042 (0.41): 148 of 534 defective (0.28) and 276 of 508 clean (0.54).
  - For comparison, LOCATE and CHECKLIST rescue 0% by construction.
  - The use-site seat of the same day rescued 38% of a 39-change floor, but at AUC 0.66.
- **Damage:** H is wrong on 611 of the 3,515 changes all three Jev seats get right (0.17): 0.26 on defective, 0.09
  on clean.
- **All four wrong:** 10.3%, against 0.7% if independent. The faults are less shared, not independent.

**Panels** (out-of-fold, decided at $\tau$):

| Arm | BA | Precision | Recall | Price per change | BA Cataclysm / Blender / Krita |
|---|---|---|---|---|---|
| H, one Haiku review | 71.2% | 0.765 | 0.610 | \$0.001267 | 73.7 / 69.2 / 70.6 |
| B, one-seat WaRF | 71.8% | 0.713 | 0.729 | \$0.000138 | 72.7 / 72.9 / 69.6 |
| PANEL3 | 72.1% | 0.719 | 0.725 | \$0.000561 | 72.0 / 74.3 / 69.9 |
| B+H | 73.0% | 0.747 | 0.697 | \$0.001405 | 75.0 / 73.4 / 70.7 |
| PANEL3+H | 73.9% | 0.742 | 0.731 | \$0.001828 | 74.8 / 75.2 / 71.6 |
| B+H, learned weight | 73.2% | 0.736 | 0.721 | \$0.001405 | 74.6 / 73.8 / 71.0 |
| PANEL3+H, learned weight | 73.8% | 0.742 | 0.729 | \$0.001828 | 75.4 / 75.1 / 71.0 |

**Tests** (exact McNemar, pooled; per project in `overlap.log`):

| Comparison | Right alone | $p$ | Difference [95%] |
|---|---|---|---|
| PRIMARY: B+H vs PANEL3 | 585 vs 526 | 0.082 | +1.0 [−0.1, +2.1] |
| secondary: PANEL3+H vs PANEL3 | 325 vs 216 | $3.2 \times 10^{-6}$ | +1.8 [+1.1, +2.6] |
| secondary: B+H vs H | 346 vs 232 | $2.4 \times 10^{-6}$ | +1.9 [+1.1, +2.7] |
| descriptive: B+H vs B | 593 vs 515 | 0.021 | +1.3 [+0.2, +2.4] |

- **PANEL3+H per project:** +2.8 points on Cataclysm-DDA ($p = 0.0001$), +0.9 on Blender ($p = 0.13$), +1.8 on Krita
  ($p = 0.017$).
- **How much of the ideal H reaches:** a seat as strong as H with fully independent faults would add 5.5 points to B
  and 4.3 to PANEL3; H adds 1.3 and 1.8.

**Cascade** (descriptive): H is asked only where B is unsure, $|m_B| < t$.

| $t$ | Sent to H | BA | Price per change |
|---|---|---|---|
| 0.25 | 15.7% | 72.7% | \$0.000337 |
| 0.5 | 30.4% | 72.7% | \$0.000523 |
| 1.0 | 56.2% | 72.9% | \$0.000850 |
| all | 100% | 73.0% | \$0.001405 |

At $t = 0.25$ the cascade is 0.6 points above PANEL3 at 60% of its price. This is not tested; $t$ was read off the
grid after the run.

**Label check** (`label_check.py`, added after the result): H's rescues are not label noise.
- **Overturned labels:** both auditors found 11 audited clean floor changes to be real defects. H flags 10 of them,
  so the stored labels count these as H's errors. The noise works against H.
- **Confirmed clean labels:** on the 35 audited clean floor changes whose label both auditors kept, H is right on 25
  (71%).
- **Defective floor:** on the 50 audited defective floor changes, H is right on 20 (40%).

**Reading.**
- **Independence:** a second model family gives what Jev-only seats did not, a seat both strong and with far less
  shared faults. Haiku alone is as accurate as one Jev seat and rescues 41% of the floor.
- **Gain:** as a fourth seat it is the first lever to beat PANEL3 significantly on the big test. Every Jev-only lever
  so far stayed within about 0.3 points.
- **Limits:**
  - **Primary test:** as preregistered, B+H against PANEL3 is "not shown". The +1.8 points is a secondary test.
  - **Data:** it comes from the same 6,000 changes as the 12-08 Haiku test. H's weight is fitted out-of-fold, but
    nothing here was tested on fresh changes.
  - **Setup:** one Haiku prompt (BOUNDARY's persona), one model.
- **Next:** whether a second family may become a seat is Teymur's decision ("Jev only" stands). A confirmation on
  fresh changes would come before anything else.

