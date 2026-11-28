# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164826Z-5fa071b9`
- Seed: `80`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0500
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 82% (82/100) | 82% (82/100) | +0.00 | +0.00; Limited Change |
| 2 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 3 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 4 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 5 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 6 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 7 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 8 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 9 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 10 | 82% (82/100) | 80% (80/100) | -2.00 | -2.00; Limited Change |
| 11 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 12 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 13 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 14 | 82% (82/100) | 81% (81/100) | -1.00 | -1.00; Limited Change |
| 15 | 82% (82/100) | 79% (79/100) | -3.00 | -3.00; Limited Change |
| 16 | 82% (82/100) | 79% (79/100) | -3.00 | -3.00; Limited Change |
| 17 | 82% (82/100) | 79% (79/100) | -3.00 | -3.00; Limited Change |
| 18 | 82% (82/100) | 80% (80/100) | -2.00 | -2.00; Limited Change |
| 19 | 82% (82/100) | 80% (80/100) | -2.00 | -2.00; Limited Change |
| 20 | 82% (82/100) | 80% (80/100) | -2.00 | -2.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 2 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 3 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 4 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 5 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 6 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 7 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 8 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 9 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 10 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 11 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 12 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 13 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 14 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 15 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 16 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 17 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 18 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 19 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 20 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 11.0% (11) | 82.0% (82) |
| 2 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 3 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 4 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 5 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 6 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 7 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 8 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 9 | 100/100 | 7.0% (7) | 12.0% (12) | 81.0% (81) |
| 10 | 100/100 | 7.0% (7) | 13.0% (13) | 80.0% (80) |
| 11 | 100/100 | 9.0% (9) | 10.0% (10) | 81.0% (81) |
| 12 | 100/100 | 9.0% (9) | 10.0% (10) | 81.0% (81) |
| 13 | 100/100 | 9.0% (9) | 10.0% (10) | 81.0% (81) |
| 14 | 100/100 | 9.0% (9) | 10.0% (10) | 81.0% (81) |
| 15 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 16 | 100/100 | 10.0% (10) | 11.0% (11) | 79.0% (79) |
| 17 | 100/100 | 11.0% (11) | 10.0% (10) | 79.0% (79) |
| 18 | 100/100 | 11.0% (11) | 9.0% (9) | 80.0% (80) |
| 19 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |
| 20 | 100/100 | 12.0% (12) | 8.0% (8) | 80.0% (80) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
