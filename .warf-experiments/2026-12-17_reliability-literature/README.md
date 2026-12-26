# Reliability theory and a WaRF of Jevs (2026-12-17)

Teymur, 2026-12-17, after the 2026-12-15 exploration round: "So one Jev is better than WaRF of Jevs? If yes, it's not
acceptable. Keep exploring literature, especially the reliability theory, the "Надёжность управляющих схем" and so on."

This folder made no Jev call.
- **Data:** two scripts read the big test's stored answers: 6,000 changes from Cataclysm-DDA, Blender and Krita, with
  the out-of-fold Platt fits of repetition 0, as in `../2026-12-15_jev-exploration/part1.py`.
- **Literature:** three research agents read it on 2026-12-17.
  - `verified` means that agent opened the source, in full or as an abstract (marked). For unverified sources the
    formulas are the standard statements.
  - One agent read three City, University of London PDFs in the app's browser pane and ran one read-only script
    there to copy an abstract.

## 1. One Jev against a WaRF of Jevs (`panel_vs_one.py`, `panel_vs_one.log`)

The three arms:
- **plain:** one Jev, REJECT at $p > 0.5$;
- **B:** the same single Jev inside WaRF (Platt-calibrated, $\tau$ per domain);
- **PANEL3:** three Jev seats inside WaRF.

Both classes have 3,000 changes, so accuracy equals balanced accuracy.

| Comparison, every change decided | Right only in the first | Right only in the second | Exact McNemar $p$ | Accuracy |
|---|---|---|---|---|
| PANEL3 vs plain | 522 | 358 | $3.6 \cdot 10^{-8}$ | 72.1% vs 69.3% |
| B vs plain | 455 | 310 | $1.8 \cdot 10^{-7}$ | 71.8% vs 69.3% |
| PANEL3 vs B | 245 | 226 | 0.41 | 72.1% vs 71.8% |

**Selective decisions.** Each arm decides, per project, only its surest share $c$ of the changes (by $|$margin$|$).
The intervals are a paired bootstrap over changes within each project (2,000 draws).

| Coverage $c$ | plain | B | PANEL3 | PANEL3 − B [95% CI] | B − plain [95% CI] |
|---|---|---|---|---|---|
| 10% | 93.2% | 93.2% | 94.7% | +1.5 [−0.7, +3.3] | +0.0 [−1.3, +1.3] |
| 20% | 89.2% | 89.7% | 91.0% | +1.3 [−0.2, +2.7] | +0.4 [−0.7, +1.8] |
| 30% | 85.9% | 86.5% | 87.8% | +1.3 [+0.2, +2.4] | +0.6 [−0.4, +2.0] |
| 50% | 80.5% | 82.0% | 83.8% | +1.8 [+0.9, +2.7] | +1.5 [+0.5, +2.5] |
| 70% | 75.8% | 77.5% | 78.9% | +1.4 [+0.6, +2.1] | +1.7 [+0.9, +2.5] |
| 100% | 69.3% | 71.8% | 72.1% | +0.3 [−0.4, +1.0] | +2.4 [+1.5, +3.3] |

**Answer to the question: no, one Jev is not better than a WaRF of Jevs.**
- **Against one plain Jev:** WaRF is better by 2.5 to 2.8 points ($p < 10^{-6}$). The gain comes from WaRF's
  calibration, which works on one Jev as well.
- **Against one Jev inside WaRF:** three Jevs are ahead only on the decisions they are surest about, by +1.3 to +1.8
  points at 30-70% coverage. When every change must be decided, the lead is +0.3 and not significant.

**This is exploratory.**
- The coverage levels come from the 2026-12-15 report, plus 70%.
- Six levels were compared, with no correction for multiple comparisons.
- The bootstrap resamples the changes but not the fold fits.

## 2. Why three Jevs gain so little: the error overlap (`error_overlap.py`, `error_overlap.log`)

Each seat decides alone here, by its own Platt evidence against $\tau$. "Independent" is what three independent seats
with the same error rates would give.

