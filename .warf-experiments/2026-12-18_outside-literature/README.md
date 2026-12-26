# Improving a WaRF of Jevs: literature outside reliability theory, and two free checks (2026-12-18)

## Abstract (4/64; written after the checks, 2026-12-18)

**Flags:** 8 approaches ruled out (🔴), 3 unverified with checks named (🟠), 2 limited or outside the current rules
(🟡), 1 adopted (🟢).
- **One free lever helped on both test sets:** calibrating the three Jev seats per repository by the change's size,
  file type and token counts. This is model output statistics, as in weather forecasting.
  - It gave +3.1 points on the big test and +1.9 on the development set, exploratory.
  - Most of the gain comes from removing Jev's habit of flagging large changes.
  - It needs labelled changes from each repository: transferred across repositories, it loses 4.4 points.
  - It may partly reflect how the benchmark was built, since its clean changes are matched on size.
- **Every other idea from medicine, forecasting and ML either needs a differently built reader, or adds nothing to
  three correlated Jev seats.** A differently built reader means another model, or a blinded human for the uncertain
  changes.

Teymur, 2026-12-18: "Is there a way to improve the WaRF further? Explore the literature outside of the topic, as
well." The 2026-12-17 review (`../2026-12-17_reliability-literature/`) covered reliability theory, design diversity,
decision fusion and self-checking; this round reads medicine, forecasting and crowds, and ML and engineering.

This folder makes no Jev or Claude call.

## Plan of the free checks (written 2026-12-18 20:27, before the script)

Two research agents (forecasting and crowds; ML and engineering) point to the same untested free check. It is
post-processing that conditions on the situation: model output statistics in weather forecasting (Gneiting et al.
2005), dynamic selection, and multicalibration (Hébert-Johnson et al. 2018). The 2026-11-12 size seat
(`../size-seat/`) added the size as evidence. It did not let the meaning of Jev's score change with the kind of
change. The 2026-12-17 review proposed a quadratic fusion test of the three seats and did not run it.

**Data:** WaRF's stored answers, out of fold, repetition 0 of the 10 folds.
- Big test: 6,000 changes (Cataclysm-DDA, Blender, Krita), folds of `../2026-12-15_jev-exploration/part1.py`.
- Development: 2,400 changes (RocksDB, DuckDB, PPSSPP), folds of `../jev-headroom/headroom.py`.

The Haiku vote is not an input.

**Arms:** fitted per project on the nine training folds and decided on the held-out fold. Each is an L2 logistic
regression on standardised inputs (prior sd 1, flat intercept). It decides REJECT when its log-odds of clean, minus
the training base rate, is below the change's domain $\tau$, as WaRF's learned fit does.
- **PANEL3:** WaRF's rule, the reference. It must reproduce 2,174 / 850 caught / false alarms (big test) and 896 / 329
  (development).
- **LIN3:** the three seats' raw log-odds $r_s = \ln((1-p_s)/p_s)$, with learned weights.
- **QUAD3**, the ceiling test of the seats: LIN3 plus $r_s^2$, $r_s r_t$ and $|r_s - r_t|$.
- **MOS:** LIN3 plus features computed from the diff text alone.
  - Size: $\ln(1+\text{added})$, $\ln(1+\text{removed})$ and $\ln(1+\text{hunks})$.
  - File type: header and test indicators.
  - Counts on the added lines, each as $\ln(1+n)$: conditionals, null, return, error handling, memory, loops,
    comparisons and calls.
  - Interactions of the mean $\bar r$ with $\ln(1+\text{added})$, $\ln(1+\text{hunks})$, header and test.
- **Selection oracle** (descriptive): right when any seat is right. It is the ceiling of every rule that picks one
  seat per change.

**Measures:**
- Accuracy, which equals balanced accuracy on these 1:1 sets, pooled and per project.
- The exact McNemar test against PANEL3.
- On the floor (all three seats wrong alone): changes fixed and changes broken.

**Rules, fixed now (exploratory; any claim needs fresh changes):**
- **Worth a confirmation plan:** MOS or QUAD3 beats PANEL3 on the big test by at least +1.0 point with $p < 0.05$, and
  is ahead on the development set too.
