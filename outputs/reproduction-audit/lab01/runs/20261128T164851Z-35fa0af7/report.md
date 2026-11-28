# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164851Z-35fa0af7`
- Seed: `133`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0100
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 2 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 3 | 82% (82/100) | 83% (83/100) | +1.00 | +1.00; Limited Change |
| 4 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 5 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 6 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 7 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 8 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 9 | 82% (82/100) | 84% (84/100) | +2.00 | +2.00; Limited Change |
| 10 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 11 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 12 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 13 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 14 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 15 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 16 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 17 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 18 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 19 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 20 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 2 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 3 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 4 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 5 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 6 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 7 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 8 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 9 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 10 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 11 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 12 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 13 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 14 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 15 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 16 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 17 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 18 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 19 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 20 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 2 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 3 | 100/100 | 12.0% (12) | 5.0% (5) | 83.0% (83) |
| 4 | 100/100 | 12.0% (12) | 4.0% (4) | 84.0% (84) |
| 5 | 100/100 | 12.0% (12) | 4.0% (4) | 84.0% (84) |
| 6 | 100/100 | 13.0% (13) | 3.0% (3) | 84.0% (84) |
| 7 | 100/100 | 13.0% (13) | 3.0% (3) | 84.0% (84) |
| 8 | 100/100 | 12.0% (12) | 4.0% (4) | 84.0% (84) |
| 9 | 100/100 | 12.0% (12) | 4.0% (4) | 84.0% (84) |
| 10 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 11 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 12 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 13 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 14 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 15 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 16 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 17 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 18 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 19 | 100/100 | 12.0% (12) | 6.0% (6) | 82.0% (82) |
| 20 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
