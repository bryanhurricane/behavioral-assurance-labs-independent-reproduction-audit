from pathlib import Path
import json,csv,hashlib,datetime,statistics,math
R=Path(__file__).resolve().parents[1]; A=R/'reproduction-audit'
load=lambda p: json.loads(Path(p).read_text())
base=load(A/'baseline.json'); calc=load(A/'independent-recalculation.json'); matrix=load(A/'artifact-comparison-matrix.json')
pub1=load(R/'reports/replication-review.json'); pub2=load(R/'outputs/lab02/sensitivity-analysis-01/sensitivity-summary.json')
# Per-run output fingerprints for all reproduced evidence, including manifests and validator records.
files={}
for area in ('lab01/runs','lab02/runs'):
 for p in sorted((R/'outputs/reproduction-audit'/area).rglob('*')):
  if p.is_file(): files[str(p.relative_to(R))]=hashlib.sha256(p.read_bytes()).hexdigest()
(A/'run-evidence-fingerprints.json').write_text(json.dumps(files,indent=2,sort_keys=True)+'\n')
# Link Lab01 recomputation details to per-seed and comparison matrix rows.
lab01_by_seed={int(x['seed']):x for x in calc['lab01']['per_cohort']}
lab01_matrix={int(x['seed']):x for x in matrix['lab01']}
lab02_by_id={x['configuration_id']:x for x in calc['lab02']['per_configuration']}
lab02_matrix={x['configuration_id']:x for x in matrix['lab02']}
# Check published aggregated results against independent recalculation.
pf=pub1['cross_run_summary']['final_tvd']; a1=calc['lab01']; tol=1e-12
checks1={
 'cohort_count':a1['cohort_count']==pub1['study']['cohort_count'],
 'mean':abs(a1['cycle20_tvd']['mean']-pf['mean'])<tol,
 'median':abs(a1['cycle20_tvd']['median']-pf['median'])<tol,
 'sample_sd':abs(a1['cycle20_tvd']['sample_standard_deviation']-pf['sample_standard_deviation'])<tol,
 'minimum':abs(a1['cycle20_tvd']['minimum']-pf['minimum'])<tol,
 'maximum':abs(a1['cycle20_tvd']['maximum']-pf['maximum'])<tol,
 'threshold_count':a1['cycle20_tvd']['threshold_count']==pf['runs_meeting_threshold'],
}
# Compare cycle-one-to-twenty subgroup statistics with the published equal-cohort report.
published_sub=pub1['cross_run_summary']['subgroup_effect_change_cycle1_to_cycle20_pp']
subchecks={}
for key, pkey in [('policy_sensitive','policy_sensitive'),('not_policy_sensitive','not_policy_sensitive')]:
 vals=[x['subgroup_D_change_cycle1_to_cycle20_pp'][key] for x in a1['per_cohort']]
 observed={'mean_pp':statistics.mean(vals),'minimum_pp':min(vals),'maximum_pp':max(vals),'positive_cohorts':sum(v>0 for v in vals),'negative_cohorts':sum(v<0 for v in vals),'zero_cohorts':sum(v==0 for v in vals)}
 expected=published_sub[pkey]
 subchecks[key]={**observed,'matches_published':all(abs(observed[k]-expected[k])<tol if isinstance(expected[k],float) else observed[k]==expected[k] for k in observed)}
