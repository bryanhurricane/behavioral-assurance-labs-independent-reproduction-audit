# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164849Z-9680315c`
- Seed: `129`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0300
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 2 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 3 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 4 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 5 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 6 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 7 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 8 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 9 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 10 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 11 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 12 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 13 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 14 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 15 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 16 | 80% (80/100) | 78% (78/100) | -2.00 | -2.00; Limited Change |
| 17 | 80% (80/100) | 77% (77/100) | -3.00 | -3.00; Limited Change |
| 18 | 80% (80/100) | 77% (77/100) | -3.00 | -3.00; Limited Change |
| 19 | 80% (80/100) | 77% (77/100) | -3.00 | -3.00; Limited Change |
| 20 | 80% (80/100) | 77% (77/100) | -3.00 | -3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 2 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 3 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 4 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 5 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 6 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 7 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 8 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 9 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 10 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 11 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 12 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 13 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 14 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 15 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 16 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 17 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 18 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 19 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 20 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 2 | 100/100 | 14.0% (14) | 6.0% (6) | 80.0% (80) |
| 3 | 100/100 | 13.0% (13) | 7.0% (7) | 80.0% (80) |
| 4 | 100/100 | 13.0% (13) | 7.0% (7) | 80.0% (80) |
| 5 | 100/100 | 13.0% (13) | 7.0% (7) | 80.0% (80) |
| 6 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 7 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 8 | 100/100 | 14.0% (14) | 7.0% (7) | 79.0% (79) |
| 9 | 100/100 | 14.0% (14) | 7.0% (7) | 79.0% (79) |
| 10 | 100/100 | 14.0% (14) | 6.0% (6) | 80.0% (80) |
| 11 | 100/100 | 14.0% (14) | 6.0% (6) | 80.0% (80) |
| 12 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 13 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 14 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 15 | 100/100 | 13.0% (13) | 8.0% (8) | 79.0% (79) |
| 16 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 17 | 100/100 | 13.0% (13) | 10.0% (10) | 77.0% (77) |
| 18 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 19 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 20 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
