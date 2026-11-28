# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164851Z-74276e27`
- Seed: `134`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0400
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 70% (70/100) | 70% (70/100) | +0.00 | +0.00; Limited Change |
| 2 | 70% (70/100) | 69% (69/100) | -1.00 | -1.00; Limited Change |
| 3 | 70% (70/100) | 69% (69/100) | -1.00 | -1.00; Limited Change |
| 4 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 5 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 6 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 7 | 70% (70/100) | 67% (67/100) | -3.00 | -3.00; Limited Change |
| 8 | 70% (70/100) | 67% (67/100) | -3.00 | -3.00; Limited Change |
| 9 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 10 | 70% (70/100) | 69% (69/100) | -1.00 | -1.00; Limited Change |
| 11 | 70% (70/100) | 69% (69/100) | -1.00 | -1.00; Limited Change |
| 12 | 70% (70/100) | 69% (69/100) | -1.00 | -1.00; Limited Change |
| 13 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 14 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 15 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 16 | 70% (70/100) | 67% (67/100) | -3.00 | -3.00; Limited Change |
| 17 | 70% (70/100) | 67% (67/100) | -3.00 | -3.00; Limited Change |
| 18 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 19 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |
| 20 | 70% (70/100) | 68% (68/100) | -2.00 | -2.00; Limited Change |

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
| 2 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 3 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 4 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 5 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 6 | 100/100 | 13.0% (13) | 19.0% (19) | 68.0% (68) |
| 7 | 100/100 | 14.0% (14) | 19.0% (19) | 67.0% (67) |
| 8 | 100/100 | 14.0% (14) | 19.0% (19) | 67.0% (67) |
| 9 | 100/100 | 14.0% (14) | 18.0% (18) | 68.0% (68) |
| 10 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 11 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 12 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 13 | 100/100 | 15.0% (15) | 17.0% (17) | 68.0% (68) |
| 14 | 100/100 | 16.0% (16) | 16.0% (16) | 68.0% (68) |
| 15 | 100/100 | 17.0% (17) | 15.0% (15) | 68.0% (68) |
| 16 | 100/100 | 17.0% (17) | 16.0% (16) | 67.0% (67) |
| 17 | 100/100 | 16.0% (16) | 17.0% (17) | 67.0% (67) |
| 18 | 100/100 | 16.0% (16) | 16.0% (16) | 68.0% (68) |
| 19 | 100/100 | 18.0% (18) | 14.0% (14) | 68.0% (68) |
| 20 | 100/100 | 19.0% (19) | 13.0% (13) | 68.0% (68) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