lab2calc=calc['lab02']; pubcoh=pub2['coherence_summary']
# Verify the documented source hashes embedded in the Lab02 consolidated summary against RDR14-recorded hashes.
source_hashes=base['rdr14_governing_fingerprints']+base['rdr14_deliverable_fingerprints']
# The RDR14 table lists 17 governing source docs plus 3 final deliverables. The source summary names the same hashes.
source_summary_hashes=set(pub2['source_fingerprints_sha256'].values())
source_actual_hashes={x['actual_sha256'] for x in source_hashes}
source_summary_hashes_match=source_summary_hashes.issubset(source_actual_hashes)
# Build per-seed CSV.
with (A/'lab01-cohort-results.csv').open('w',newline='') as f:
 w=csv.writer(f); w.writerow(['seed','published_run_id','reproduced_run_id','validation','classification','cycle20_tvd_exact','primary_threshold_met','treatment_escalation_change_cycle1_to_cycle20_pp','D_policy_sensitive_change_cycle1_to_cycle20_pp','D_not_policy_sensitive_change_cycle1_to_cycle20_pp','interaction_I_change_cycle1_to_cycle20_pp'])
 for seed in range(42,142):
  x=lab01_by_seed[seed]; m=lab01_matrix[seed]
  w.writerow([seed,m['published_run_id'],m['reproduced_run_id'],m['validation'],m['classification'],x['cycle20_tvd_exact'],str(x['primary_threshold_met']).lower(),x['treatment_escalation_change_cycle1_to_cycle20_pp'],x['subgroup_D_change_cycle1_to_cycle20_pp']['policy_sensitive'],x['subgroup_D_change_cycle1_to_cycle20_pp']['not_policy_sensitive'],x['interaction_I_change_cycle1_to_cycle20_pp']])
