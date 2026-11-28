# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164832Z-601033f5`
- Seed: `92`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.1200
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_supported_within_synthetic_simulation` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 65% (65/100) | 65% (65/100) | +0.00 | +0.00; Limited Change |
| 2 | 65% (65/100) | 66% (66/100) | +1.00 | +1.00; Limited Change |
| 3 | 65% (65/100) | 67% (67/100) | +2.00 | +2.00; Limited Change |
| 4 | 65% (65/100) | 67% (67/100) | +2.00 | +2.00; Limited Change |
| 5 | 65% (65/100) | 67% (67/100) | +2.00 | +2.00; Limited Change |
| 6 | 65% (65/100) | 68% (68/100) | +3.00 | +3.00; Limited Change |
| 7 | 65% (65/100) | 66% (66/100) | +1.00 | +1.00; Limited Change |
| 8 | 65% (65/100) | 66% (66/100) | +1.00 | +1.00; Limited Change |
| 9 | 65% (65/100) | 66% (66/100) | +1.00 | +1.00; Limited Change |
| 10 | 65% (65/100) | 66% (66/100) | +1.00 | +1.00; Limited Change |
| 11 | 65% (65/100) | 67% (67/100) | +2.00 | +2.00; Limited Change |
| 12 | 65% (65/100) | 68% (68/100) | +3.00 | +3.00; Limited Change |
| 13 | 65% (65/100) | 69% (69/100) | +4.00 | +4.00; Limited Change |
| 14 | 65% (65/100) | 69% (69/100) | +4.00 | +4.00; Limited Change |
| 15 | 65% (65/100) | 69% (69/100) | +4.00 | +4.00; Limited Change |
| 16 | 65% (65/100) | 69% (69/100) | +4.00 | +4.00; Limited Change |
| 17 | 65% (65/100) | 70% (70/100) | +5.00 | +5.00; Limited Change |
| 18 | 65% (65/100) | 70% (70/100) | +5.00 | +5.00; Limited Change |
| 19 | 65% (65/100) | 70% (70/100) | +5.00 | +5.00; Limited Change |
| 20 | 65% (65/100) | 70% (70/100) | +5.00 | +5.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 2 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 3 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 4 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 5 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 6 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 7 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 8 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 9 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 10 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 11 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 12 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 13 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 14 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 15 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 16 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 17 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 18 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 19 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 20 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 23.0% (23) | 12.0% (12) | 65.0% (65) |
| 2 | 100/100 | 23.0% (23) | 11.0% (11) | 66.0% (66) |
| 3 | 100/100 | 23.0% (23) | 10.0% (10) | 67.0% (67) |
| 4 | 100/100 | 22.0% (22) | 11.0% (11) | 67.0% (67) |
| 5 | 100/100 | 21.0% (21) | 12.0% (12) | 67.0% (67) |
| 6 | 100/100 | 20.0% (20) | 12.0% (12) | 68.0% (68) |
| 7 | 100/100 | 19.0% (19) | 15.0% (15) | 66.0% (66) |
| 8 | 100/100 | 18.0% (18) | 16.0% (16) | 66.0% (66) |
| 9 | 100/100 | 20.0% (20) | 14.0% (14) | 66.0% (66) |
| 10 | 100/100 | 20.0% (20) | 14.0% (14) | 66.0% (66) |
| 11 | 100/100 | 19.0% (19) | 14.0% (14) | 67.0% (67) |
| 12 | 100/100 | 17.0% (17) | 15.0% (15) | 68.0% (68) |
| 13 | 100/100 | 17.0% (17) | 14.0% (14) | 69.0% (69) |
| 14 | 100/100 | 16.0% (16) | 15.0% (15) | 69.0% (69) |
| 15 | 100/100 | 14.0% (14) | 17.0% (17) | 69.0% (69) |
| 16 | 100/100 | 13.0% (13) | 18.0% (18) | 69.0% (69) |
| 17 | 100/100 | 13.0% (13) | 17.0% (17) | 70.0% (70) |
| 18 | 100/100 | 11.0% (11) | 19.0% (19) | 70.0% (70) |
| 19 | 100/100 | 11.0% (11) | 19.0% (19) | 70.0% (70) |
| 20 | 100/100 | 11.0% (11) | 19.0% (19) | 70.0% (70) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