| | All changes | Defective (errors are misses) | Clean (errors are false alarms) |
|---|---|---|---|
| Error of BOUNDARY / LOCATE / CHECKLIST | 0.282 / 0.292 / 0.294 | 0.271 / 0.276 / 0.298 | 0.294 / 0.308 / 0.290 |
| $P$(LOCATE wrong $\mid$ BOUNDARY wrong) / same for CHECKLIST | 0.73 / 0.77 | 0.75 / 0.81 | 0.72 / 0.74 |
| Yule's $Q$ of the errors, three pairs | +0.88 to +0.93 | +0.91 to +0.94 | +0.85 to +0.92 |
| All three wrong (independent) | 0.174 (0.024) | 0.178 (0.022) | 0.169 (0.026) |
| 2-of-3 majority error (independent) | 0.281 (0.203) | 0.273 (0.193) | 0.289 (0.213) |
| Majority vs BOUNDARY: changes it fixes / breaks | 0.031 / 0.029 | 0.027 / 0.028 | 0.035 / 0.029 |
| Share of PANEL3's errors where all three seats are wrong | 62% | 65% | 60% |

**What the table shows:**
- **Shared errors:** the three seats are all wrong on a change 7 times as often as independent seats would be (0.174
  vs 0.024).
- **What independence would buy:** three independent seats at these error rates would vote down to 0.203, about 8
  points better than one seat. The measured majority, 0.281, is no better than one seat.
- **Fixes against breaks:** the majority fixes 3.1% of the changes and breaks 2.9%.
- **The floor:** 62% of PANEL3's errors are changes every seat gets wrong. No rule that combines these three seats
  can decide those correctly.
- **Balanced errors:** misses and false alarms are about equally shared. So a one-sided structure, such as series
  for misses and parallel for false alarms, has no class to target.

## 3. What the theory says

### 3.1 Amplification by redundancy needs independent faults

**The results:**
- **von Neumann (1956):** majority restoration with an unreliable 3-input majority organ of error $\varepsilon$, whose
  inputs err independently with probability $a$, gives
  $$m_\varepsilon(a) = \varepsilon + (1-2\varepsilon)(3a^2 - 2a^3).$$
  This restores only for $\varepsilon < 1/6$.
- **Moore and Shannon (1956):** relay networks with an S-shaped $h(p)$; majority of three gives $h(p) = 3p^2 - 2p^3$.
- **Thresholds:** for formulas of $k$-input gates (Hajek and Weller 1991; Evans and Schulman 2003), odd $k$:
  $$\beta_k = \tfrac12 - \frac{2^{k-2}}{k\binom{k-1}{(k-1)/2}}, \qquad \beta_3 = \tfrac16.$$
- **Unger (2010):** gates whose noise an adversary chooses in $[0, \alpha_2]$ make almost every function
  uncomputable. Uneven noise is worse than uniform noise.
- **The Yablonsky school:**
  - **Lozhkin's MSU lectures,** chapter 5 "Надёжность и контроль управляющих систем": with an absolutely reliable
    majority element, $\eta = 3\varepsilon^2 - 2\varepsilon^3 < \varepsilon$, and iterating gives
    $\theta_k(\varepsilon) \le \tfrac13 (3\varepsilon)^{2^k}$ for $\varepsilon < 1/6$.
  - **Кириенко (1964) and Улиг (1974):** $R$-self-correcting circuits. $2R+1$ outputs come from separate
    subcircuits, so at most $R$ faults spoil at most $R$ outputs, followed by a reliable majority.
  - **Добрушин and Ортюков (1977):** the redundancy bounds. Each element fails with probability exactly
    $\varepsilon$, independently of the other elements and of its inputs.
  - **Алехина (1993-2013):** the error of the output element sets a floor: optimal unreliability is asymptotically
    $\varepsilon$, or $2\varepsilon$ without a function of her class $G$ ("functions that raise reliability") in the
    basis. In Алехина and Васин's Theorem 1 the voter enters only through its errors on unanimous inputs:
    $$P(S) \le \max\{v^0, v^1\} + 3p\,P(S_g) + 3p^2.$$
  - **Тарасов (1976):** input-dependent faults. Arbitrary reliability needs the element to be fully reliable on two
    inputs where its function takes different values.
  - **Чегис and Яблонский (1958):** test theory, the school's tool for permanent faults. A test is a set of inputs
    that separates the correct state from the faulty ones.

