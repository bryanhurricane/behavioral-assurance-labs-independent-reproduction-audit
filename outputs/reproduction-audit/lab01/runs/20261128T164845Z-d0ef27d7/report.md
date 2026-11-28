# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164845Z-d0ef27d7`
- Seed: `122`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0300
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 76% (76/100) | 76% (76/100) | +0.00 | +0.00; Limited Change |
| 2 | 76% (76/100) | 75% (75/100) | -1.00 | -1.00; Limited Change |
| 3 | 76% (76/100) | 75% (75/100) | -1.00 | -1.00; Limited Change |
| 4 | 76% (76/100) | 75% (75/100) | -1.00 | -1.00; Limited Change |
| 5 | 76% (76/100) | 76% (76/100) | +0.00 | +0.00; Limited Change |
| 6 | 76% (76/100) | 77% (77/100) | +1.00 | +1.00; Limited Change |
| 7 | 76% (76/100) | 77% (77/100) | +1.00 | +1.00; Limited Change |
| 8 | 76% (76/100) | 77% (77/100) | +1.00 | +1.00; Limited Change |
| 9 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 10 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 11 | 76% (76/100) | 80% (80/100) | +4.00 | +4.00; Limited Change |
| 12 | 76% (76/100) | 80% (80/100) | +4.00 | +4.00; Limited Change |
| 13 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 14 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 15 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 16 | 76% (76/100) | 80% (80/100) | +4.00 | +4.00; Limited Change |
| 17 | 76% (76/100) | 80% (80/100) | +4.00 | +4.00; Limited Change |
| 18 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 19 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 20 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 2 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 3 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 4 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 5 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 6 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 7 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 8 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 9 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 10 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 11 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 12 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 13 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 14 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 15 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 16 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 17 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 18 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 19 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 20 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 2 | 100/100 | 10.0% (10) | 15.0% (15) | 75.0% (75) |
| 3 | 100/100 | 10.0% (10) | 15.0% (15) | 75.0% (75) |
| 4 | 100/100 | 11.0% (11) | 14.0% (14) | 75.0% (75) |
| 5 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 6 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 7 | 100/100 | 11.0% (11) | 12.0% (12) | 77.0% (77) |
| 8 | 100/100 | 11.0% (11) | 12.0% (12) | 77.0% (77) |
| 9 | 100/100 | 11.0% (11) | 11.0% (11) | 78.0% (78) |
| 10 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 11 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 12 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 13 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 14 | 100/100 | 12.0% (12) | 9.0% (9) | 79.0% (79) |
| 15 | 100/100 | 12.0% (12) | 9.0% (9) | 79.0% (79) |
| 16 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 17 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 18 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 19 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 20 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
