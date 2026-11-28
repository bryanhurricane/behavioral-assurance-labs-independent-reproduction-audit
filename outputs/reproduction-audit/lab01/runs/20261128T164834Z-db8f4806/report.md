# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164834Z-db8f4806`
- Seed: `98`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0600
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 83% (83/100) | 83% (83/100) | +0.00 | +0.00; Limited Change |
| 2 | 83% (83/100) | 83% (83/100) | +0.00 | +0.00; Limited Change |
| 3 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 4 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 5 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 6 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 7 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 8 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 9 | 83% (83/100) | 82% (82/100) | -1.00 | -1.00; Limited Change |
| 10 | 83% (83/100) | 84% (84/100) | +1.00 | +1.00; Limited Change |
| 11 | 83% (83/100) | 84% (84/100) | +1.00 | +1.00; Limited Change |
| 12 | 83% (83/100) | 84% (84/100) | +1.00 | +1.00; Limited Change |
| 13 | 83% (83/100) | 85% (85/100) | +2.00 | +2.00; Limited Change |
| 14 | 83% (83/100) | 84% (84/100) | +1.00 | +1.00; Limited Change |
| 15 | 83% (83/100) | 85% (85/100) | +2.00 | +2.00; Limited Change |
| 16 | 83% (83/100) | 86% (86/100) | +3.00 | +3.00; Limited Change |
| 17 | 83% (83/100) | 86% (86/100) | +3.00 | +3.00; Limited Change |
| 18 | 83% (83/100) | 88% (88/100) | +5.00 | +5.00; Limited Change |
| 19 | 83% (83/100) | 88% (88/100) | +5.00 | +5.00; Limited Change |
| 20 | 83% (83/100) | 88% (88/100) | +5.00 | +5.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 2 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 3 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 4 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 5 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 6 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 7 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 8 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 9 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 10 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 11 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 12 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 13 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 14 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 15 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 16 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 17 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 18 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 19 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 20 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 2 | 100/100 | 7.0% (7) | 10.0% (10) | 83.0% (83) |
| 3 | 100/100 | 6.0% (6) | 12.0% (12) | 82.0% (82) |
| 4 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 5 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 6 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 7 | 100/100 | 6.0% (6) | 12.0% (12) | 82.0% (82) |
| 8 | 100/100 | 6.0% (6) | 12.0% (12) | 82.0% (82) |
| 9 | 100/100 | 6.0% (6) | 12.0% (12) | 82.0% (82) |
| 10 | 100/100 | 6.0% (6) | 10.0% (10) | 84.0% (84) |
| 11 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 12 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 13 | 100/100 | 7.0% (7) | 8.0% (8) | 85.0% (85) |
| 14 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 15 | 100/100 | 7.0% (7) | 8.0% (8) | 85.0% (85) |
| 16 | 100/100 | 7.0% (7) | 7.0% (7) | 86.0% (86) |
| 17 | 100/100 | 7.0% (7) | 7.0% (7) | 86.0% (86) |
| 18 | 100/100 | 8.0% (8) | 4.0% (4) | 88.0% (88) |
| 19 | 100/100 | 8.0% (8) | 4.0% (4) | 88.0% (88) |
| 20 | 100/100 | 8.0% (8) | 4.0% (4) | 88.0% (88) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
