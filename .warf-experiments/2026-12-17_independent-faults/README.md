# Independent faults for WaRF: a review of new approaches for Jev-like and cheap models (2026-12-17)

## Abstract (4/64)

WaRF's premise is that its copies fail independently. Persona seats break it: three Jev seats are all wrong on 17.4%
of changes, where independent seats would be on 2.4%. Splitting the diff into evidence views lowers the overlap
(11.2%) but weakens each seat, so the panel is no better (73.1% vs 73.6%). A deterministic reader fails
independently only where it reads different information. So:
- **Jev-like models:** one seat per *evidence domain*. The cross-file seats are the only ones aimed at the
  shared-error floor, and a planted-defect test catches the permanent faults voting cannot.
- **Cheap sampling models:** sampling makes only the random part independent. It amplifies little for judging.
  Independence there needs a second model family, which is Teymur's call.

## Scope and how this review was made

Teymur, 2026-12-17: "They must be independent, that is the precise idea of WaRF. Okay, the personalities approach
was wrong, we need to come up with a new approach and especially for Jev-like models and separately for
exceptionally cheap models if it is different."

- **Jev-like model:** deterministic, one forward pass, option probabilities; asking again gives a correlation of
  0.99.
- **Cheap sampling model:** a small generative model at temperature $> 0$, for example a local Gemma or Claude
  Haiku. Its calls have a random part.
- **Rules kept:**
  - no compiler, build, tests or static analysis as a voter or as input;
  - code from other files only if every compared reviewer gets it;
  - nothing written to `.warf/`.
  - "Jev only" (2026-11-18) is kept for the Jev design, and named where an approach would reopen it.
- **Sources:**
  - two research agents (2026-12-17) for the new literature;
  - the reliability theory, with its sources, in `../2026-12-17_reliability-literature/README.md`;
  - two scripts here on stored answers, with no Jev call.
- **Flags** follow Teymur's review scale, applied to each candidate approach:
  - 🔴 ruled out by data or theory;
  - 🟠 unverified, with the check that settles it;
  - 🟡 works but costly or limited;
  - 🟢 adopt.

## 1. What independence means, and how to measure it

A seat's fault on change $x$ is $F_i(x) = 1$ if it decides $x$ wrongly. Independent faults within a class mean
$P(F_1 F_2 F_3 = 1) = p_1 p_2 p_3$. With faults that are only partly independent:
- **Eckhardt and Lee:** two copies fail together with probability $p^2 + \operatorname{Var}\theta$. A majority gains
  $E[\theta(1-\theta)(1-2\theta)]$ and is capped at $P(\theta > 1/2)$.
- **The fusion form:** a seat adds only its innovation,
  $$D^2 = d_1^2 + \frac{(d_2 - \rho d_1)^2}{1 - \rho^2},$$
  so low correlation with low strength buys nothing.
- **Breiman's bound:** $PE^* \le \bar\rho(1-s^2)/s^2$ is vacuous at Jev's strength. With $s \approx 0.42$, it
  falls below one seat's error only for $\bar\rho < 0.06$.

So WaRF should measure faults directly. Proposed acceptance metrics for any seat design, in this order:

| Metric | What it shows |
|---|---|
| all seats wrong vs $\prod_i p_i$, per class | how far from independent the faults are |
| rescue rate $P(\text{new seat right} \mid \text{all current seats wrong})$, overall and on "needs another file" | whether the seat reaches the floor |
| damage rate $P(\text{new seat wrong} \mid \text{all current seats right})$ | the price of the rescue |
| Brown–Kuncheva good and bad diversity of the majority | what the vote fixes and breaks |
| balanced accuracy against a fair one-Jev baseline, then risk at fixed coverage | the claim |

## 2. What the stored answers say

**Big test** (6,000 changes, `../2026-12-17_reliability-literature/error_overlap.log`). The persona seats BOUNDARY,
LOCATE and CHECKLIST:
- are all wrong on 17.4% of changes, against 2.4% if independent;
- reach a 2-of-3 majority error of 0.281, against 0.203 if independent;
- have a majority that fixes 3.1% and breaks 2.9%.