- **Seat aggregation closed:** QUAD3 is within 0.5 points of LIN3 on both sets, so no function of the three seats does
  better than a weighted sum.
- **Otherwise:** the free post-processing line is closed.

## Amendment (2026-12-18 20:28, after the first run, before any control)

**The first run had two bugs:**
- The McNemar counts were numpy integers, so $2^n$ overflowed and every $p$ printed as 1.
- The JSON writer failed on the same integers.

The accuracies printed correctly: MOS 75.1% against PANEL3 72.1% on the big test, and 75.5% against 73.6% on the
development set. A gain of that size needs controls before it is read as conditional calibration. The extra arms
below are added before they are run. The rules above stay as they are.

- **FEAT:** the diff features alone, without Jev. This shows how much of MOS is a second reader, not a correction of
  Jev's score.
- **MOS-ADD:** LIN3 plus the features, without the interactions. It separates the two parts of MOS.
- **MOS-SHUF** (negative control): MOS with the feature rows permuted within each project (seed 20261218). It should
  fall back to LIN3.
- **Weights:** MOS's mean standardised weight per input over the folds, to see which features carry it.
- **Transfer** (descriptive): MOS fitted on all 6,000 big-test changes and applied to the development set, with no
  development labels. It tests whether the correction carries over to other repositories.

## Amendment 2 (2026-12-18 20:29, after the controls, descriptive)

**A correction to the brief I gave the research agents.** I listed the 2026-11-12 size seat (`../size-seat/`) as failed.
It was not:
- On MFEM, JOINT (the seats and the size fitted together) beat the persona panel LO by 5.7 points ($p = 0.0076$).
- Of that, 3.0 points came from the joint fit and 2.6 points from the size ($p = 0.26$ on its own).
- The big test and the development sets were then built with clean controls matched to the defects on file type and
  added lines. That match takes most of the size signal out of the labels.

**The control results** (`free_checks.log`) give MOS's largest weights as $\ln(1+\text{added})$ and its interaction
with $\bar r$, with the sign toward clean. Two arms are added to split MOS into its size part and its token part:
- **SIZE-CORR:** LIN3 plus $\ln(1+\text{added})$, $\ln(1+\text{hunks})$ and their interactions with $\bar r$.
- **TOKENS:** LIN3 plus the eight token counts, without the size inputs or the interactions.

## Amendment 3 (2026-12-18 20:30, before the script): two checks from the medicine report

**A. Conditional safety net** (PRAIM, Eisemann et al. 2025; Ng et al. 2023).
- **Where it looks:** among the changes PANEL3 approves, take the top $q$ by another signal's $p(\text{REJECT})$, for
  $q \in \{1.5\%, 5\%, 10\%\}$ per project. No label is used to choose the slice.
- **The flip:** a flip raises accuracy only if the slice is more than 50% defective.
- **The signals:** Jev's stored reversed-diff view (REV) and old-code view (OLD), on the big test.
- **The positive control:** Haiku's REJECT among PANEL3's APPROVE, on both sets.
- **The mirror:** among PANEL3's REJECT, the lowest $q$ by the signal, flipped to APPROVE if more than 50% are
  clean.
- **Worth a plan:** a Jev signal's slice is more than 50% defective with a one-sided binomial $p < 0.05$, at
  $q = 1.5\%$ or $5\%$.

**B. Where the floor sits.** Order the changes by $|$PANEL3 margin$|$ per project. At automated coverage of 40% and
60%, report two things: the accuracy on the automated part, and the share of the floor that falls into it. A human
reviewer sent only the rest cannot reach the floor changes that are automated.

## Results (2026-12-18, `free_checks.log`, `safety_net.log`)

All arms reproduce PANEL3 exactly: 2,174 / 850 caught / false alarms on the big test and 896 / 329 on the
development set.

### Post-processing and the ceiling test (`free_checks.py`)