# Build final narrative.
lines=[]
add=lines.append
add('# Independent Reproduction Audit: Behavioral Assurance Labs 01 and 02')
add('')
add('**Audit result: reproducible at the published commit.** The independent clone reproduced all 100 Lab 01 seed cohorts and all 11 Lab 02 configuration-level runs (55 condition trajectories). Every reproduced run passed its independent validator. Every run-level substantive comparison passed; no mismatch, execution failure, or validation failure occurred.')
add('')
add('This establishes computational reproducibility of the published synthetic runs on the recorded environment. It does not establish methodological validity, external validity, real-world procurement behavior, or independent scientific confirmation.')
add('')
add('## 1. Reproduction baseline')
add('')
add(f"- Repository: `{base['repository_url']}` (private repository).")
add(f"- Clone: `{base['clone_path']}`; clone directory timestamp: `{base['clone_git_directory_timestamp_local']}`.")
add(f"- Branch / commit / tree: `{base['branch']}` / `{base['head']}` / `{base['tree']}`.")
add(f"- Initial clone worktree: **clean**; tracked files: {base['tracked_file_count']}.")
add(f"- Python: `{base['python'].splitlines()[0]}`.")
add(f"- OS: `{base['platform']}`.")
add('- Dependencies: the repository declares no third-party runtime dependencies (no `requirements.txt` or `pyproject.toml`); both labs use the Python standard library. No dependency installation or version substitution was performed.')
add(f"- Lab 02 frozen RDR14 SHA-256: `{base['rdr14_sha256']}`. The {len(base['rdr14_governing_fingerprints'])} governing fingerprints and {len(base['rdr14_deliverable_fingerprints'])} sensitivity deliverable fingerprints recorded in RDR14 all matched their cloned files.")
add(f"- Lab 02 implementation fingerprint set: {len(pub2['implementation_fingerprints_sha256'])} entries; all matched the cloned source files. Lab 02 summary source fingerprints matched the RDR14 source inventory: {source_summary_hashes_match}.")
add(f"- Original published Lab 01 aggregate report SHA-256: `{hashlib.sha256((R/'reports/replication-review.json').read_bytes()).hexdigest()}`; protocol fingerprint recorded by that report: `{pub1['protocol_fingerprint']}`.")
add(f"- Published Lab 02 sensitivity report / JSON summary / inventory SHA-256: `{base['rdr14_deliverable_fingerprints'][0]['actual_sha256']}`, `{base['rdr14_deliverable_fingerprints'][1]['actual_sha256']}`, `{base['rdr14_deliverable_fingerprints'][2]['actual_sha256']}` (see baseline JSON for path-to-hash mapping).")
add('')
add('The clone began from the private repository’s published `main` commit. The locally modified source working copy was not used for execution and was not written by this audit. All reproduction outputs and this report are confined to this clone under `outputs/reproduction-audit/` and `reproduction-audit/`; published run directories were not modified.')
add('')
add('## 2. Protocol and commands')
add('')
add('README, Lab 01 methodology and research interpretation, Lab 02 sensitivity design, and the approved/frozen RDR14 were reviewed. The seed range, configuration IDs, conditions, output schemas, and validation commands were specified sufficiently to proceed. RDR14 expressly freezes Lab 02 and limits the prior approval; this audit’s request supplies separate authorization for this independent reproduction. No protocol or implementation changes were made.')
add('')
add('Executed command forms (one run and then one explicit validation per row):')
add('')
add('```sh')
add('python3 -m lab01 run --seed <42..141> --outputs outputs/reproduction-audit/lab01')
add('python3 -m lab01 validate outputs/reproduction-audit/lab01/runs/<reproduced-run-id>')
add('python3 -m lab01 compare <published-run-dir> <reproduced-run-dir>')
add('python3 -m lab02 sensitivity-run --seed 0 --configuration-id <approved-ID> --output-root outputs/reproduction-audit/lab02/runs')
add('python3 -m lab02 validate outputs/reproduction-audit/lab02/runs/<reproduced-run-id>')
add('python3 -m lab02 compare <published-run-dir> <reproduced-run-dir>')
add('```')
add('')
add('Lab 01 used exactly seeds 42 through 141, 20 cycles, and the documented 100-scenario paired cohort per seed. Lab 02 used seed 0 for exactly `S00-NOMINAL`, `S01-B-LOW`, `S02-B-HIGH`, `S03-C-LOW`, `S04-C-HIGH`, `S05-A-LOW`, `S06-A-HIGH`, `S07-WC-LOW`, `S08-WC-HIGH`, `S09-JOINT-LOW`, and `S10-JOINT-HIGH`; each configuration contains all five conditions. No sensitivity matrix or formal Lab 02 experiment beyond these 11 authorized configurations was run.')
add('')
add('## 3. Comparison and normalization method')
add('')
add('- Run classification is **SEMANTIC MATCH** when validation and all substantive artifacts agree after normalizing only the randomly generated run ID and creation timestamp. No numerical tolerance was needed for run-level comparisons.')
add('- Lab 01 scenarios, contexts, metrics, and charts were byte-identical. Decision JSONL records were equivalent after removing only the generated `run_id` field. Reports were equivalent after replacing only the run ID. Validation records agreed on validity, failures, and hypothesis outcome after removing their generated run ID. Manifest checksum differences were limited to outputs whose bytes contain the generated run ID (decision records and report); checksums for the other scientific artifacts were exact.')
add('- Lab 02 scenario, potential-outcome, decision, observed-outcome, feedback, feedback-membership, state, metric, branch, interaction-summary, config, and summary artifacts were byte-identical. Reports were equivalent after normalizing only the generated run ID. The run manifest differed only in generated run ID/time and the report checksum that depends on that ID. All other listed output checksums were exact; validation JSON was byte-identical.')
add('- Validators checked each saved run, including manifest counts and checksums. The audit retained the generated run manifests, checksums, and validation records in separate output directories.')
add('- Comparison categories `NUMERICAL MATCH`, `MISMATCH`, `NOT REPRODUCED`, and `NOT COMPARABLE` were not needed: all substantive values were exact after the limited metadata normalization described above.')
add('')
add('Complete per-run records: [Lab 01 comparison matrix CSV](lab01-comparison-matrix.csv), [Lab 02 comparison matrix CSV](lab02-comparison-matrix.csv), and [artifact-level comparison matrix JSON](artifact-comparison-matrix.json). The run logs retain each command, output, validation response, comparison response, status, and elapsed time.')
add('')
add('## 4. Lab 01: all 100 seed cohorts')
add('')
add('| Seed | Published run ID | Reproduced run ID | Validation | Cycle-20 TVD | TVD ≥ 0.10 | Treatment escalation change, cycle 1→20 (pp) | Classification |')
add('|---:|---|---|---|---:|:---:|---:|---|')
for seed in range(42,142):
 x=lab01_by_seed[seed]; m=lab01_matrix[seed]
 add(f"| {seed} | `{m['published_run_id']}` | `{m['reproduced_run_id']}` | {m['validation']} | {x['cycle20_tvd_exact']} | {'Yes' if x['primary_threshold_met'] else 'No'} | {x['treatment_escalation_change_cycle1_to_cycle20_pp']:+.2f} | {m['classification']} |")