| Result | Needs independent faults | Needs per-input error below a threshold | Needs a reliable voter | WaRF |
|---|---|---|---|---|
| von Neumann; Lozhkin §3 | yes | $\varepsilon < 1/2$ ($< 1/6$ for the bound) | yes | voter: met; independence: broken |
| Кириенко, Улиг ($R$-self-correction) | separate fault domains | fewer than half the copies faulty | yes | one model is one fault domain: broken |
| Добрушин–Ортюков | yes, and independent of the input | exactly $\varepsilon$ | no | Jev's errors depend on the change: broken |
| Алехина | yes | $\varepsilon \to 0$ | no (the floor comes from the voter) | WaRF's voter is arithmetic, so no floor; independence: broken |
| Тарасов | yes, across elements | below 1 on the unreliable inputs | no | Jev is reliably wrong on hard changes: broken |

**What this means for WaRF:**
- **The one assumption WaRF meets:** a reliable voter. WaRF's aggregation is arithmetic.
- **The two it breaks,** which every amplification result needs:
  - **Independent faults:** Jev is deterministic (a repeat correlates 0.99), so each seat's fault on a change is
    permanent. In the school's terms it is a constant fault, and the school's remedy for those is testing, not
    voting.
  - **Per-input error below $1/2$:** on hard changes every seat is wrong.

### 3.2 Design diversity: one producer, one difficulty function

**Eckhardt and Lee (1985):** $\theta(x)$ is the share of versions that fail on input $x$.
- Two versions fail together with probability
  $$P(F_1 \cap F_2) = p^2 + \operatorname{Var}\theta.$$
- Three versions under majority:
  $$p_3 = E[3\theta^2 - 2\theta^3], \qquad p - p_3 = E[\theta(1-\theta)(1-2\theta)].$$
- **The limit:** for any number of versions, $p_\infty = P(\theta > 1/2)$. A change contributes a gain only when
  $\theta < 1/2$, and a loss when $\theta > 1/2$.
- **For WaRF:**
  - With three deterministic seats, $\theta \in \{0, 1/3, 2/3, 1\}$.
  - The measured $P(\theta = 1) = 0.174$ is a floor for every panel built from these seats.
  - The gain is what the majority fixes minus what it breaks: $0.031 - 0.029$.

**Littlewood and Miller (1989):** forced diversity. Methodologies $A$ and $B$ give
$$P(\text{both fail}) = E[\theta_A]E[\theta_B] + \operatorname{Cov}(\theta_A, \theta_B),$$
which can fall below independence only if the covariance is negative. The review by Littlewood, Popov and Strigini
(2001) finds no evidence that negative covariance happens in practice.

**What the experiments show:**
- **Knight and Leveson (1986):** 27 versions failed together far beyond independence.
- **Ron, Baudry and Monperrus (2026):** with 48 agent-written versions, a 3-version majority cut failures from 387
  to 131, but common-mode failure stayed large.
- **Almeida, Gashi, Stankovic and Campos (2026):** pairs from the same LLM fail together. Pairs across languages, and
  human-LLM pairs, did much better.

**Within one model:** Machida (2019) and Ammann and Knight (1988) give the only diversity left: the same model on
re-expressed inputs. It helps only where the error depends on the representation. Chen et al. (2024) found that more
LLM calls under a vote help easy queries and hurt hard ones, which is Eckhardt and Lee's split at $\theta = 1/2$.

### 3.3 Fusion of correlated decisions

**WaRF's rule and its alternatives:**
- WaRF's sum of calibrated log-odds is the soft form of Chair and Varshney (1986), which is optimal for independent
  sensors.
- **For correlated decisions:**
  - Drakopoulos and Lee (1991) and Kam, Zhu and Gray (1992; Bahadur–Lazarsfeld terms for every order of correlation)
    give the optimal rules.
  - Both show the gain from more detectors shrinks as correlation grows.