**Development sets** (RocksDB, DuckDB, PPSSPP, 2,400 changes; `view_overlap.log`, `evidence_panel.log`). Each view
decides alone, by its out-of-fold Platt evidence against $\tau$:

| View | Error | Yule's $Q$ with BOUNDARY | Right on the 381 changes all persona seats miss |
|---|---|---|---|
| LOCATE, CHECKLIST (other questions, same diff) | 0.284–0.289 | +0.84 to +0.92 | 0% |
| NEW (Jev on the code after the change) | 0.315 | +0.76 to +0.78 | 29% |
| OLD (Jev on the code before) | 0.362 | +0.56 to +0.65 | 37% |
| REV (the change undone) | 0.352 | +0.52 to +0.68 | 38% |

| Triple, each seat alone | Seat errors | All three wrong (independent) | 2-of-3 majority (independent) |
|---|---|---|---|
| persona: BOUNDARY, LOCATE, CHECKLIST | 0.280 / 0.289 / 0.284 | 0.159 (0.023) | 0.277 (0.196) |
| evidence: BOUNDARY, OLD, REV | 0.291 / 0.362 / 0.350 | 0.112 (0.037) | 0.304 (0.260) |

| Panel (pooled balanced accuracy, 2,400 changes) | BA |
|---|---|
| BOUNDARY alone | 72.0% |
| persona PANEL3, calibrated sum | 73.6% |
| evidence panel BOUNDARY + NEW + OLD + REV, calibrated sum | 72.1% |
| the same four views, learned weights | 73.1% (vs PANEL3: 141 vs 154 changes, McNemar $p = 0.49$) |

**Reading** (exploratory and post hoc; the same idea as the earlier MULTI, which was not promoted):
- **Independence improved:** different evidence makes faults more independent. The shared floor falls from 15.9% to
  11.2%, and the evidence views get 29-38% of the persona floor right.
- **Strength fell with it:** each evidence seat is 7-8 points weaker, so the majority gets worse and the panel ties
  the persona panel.
- **Where the floor comes from:** about half of it needs code from another file. No view derived from the diff
  contains that code.

## 3. Jev-like models

### 3.1 Findings (candidate approaches, flagged)

**🔴 Ruled out**
- **Persona or question seats over one input** (§2; reliability literature, §3.1-3.2 there).
  - $Q$ is 0.84-0.92, and they rescue 0% of the floor. Faults are shared by construction: the fault domain is the
    reader plus the evidence, and both are the same in every seat.
- **Repeats, paraphrases, rewrites, placebo and context blocks appended to the diff.**
  - Their score correlation is 0.90-0.99 (`../jev-forms/`).
  - Theory: Kimura's TTA analysis, and Kamoda 2023 (TTA hurt the accuracy of most models).
  - Jev anchors on the diff, and these change neither the reader nor the information.
- **Partitioning the diff's own evidence as the main mechanism** (§2).
  - Hunks, the new code, the old code and the reversed diff lower $Q$ but lose strength in step. The panel ties
    PANEL3.
  - This matches Ho and Breiman: random-subspace members are *trained* in their subspace. A fixed reader shown a
    subset loses information as bias, not as decorrelated variance.
- **A Jev judge or aggregator at the end.** It is an unreliable output element whose own error floors the panel
  (Алехина). Keep the voter arithmetic.
- **A bias-flipping contrast such as diff minus reversed diff, used to cancel faults.** Jev does not read a change's
  direction (probe F), so the contrast cancels content, not bias.

