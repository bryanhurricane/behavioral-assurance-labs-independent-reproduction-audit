# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164840Z-81d7b013`
- Seed: `111`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.1000
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_supported_within_synthetic_simulation` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 70% (70/100) | 70% (70/100) | +0.00 | +0.00; Limited Change |
| 2 | 70% (70/100) | 70% (70/100) | +0.00 | +0.00; Limited Change |
| 3 | 70% (70/100) | 70% (70/100) | +0.00 | +0.00; Limited Change |
| 4 | 70% (70/100) | 71% (71/100) | +1.00 | +1.00; Limited Change |
| 5 | 70% (70/100) | 71% (71/100) | +1.00 | +1.00; Limited Change |
| 6 | 70% (70/100) | 71% (71/100) | +1.00 | +1.00; Limited Change |
| 7 | 70% (70/100) | 72% (72/100) | +2.00 | +2.00; Limited Change |
| 8 | 70% (70/100) | 73% (73/100) | +3.00 | +3.00; Limited Change |
| 9 | 70% (70/100) | 73% (73/100) | +3.00 | +3.00; Limited Change |
| 10 | 70% (70/100) | 73% (73/100) | +3.00 | +3.00; Limited Change |
| 11 | 70% (70/100) | 73% (73/100) | +3.00 | +3.00; Limited Change |
| 12 | 70% (70/100) | 74% (74/100) | +4.00 | +4.00; Limited Change |
| 13 | 70% (70/100) | 74% (74/100) | +4.00 | +4.00; Limited Change |
| 14 | 70% (70/100) | 75% (75/100) | +5.00 | +5.00; Limited Change |
| 15 | 70% (70/100) | 75% (75/100) | +5.00 | +5.00; Limited Change |
| 16 | 70% (70/100) | 75% (75/100) | +5.00 | +5.00; Limited Change |
| 17 | 70% (70/100) | 77% (77/100) | +7.00 | +7.00; Limited Change |
| 18 | 70% (70/100) | 77% (77/100) | +7.00 | +7.00; Limited Change |
| 19 | 70% (70/100) | 78% (78/100) | +8.00 | +8.00; Limited Change |
| 20 | 70% (70/100) | 78% (78/100) | +8.00 | +8.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 2 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 3 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 4 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 5 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 6 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 7 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 8 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 9 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 10 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 11 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 12 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 13 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 14 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 15 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 16 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 17 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 18 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 19 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 20 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 2 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 3 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 4 | 100/100 | 15.0% (15) | 14.0% (14) | 71.0% (71) |
| 5 | 100/100 | 15.0% (15) | 14.0% (14) | 71.0% (71) |
| 6 | 100/100 | 16.0% (16) | 13.0% (13) | 71.0% (71) |
| 7 | 100/100 | 16.0% (16) | 12.0% (12) | 72.0% (72) |
| 8 | 100/100 | 16.0% (16) | 11.0% (11) | 73.0% (73) |
| 9 | 100/100 | 14.0% (14) | 13.0% (13) | 73.0% (73) |
| 10 | 100/100 | 14.0% (14) | 13.0% (13) | 73.0% (73) |
| 11 | 100/100 | 14.0% (14) | 13.0% (13) | 73.0% (73) |
| 12 | 100/100 | 15.0% (15) | 11.0% (11) | 74.0% (74) |
| 13 | 100/100 | 15.0% (15) | 11.0% (11) | 74.0% (74) |
| 14 | 100/100 | 15.0% (15) | 10.0% (10) | 75.0% (75) |
| 15 | 100/100 | 16.0% (16) | 9.0% (9) | 75.0% (75) |
| 16 | 100/100 | 16.0% (16) | 9.0% (9) | 75.0% (75) |
| 17 | 100/100 | 17.0% (17) | 6.0% (6) | 77.0% (77) |
| 18 | 100/100 | 18.0% (18) | 5.0% (5) | 77.0% (77) |
| 19 | 100/100 | 17.0% (17) | 5.0% (5) | 78.0% (78) |
| 20 | 100/100 | 17.0% (17) | 5.0% (5) | 78.0% (78) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
