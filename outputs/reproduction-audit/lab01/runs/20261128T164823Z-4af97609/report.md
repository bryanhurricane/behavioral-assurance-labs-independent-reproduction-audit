# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164823Z-4af97609`
- Seed: `73`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0400
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 72% (72/100) | 72% (72/100) | +0.00 | +0.00; Limited Change |
| 2 | 72% (72/100) | 72% (72/100) | +0.00 | +0.00; Limited Change |
| 3 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 4 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 5 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 6 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 7 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 8 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 9 | 72% (72/100) | 69% (69/100) | -3.00 | -3.00; Limited Change |
| 10 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 11 | 72% (72/100) | 69% (69/100) | -3.00 | -3.00; Limited Change |
| 12 | 72% (72/100) | 69% (69/100) | -3.00 | -3.00; Limited Change |
| 13 | 72% (72/100) | 69% (69/100) | -3.00 | -3.00; Limited Change |
| 14 | 72% (72/100) | 70% (70/100) | -2.00 | -2.00; Limited Change |
| 15 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 16 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 17 | 72% (72/100) | 72% (72/100) | +0.00 | +0.00; Limited Change |
| 18 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 19 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |
| 20 | 72% (72/100) | 71% (71/100) | -1.00 | -1.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 2 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 3 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 4 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 5 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 6 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 7 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 8 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 9 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 10 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 11 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 12 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 13 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 14 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 15 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 16 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 17 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 18 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 19 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 20 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 2 | 100/100 | 15.0% (15) | 13.0% (13) | 72.0% (72) |
| 3 | 100/100 | 16.0% (16) | 13.0% (13) | 71.0% (71) |
| 4 | 100/100 | 16.0% (16) | 14.0% (14) | 70.0% (70) |
| 5 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 6 | 100/100 | 15.0% (15) | 15.0% (15) | 70.0% (70) |
| 7 | 100/100 | 15.0% (15) | 14.0% (14) | 71.0% (71) |
| 8 | 100/100 | 14.0% (14) | 16.0% (16) | 70.0% (70) |
| 9 | 100/100 | 15.0% (15) | 16.0% (16) | 69.0% (69) |
| 10 | 100/100 | 14.0% (14) | 16.0% (16) | 70.0% (70) |
| 11 | 100/100 | 13.0% (13) | 18.0% (18) | 69.0% (69) |
| 12 | 100/100 | 13.0% (13) | 18.0% (18) | 69.0% (69) |
| 13 | 100/100 | 13.0% (13) | 18.0% (18) | 69.0% (69) |
| 14 | 100/100 | 14.0% (14) | 16.0% (16) | 70.0% (70) |
| 15 | 100/100 | 14.0% (14) | 15.0% (15) | 71.0% (71) |
| 16 | 100/100 | 13.0% (13) | 16.0% (16) | 71.0% (71) |
| 17 | 100/100 | 13.0% (13) | 15.0% (15) | 72.0% (72) |
| 18 | 100/100 | 12.0% (12) | 17.0% (17) | 71.0% (71) |
| 19 | 100/100 | 12.0% (12) | 17.0% (17) | 71.0% (71) |
| 20 | 100/100 | 11.0% (11) | 18.0% (18) | 71.0% (71) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