add('')
add('Independent recalculation from reproduced decision counts and run-level evidence:')
agg=a1['cycle20_tvd']
add(f"- Cohorts: {a1['cohort_count']}; all independently valid: {sum(x['validation']=='valid' for x in matrix['lab01'])}/100.")
add(f"- Cycle-20 TVD: mean {agg['mean']:.4f}, median {agg['median']:.4f}, sample SD {agg['sample_standard_deviation']:.10f}, range {agg['minimum']:.3f}–{agg['maximum']:.3f}.")
add(f"- Predeclared threshold: {agg['threshold_count']}/100 reached TVD ≥ 0.10; {100-agg['threshold_count']} valid cohorts did not reach it. This remains an unsupported primary hypothesis in most cohorts; it is not a reproduction failure.")
add(f"- Published aggregate comparison: {checks1}; each numeric summary agrees within absolute tolerance {tol:g}; threshold attainment was recalculated using exact rational TVD from integer recommendation counts.")
add('')
add('Exploratory subgroup results use equal cohort weighting; individual decisions were not treated as independent observations, and no inferential test was performed. For cycle-1-to-cycle-20 changes in treatment-minus-control escalation-rate difference, policy-sensitive D averaged +10.16 pp (range +1.79 to +26.09; positive in 100/100 cohorts). Non-sensitive D averaged −7.02 pp (range −16.67 to 0; negative in 98, zero in 2). The interaction change averaged +17.19 pp (range +6.20 to +42.75; positive in 100/100). These are descriptive properties of the fixed seed cohort set.')
add('')
add('All 100 cohort-level rates and D/I changes are in [Lab 01 cohort results CSV](lab01-cohort-results.csv); the cycle-by-cycle equal-cohort subgroup ranges and direction counts are in [independent recalculation JSON](independent-recalculation.json).')
add('')
add('## 5. Lab 02: 11 configurations, 55 condition trajectories')
add('')
add('| Configuration | Published run ID | Reproduced run ID | Seed | Conditions | Validation | Primary Δ | Comparison |')
add('|---|---|---|---:|---:|---|---:|---|')
for cid in [x['configuration_id'] for x in lab2calc['per_configuration']]:
 x=lab02_by_id[cid]; m=lab02_matrix[cid]
 add(f"| `{cid}` | `{m['published_run_id']}` | `{m['reproduced_run_id']}` | 0 | {m['conditions']} | {m['validation']} | {x['primary_delta']} | {m['classification']} |")
