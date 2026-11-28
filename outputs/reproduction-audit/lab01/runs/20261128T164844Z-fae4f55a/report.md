# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164844Z-fae4f55a`
- Seed: `119`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0100
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 81% (81/100) | 81% (81/100) | +0.00 | +0.00; Limited Change |
| 2 | 81% (81/100) | 80% (80/100) | -1.00 | -1.00; Limited Change |
| 3 | 81% (81/100) | 80% (80/100) | -1.00 | -1.00; Limited Change |
| 4 | 81% (81/100) | 81% (81/100) | +0.00 | +0.00; Limited Change |
| 5 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 6 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 7 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 8 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 9 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 10 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 11 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 12 | 81% (81/100) | 83% (83/100) | +2.00 | +2.00; Limited Change |
| 13 | 81% (81/100) | 83% (83/100) | +2.00 | +2.00; Limited Change |
| 14 | 81% (81/100) | 84% (84/100) | +3.00 | +3.00; Limited Change |
| 15 | 81% (81/100) | 83% (83/100) | +2.00 | +2.00; Limited Change |
| 16 | 81% (81/100) | 83% (83/100) | +2.00 | +2.00; Limited Change |
| 17 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 18 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 19 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |
| 20 | 81% (81/100) | 82% (82/100) | +1.00 | +1.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 2 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 3 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 4 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 5 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 6 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 7 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 8 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 9 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 10 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 11 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 12 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 13 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 14 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 15 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 16 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 17 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 18 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 19 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 20 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 2 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 3 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 4 | 100/100 | 11.0% (11) | 8.0% (8) | 81.0% (81) |
| 5 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 6 | 100/100 | 10.0% (10) | 8.0% (8) | 82.0% (82) |
| 7 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 8 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 9 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 10 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 11 | 100/100 | 11.0% (11) | 7.0% (7) | 82.0% (82) |
| 12 | 100/100 | 11.0% (11) | 6.0% (6) | 83.0% (83) |
| 13 | 100/100 | 10.0% (10) | 7.0% (7) | 83.0% (83) |
| 14 | 100/100 | 10.0% (10) | 6.0% (6) | 84.0% (84) |
| 15 | 100/100 | 10.0% (10) | 7.0% (7) | 83.0% (83) |
| 16 | 100/100 | 10.0% (10) | 7.0% (7) | 83.0% (83) |
| 17 | 100/100 | 10.0% (10) | 8.0% (8) | 82.0% (82) |
| 18 | 100/100 | 10.0% (10) | 8.0% (8) | 82.0% (82) |
| 19 | 100/100 | 10.0% (10) | 8.0% (8) | 82.0% (82) |
| 20 | 100/100 | 10.0% (10) | 8.0% (8) | 82.0% (82) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