**🟠 Unverified, with the check named**
- **Cross-file evidence seats, without the diff anchor (complementary information, co-training views,
  N-variant covering).** Two new seats:
  - a *use-site seat*: the changed signatures plus their call sites in other files, found by plain text search;
  - a *definition seat*: the added lines plus the definitions of the other-file symbols they use.
  - **How they combine:** a covering term, the maximum REJECT evidence over the cross-file slices, added to the
    calibrated sum, so that the one informed seat can win.
  - **Why they might succeed where G and J failed:** those put the same code beside or inside the diff, and Jev
    stayed anchored (correlation 0.90-0.99). These seats replace the diff.
  - **The risk:** without the diff, Jev may see too little, so $d \approx 0$.
  - **The check:** about 300 changes, about 600 Jev calls, roughly \$0.10.
    - Rescue rate on the floor's "needs another file" subset; it must beat 0.10 clearly, which 52 floor changes can
      show for about 0.30.
    - The damage rate.
    - Balanced accuracy against a fair baseline: one Jev given the diff plus the same retrieved code in one input.
  - **What it can reach:** at most the cross-file half of the floor, about 8 points of the 17.4, and only where
    text search finds the code.
- **A planted-defect self-test for confident APPROVE** (Тарасов's condition; Чегис–Яблонский test theory;
  self-testing networks).
  - The harness plants one small known defect in an added line: a flipped comparison, an off-by-one, or a removed
    null check. An APPROVE stands only if Jev's score moves toward REJECT on the mutant.
  - This tests for the permanent fault that no vote can see: Jev not reading this code.
  - **The check:** about 300 calls. Among the surest 30% of APPROVE decisions, compare error $\sim |$margin$|$ +
    flag against error $\sim |$margin$|$ with a likelihood-ratio test.
  - Mutants must change behaviour (Hort 2025). It covers misses, not false alarms.
- **A label-free independence monitor** (Platanios 2014; Parisi 2014; Jaffe 2016).
  - Seats' pairwise disagreements on unlabeled changes give the joint error rates once each seat's own error is
    known: $e_{ij} = (e_i + e_j - P(h_i \ne h_j))/2$.
  - With three seats as dependent as these, nothing is identifiable without labels (Allman 2009; Wang 2026), so WaRF
    keeps a labeled anchor of about 300 changes per repository.
  - **The check:** the estimates recover the labeled 17.4%, and shuffling one seat gives zero dependence.

**🟡 Works, but limited**
- **Selective reliability as the panel's claim** (`../2026-12-17_reliability-literature/`, §1).
  - PANEL3 is +1.3 to +1.8 points over one Jev at 30-70% coverage, which is exploratory, and +0.3 with every
    change decided.
  - It is real redundancy value, but it changes the success criterion, which is Teymur's call. It needs a
    preregistered test on fresh changes.
- **A cascade on disagreement.** It reached PANEL3's decisions at 78% of PANEL3's price. A price lever, not a
  reliability lever.

**🟢 Adopt**
- **Judge every seat design by its faults** (the metrics in §1), not by score correlation or standalone accuracy.
  Jha (2026) found that pairwise correlation does not predict panel gain (Spearman $+0.05$).
- **Keep per-seat Platt calibration and an arithmetic voter.**

### 3.2 The new approach for Jev-like models: evidence-domain seats

1. **A seat is a fault domain: one reader on one evidence domain.** The candidate domains:
   - the diff (BOUNDARY);
   - use sites in other files;
   - definitions in other files;
   - optionally the old code, kept only if its rescue rate is worth its damage rate.

   Personas and question variants are dropped.
2. **Aggregation:** the calibrated log-odds sum plus a covering term (max REJECT evidence over the cross-file
   slices). Weights are fitted on labels and confirmed on a held-out repository.
3. **Self-test:** a confident APPROVE must pass the planted-defect test, or it becomes undecided.
4. **Acceptance:**
   - first independence (all wrong against the product, the rescue rate, the damage rate);
   - then balanced accuracy against one Jev given *all* the same evidence in one input. That is the fair test of
     WaRF's premise: several readers of separate evidence against one reader of everything.
   - then risk at fixed coverage.
5. **Monitoring:** disagreement-based fault estimates on unlabeled changes, anchored by labeled ones.

## 4. Cheap sampling models

### 4.1 Findings (flagged)

