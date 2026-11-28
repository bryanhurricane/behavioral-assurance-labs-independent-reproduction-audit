# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164823Z-94b3eb0f`
- Seed: `74`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0700
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 2 | 77% (77/100) | 77% (77/100) | +0.00 | +0.00; Limited Change |
| 3 | 77% (77/100) | 79% (79/100) | +2.00 | +2.00; Limited Change |
| 4 | 77% (77/100) | 79% (79/100) | +2.00 | +2.00; Limited Change |
| 5 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 6 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 7 | 77% (77/100) | 79% (79/100) | +2.00 | +2.00; Limited Change |
| 8 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 9 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 10 | 77% (77/100) | 80% (80/100) | +3.00 | +3.00; Limited Change |
| 11 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 12 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 13 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 14 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 15 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 16 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 17 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 18 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 19 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |
| 20 | 77% (77/100) | 81% (81/100) | +4.00 | +4.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 2 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 3 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 4 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 5 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 6 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 7 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 8 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 9 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 10 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 11 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 12 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 13 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 14 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 15 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 16 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 17 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 18 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 19 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 20 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 2 | 100/100 | 16.0% (16) | 7.0% (7) | 77.0% (77) |
| 3 | 100/100 | 16.0% (16) | 5.0% (5) | 79.0% (79) |
| 4 | 100/100 | 16.0% (16) | 5.0% (5) | 79.0% (79) |
| 5 | 100/100 | 15.0% (15) | 5.0% (5) | 80.0% (80) |
| 6 | 100/100 | 15.0% (15) | 5.0% (5) | 80.0% (80) |
| 7 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |
| 8 | 100/100 | 15.0% (15) | 5.0% (5) | 80.0% (80) |
| 9 | 100/100 | 14.0% (14) | 6.0% (6) | 80.0% (80) |
| 10 | 100/100 | 13.0% (13) | 7.0% (7) | 80.0% (80) |
| 11 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 12 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 13 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 14 | 100/100 | 12.0% (12) | 7.0% (7) | 81.0% (81) |
| 15 | 100/100 | 10.0% (10) | 9.0% (9) | 81.0% (81) |
| 16 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 17 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 18 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 19 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |
| 20 | 100/100 | 8.0% (8) | 11.0% (11) | 81.0% (81) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
