# ADR 0005: Without labels, Jev's own probabilities give the confidence

- Status: accepted (Teymur, 2026-12-31). Measured on stored answers; not yet on a project outside the six below.
- Date: 2026-12-31
- Changes: [ADR 0001](0001-pool-calibrated-log-odds.md), by which the three seats never say HIGH without labels.
- Builds on: [ADR 0003](0003-question-seats-and-learned-weights.md) (three seats on Jev 1.16),
  [ADR 0004](0004-risk-list.md) (the order of the risk list)
- Spec: [`docs/spec/logodds-aggregation.md`](../spec/logodds-aggregation.md) §4

## Context

- **Without labels WaRF's three seats never said HIGH.** ADR 0001 caps what a seat counts until it has labels: a
  p(REJECT) of 0.66 counts as much as one of 0.99. Three seats then reach at most $\Lambda = +1.47$ or $-1.88$, and HIGH
  begins at $+2.89$ and $-2.25$. So `--fail-on HIGH`, the recommended gate, never failed.
- **The level hid what the seats had said.** 81% of the changes were MEDIUM, a change that all three seats call almost
  certainly wrong as well as one that they call probably wrong.
- **One reviewer that says how sure it is did better.** On 4,200 changes a single Haiku, asked for its probability, could
  decide 24% alone and be right in 90% of them. WaRF could decide none, though its seats' full probabilities, taken
  together, were enough for 36% (`.warf-experiments/2026-12-31_haiku-sure/README.md`).

## Decision

1. **While no seat is calibrated, the confidence comes from the mean of the seats' full log-odds for APPROVE,** $m$. It is
   the number that already sorts the risk list.
   - **LOW** if $|m - \tau| < \ln 2$, or if $m$ lies on the other side of $\tau$ than the verdict;
   - **HIGH** if $m \ge A = +2.890$ or $m \le B = -2.251$;
   - **MEDIUM** otherwise.
2. **The verdict stays with the capped evidence,** $\Lambda$ against $\tau$.
3. **Every seat is asked.** There is no early stop as long as $m$ can still give the confidence.
4. **Only where it was measured:** every vote comes from Jev 1.16, on a change with added lines and nothing next to it.
   Another version or model, a text agent, a seat shown other evidence, a SAST vote, `--commit-context`, a whole file and
   a pure deletion keep the rule of ADR 0001, its early stop included. Only the first review after `jev-latest` has moved
   can miss that stop, because the log does not know the new version yet.

## Evidence

8,400 changes of six C++ projects, half of them defects. One change is one file of one commit. Jev 1.16's stored answers
went through WaRF's own code without labels, before and after the change
(`.warf-experiments/2026-12-31_level-without-labels/`). All 8,400 verdicts are the same, 76.2% of them right, and so are
$\Lambda$ and the score.

| Confidence | Before: share, right | Now: share, right | Right per project, now |
|---|---|---|---|
| LOW | 19%, 59% | 23%, 57% | 54 to 60% |
| MEDIUM | 81%, 80% | 44%, 76% | 74 to 79% |
| HIGH | none | 32%, 91% | 87 to 95% |

Real changes hold fewer defects. Of 1,000 changes with 20 defects:

| Confidence, now | REJECT | APPROVE |
|---|---|---|
| LOW | 2.7 defects, 119 clean | 1.6 defects, 128 clean |
| MEDIUM | 5.7 defects, 116 clean | 1.9 defects, 382 clean |
| HIGH | 8.0 defects, 54 clean | 0.1 defects, 182 clean |

- **The limits were not fitted:** $A$, $B$ and $\ln 2$ are WaRF's own. But the rule was found on these changes, so a new
  project may give other shares.
- **The first labels no longer inflate HIGH.** They raise the weights and with them the caps, so before the change three
  REJECTs could cross $B$ after one right label each. Weights of 0.67 to 0.90 gave 2,362 to 2,900 REJECT HIGH, 86 to 84%
  of them right. Now it is 1,906, 88% right, at every weight. The verdicts are those of the code before the change, at
  every weight.
- **It does not hang on the three seats together:** with any one or two of them HIGH is right in 87 to 92%. Five persona
  seats on the older versions give 92, 99 and 94% on RocksDB, DuckDB and PPSSPP (800 changes each).
- **It does hang on the model:** Laya, which ranks near chance, would say HIGH for 3% of 22,293 changes and be right in
  80%. Its MEDIUM is right in 50%.

## Consequences

- **`--fail-on HIGH` now fails without labels.** At 2% defects it stops 62 of 1,000 changes, and 8 of them are defects.
  That is 40% of all defects, with about seven false alarms for each. The gate looks at a whole run: if its files were
  independent, a commit of five would fail about one time in four.
- **APPROVE HIGH hardly ever hid a defect:** it takes 18% of the changes off the reader's list, with 0.6% of the defects.
  Jev may have known later fixes of these projects from its training, so on new code it can be less good.
- **HIGH no longer means that $\Lambda$ crossed a boundary.** The log shows $m$ as `mean_logodds` when it gave the
  confidence. `sprt_fired` is then false, so no dashboard counts the review as an early stop.
- **The next version of Jev starts without HIGH,** until it is measured in the same way and added to
  `calibration.MEASURED_VERSION`. A panel on `jev-latest` loses HIGH on the day the alias moves, one more reason to name
  the version (ADR 0003).
- **With labels HIGH is another number, and a looser one.** Once a seat is calibrated (10 labels of each class),
  $\Lambda$ gives the confidence, as before. With all three calibrated on 360 to 900 labels of each class, HIGH comes for
  60% of the changes and is right in 87%. The gate then stops 109 of 1,000 changes, 11 of them defects. With 10 labels of
  each class HIGH is right in 85%, and the gate stops between 43 and 219 of 1,000 in nine cases out of ten, depending on
  the project and the labels.
- **Earlier sessions keep their level.** A rerun reuses them; `review-commit --force` reviews again.

## Alternatives considered

- **The sum of the full log-odds instead of the mean:** HIGH for 72% of the changes, 83% right. The seats run on one model
  and share errors, so the sum counts one opinion three times.
- **The verdict from $m$ too:** 76.5% right against 76.2% (161 changes better, 137 worse), no shown gain.
- **HIGH for the older versions as well:** the panel on 1.13 and 1.14 was right in 91% of its HIGH verdicts too. They are
  left out because the panel moved to 1.16 for its price (ADR 0003).
- **Other limits, fitted on these changes:** WaRF's own already do what HIGH should do, and fitted ones would look better
  than they are.