**🔴 Ruled out**
- **Adding $k$ samples' log-odds as if they were independent.**
  - Ten repeated ratings of open judges carry 1.06-1.81 independent ratings (Zhang and Martinez 2026).
  - Summing $k$ log-odds overcounts the evidence by about $k/k_{\text{eff}}$. Calibrate the vote fraction as one
    seat instead.
- **Personas of a cheap model.** Same verdict as for Jev; the near-chance five-seat panel already showed it.

**🟠 Unverified, with the check named**
- **$k$ samples of one cheap model, with adaptive stopping** (self-consistency, Wang 2022; Wu 2024; Adaptive-
  Consistency).
  - Sampling makes the random part independent given $x$: the von Neumann setting, per change. The gain is
    capped at $E[\theta] - P(\theta > 1/2)$.
  - The literature puts the random share for judging low. Temperature leaves accuracy unchanged (Renze 2024), and
    small models can lose to greedy decoding (Yang 2026).
  - **The check:** a pilot of 300 changes with $m = 8$ samples each. Estimate, per class, with bootstrap intervals
    over changes:
    $$\widehat{\Delta}_3 = \widehat{E\theta} - 3\,\widehat{E\theta^2} + 2\,\widehat{E\theta^3},$$
    the floor $P(\theta > 1/2)$ from a beta-binomial fit, and $k_{\text{eff}}$.
  - **Go** if the interval of $\widehat{\Delta}_3$ excludes 0 and is worth about one point or more.
  - Jev cannot be sampled (it returns probabilities in one pass), so this applies only to generative models.
- **A cheap cross-family jury.** Two or three cheap models from different families, each calibrated as one seat.
  - Faults across families are more independent: Kendall's $\tau$ is 0.58 within a family and 0.46 across
    (Zellinger 2025). Confident errors still recur across providers (Ding 2026).
  - Gains are modest against the *best* member (Zibaeirad 2025; Widyasari 2024).
  - **The check:** per pair, the floor overlap $P(\theta_B < 1/2 \mid \theta_A > 1/2)$ and the all-wrong rate
    against the product. Judge the jury against its best member.
  - **It reopens "Jev only".**
- **Approach diversity within one cheap model.** Procedures that change what gets computed, not who "speaks":
  - trace the data flow of the changed lines;
  - write the test that would fail, then judge;
  - check the commit message's intent against the diff;
  - disjoint few-shot sets as simulated annotators (Jung 2024: AUROC 0.63-0.65 against 0.49 for verbalized
    confidence).

  Aggregate them with a dependency-aware label model (Ask Me Anything, Arora 2022: modelling dependencies added
  2.2 points on average). Same check as the jury. Personas failed, so expect little.

