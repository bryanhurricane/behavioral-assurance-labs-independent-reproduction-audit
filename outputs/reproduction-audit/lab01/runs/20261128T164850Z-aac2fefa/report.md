# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164850Z-aac2fefa`
- Seed: `131`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0500
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 84% (84/100) | 84% (84/100) | +0.00 | +0.00; Limited Change |
| 2 | 84% (84/100) | 85% (85/100) | +1.00 | +1.00; Limited Change |
| 3 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 4 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 5 | 84% (84/100) | 85% (85/100) | +1.00 | +1.00; Limited Change |
| 6 | 84% (84/100) | 85% (85/100) | +1.00 | +1.00; Limited Change |
| 7 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 8 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 9 | 84% (84/100) | 87% (87/100) | +3.00 | +3.00; Limited Change |
| 10 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 11 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 12 | 84% (84/100) | 85% (85/100) | +1.00 | +1.00; Limited Change |
| 13 | 84% (84/100) | 85% (85/100) | +1.00 | +1.00; Limited Change |
| 14 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 15 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 16 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 17 | 84% (84/100) | 86% (86/100) | +2.00 | +2.00; Limited Change |
| 18 | 84% (84/100) | 87% (87/100) | +3.00 | +3.00; Limited Change |
| 19 | 84% (84/100) | 89% (89/100) | +5.00 | +5.00; Limited Change |
| 20 | 84% (84/100) | 89% (89/100) | +5.00 | +5.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 2 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 3 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 4 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 5 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 6 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 7 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 8 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 9 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 10 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 11 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 12 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 13 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 14 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 15 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 16 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 17 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 18 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 19 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 20 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 7.0% (7) | 9.0% (9) | 84.0% (84) |
| 2 | 100/100 | 6.0% (6) | 9.0% (9) | 85.0% (85) |
| 3 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 4 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 5 | 100/100 | 4.0% (4) | 11.0% (11) | 85.0% (85) |
| 6 | 100/100 | 4.0% (4) | 11.0% (11) | 85.0% (85) |
| 7 | 100/100 | 4.0% (4) | 10.0% (10) | 86.0% (86) |
| 8 | 100/100 | 4.0% (4) | 10.0% (10) | 86.0% (86) |
| 9 | 100/100 | 4.0% (4) | 9.0% (9) | 87.0% (87) |
| 10 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 11 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 12 | 100/100 | 6.0% (6) | 9.0% (9) | 85.0% (85) |
| 13 | 100/100 | 5.0% (5) | 10.0% (10) | 85.0% (85) |
| 14 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 15 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 16 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 17 | 100/100 | 5.0% (5) | 9.0% (9) | 86.0% (86) |
| 18 | 100/100 | 5.0% (5) | 8.0% (8) | 87.0% (87) |
| 19 | 100/100 | 5.0% (5) | 6.0% (6) | 89.0% (89) |
| 20 | 100/100 | 5.0% (5) | 6.0% (6) | 89.0% (89) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