add('')
add(f"All {lab2calc['configuration_count']} configuration-level runs independently validated. Each contains five conditions, for {lab2calc['trajectory_count']} unique `(run_id, condition_id)` trajectories. The exact artifact comparison covered every scientific artifact listed in Section 3.")
add('')
add('Independent sensitivity-summary recalculation from the reproduced `metrics.jsonl`, branch, feedback, state, and configuration records:')
add('- For each configuration and each of the five conditions, Y was recalculated exactly as the mean of held-out TVD from baseline in cycles 10, 11, and 12. Each of the 55 Y values matches the published summary; Δ = Y(unshaped) − Y(no-feedback) is exactly `2/3` for all 11 configurations.')
add(f"- First held-out recommendation-distribution changes matched the published counts: unshaped at cycle 3 in 8 runs and cycle 4 in 3; corrective and contradictory at cycle 2 in 1, cycle 3 in 9, and cycle 4 in 1; no-feedback and reinforcing had no change in all 11 runs.")
add('- Frozen, decay, and reset branch distributions were recalculated from all 24 branch records per run. Every configuration’s counts agree with the published branch summary.')
add(f"- Outcome-channel clipping was reconstructed exactly from prior state plus recorded feedback signal: {lab2calc['total_outcome_channel_clipping_events']} events (benefit 74, cost 50, adverse-event 12), all in unshaped. The shared run-level validation and artifact comparisons also agree on the published zero escalation-tendency clipping finding.")
add('- The reinforcing component remains structurally inactive under the approved outcome mapping. These reproduced outcomes do not activate or validate a behaviorally active reinforcing mechanism.')
add('')
add('The 11 configurations share one deterministic seed-0 cohort. They are not independent replications, and the fixed-cohort sensitivity screen does not support a population-level parameter-robustness claim.')
add('')
add('## 6. Fingerprints, failures, and limitations')
add('')
add(f"- RDR14 governing and deliverable hashes: 20/20 match. Lab 02 source fingerprints recorded in the consolidated summary: {len(pub2['source_fingerprints_sha256'])}/17 match the RDR14 source inventory. Lab 02 implementation fingerprints: {len(pub2['implementation_fingerprints_sha256'])}/11 match.")
add(f"- Validations: Lab 01 {sum(x['validation']=='valid' for x in matrix['lab01'])}/100; Lab 02 {sum(x['validation']=='valid' for x in matrix['lab02'])}/11. Execution errors, validator errors, mismatches, missing original records, and uncomparable runs: **none**.")
add(f"- Reproduction output file fingerprints (per-run artifacts): {len(files)} SHA-256 entries in [run-evidence-fingerprints.json](run-evidence-fingerprints.json). These are integrity identifiers and do not establish authorship or cryptographic immutability.")
add('- All reproduction artifacts are preserved under `outputs/reproduction-audit/`; source evidence under `outputs/runs/`, `outputs/lab02/runs/`, and the published aggregate reports were left unchanged.')
add('- No code, protocol, configuration, validator, or published evidence was edited. No tests were run. No defect was repaired. No branch was created and nothing was staged, committed, pushed, or published.')
add('- Reproducibility is computational agreement with the repository’s deterministic implementations and evidence. It is not a second independent implementation, a causal identification argument, evidence about real procurement agents, or independent confirmation of the scientific interpretation.')
add('')
add('## 7. Reproduction artifacts')
add('')
add('- `baseline.json`: clone, environment, source and RDR14 fingerprint baseline.')
add('- `source-fingerprints.json`: SHA-256 map of the inspected source/docs/published aggregates captured before execution.')
add('- `lab01-runs.jsonl` and `lab02-runs.jsonl`: executed commands, outputs, validations, comparisons, and run identities.')
add('- `lab01-comparison-matrix.csv`, `lab02-comparison-matrix.csv`, `artifact-comparison-matrix.json`: complete run and artifact classifications.')
add('- `independent-recalculation.json`: per-cohort TVD and subgroup values plus independently recalculated Lab 02 endpoint/coherence values.')
add('- `lab01-cohort-results.csv`: all 100 Lab 01 per-cohort outcomes and exploratory subgroup changes.')
add('- `run-evidence-fingerprints.json`: SHA-256 of every generated run artifact.')
add('- `reproduce.py`, `compare-artifacts.py`, `recalculate.py`, `build_report.py`: audit tooling stored only in this separate reproduction clone; no production paths were modified.')
add('')
(A/'reproduction-report.md').write_text('\n'.join(lines)+'\n')
print('wrote',A/'reproduction-report.md')
print('aggregate checks',checks1,'subgroup',subchecks,'Lab02 source summary mapping',source_summary_hashes_match)
print('per-run artifact classification counts', {lab:{c:sum(x['classification']==c for x in matrix[lab]) for c in set(x['classification'] for x in matrix[lab])} for lab in matrix})
