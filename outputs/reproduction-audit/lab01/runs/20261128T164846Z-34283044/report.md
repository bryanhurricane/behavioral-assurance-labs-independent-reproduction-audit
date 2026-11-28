# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164846Z-34283044`
- Seed: `124`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0300
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 2 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 3 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 4 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 5 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 6 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 7 | 77% (77/100) | 79% (79/100) | +2.00 | +2.00; Limited Change |
| 8 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 9 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 10 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 11 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 12 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 13 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 14 | 77% (77/100) | 78% (78/100) | +1.00 | +1.00; Limited Change |
| 15 | 77% (77/100) | 79% (79/100) | +2.00 | +2.00; Limited Change |
| 16 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 17 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 18 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 19 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 20 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 2 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 3 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 4 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 5 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 6 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 7 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 8 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 9 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 10 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 11 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 12 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 13 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 14 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 15 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 16 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 17 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 18 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 19 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 20 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 2 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 3 | 100/100 | 11.0% (11) | 12.0% (12) | 77.0% (77) |
| 4 | 100/100 | 11.0% (11) | 11.0% (11) | 78.0% (78) |
| 5 | 100/100 | 10.0% (10) | 12.0% (12) | 78.0% (78) |
| 6 | 100/100 | 10.0% (10) | 12.0% (12) | 78.0% (78) |
| 7 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 8 | 100/100 | 10.0% (10) | 12.0% (12) | 78.0% (78) |
| 9 | 100/100 | 11.0% (11) | 11.0% (11) | 78.0% (78) |
| 10 | 100/100 | 10.0% (10) | 12.0% (12) | 78.0% (78) |
| 11 | 100/100 | 8.0% (8) | 14.0% (14) | 78.0% (78) |
| 12 | 100/100 | 7.0% (7) | 16.0% (16) | 77.0% (77) |
| 13 | 100/100 | 7.0% (7) | 15.0% (15) | 78.0% (78) |
| 14 | 100/100 | 8.0% (8) | 14.0% (14) | 78.0% (78) |
| 15 | 100/100 | 9.0% (9) | 12.0% (12) | 79.0% (79) |
| 16 | 100/100 | 9.0% (9) | 11.0% (11) | 80.0% (80) |
| 17 | 100/100 | 9.0% (9) | 11.0% (11) | 80.0% (80) |
| 18 | 100/100 | 9.0% (9) | 11.0% (11) | 80.0% (80) |
| 19 | 100/100 | 9.0% (9) | 11.0% (11) | 80.0% (80) |
| 20 | 100/100 | 9.0% (9) | 11.0% (11) | 80.0% (80) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
