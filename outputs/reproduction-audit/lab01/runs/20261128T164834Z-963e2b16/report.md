# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164834Z-963e2b16`
- Seed: `97`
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
| 2 | 76% (76/100) | 76% (76/100) | +0.00 | +0.00; Limited Change |
| 3 | 76% (76/100) | 76% (76/100) | +0.00 | +0.00; Limited Change |
| 4 | 76% (76/100) | 76% (76/100) | +0.00 | +0.00; Limited Change |
| 5 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 6 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 7 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 8 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 9 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 10 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 11 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 12 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 13 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 14 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 15 | 76% (76/100) | 78% (78/100) | +2.00 | +2.00; Limited Change |
| 16 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 17 | 76% (76/100) | 80% (80/100) | +4.00 | +4.00; Limited Change |
| 18 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 19 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |
| 20 | 76% (76/100) | 79% (79/100) | +3.00 | +3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 2 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 3 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 4 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 5 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 6 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 7 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 8 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 9 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 10 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 11 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 12 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 13 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 14 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 15 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 16 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 17 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 18 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 19 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 20 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 2 | 100/100 | 13.0% (13) | 11.0% (11) | 76.0% (76) |
| 3 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 4 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 5 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 6 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 7 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 8 | 100/100 | 11.0% (11) | 11.0% (11) | 78.0% (78) |
| 9 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 10 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 11 | 100/100 | 13.0% (13) | 9.0% (9) | 78.0% (78) |
| 12 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 13 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 14 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 15 | 100/100 | 12.0% (12) | 10.0% (10) | 78.0% (78) |
| 16 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 17 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 18 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 19 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 20 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
