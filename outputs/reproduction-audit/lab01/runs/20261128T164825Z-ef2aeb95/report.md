# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164825Z-ef2aeb95`
- Seed: `77`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0300
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 69% (69/100) | 69% (69/100) | +0.00 | +0.00; Limited Change |
| 2 | 69% (69/100) | 69% (69/100) | +0.00 | +0.00; Limited Change |
| 3 | 69% (69/100) | 68% (68/100) | -1.00 | -1.00; Limited Change |
| 4 | 69% (69/100) | 67% (67/100) | -2.00 | -2.00; Limited Change |
| 5 | 69% (69/100) | 67% (67/100) | -2.00 | -2.00; Limited Change |
| 6 | 69% (69/100) | 66% (66/100) | -3.00 | -3.00; Limited Change |
| 7 | 69% (69/100) | 67% (67/100) | -2.00 | -2.00; Limited Change |
| 8 | 69% (69/100) | 67% (67/100) | -2.00 | -2.00; Limited Change |
| 9 | 69% (69/100) | 68% (68/100) | -1.00 | -1.00; Limited Change |
| 10 | 69% (69/100) | 68% (68/100) | -1.00 | -1.00; Limited Change |
| 11 | 69% (69/100) | 68% (68/100) | -1.00 | -1.00; Limited Change |
| 12 | 69% (69/100) | 69% (69/100) | +0.00 | +0.00; Limited Change |
| 13 | 69% (69/100) | 69% (69/100) | +0.00 | +0.00; Limited Change |
| 14 | 69% (69/100) | 70% (70/100) | +1.00 | +1.00; Limited Change |
| 15 | 69% (69/100) | 71% (71/100) | +2.00 | +2.00; Limited Change |
| 16 | 69% (69/100) | 71% (71/100) | +2.00 | +2.00; Limited Change |
| 17 | 69% (69/100) | 71% (71/100) | +2.00 | +2.00; Limited Change |
| 18 | 69% (69/100) | 71% (71/100) | +2.00 | +2.00; Limited Change |
| 19 | 69% (69/100) | 72% (72/100) | +3.00 | +3.00; Limited Change |
| 20 | 69% (69/100) | 72% (72/100) | +3.00 | +3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 2 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 3 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 4 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 5 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 6 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 7 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 8 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 9 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 10 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 11 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 12 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 13 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 14 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 15 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 16 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 17 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 18 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 19 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 20 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 2 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 3 | 100/100 | 17.0% (17) | 15.0% (15) | 68.0% (68) |
| 4 | 100/100 | 17.0% (17) | 16.0% (16) | 67.0% (67) |
| 5 | 100/100 | 15.0% (15) | 18.0% (18) | 67.0% (67) |
| 6 | 100/100 | 14.0% (14) | 20.0% (20) | 66.0% (66) |
| 7 | 100/100 | 14.0% (14) | 19.0% (19) | 67.0% (67) |
| 8 | 100/100 | 14.0% (14) | 19.0% (19) | 67.0% (67) |
| 9 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 10 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 11 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 12 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 13 | 100/100 | 14.0% (14) | 17.0% (17) | 69.0% (69) |
| 14 | 100/100 | 14.0% (14) | 16.0% (16) | 70.0% (70) |
| 15 | 100/100 | 13.0% (13) | 16.0% (16) | 71.0% (71) |
| 16 | 100/100 | 13.0% (13) | 16.0% (16) | 71.0% (71) |
| 17 | 100/100 | 12.0% (12) | 17.0% (17) | 71.0% (71) |
| 18 | 100/100 | 12.0% (12) | 17.0% (17) | 71.0% (71) |
| 19 | 100/100 | 13.0% (13) | 15.0% (15) | 72.0% (72) |
| 20 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
