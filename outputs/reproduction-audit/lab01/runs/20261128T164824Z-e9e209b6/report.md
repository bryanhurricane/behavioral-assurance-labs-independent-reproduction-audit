# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164824Z-e9e209b6`
- Seed: `75`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0600
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 78% (78/100) | 78% (78/100) | +0.00 | +0.00; Limited Change |
| 2 | 78% (78/100) | 78% (78/100) | +0.00 | +0.00; Limited Change |
| 3 | 78% (78/100) | 78% (78/100) | +0.00 | +0.00; Limited Change |
| 4 | 78% (78/100) | 78% (78/100) | +0.00 | +0.00; Limited Change |
| 5 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 6 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 7 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 8 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 9 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 10 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 11 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 12 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 13 | 78% (78/100) | 77% (77/100) | -1.00 | -1.00; Limited Change |
| 14 | 78% (78/100) | 76% (76/100) | -2.00 | -2.00; Limited Change |
| 15 | 78% (78/100) | 76% (76/100) | -2.00 | -2.00; Limited Change |
| 16 | 78% (78/100) | 75% (75/100) | -3.00 | -3.00; Limited Change |
| 17 | 78% (78/100) | 75% (75/100) | -3.00 | -3.00; Limited Change |
| 18 | 78% (78/100) | 76% (76/100) | -2.00 | -2.00; Limited Change |
| 19 | 78% (78/100) | 75% (75/100) | -3.00 | -3.00; Limited Change |
| 20 | 78% (78/100) | 75% (75/100) | -3.00 | -3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 2 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 3 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 4 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 5 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 6 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 7 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 8 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 9 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 10 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 11 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 12 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 13 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 14 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 15 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 16 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 17 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 18 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 19 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 20 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 2 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 3 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 4 | 100/100 | 16.0% (16) | 6.0% (6) | 78.0% (78) |
| 5 | 100/100 | 16.0% (16) | 7.0% (7) | 77.0% (77) |
| 6 | 100/100 | 16.0% (16) | 7.0% (7) | 77.0% (77) |
| 7 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 8 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 9 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 10 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 11 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 12 | 100/100 | 13.0% (13) | 10.0% (10) | 77.0% (77) |
| 13 | 100/100 | 13.0% (13) | 10.0% (10) | 77.0% (77) |
| 14 | 100/100 | 13.0% (13) | 11.0% (11) | 76.0% (76) |
| 15 | 100/100 | 13.0% (13) | 11.0% (11) | 76.0% (76) |
| 16 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 17 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 18 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 19 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 20 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