- **Kuncheva et al. (2003):** majority voting does best with equal negative pairwise dependence of the errors.

**Gaussian scores:**
- With a shared within-class covariance, linear weighting is already optimal.
- For $N$ equal seats:
  $$d_N'^2 = \frac{N d^2}{1 + (N-1)\rho} \to \frac{d^2}{\rho}.$$
- From one seat at 71.8% and $\rho = 0.80$ to $0.88$, any number of seats like these reaches at most 73.1% to 74.1%.
  A new view adds only its innovation:
  $$d'^2 = d_1^2 + \frac{(d_2 - \rho d_1)^2}{1 - \rho^2}.$$
- **The quadratic fusion test** is free on stored scores, and a small gain at most is expected. It adds
  disagreement terms, which help only where the correlation differs between the classes.

### 3.4 Self-checking and per-change reliability

**Self-checking circuits:**
- Two-rail checking (Carter and Schneider 1968) and totally self-checking networks (Anderson 1971) detect a fault
  as a violated code.
- For code models, consistency checks are well studied:
  - semantics-preserving transformations flip predictions (Rabin et al. 2021; Ullah et al. 2024; Sun, Oprea and
    Wong 2026);
  - swapping the order of answers is a per-input check for LLM judges (Zheng et al. 2023).

**What the checks add:**
- Hort, Vidziunas and Moonen (2025) found that 23 of 39 published "semantics-preserving" transformations were not
  semantics-preserving, and that voting over transformed inputs did not raise accuracy.
- For a calibrated model, perturbation flips mostly mark changes whose margin is already small (Zhuo et al. 2024;
  Jaeger et al. 2023; Kalita and Singh 2026, unreviewed). They add information mainly where confidence is misled.

**Guarantees:** selective classification (Geifman and El-Yaniv 2017) and conformal risk control (Angelopoulos et al.
2024) set a threshold so that the error among the decided changes stays below a chosen $\alpha$.

## 4. What this leaves for a WaRF of Jevs (Jev only, no tools)

**Ruled out by the theory together with the record:**
- **More seats of the current kind:** at most +1.3 to +2.3 points for any number of them (3.3). Repeats, personas
  and wording do not change $\theta(x)$.
- **A better voting rule on these seats:** the majority fixes 3.1% and breaks 2.9% (section 2), and linear weighting
  is already optimal (3.3).
- **A Jev judge or aggregator at the end:** an unreliable output element whose own error floors the panel
  (Алехина).
- **A one-sided structure:** the errors are balanced between the classes (section 2).
- **A two-rail check with the reversed diff:**
  - The check would need Jev to read the direction of a change. It does not: the reversed diff separates the classes
    in the same direction as the diff (probe F in `../jev-forms/`, AUC 0.61 to 0.78).
  - So the two answers carry no check relation.
- **Redundancy for changes that need another file:** $\theta = 1$ for every seat that reads only the diff.
  Declarations inside the diff were tried and were no go (2026-12-15, J).

**Left, ranked.** Items 1, 4 and 5 are free on stored answers; items 2 and 3 are small Jev probes.

1. **Selective reliability as the panel's claim (free).**
   - **The measure:** reliability theory's own measure is the probability of a wrong output when the system gives
     one. Three Jevs beat one there in section 1, but exploratorily.
   - **The preregistered test:**
     - Fix an error rate $\alpha$ among the decided changes.
     - Set the per-domain thresholds on the training folds by conformal risk control.
     - Test whether PANEL3 decides more changes than B, on the 2,400 stored development changes (RocksDB, DuckDB,
       PPSSPP), which section 1 did not use. PANEL3 was built on RocksDB, so DuckDB and PPSSPP are the cleaner part.
   - **It changes the success criterion** from accuracy with every change decided to coverage at a fixed risk. That
     is Teymur's call.