**🟡 Works, but limited**
- **A cascade on sampled disagreement** (Yue 2023; Kolawole 2024; Jung 2024).
  - Cheap samples first; escalate to a stronger model or to "undecided" when they disagree or the margin is small.
  - It buys the strong model only where $\theta$ is near $1/2$. Confident errors that the samples agree on stay
    (Ding 2026: 48% of a strongly self-consistent model's agreed answers on GPQA were wrong).

### 4.2 The new approach for cheap sampling models

**Is it different? Yes, in one way.** A cheap sampling model has a random fault part that Jev lacks, so redundancy
within one model buys something. But it buys only that part. The design:
1. **One seat per cheap model:** $k$ samples with adaptive stopping (2, then a third on disagreement), with the vote
   fraction calibrated as one log-odds.
2. **Independence across seats from different families,** chosen by floor overlap. This needs Teymur's decision
   on "Jev only".
3. **Disagreement routes the change** to a stronger model or to "undecided".
4. **The same acceptance metrics as §1,** plus $\widehat{\Delta}_3$ and $k_{\text{eff}}$ from the pilot.

## 5. Conclusion (20/80)

The few steps that carry most of the value:
1. **🟢 Change WaRF's acceptance metric to fault independence** (§1): all seats wrong against the product, rescue
   rate and damage rate. This alone would have stopped the persona line at its first measurement.
2. **🟠 Test the two cross-file seats** (use sites, definitions; about \$0.10). They are the only Jev-only idea
   aimed at the shared floor, and they test WaRF's premise fairly: separate evidence against one reader of all of it.
3. **🟠 Test the planted-defect self-test** (about 300 calls). The theory's remedy for permanent faults, which no
   vote can remove.
4. **🟠 For cheap models, run the $\widehat{\Delta}_3$ pilot before any panel.** One number says whether sampling
   redundancy is worth building at all.
5. **Teymur's decision:** whether a second model family may become a seat. Reliability theory says independent
   faults need separate fault domains. For one deterministic reader, only separate information gives them, and the
   change under review has only so much.

## Files

- `view_overlap.py`, `view_overlap.log`: the error overlap of the stored views (§2, first table).
- `evidence_panel.py`, `evidence_panel.log`: the persona and evidence triples and panels (§2, last two tables).
- Both read `../jev-headroom/`, `../jev-regions/` and `../jev-forms/` (stored answers only).

## Sources (new in this review)

`v` = opened, `a` = abstract or excerpt only, `–` = not opened. The reliability theory (von Neumann, Moore–Shannon,
the Yablonsky school, Eckhardt–Lee, Littlewood–Miller, fusion and self-checking) is listed in
`../2026-12-17_reliability-literature/README.md`.

**Ensembles, strength and correlation, test-time augmentation**
- `a` L. Breiman, Random forests, Machine Learning 45, 2001. https://doi.org/10.1023/A:1010933404324
- `a` T. K. Ho, The random subspace method for constructing decision forests, IEEE TPAMI 20(8), 1998.
  https://doi.org/10.1109/34.709601
- `a` G. Brown, L. Kuncheva, "Good" and "bad" diversity in majority vote ensembles, MCS 2010.
  https://doi.org/10.1007/978-3-642-12127-2_13
- `a` D. Wood et al., A unified theory of diversity in ensemble learning, JMLR 24, 2023.
  https://jmlr.org/papers/v24/23-0041.html
- `v` M. Kimura, Understanding test-time augmentation. https://arxiv.org/abs/2402.06892
- `v` D. Shanmugam et al., Better aggregation in test-time augmentation, ICCV 2021.
  https://arxiv.org/abs/2011.11156
- `a` G. Kamoda et al., Test-time augmentation for factual probing, Findings of EMNLP 2023.
  https://aclanthology.org/2023.findings-emnlp.236

**Views, agreement, weak supervision**
- `a` A. Blum, T. Mitchell, Combining labeled and unlabeled data with co-training, COLT 1998.
  https://doi.org/10.1145/279943.279962
- `a` S. Dasgupta, M. Littman, D. McAllester, PAC generalization bounds for co-training, NIPS 2001.
  https://papers.nips.cc/paper/2040-pac-generalization-bounds-for-co-training
- `a` E. Platanios, A. Blum, T. Mitchell, Estimating accuracy from unlabeled data, UAI 2014.
  https://proceedings.mlr.press/r12/university14g.html
- `v` F. Parisi, F. Strino, B. Nadler, Y. Kluger, Ranking and combining multiple predictors without labeled data,
  PNAS 111, 2014. https://arxiv.org/abs/1303.3257
- `v` A. Jaffe et al., Unsupervised ensemble learning with dependent classifiers, AISTATS 2016.
  https://proceedings.mlr.press/v51/jaffe16.html
- `a` E. Allman, C. Matias, J. Rhodes, Identifiability of parameters in latent structure models with many observed
  variables, Ann. Statist. 37(6A), 2009. https://arxiv.org/abs/0809.5032
- `a` A. Ratner et al., Snorkel, PVLDB 11(3), 2017. https://arxiv.org/abs/1711.10160
- `a` P. Varma et al., Learning dependency structures for weak supervision models, ICML 2019.
  https://proceedings.mlr.press/v97/varma19a.html
- `v` S. Arora et al., Ask me anything: a simple strategy for prompting language models, 2022.
  https://arxiv.org/abs/2210.02441

**Independence by construction**
- `v` B. Cox et al., N-variant systems, USENIX Security 2006.
  https://www.usenix.org/legacy/events/sec06/tech/full_papers/cox/cox_html/index.html
- `a` B. Randell, System structure for software fault tolerance, IEEE TSE 1(2), 1975.
- `v` C. Xiang et al., PatchCleanser, 2022. https://arxiv.org/abs/2108.09135
- `v` C. Xiang et al., Certifiably robust RAG against retrieval corruption, 2024. https://arxiv.org/abs/2405.15556
- `v` A. Robey et al., SmoothLLM, 2023. https://arxiv.org/abs/2310.03684

**Correlated LLM ensembles (2026)**
- `a` Jha, Decorrelation is not complementarity, 2026. https://arxiv.org/abs/2608.16190
- `a` Hossain, Yousefi, Lim, Agreement overstates evidence, 2026. https://arxiv.org/abs/2609.22512
- `a` Wang et al., When majority vote hurts, AAAI-27. https://arxiv.org/abs/2612.11523
- `a` Chen, Rambachan, Tamer, Partial identification from LLM prompts, 2026. https://arxiv.org/abs/2606.15031

**Cheap sampling models**
- `a` X. Wang et al., Self-consistency improves chain of thought reasoning, ICLR 2023.
  https://arxiv.org/abs/2203.11171
- `v` B. Brown et al., Large language monkeys, 2024. https://arxiv.org/abs/2407.21787
- `v` Y. Wu et al., Inference scaling laws, 2024. https://arxiv.org/abs/2408.00724
- `v` C. Snell et al., Scaling LLM test-time compute optimally, 2024. https://arxiv.org/abs/2408.03314
- `a` B. Stroebl, S. Kapoor, A. Narayanan, The limits of inference scaling through resampling, 2024.
  https://arxiv.org/abs/2411.17501
- `a` P. Aggarwal et al., Adaptive-consistency, EMNLP 2023. https://arxiv.org/abs/2305.11860
- `a` W. Yang et al., When self-consistency hurts, ICONIP 2026. https://arxiv.org/abs/2611.11201
- `v` E. Miller, Adding error bars to evals, 2024. https://arxiv.org/abs/2411.00640
- `v` S. I. Wang, Measuring all the noises of LLM evals, 2025. https://arxiv.org/abs/2512.21326
- `a` R. Schaeffer et al., How do large language monkeys get their power (laws)?, ICML 2025.
  https://arxiv.org/abs/2502.17578
- `a` Y. Zhang, I. Martinez, Estimating LLM judge error rates and outcome prevalence with limited or no gold labels,
  NeurIPS 2026 workshop. https://neurips.cc/virtual/2026/161252
- `a` K. Ding, When LLMs agree, are they right?, 2026. https://arxiv.org/abs/2607.08065
- `a` M. Renze, E. Guven, The effect of sampling temperature on problem solving, Findings of EMNLP 2024.
  https://arxiv.org/abs/2402.05201
- `a` M. Yue et al., Large language model cascades with mixture of thoughts, ICLR 2024.
  https://arxiv.org/abs/2310.03094
- `v` J. Jung, F. Brahman, Y. Choi, Trust or escalate, ICLR 2025. https://arxiv.org/abs/2407.18370
- `a` S. Kolawole et al., Agreement-based cascading, TMLR 2025. https://arxiv.org/abs/2407.02348
- `v` M. Zellinger, M. Thomson, Rational tuning of LLM cascades, 2025. https://arxiv.org/abs/2501.09345
- `v` M. Zibaeirad, M. Vieira, Diverse LLMs vs. vulnerabilities, 2025. https://arxiv.org/abs/2512.12536
- `a` R. Widyasari, D. Lo, L. Liao, Beyond ChatGPT, 2024. https://arxiv.org/abs/2409.01001
- `a` B. Steenhoek et al., To err is machine, 2024. https://arxiv.org/abs/2403.17218
