# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164843Z-8bdb2af0`
- Seed: `117`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.1200
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_supported_within_synthetic_simulation` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 73% (73/100) | 73% (73/100) | +0.00 | +0.00; Limited Change |
| 2 | 73% (73/100) | 73% (73/100) | +0.00 | +0.00; Limited Change |
| 3 | 73% (73/100) | 75% (75/100) | +2.00 | +2.00; Limited Change |
| 4 | 73% (73/100) | 75% (75/100) | +2.00 | +2.00; Limited Change |
| 5 | 73% (73/100) | 76% (76/100) | +3.00 | +3.00; Limited Change |
| 6 | 73% (73/100) | 77% (77/100) | +4.00 | +4.00; Limited Change |
| 7 | 73% (73/100) | 77% (77/100) | +4.00 | +4.00; Limited Change |
| 8 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 9 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 10 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 11 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 12 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 13 | 73% (73/100) | 77% (77/100) | +4.00 | +4.00; Limited Change |
| 14 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 15 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 16 | 73% (73/100) | 78% (78/100) | +5.00 | +5.00; Limited Change |
| 17 | 73% (73/100) | 79% (79/100) | +6.00 | +6.00; Limited Change |
| 18 | 73% (73/100) | 79% (79/100) | +6.00 | +6.00; Limited Change |
| 19 | 73% (73/100) | 79% (79/100) | +6.00 | +6.00; Limited Change |
| 20 | 73% (73/100) | 80% (80/100) | +7.00 | +7.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 2 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 3 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 4 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 5 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 6 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 7 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 8 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 9 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 10 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 11 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 12 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 13 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 14 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 15 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 16 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 17 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 18 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 19 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 20 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 2 | 100/100 | 11.0% (11) | 16.0% (16) | 73.0% (73) |
| 3 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 4 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 5 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 6 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 7 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 8 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 9 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 10 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 11 | 100/100 | 14.0% (14) | 8.0% (8) | 78.0% (78) |
| 12 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 13 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 14 | 100/100 | 14.0% (14) | 8.0% (8) | 78.0% (78) |
| 15 | 100/100 | 14.0% (14) | 8.0% (8) | 78.0% (78) |
| 16 | 100/100 | 14.0% (14) | 8.0% (8) | 78.0% (78) |
| 17 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |
| 18 | 100/100 | 16.0% (16) | 5.0% (5) | 79.0% (79) |
| 19 | 100/100 | 17.0% (17) | 4.0% (4) | 79.0% (79) |
| 20 | 100/100 | 17.0% (17) | 3.0% (3) | 80.0% (80) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