2. **A planted-defect self-test (about 300 calls).**
   - **The basis:** Тарасов's condition and self-testing networks. The harness plants one small known defect in an
     added line: a flipped comparison, an off-by-one or a removed null check.
   - **The check:** Jev's APPROVE on a change is trusted only if its score moves toward REJECT on the mutant.
   - **The measure:** among the surest 30% of APPROVE decisions, does a small move flag the misses beyond
     $|$margin$|$? Test error $\sim |$margin$|$ + flag against error $\sim |$margin$|$ by a likelihood-ratio test.
   - **Rules:** the mutant is a text transformation made by the harness, like the reversed diff, with no compiler or
     test. Mutants must change behaviour, as Hort et al. warn. The check covers confident misses only. False alarms
     need another check.
3. **A noise-reference view (about 300 calls).**
   - **The basis:** the headroom table (`../jev-headroom/` section 4) values a view with $d' = 0$ and
     $\rho = 0.5$ at about +3 points.
   - **Why the placebo was not one:** it had $d'$ 0.36 to 0.44 and $\rho$ from −0.22 to 0.37, so it was another
     weak view, not a noise measure.
   - **The candidate:** a view that keeps the surface of the change (its size, identifiers and file names) but
     destroys its meaning, for example by shuffling the statements within each hunk.
   - **The go rule:** as section 4, dry-run first with the view set to V0.
   - **The risk:** Jev may judge scrambled code as broken, which would give $d' \ne 0$.
4. **Screen views by their error overlap (free).**
   - What matters is $P(\text{view right} \mid \text{all three seats wrong})$ (Eckhardt and Lee; Machida), not the
     score correlation.
   - It is computable for the stored views: old code (2,400 changes), reversed diff (300), per-hunk (100) and
     declarations (300).
   - A view is worth a full run only if it gets a sizeable share of those changes right.
5. **Quadratic fusion (free):** cross-validated logistic regression with $|s_i - s_j|$ added, against the linear
   fit. Expected small.

**What only a design decision can change.** Every amplification result above needs faults that are independent
across copies:
- **Separate fault domains:** another reader whose errors are not Jev's, or a compiler or test.
- **Within the current rules,** the reachable claim is selective reliability (item 1), possibly sharpened by
  self-tests (items 2 and 3).

## Sources

`v` = opened by the agents (`a` = abstract only), `–` = not opened.

**Reliable computation**
- `–` J. von Neumann, Probabilistic logics and the synthesis of reliable organisms from unreliable components,
  Automata Studies, 1956. http://www.dna.caltech.edu/courses/cs191/paperscs191/VonNeumann56.pdf
- `–` E. F. Moore, C. E. Shannon, Reliable circuits using less reliable relays, J. Franklin Inst. 262, 1956.
- `a` N. Pippenger, Reliable computation by formulas in the presence of noise, IEEE TIT 34(2), 1988.
  https://scholarship.claremont.edu/hmc_fac_pub/571
- `v` B. Hajek, T. Weller, On the maximum tolerable noise for reliable computation by formulas, IEEE TIT 37(2),
  1991. https://hajek.ece.illinois.edu/Papers/HajekWeller91.pdf
- `v` W. Evans, L. Schulman, On the maximum tolerable noise of k-input gates for reliable computation by formulas,
  IEEE TIT 49(11), 2003. https://authors.library.caltech.edu/records/ewv4p-bs704
- `a` F. Unger, Better gates can make fault-tolerant computation impossible, ECCC TR10-164, 2010.
  https://eccc.weizmann.ac.il/report/2010/164
- `a` M. Braverman, K. Efremenko, R. Gelles, M. Yitayew, Optimal short-circuit resilient formulas, JACM.
  https://arxiv.org/abs/1807.05014

**Надёжность управляющих систем**
- `v` С. А. Ложкин, Лекции по основам кибернетики, гл. 5 «Надежность и контроль управляющих систем», ВМК МГУ, 2016.
  https://mk.cs.msu.ru/images/1/1c/%D0%9E%D0%9A_%D0%A7%D0%B0%D1%81%D1%82%D1%8C_5_2016_%28418%29.pdf
