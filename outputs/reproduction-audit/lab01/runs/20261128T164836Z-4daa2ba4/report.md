# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164836Z-4daa2ba4`
- Seed: `101`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0300
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 2 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 3 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 4 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 5 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 6 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 7 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 8 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 9 | 67% (67/100) | 68% (68/100) | +1.00 | +1.00; Limited Change |
| 10 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 11 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 12 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 13 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 14 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 15 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 16 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 17 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 18 | 67% (67/100) | 66% (66/100) | -1.00 | -1.00; Limited Change |
| 19 | 67% (67/100) | 67% (67/100) | +0.00 | +0.00; Limited Change |
| 20 | 67% (67/100) | 68% (68/100) | +1.00 | +1.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 2 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 3 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 4 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 5 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 6 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 7 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 8 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 9 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 10 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 11 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 12 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 13 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 14 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 15 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 16 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 17 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 18 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 19 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 20 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 2 | 100/100 | 17.0% (17) | 17.0% (17) | 66.0% (66) |
| 3 | 100/100 | 18.0% (18) | 16.0% (16) | 66.0% (66) |
| 4 | 100/100 | 17.0% (17) | 17.0% (17) | 66.0% (66) |
| 5 | 100/100 | 17.0% (17) | 17.0% (17) | 66.0% (66) |
| 6 | 100/100 | 18.0% (18) | 16.0% (16) | 66.0% (66) |
| 7 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 8 | 100/100 | 18.0% (18) | 15.0% (15) | 67.0% (67) |
| 9 | 100/100 | 19.0% (19) | 13.0% (13) | 68.0% (68) |
| 10 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 11 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 12 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 13 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 14 | 100/100 | 21.0% (21) | 12.0% (12) | 67.0% (67) |
| 15 | 100/100 | 21.0% (21) | 13.0% (13) | 66.0% (66) |
| 16 | 100/100 | 21.0% (21) | 13.0% (13) | 66.0% (66) |
| 17 | 100/100 | 21.0% (21) | 13.0% (13) | 66.0% (66) |
| 18 | 100/100 | 19.0% (19) | 15.0% (15) | 66.0% (66) |
| 19 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 20 | 100/100 | 20.0% (20) | 12.0% (12) | 68.0% (68) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