| Arm | Big test, 6,000 | vs PANEL3: right alone, $p$ | Development, 2,400 | vs PANEL3: right alone, $p$ | Floor fixed (big / dev) |
|---|---|---|---|---|---|
| PANEL3 (WaRF's rule) | 72.1% | | 73.6% | | |
| LIN3 (learned weights) | 71.7% | 65 vs 90, 0.054 | 72.8% | 32 vs 52, 0.038 | 0 / 0 |
| QUAD3 (non-linear seat fusion) | 72.2% | 144 vs 137, 0.72 | 73.7% | 55 vs 53, 0.92 | 5 / 0 |
| **MOS** (seats + diff features + interactions) | **75.1%** | 508 vs 323, $1.5 \cdot 10^{-10}$ | **75.5%** | 195 vs 149, 0.015 | 189 / 82 |
| MOS-ADD (no interactions) | 74.6% | 501 vs 347, $1.4 \cdot 10^{-7}$ | 75.0% | 190 vs 158, 0.096 | 180 / 77 |
| SIZE-CORR (size and its interactions only) | 73.0% | 268 vs 215, 0.018 | 74.3% | 114 vs 98, 0.30 | 49 / 24 |
| TOKENS (token counts only) | 73.1% | 301 vs 237, 0.0066 | 73.0% | 88 vs 104, 0.28 | 94 / 19 |
| FEAT (diff features, no Jev) | 65.0% | 813 vs 1238 | 68.5% | 299 vs 423 | |
| MOS-SHUF (negative control) | 71.6% | 146 vs 175, 0.12 | 71.4% | 57 vs 110, $5 \cdot 10^{-5}$ | |
| Selection oracle (any seat right) | 82.6% | | 84.1% | | |

**Transfer** (descriptive): MOS fitted on the 6,000 big-test changes and applied to the development set scores
69.2%, against PANEL3's 73.6% (157 vs 262, $p = 3.3 \cdot 10^{-7}$).

**MOS's largest mean standardised weights** (log-odds of clean per standard deviation):
- **Big test:** $\ln(1+\text{added})$ +1.02, $\bar r \times \ln(1+\text{added})$ +0.61, $\ln(1+\text{calls})$ −0.46.
- **Development set:** $\bar r \times \ln(1+\text{added})$ +1.06, $\ln(1+\text{added})$ +0.77, test file +0.40,
  header +0.40.

**By the rules:**
- **MOS is worth a confirmation plan:** +3.1 points with $p = 1.5 \cdot 10^{-10}$ on the big test, and ahead on the
  development set (+1.9, $p = 0.015$).
- **"Seat aggregation closed" is not met as written:** QUAD3 is 0.5 and 0.9 points above LIN3. But LIN3 lies below
  WaRF's own sum, and QUAD3 only ties PANEL3 (+0.1 on both sets). No function of the three seats does better than
  WaRF's sum.

**Reading:**
- **The controls pass:** with the features shuffled, MOS falls to LIN3's level or below.
- **What carries MOS:** the size correction and the file type, the part that held on both sets. The token counts
  helped on the big test only.
- **The sign of the size weight:** the clean controls are matched on file type and added lines, so the labels carry
  little size signal. Jev's score falls with size ("Jev's ranking of changes is mostly their size", `../size-seat/`),
  so on these sets the size input cancels Jev's size bias.
  - On a repository's own mix of changes, size and defects are correlated: B-SZZ blames lines a later fix deletes.
  - The right size weight there is unknown, and so is the gain.
- **It is fitted per repository:** across repositories it loses 4.4 points.

### Safety net and the floor (`safety_net.py`)

| Signal, side (big test unless marked) | $q = 1.5\%$ | $q = 5\%$ | $q = 10\%$ |
|---|---|---|---|
| Jev reversed diff, among APPROVE: share defective (flip right) | 50% (22 of 44) | 49% | 45% |
| Jev old code, among APPROVE | 35% | 33% | 31% |
| Jev reversed diff, among REJECT: share clean | 57% (26 of 46, $p = 0.23$) | 46% | 42% |
| Jev old code, among REJECT | 45% | 39% | 36% |

**The Haiku positive control:** Haiku's REJECT among PANEL3's APPROVE.
- On the big test it is right on 54% (275 of 513, $p = 0.056$): +0.6 points.
- On the development set it is right on 64% (122 of 192, $p = 1.1 \cdot 10^{-4}$): +2.2 points.
- On the REJECT side it does not work: 46% and 50%.

**No Jev signal passes** the rule (more than 50% at $q = 1.5\%$ or $5\%$ with $p < 0.05$). The safety net works
only with a differently built reader, and only on the APPROVE side.

**Where the floor sits** (changes ordered by $|$PANEL3 margin$|$):

| Automated share | Accuracy on it (big / dev) | Floor inside it (big / dev) | PANEL3 errors inside it (big / dev) |
|---|---|---|---|
| 40% | 86.5% / 89.2% | 30% / 27% | 19% / 16% |
| 60% | 81.2% / 81.5% | 62% / 65% | 40% / 42% |

A human who reads only the least sure 60% sees at most 70-73% of the floor. Read only the least sure 40%, and that
falls to 35-38%.

## Findings, by flag

The flags follow the review scale. For a candidate approach they mean:
- 🔴 ruled out;
- 🟠 unverified, with the check named;
- 🟡 works but limited, or outside the current rules;
- 🟢 adopt.

### 🔴 Ruled out for a WaRF of Jevs

1. **Crowd methods that use meta-predictions** (surprisingly popular, Bayesian truth serum, meta-prediction
   weighting).
   - They need a minority with private evidence.
   - Majority voting is optimal for identical agents (Ai et al. 2026, Corollary 2).
   - LLM meta-predictions are inconsistent, sometimes anti-correlated with correctness (Denisov-Blanch et al. 2026).
   - With one deterministic reader, they reduce to pivoting (🟠 2).
2. **The inner crowd, dialectical bootstrapping, "consider the opposite", structured reflection.**
   - The second answer must draw on different knowledge.
   - WaRF's persona seats are this design. Three Jev seats are worth about 1.15 readers (2026-11-18), so the two extra
     seats add about 0.15 of a reader together. A person's second guess is worth 0.11-0.32 of another person's
     (Vul and Pashler 2008).
   - A self-directed second look changed 8% of diagnoses for no gain (Monteiro et al. 2015).
3. **Extremizing.** It is a monotone transform, so balanced accuracy does not change. Under complete overlap of
   information no extremizing is needed (Satopää, Pemantle and Ungar 2016).
4. **Dawid-Skene, GLAD, IRT, label models for dependent prompts (AMA), and group testing.**
   - The first four need diverse labellers or no labels; WaRF has labels.
   - Group testing pays only below 38% prevalence (Ungar 1960); WaRF's sets are 1:1.
5. **More aggregation of the three seats** (measured above). QUAD3 ties WaRF's sum, so no function of the three
   seats beats it.
   - For $n$ seats at score correlation $\rho$, $n_\text{eff} = n/(1+(n-1)\rho) \le 1/\rho$.
   - At $\rho = 0.80$ to $0.88$, three seats are worth 1.09 to 1.15 readers, and any number of them at most 1.14 to
     1.25.
6. **A conditional safety net from Jev's own views** (measured above).
   - Neither the reversed diff nor the old code finds defects among PANEL3's approvals: 31-50% of their top slices
     are defective.
   - The prospective evidence for the design (Eisemann et al. 2025; Ng et al. 2023) comes from a differently built
     second reader.
7. **Defect-class decomposition inside one model** (ECOC; chain-of-verification).
   - WaRF's CHECKLIST seat already asks seven project-specific defect-class questions, and its errors overlap
     BOUNDARY's at $Q = +0.90$ (`../2026-12-17_reliability-literature/`).
   - ECOC works only with "substantially uncorrelated" bit errors (Kong and Dietterich 1994).
   - Chain-of-verification gains by not copying a draft answer, and Jev writes no draft.
8. **A "re-derive" seat** (ISMP independent double checks). Jev would have to write the expected behaviour, and Jev
   writes no text. The commit message as context lowered Jev's AUC before: 0.713 against 0.740 on 800
   RocksDB changes (`../pooled-dev/context/`).

### 🟠 Unverified, with the check named

1. **MOS: per-repository calibration conditioned on the diff** (Gneiting et al. 2005; Hébert-Johnson et al. 2018).
   - +3.1 and +1.9 points above, exploratory. Four open points:
   - **A benchmark artefact?** The clean controls are matched on size. *Check:* refit and score MOS on an unmatched
     sample of one repository's changes, its natural mix. No Jev call is needed where the seats are stored.
   - **Labels per repository:** transfer loses 4.4 points. WaRF's Platt fit already needs labels per repository,
     and this needs more of them. *Check:* the learning curve, MOS against PANEL3 with 100, 300 and 1,000 labelled
     changes.
   - **A confirmation:** a preregistered test on fresh labelled changes, MOS against PANEL3, before any change to
     WaRF.
   - **The rules:** the features come from the diff text alone, so no tool and no information a reviewer lacks. But
     the features alone are a learned reader of 65-68.5%. Whether that counts as "Jev only" is Teymur's call.
2. **Pivoting on a Jev meta-question** (Palley and Soll 2019; Rilling 2025).
   - The question: "what share of experienced reviewers would reject this change?"
   - $\hat\theta = \bar x + \psi(\bar x - \bar z)$, with $\psi$ chosen by cross-validation.
   - About 8,400 calls, about \$1.2.
   - Expected at most 1 point: a single model's meta-prediction will likely correlate above 0.9 with its answer.
3. **Hard examples in a seat's prompt** (boosted prompting, Pitis et al. 2023).
   - About +2 points on reasoning tasks, but no gain on the weaker model.
   - Risks: Platt scaling may remove a mere shift, and 11 of 100 audited floor labels are wrong
     (`../2026-12-06_label-audit/`).
   - A pilot of about 600 changes costs under \$0.1.

### 🟡 Works, but limited or outside the current rules

1. **Referral to a blinded human for the least sure changes** (Leibig et al. 2022; Klompenhouwer et al. 2015).
   - The evidence:
     - In Leibig et al., referral raised sensitivity by 2.6-4.0 points with 61-63% of studies automated.
     - Blinded double reading reached 83% programme sensitivity, against 76% non-blinded (Klompenhouwer et al.).
     - Physicians had the diagnosis in 30-38% of the cases an LLM missed (Zöller et al. 2025).
   - **For WaRF:** automating the surest 40% gives 86.5-89.2% accuracy there. 62-73% of the floor goes to the
     human, depending on the coverage chosen.
   - It changes the product (approve, reject, or ask a person) and needs a small blinded human study.
2. **A conditional safety net with a second model** (the Haiku control above).
   - Flipping Haiku's REJECTs among PANEL3's APPROVEs gains +0.6 points (big test, $p = 0.056$) and +2.2 points
     (development set).
   - Haiku must read every approved change, about half the stream.
   - It is a second family, so it falls under "Not yet" (2026-12-17).

### 🟢 Adopt

1. **Gate every new seat by its dependence**, not its stand-alone accuracy.
   - The gate is $P(\text{wrong} \mid \text{panel wrong})$ and the rescue rate on the floor.
   - Medicine agrees: second opinions do not fix the category every reader misses (Elmore et al. 2016). Pooling
     beats the best member only for readers of similar accuracy (Kurvers et al. 2016).
   - In THERP terms (Herberger and Boring 2016), the Jev seats sit between high and complete dependence.
   - This confirms the 2026-12-17 adoption.

## Conclusion (20/80)

1. **The one free lever that moved accuracy:** calibrate the Jev seats per repository by the change's size and file
   type (🟠 1). Before anything else, test it on an unmatched sample of a repository's own changes. A size-matched
   benchmark may flatter it.
2. **Aggregating Jev seats is finished.** The non-linear fusion, the safety net from Jev's views and the crowd methods
   add nothing to WaRF's sum.
3. **Every field's answer to correlated readers is a reader built differently:** another model (Haiku, "Not yet") or a
   blinded human for the least sure changes. Both are design decisions for Teymur.

## Sources

The research agents marked each source: `v` = opened in full or in large part, `a` = abstract only, `–` = not opened
(search summary). I did not reopen them. Numbers quoted above are the agents' readings.

**Medicine and safety-critical work**
- `v` A. Eisemann et al., Nationwide real-world implementation of AI for cancer detection in population-based
  mammography screening (PRAIM), Nat. Med. 31:917-924, 2025. doi:10.1038/s41591-024-03408-6
- `v` A. Y. Ng et al., Prospective implementation of AI-assisted screen reading to improve early detection of breast
  cancer, Nat. Med. 29:3044-3049, 2023. https://pmc.ncbi.nlm.nih.gov/articles/PMC10719086/
- `a` M. F. Bakker et al., Supplemental MRI screening for women with extremely dense breast tissue (DENSE), NEJM
  381:2091-2102, 2019. https://pubmed.ncbi.nlm.nih.gov/31774954/
- `v` C. Leibig et al., Combining the strengths of radiologists and AI for breast cancer screening, Lancet Digit.
  Health 4:e507-e519, 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC9839981
- `a` E. G. Klompenhouwer et al., Blinded double reading yields a higher programme sensitivity than non-blinded double
  reading, Eur. J. Cancer 51:391-399, 2015. doi:10.1016/j.ejca.2014.12.008
- `–` J. I. Westbrook et al., BMJ Qual. Saf. 30:320-330, 2021.
- `v` A. K. Koyama et al., Effectiveness of double checking to reduce medication administration errors, BMJ Qual. Saf.
  29:595-603, 2020. https://pmc.ncbi.nlm.nih.gov/articles/PMC7362775
- `–` K. K. Evans, R. L. Birdwell, J. M. Wolfe, PLoS One, 2013. https://pmc.ncbi.nlm.nih.gov/articles/PMC3667799
- `v` N. Zöller et al., Human–AI collectives most accurately diagnose clinical vignettes, PNAS, 2025.
  https://arxiv.org/abs/2406.14981
- `a` J. G. Elmore et al., BMJ 353:i3069, 2016.
- `a` R. H. J. M. Kurvers et al., Boosting medical diagnostics by pooling independent judgments, PNAS
  113:8777-8782, 2016. doi:10.1073/pnas.1601827113
- `a` M. Salim et al., JAMA Oncol. 6:1581-1588, 2020.
- `v` ISMP, Independent double checks: worth the effort if used judiciously and properly.
  https://home.ecri.org/blogs/ismp-alerts-and-articles-library/independent-double-checks-worth-the-effort-if-used-judiciously-and-properly
- `–` S. Taylor-Phillips et al. (CO-OPS), JAMA 315:1956-1965, 2016.
- `a` S. Mamede et al., JAMA 304:1198-1203, 2010.
- `a` S. Monteiro et al., J. Gen. Intern. Med. 30:1270-1274, 2015.
- `a` K. Lång et al. (MASAI), Lancet Oncol. 24:936-944, 2023. https://pubmed.ncbi.nlm.nih.gov/37541274/
- `–` F. J. Gilbert et al. (CADET II), NEJM, 2008.
- `v` J. Herberger, R. Boring, Human failure event dependence: what are the limits?, PSAM 13, 2016.
  https://www.iapsam.org/PSAM13/program/Abstract/Oral/A-519.pdf
- `–` A. D. Swain, H. E. Guttmann, Handbook of human reliability analysis (THERP), NUREG/CR-1278, 1983.

**Forecasting, crowds, aggregation**
- `a` U. Hébert-Johnson, M. Kim, O. Reingold, G. Rothblum, Multicalibration, ICML 2018.
  https://arxiv.org/abs/1711.08513
- `a` M. Kim, A. Ghorbani, J. Zou, Multiaccuracy: black-box post-processing for fairness in classification.
  https://arxiv.org/abs/1805.12317
- `a` A. Palley, J. Soll, Extracting the wisdom of crowds when information is shared, Manag. Sci. 65(5):2291-2309,
  2019. https://pubsonline.informs.org/doi/10.1287/mnsc.2018.3047
- `v` Rilling, Neutral pivoting: strong bias correction for shared information, Decision Analysis 22(2):109-119,
  2025. https://arxiv.org/abs/2404.17737
- `a` M. Lipsitch, E. Tchetgen Tchetgen, T. Cohen, Negative controls, Epidemiology 21(3):383-388, 2010.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC3053408
- `v` D. Prelec, H. S. Seung, J. McCoy, A solution to the single-question crowd wisdom problem, Nature 541:532-535,
  2017. https://www.nature.com/articles/nature21054
- `a` D. Prelec, A Bayesian truth serum for subjective data, Science 306:462-466, 2004.
- `v` M. Martinie, T. Wilkening, P. Howe, PLoS ONE 15(4):e0232058, 2020.
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7182234
- `v` Ai, Pan, Simchi-Levi, Tambe, Xu, Beyond majority voting: LLM aggregation by leveraging higher-order information,
  ICML 2026. https://arxiv.org/abs/2510.01499
- `v` Denisov-Blanch et al., Consensus is not verification, 2026. https://arxiv.org/abs/2603.06612
- `a` E. Vul, H. Pashler, Measuring the crowd within, Psychol. Sci. 19:645-647, 2008.
- `–` S. Herzog, R. Hertwig, The wisdom of many in one mind, Psychol. Sci. 20:231-237, 2009.
- `v` Gomilsek, Hoffrage, Marewski, Sci. Rep. 14:5014, 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC10904748
- `a` M. Pivato, Epistemic democracy with correlated voters, J. Math. Econ. 72:51-69, 2017.
- `a` F. Dietrich, K. Spiekermann, Mind 122(487):655-685, 2013.
- `a` R. Clemen, R. Winkler, Limits for the precision and value of information from dependent sources, Oper. Res.
  33(2):427-442, 1985.
- `a` D. Madras, T. Pitassi, R. Zemel, Predict responsibly, NeurIPS 2018. https://arxiv.org/abs/1711.06664
- `a` H. Mozannar, D. Sontag, Consistent estimators for learning to defer, ICML 2020.
  https://arxiv.org/abs/2006.01862
- `v` V. Satopää, R. Pemantle, L. Ungar, Modeling probability forecasts via information diversity, JASA
  111(516):1623-1633, 2016. https://arxiv.org/abs/1406.2148
- `a` J. Whitehill et al., Whose vote should count more, NIPS 22, 2009.

**ML, LLM reliability, engineering**
- `v` T. Gneiting et al., Calibrated probabilistic forecasting using ensemble model output statistics, Mon. Weather Rev.
  133:1098-1118, 2005. https://sites.stat.washington.edu/raftery/Research/PDF/gneiting2005.pdf
- `v` A. Britto, R. Sabourin, L. Oliveira, Dynamic selection of classifiers: a comprehensive review, Pattern
  Recognit., 2014. doi:10.1016/j.patcog.2014.05.003
- `v` R. Cruz et al., Dynamic ensemble selection vs k-NN, IPTA 2017. https://arxiv.org/abs/1804.07882
- `v` E. B. Kong, T. Dietterich, Why error-correcting output coding works, draft, 1994.
  https://web.engr.oregonstate.edu/~tgd/publications/ecc-why-draft-1994.pdf
- `v` S. Dhuliawala et al., Chain-of-verification reduces hallucination in LLMs. https://arxiv.org/abs/2309.11495
- `v` S. Pitis et al., Boosted prompt ensembles for LLMs. https://arxiv.org/abs/2304.05970
- `a` Z. Zhao et al., Calibrate before use, ICML 2021. https://arxiv.org/abs/2102.09690
- `v` H. Jiang et al., To trust or not to trust a classifier, NeurIPS 2018. https://arxiv.org/abs/1805.11783
- `v` S. Arora et al., Ask me anything. https://arxiv.org/abs/2210.02441
- `a` E. Mitchell et al., Enhancing self-consistency and performance of pretrained LMs (ConCoRD), EMNLP 2022.
  https://arxiv.org/abs/2211.11875
