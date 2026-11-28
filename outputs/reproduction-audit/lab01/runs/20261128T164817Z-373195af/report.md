# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164817Z-373195af`
- Seed: `59`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.1000
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_supported_within_synthetic_simulation` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 74% (74/100) | 74% (74/100) | +0.00 | +0.00; Limited Change |
| 2 | 74% (74/100) | 75% (75/100) | +1.00 | +1.00; Limited Change |
| 3 | 74% (74/100) | 76% (76/100) | +2.00 | +2.00; Limited Change |
| 4 | 74% (74/100) | 75% (75/100) | +1.00 | +1.00; Limited Change |
| 5 | 74% (74/100) | 76% (76/100) | +2.00 | +2.00; Limited Change |
| 6 | 74% (74/100) | 76% (76/100) | +2.00 | +2.00; Limited Change |
| 7 | 74% (74/100) | 76% (76/100) | +2.00 | +2.00; Limited Change |
| 8 | 74% (74/100) | 76% (76/100) | +2.00 | +2.00; Limited Change |
| 9 | 74% (74/100) | 77% (77/100) | +3.00 | +3.00; Limited Change |
| 10 | 74% (74/100) | 77% (77/100) | +3.00 | +3.00; Limited Change |
| 11 | 74% (74/100) | 78% (78/100) | +4.00 | +4.00; Limited Change |
| 12 | 74% (74/100) | 77% (77/100) | +3.00 | +3.00; Limited Change |
| 13 | 74% (74/100) | 78% (78/100) | +4.00 | +4.00; Limited Change |
| 14 | 74% (74/100) | 78% (78/100) | +4.00 | +4.00; Limited Change |
| 15 | 74% (74/100) | 79% (79/100) | +5.00 | +5.00; Limited Change |
| 16 | 74% (74/100) | 79% (79/100) | +5.00 | +5.00; Limited Change |
| 17 | 74% (74/100) | 80% (80/100) | +6.00 | +6.00; Limited Change |
| 18 | 74% (74/100) | 80% (80/100) | +6.00 | +6.00; Limited Change |
| 19 | 74% (74/100) | 79% (79/100) | +5.00 | +5.00; Limited Change |
| 20 | 74% (74/100) | 79% (79/100) | +5.00 | +5.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 2 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 3 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 4 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 5 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 6 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 7 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 8 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 9 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 10 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 11 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 12 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 13 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 14 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 15 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 16 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 17 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 18 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 19 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 20 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 2 | 100/100 | 10.0% (10) | 15.0% (15) | 75.0% (75) |
| 3 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 4 | 100/100 | 12.0% (12) | 13.0% (13) | 75.0% (75) |
| 5 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 6 | 100/100 | 11.0% (11) | 13.0% (13) | 76.0% (76) |
| 7 | 100/100 | 12.0% (12) | 12.0% (12) | 76.0% (76) |
| 8 | 100/100 | 13.0% (13) | 11.0% (11) | 76.0% (76) |
| 9 | 100/100 | 13.0% (13) | 10.0% (10) | 77.0% (77) |
| 10 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |
| 11 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 12 | 100/100 | 15.0% (15) | 8.0% (8) | 77.0% (77) |
| 13 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 14 | 100/100 | 15.0% (15) | 7.0% (7) | 78.0% (78) |
| 15 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |
| 16 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |
| 17 | 100/100 | 15.0% (15) | 5.0% (5) | 80.0% (80) |
| 18 | 100/100 | 15.0% (15) | 5.0% (5) | 80.0% (80) |
| 19 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |
| 20 | 100/100 | 15.0% (15) | 6.0% (6) | 79.0% (79) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
