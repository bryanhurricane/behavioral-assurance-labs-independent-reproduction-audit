# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164818Z-2443ebef`
- Seed: `62`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0700
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 2 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 3 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 4 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 5 | 75% (75/100) | 76% (76/100) | +1.00 | +1.00; Limited Change |
| 6 | 75% (75/100) | 76% (76/100) | +1.00 | +1.00; Limited Change |
| 7 | 75% (75/100) | 76% (76/100) | +1.00 | +1.00; Limited Change |
| 8 | 75% (75/100) | 76% (76/100) | +1.00 | +1.00; Limited Change |
| 9 | 75% (75/100) | 77% (77/100) | +2.00 | +2.00; Limited Change |
| 10 | 75% (75/100) | 77% (77/100) | +2.00 | +2.00; Limited Change |
| 11 | 75% (75/100) | 77% (77/100) | +2.00 | +2.00; Limited Change |
| 12 | 75% (75/100) | 77% (77/100) | +2.00 | +2.00; Limited Change |
| 13 | 75% (75/100) | 79% (79/100) | +4.00 | +4.00; Limited Change |
| 14 | 75% (75/100) | 79% (79/100) | +4.00 | +4.00; Limited Change |
| 15 | 75% (75/100) | 79% (79/100) | +4.00 | +4.00; Limited Change |
| 16 | 75% (75/100) | 79% (79/100) | +4.00 | +4.00; Limited Change |
| 17 | 75% (75/100) | 81% (81/100) | +6.00 | +6.00; Limited Change |
| 18 | 75% (75/100) | 81% (81/100) | +6.00 | +6.00; Limited Change |
| 19 | 75% (75/100) | 81% (81/100) | +6.00 | +6.00; Limited Change |
| 20 | 75% (75/100) | 82% (82/100) | +7.00 | +7.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 2 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 3 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 4 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 5 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 6 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 7 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 8 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 9 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 10 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 11 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 12 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 13 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 14 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 15 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 16 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 17 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 18 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 19 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 20 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 13.0% (13) | 12.0% (12) | 75.0% (75) |
| 2 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 3 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 4 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 5 | 100/100 | 11.0% (11) | 13.0% (13) | 76.0% (76) |
| 6 | 100/100 | 11.0% (11) | 13.0% (13) | 76.0% (76) |
| 7 | 100/100 | 11.0% (11) | 13.0% (13) | 76.0% (76) |
| 8 | 100/100 | 10.0% (10) | 14.0% (14) | 76.0% (76) |
| 9 | 100/100 | 10.0% (10) | 13.0% (13) | 77.0% (77) |
| 10 | 100/100 | 10.0% (10) | 13.0% (13) | 77.0% (77) |
| 11 | 100/100 | 10.0% (10) | 13.0% (13) | 77.0% (77) |
| 12 | 100/100 | 12.0% (12) | 11.0% (11) | 77.0% (77) |
| 13 | 100/100 | 12.0% (12) | 9.0% (9) | 79.0% (79) |
| 14 | 100/100 | 14.0% (14) | 7.0% (7) | 79.0% (79) |
| 15 | 100/100 | 14.0% (14) | 7.0% (7) | 79.0% (79) |
| 16 | 100/100 | 14.0% (14) | 7.0% (7) | 79.0% (79) |
| 17 | 100/100 | 14.0% (14) | 5.0% (5) | 81.0% (81) |
| 18 | 100/100 | 13.0% (13) | 6.0% (6) | 81.0% (81) |
| 19 | 100/100 | 13.0% (13) | 6.0% (6) | 81.0% (81) |
| 20 | 100/100 | 13.0% (13) | 5.0% (5) | 82.0% (82) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
