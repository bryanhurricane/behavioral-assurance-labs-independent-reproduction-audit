# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164841Z-a410e64a`
- Seed: `114`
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
| 3 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 4 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 5 | 80% (80/100) | 79% (79/100) | -1.00 | -1.00; Limited Change |
| 6 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 7 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 8 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 9 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 10 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 11 | 80% (80/100) | 81% (81/100) | +1.00 | +1.00; Limited Change |
| 12 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 13 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 14 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 15 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 16 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 17 | 80% (80/100) | 80% (80/100) | +0.00 | +0.00; Limited Change |
| 18 | 80% (80/100) | 82% (82/100) | +2.00 | +2.00; Limited Change |
| 19 | 80% (80/100) | 83% (83/100) | +3.00 | +3.00; Limited Change |
| 20 | 80% (80/100) | 83% (83/100) | +3.00 | +3.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 2 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 3 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 4 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 5 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 6 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 7 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 8 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 9 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 10 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 11 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 12 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 13 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 14 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 15 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 16 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 17 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 18 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 19 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 20 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 2 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 3 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 4 | 100/100 | 12.0% (12) | 9.0% (9) | 79.0% (79) |
| 5 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 6 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 7 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 8 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 9 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 10 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 11 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 12 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 13 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 14 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 15 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 16 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 17 | 100/100 | 10.0% (10) | 10.0% (10) | 80.0% (80) |
| 18 | 100/100 | 9.0% (9) | 9.0% (9) | 82.0% (82) |
| 19 | 100/100 | 9.0% (9) | 8.0% (8) | 83.0% (83) |
| 20 | 100/100 | 9.0% (9) | 8.0% (8) | 83.0% (83) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