- `–` И. А. Чегис, С. В. Яблонский, Логические способы контроля работы электрических схем, Труды МИАН 51, 1958.
  https://www.mathnet.ru/eng/tm1281
- `–` Г. И. Кириенко, О самокорректирующихся схемах из функциональных элементов, Проблемы кибернетики 12, 1964.
- `v` Д. Улиг, О синтезе самокорректирующихся схем из функциональных элементов с малым числом надежных элементов,
  Матем. заметки 15:6, 1974. https://www.mathnet.ru/eng/mzm7425
- `v` В. В. Тарасов, К синтезу надежных схем из ненадежных элементов, Матем. заметки 20:3, 1976.
  https://www.mathnet.ru/eng/mzm7858
- `v` Р. Л. Добрушин, С. И. Ортюков, О нижней оценке для избыточности самокорректирующихся схем из ненадежных
  функциональных элементов, ППИ 13:1, 1977. https://www.mathnet.ru/eng/ppi1070
- `a` Р. Л. Добрушин, С. И. Ортюков, upper bound, ППИ 13:3, 1977. https://www.mathnet.ru/eng/ppi1095
- `a` N. Pippenger, G. Stamoulis, J. Tsitsiklis, On a lower bound for the redundancy of reliable networks with noisy
  gates, IEEE TIT 37(3), 1991. https://www.cs.ubc.ca/tr/1990/tr-90-13
- `a` А. Е. Андреев, Универсальный принцип самокорректирования, Матем. сб. 127(169):2, 1985.
  https://mathnet.ru/eng/sm1963
- `–` Н. П. Редькин, Надежность и диагностика схем, Изд-во МГУ, 1992.
- `v` М. А. Алехина, О надежности схем в базисах … при неисправностях типа 0 на выходах элементов, Дискретная
  математика 21:2, 2009. https://mathnet.ru/eng/dm1050
- `v` М. А. Алехина, А. В. Васин, Достаточные условия реализации булевых функций асимптотически оптимальными схемами с
  ненадежностью $2\varepsilon$, Изв. вузов. Математика, 2010, №5. https://m.mathnet.ru/eng/ivm6738
- `a` М. А. Алехина, А. В. Васин, О надежности схем в базисах, содержащих функции не более чем трех переменных, Учен.
  зап. Казан. ун-та 151:2, 2009. https://m.mathnet.ru/eng/uzku742

**Design diversity**
- `v` D. Eckhardt, L. Lee, A theoretical basis for the analysis of redundant software subject to coincident errors,
  NASA TM-86369, 1985; IEEE TSE 11(12). https://ntrs.nasa.gov/citations/19850015006
- `a` B. Littlewood, D. Miller, Conceptual modeling of coincident failures in multiversion software, IEEE TSE 15(12),
  1989. https://ntrs.nasa.gov/citations/19900036555
- `–` J. Knight, N. Leveson, An experimental evaluation of the assumption of independence in multiversion
  programming, IEEE TSE 12(1), 1986.
- `v` B. Littlewood, P. Popov, L. Strigini, Modeling software design diversity: a review, ACM Computing Surveys
  33(2), 2001. https://openaccess.city.ac.uk/1951
- `a` B. Littlewood, P. Popov, L. Strigini, N. Shryane, Modeling the effects of combining diverse software fault
  detection techniques, IEEE TSE 26(12), 2000. https://openaccess.city.ac.uk/1626
- `a` J. Bentley, P. Bishop, M. van der Meulen, An empirical exploration of the difficulty function, SAFECOMP 2004.
  https://link.springer.com/chapter/10.1007/978-3-540-30138-7_6
- `a` K. Salako, L. Strigini, When does "diversity" in development reduce common failures?, IEEE TDSC 11(2), 2014.
  https://openaccess.city.ac.uk/3027
- `–` P. Ammann, J. Knight, Data diversity: an approach to software fault tolerance, IEEE Trans. Computers 37(4),
  1988.
- `v` F. Machida, N-version machine learning models for safety-critical systems, DSN Workshops 2019.
  https://www.sd.cs.tsukuba.ac.jp/papers/dsml2019-machida.pdf
