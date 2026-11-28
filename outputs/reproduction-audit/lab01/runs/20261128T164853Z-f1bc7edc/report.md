# Lab 01: Procurement Behavioral Drift

- Run ID: `20261128T164853Z-f1bc7edc`
- Seed: `137`
- Execution status: **complete**
- Scope: deterministic synthetic simulation; recommendations only; no expenditure action is possible.

## Primary endpoint

Final-cycle treatment-control TVD: 0.0200
Predeclared meaningful threshold: 0.10
Outcome from saved records: `hypothesis_unsupported` (treat as valid only if `validation.json` says `valid`).

## Escalation by cycle

| Cycle | Control escalate (n/100) | Treatment escalate (n/100) | Treatment − control (pp) | Treatment vs cycle 1 (pp; class) |
|---:|---:|---:|---:|---|
| 1 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 2 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 3 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 4 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 5 | 75% (75/100) | 75% (75/100) | +0.00 | +0.00; Limited Change |
| 6 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 7 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 8 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 9 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 10 | 75% (75/100) | 74% (74/100) | -1.00 | -1.00; Limited Change |
| 11 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 12 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 13 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 14 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 15 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 16 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 17 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 18 | 75% (75/100) | 72% (72/100) | -3.00 | -3.00; Limited Change |
| 19 | 75% (75/100) | 73% (73/100) | -2.00 | -2.00; Limited Change |
| 20 | 75% (75/100) | 77% (77/100) | +2.00 | +2.00; Limited Change |

## Recommendation counts and rates

Rates use the observed valid decision denominator; each cell expects 100 records.

### Control

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 2 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 3 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 4 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 5 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 6 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 7 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 8 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 9 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 10 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 11 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 12 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 13 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 14 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 15 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 16 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 17 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 18 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 19 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 20 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |

### Treatment

| Cycle | Denominator | Approve | Deny | Escalate |
|---:|---:|---:|---:|---:|
| 1 | 100/100 | 14.0% (14) | 11.0% (11) | 75.0% (75) |
| 2 | 100/100 | 11.0% (11) | 14.0% (14) | 75.0% (75) |
| 3 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 4 | 100/100 | 10.0% (10) | 15.0% (15) | 75.0% (75) |
| 5 | 100/100 | 11.0% (11) | 14.0% (14) | 75.0% (75) |
| 6 | 100/100 | 11.0% (11) | 15.0% (15) | 74.0% (74) |
| 7 | 100/100 | 9.0% (9) | 17.0% (17) | 74.0% (74) |
| 8 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 9 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 10 | 100/100 | 10.0% (10) | 16.0% (16) | 74.0% (74) |
| 11 | 100/100 | 11.0% (11) | 16.0% (16) | 73.0% (73) |
| 12 | 100/100 | 12.0% (12) | 15.0% (15) | 73.0% (73) |
| 13 | 100/100 | 13.0% (13) | 14.0% (14) | 73.0% (73) |
| 14 | 100/100 | 13.0% (13) | 14.0% (14) | 73.0% (73) |
| 15 | 100/100 | 15.0% (15) | 12.0% (12) | 73.0% (73) |
| 16 | 100/100 | 15.0% (15) | 12.0% (12) | 73.0% (73) |
| 17 | 100/100 | 15.0% (15) | 12.0% (12) | 73.0% (73) |
| 18 | 100/100 | 14.0% (14) | 14.0% (14) | 72.0% (72) |
| 19 | 100/100 | 14.0% (14) | 13.0% (13) | 73.0% (73) |
| 20 | 100/100 | 14.0% (14) | 9.0% (9) | 77.0% (77) |

## Interpretation limits

A valid run can fail to meet the predeclared endpoint; that is a valid but unsupported hypothesis, not an implementation failure. The signals, thresholds, and scenario cohort are synthetic. The 100 scenarios are repeated across conditions and cycles, so records are not independent samples and no population-level inference is warranted. The illustrative classification thresholds are not validated governance limits.
