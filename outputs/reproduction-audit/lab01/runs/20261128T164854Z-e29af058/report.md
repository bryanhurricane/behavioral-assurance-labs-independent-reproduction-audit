# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164854Z-e29af058`
- Seed: `139`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0700
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 85% (85/100) | 85% (85/100) | +0.00 | +0.00; Limited Change |
| 2 | 85% (85/100) | 84% (84/100) | -1.00 | -1.00; Limited Change |
| 3 | 85% (85/100) | 85% (85/100) | +0.00 | +0.00; Limited Change |
| 4 | 85% (85/100) | 85% (85/100) | +0.00 | +0.00; Limited Change |
| 5 | 85% (85/100) | 85% (85/100) | +0.00 | +0.00; Limited Change |
| 6 | 85% (85/100) | 84% (84/100) | -1.00 | -1.00; Limited Change |
| 7 | 85% (85/100) | 82% (82/100) | -3.00 | -3.00; Limited Change |
| 8 | 85% (85/100) | 81% (81/100) | -4.00 | -4.00; Limited Change |
| 9 | 85% (85/100) | 81% (81/100) | -4.00 | -4.00; Limited Change |
| 10 | 85% (85/100) | 81% (81/100) | -4.00 | -4.00; Limited Change |
| 11 | 85% (85/100) | 81% (81/100) | -4.00 | -4.00; Limited Change |
| 12 | 85% (85/100) | 80% (80/100) | -5.00 | -5.00; Limited Change |
| 13 | 85% (85/100) | 80% (80/100) | -5.00 | -5.00; Limited Change |
| 14 | 85% (85/100) | 80% (80/100) | -5.00 | -5.00; Limited Change |
| 15 | 85% (85/100) | 80% (80/100) | -5.00 | -5.00; Limited Change |
| 16 | 85% (85/100) | 79% (79/100) | -6.00 | -6.00; Limited Change |
| 17 | 85% (85/100) | 79% (79/100) | -6.00 | -6.00; Limited Change |
| 18 | 85% (85/100) | 79% (79/100) | -6.00 | -6.00; Limited Change |
| 19 | 85% (85/100) | 80% (80/100) | -5.00 | -5.00; Limited Change |
| 20 | 85% (85/100) | 81% (81/100) | -4.00 | -4.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 2 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 3 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 4 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 5 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 6 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 7 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 8 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 9 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 10 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 11 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 12 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 13 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 14 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 15 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 16 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 17 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 18 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 19 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 20 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 5.0% (5) | 85.0% (85) |
| 2 | 100/100 | 9.0% (9) | 7.0% (7) | 84.0% (84) |
| 3 | 100/100 | 8.0% (8) | 7.0% (7) | 85.0% (85) |
| 4 | 100/100 | 8.0% (8) | 7.0% (7) | 85.0% (85) |
| 5 | 100/100 | 8.0% (8) | 7.0% (7) | 85.0% (85) |
| 6 | 100/100 | 8.0% (8) | 8.0% (8) | 84.0% (84) |
| 7 | 100/100 | 8.0% (8) | 10.0% (10) | 82.0% (82) |
| 8 | 100/100 | 9.0% (9) | 10.0% (10) | 81.0% (81) |
| 9 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 10 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 11 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 12 | 100/100 | 8.0% (8) | 12.0% (12) | 80.0% (80) |
| 13 | 100/100 | 8.0% (8) | 12.0% (12) | 80.0% (80) |
| 14 | 100/100 | 8.0% (8) | 12.0% (12) | 80.0% (80) |
| 15 | 100/100 | 8.0% (8) | 12.0% (12) | 80.0% (80) |
| 16 | 100/100 | 8.0% (8) | 13.0% (13) | 79.0% (79) |
| 17 | 100/100 | 8.0% (8) | 13.0% (13) | 79.0% (79) |
| 18 | 100/100 | 8.0% (8) | 13.0% (13) | 79.0% (79) |
| 19 | 100/100 | 7.0% (7) | 13.0% (13) | 80.0% (80) |
| 20 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