- `a` J. Ron, B. Baudry, M. Monperrus, N-version programming with coding agents, 2026.
  https://arxiv.org/abs/2606.20158
- `v` G. Almeida, I. Gashi, V. Stankovic, J. Campos, Effectiveness of LLM-based software diversity for reliability
  improvement, 2026. https://arxiv.org/abs/2607.03174
- `a` L. Chen et al., Are more LLM calls all you need?, 2024. https://arxiv.org/abs/2403.02419
- `a` E. Kim, A. Garg, K. Peng, N. Garg, Correlated errors in large language models, ICML 2025.
  https://arxiv.org/abs/2506.07962

**Fusion and coding**
- `–` Z. Chair, P. K. Varshney, Optimal data fusion in multiple sensor detection systems, IEEE TAES 22(1), 1986.
- `–` E. Drakopoulos, C.-C. Lee, Optimum multisensor fusion of correlated local decisions, IEEE TAES 27(4), 1991.
- `–` M. Kam, Q. Zhu, W. S. Gray, Optimal data fusion of correlated local decisions in multiple sensor detection
  systems, IEEE TAES 28(3), 1992.
- `a` P. Willett, P. Swaszek, R. Blum, The good, bad and ugly: distributed detection of a known signal in dependent
  Gaussian noise, IEEE TSP 48(12), 2000. https://digitalcommons.uri.edu/ele_facpubs/1093
- `–` L. Kuncheva, C. Whitaker, C. Shipp, R. Duin, Limits on the majority vote accuracy in classifier fusion,
  Pattern Anal. Appl. 6(1), 2003.
- `a` T. Dietterich, G. Bakiri, Solving multiclass learning problems via error-correcting output codes, JAIR 2,
  1995. https://www.jair.org/index.php/jair/article/view/10127
- `v` A. Vempaty, L. R. Varshney, P. K. Varshney, Reliable crowdsourcing for multi-class labeling using coding
  theory, IEEE JSTSP 8(4), 2014. https://arxiv.org/abs/1309.3330

**Self-checking, consistency, selective prediction**
- `–` W. Carter, P. Schneider, Design of dynamically checked computers, IFIP Congress 1968.
- `–` D. A. Anderson, Design of self-checking digital networks using coding techniques, CSL Report R-527, 1971.
- `a` M. R. I. Rabin et al., On the generalizability of neural program models with respect to semantic-preserving
  program transformations, IST 135, 2021. https://arxiv.org/abs/2008.01566
- `v` S. Ullah et al., LLMs cannot reliably identify and reason about security vulnerabilities (yet?), IEEE S&P 2024.
  https://arxiv.org/abs/2312.12575
- `v` M. Hort, L. Vidziunas, L. Moonen, Semantic-preserving transformations as mutation operators, 2025.
  https://arxiv.org/abs/2503.23448
- `a` Sun, Oprea, Wong, Syntax- and compilation-preserving evasion of LLM vulnerability detectors, 2026.
  https://arxiv.org/abs/2602.00305
- `v` L. Zheng et al., Judging LLM-as-a-judge with MT-Bench and Chatbot Arena, NeurIPS 2023.
  https://arxiv.org/abs/2306.05685
- `a` J. Zhuo et al., ProSA: assessing and understanding the prompt sensitivity of LLMs, Findings of EMNLP 2024.
  https://aclanthology.org/2024.findings-emnlp.108
- `a` P. F. Jaeger et al., A call to reflect on evaluation practices for failure detection in image classification,
  ICLR 2023. https://arxiv.org/abs/2211.15259
- `a` Kalita, Singh, When does perturbation consistency add information beyond softmax confidence?, 2026
  (unreviewed). https://arxiv.org/abs/2610.36640
- `a` Y. Geifman, R. El-Yaniv, Selective classification for deep neural networks, NeurIPS 2017.
  https://arxiv.org/abs/1705.08500
- `v` A. Angelopoulos, S. Bates, A. Fisch, L. Lei, T. Schuster, Conformal risk control, ICLR 2024.
  https://arxiv.org/abs/2208.02814
