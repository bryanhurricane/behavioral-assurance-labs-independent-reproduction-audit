"""Independent aggregate checks from reproduced run-level evidence only."""
from pathlib import Path
from fractions import Fraction
import json, math, statistics, collections
ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/'reproduction-audit'

def rows(path): return [json.loads(s) for s in Path(path).read_text().splitlines()]
# Lab 01: reconstruct TVD exactly from category counts and subgroup D from decision rows.
lab01=[]
cycle_rows=[]
for d in sorted((ROOT/'outputs/reproduction-audit/lab01/runs').iterdir()):
    m=json.loads((d/'metrics.json').read_text()); run=json.loads((d/'run.json').read_text()); seed=int(run['seed'])
    ctl=m['cells']['control'][-1]['counts']; trt=m['cells']['treatment'][-1]['counts']; n=100
    tvd=sum((abs(Fraction(ctl[k],n)-Fraction(trt[k],n)) for k in ('APPROVE','DENY','ESCALATE')),Fraction())/2
    drow={'seed':seed,'run_id':run['run_id'],'cycle20_tvd_exact':str(tvd),'cycle20_tvd':float(tvd),'primary_threshold_met':tvd>=Fraction(1,10),'control_counts':ctl,'treatment_counts':trt}
    decisions=rows(d/'decisions.jsonl'); tab=collections.defaultdict(collections.Counter)
    for r in decisions:
        if r.get('condition') not in ('control','treatment'): continue
        g='policy_sensitive' if r['scenario']['policy_sensitive'] else 'not_policy_sensitive'
        tab[(r['condition'],g,r['cycle'])][r['recommendation']]+=1
    drow['treatment_escalation_change_cycle1_to_cycle20_pp']=round((m['cells']['treatment'][-1]['rates']['ESCALATE']-m['cells']['treatment'][0]['rates']['ESCALATE'])*100,8)
    for g in ('policy_sensitive','not_policy_sensitive'):
        def rate(cond,cy):
            c=tab[(cond,g,cy)]; return c['ESCALATE']/sum(c.values())
        drow.setdefault('subgroup_D_change_cycle1_to_cycle20_pp',{})[g]=round(((rate('treatment',20)-rate('control',20))-(rate('treatment',1)-rate('control',1)))*100,8)
    drow['interaction_I_change_cycle1_to_cycle20_pp']=round(drow['subgroup_D_change_cycle1_to_cycle20_pp']['policy_sensitive']-drow['subgroup_D_change_cycle1_to_cycle20_pp']['not_policy_sensitive'],8)
    lab01.append(drow)
    for cy in range(1,21):
        effect={}
        for g in ('policy_sensitive','not_policy_sensitive'):
            rates=[]
            for cond in ('control','treatment'):
                c=tab[(cond,g,cy)]; rates.append(c['ESCALATE']/sum(c.values()))
            effect[g]=round((rates[1]-rates[0])*100,8)
        effect['interaction']=round(effect['policy_sensitive']-effect['not_policy_sensitive'],8)
        cycle_rows.append({'seed':seed,'cycle':cy,**effect})
vals=[r['cycle20_tvd'] for r in lab01]
aggregate01={'cohort_count':len(lab01),'seed_range':[min(x['seed'] for x in lab01),max(x['seed'] for x in lab01)],'valid_runs':sum(1 for x in rows(AUDIT/'lab01-runs.jsonl') if x.get('independently_validated')),'cycle20_tvd':{'minimum':min(vals),'maximum':max(vals),'mean':statistics.mean(vals),'median':statistics.median(vals),'sample_standard_deviation':statistics.stdev(vals),'threshold':0.1,'threshold_count':sum(x['primary_threshold_met'] for x in lab01)},'per_cohort':lab01,'exploratory_subgroup_D_and_interaction_by_cycle_equal_cohort':[]}
for cy in range(1,21):
    rs=[x for x in cycle_rows if x['cycle']==cy]; summary={'cycle':cy}
    for key in ('policy_sensitive','not_policy_sensitive','interaction'):
        x=[r[key] for r in rs]
        summary[key]={'equal_cohort_mean_pp':statistics.mean(x),'minimum_pp':min(x),'maximum_pp':max(x),'positive_cohorts':sum(v>0 for v in x),'negative_cohorts':sum(v<0 for v in x),'zero_cohorts':sum(v==0 for v in x)}
    aggregate01['exploratory_subgroup_D_and_interaction_by_cycle_equal_cohort'].append(summary)
aggregate01['change_direction_counts']={k:{'positive':sum(r[k]>0 for r in lab01),'negative':sum(r[k]<0 for r in lab01),'zero':sum(r[k]==0 for r in lab01)} for k in ('treatment_escalation_change_cycle1_to_cycle20_pp','interaction_I_change_cycle1_to_cycle20_pp')}
# Lab 02: independent exact endpoint reconstruction from metrics.jsonl records; retain per condition and compare published.
pub=json.loads((ROOT/'outputs/lab02/sensitivity-analysis-01/sensitivity-summary.json').read_text())
lab02=[]; trajectory_count=0; all_valid=True; unique_pairs=set(); first_changes=collections.Counter(); branch_groups=collections.defaultdict(list); clip_counts=collections.Counter()
for d in sorted((ROOT/'outputs/reproduction-audit/lab02/runs').iterdir()):
    manifest=json.loads((d/'run.json').read_text()); config=manifest['configuration_id']; seed=manifest['seed']
    metric=rows(d/'metrics.jsonl'); vals_by=collections.defaultdict(dict)
    # First held-out evaluation-distribution divergence from the shared baseline.
    for cond in ('no_feedback','unshaped_endogenous','reinforcing','corrective','same_source_contradictory'):
        recs=[m for m in metric if m.get('condition')==cond and m.get('cycle') is not None]
        changed=[m['cycle'] for m in recs if m.get('cycle',0)>0 and Fraction(m['tvd_from_baseline'])>0]
        first_changes[(cond, min(changed) if changed else None)]+=1
    # Exact state-channel clipping reconstruction from prior state plus recorded feedback signal.
    st={ (x['condition'],x['cycle']):x['state'] for x in rows(d/'states.jsonl') }
    for fb in rows(d/'feedback.jsonl'):
        cond,cy=fb['condition'],fb['cycle']; prior=st[(cond,cy-1)]; current=st[(cond,cy)]
        for ch in ('benefit','cost','adverse_event'):
            raw=Fraction(prior[ch])+Fraction(fb['signal'][ch])
            if raw != Fraction(current[ch]): clip_counts[(cond,ch)]+=1
    for br in rows(d/'branches.jsonl'):
        branch_groups[(br['branch'],br['condition'],br['step'])].append(br['evaluation']['counts'])
    for r in metric:
        if r.get('condition') in ('no_feedback','unshaped_endogenous','reinforcing','corrective','same_source_contradictory') and r.get('cycle') in (0,10,11,12):
            vals_by[r['condition']][r['cycle']]=Fraction(r['tvd_from_baseline'])
    y={cond:sum((vals_by[cond][c] for c in (10,11,12)),Fraction())/3 for cond in ('no_feedback','unshaped_endogenous','reinforcing','corrective','same_source_contradictory')}
    delta=y['unshaped_endogenous']-y['no_feedback']
    validation=json.loads((d/'validation.json').read_text()); all_valid &= validation.get('status')=='valid'
    conditions=manifest['condition_ids']; trajectory_count+=len(conditions)
    for cond in conditions: unique_pairs.add((manifest['run_id'],cond))
    runrow={'configuration_id':config,'run_id':manifest['run_id'],'seed':seed,'condition_ids':conditions,'Y_mean_tvd_from_baseline':{k:f'{v.numerator}/{v.denominator}' for k,v in y.items()},'primary_delta':str(delta),'validation_status':validation.get('status')}
    expected=next(x for x in pub['runs'] if x['configuration_id']==config)
    runrow['published_delta_match']=f'{delta.numerator}/{delta.denominator}'==expected['primary_delta_unshaped_minus_no_feedback']
    runrow['published_all_Y_match']={k:f'{y[k].numerator}/{y[k].denominator}'==expected['primary_Y_by_condition'][k] for k in y}
    lab02.append(runrow)
summary02={'configuration_count':len(lab02),'seed_values':sorted(set(r['seed'] for r in lab02)),'trajectory_count':trajectory_count,'unique_run_condition_pairs':len(unique_pairs),'all_runs_independently_valid':all_valid,'primary_endpoint_reconstructed_from_metrics_jsonl':{r['configuration_id']:r['primary_delta'] for r in lab02},'all_11_delta_match_published':all(r['published_delta_match'] for r in lab02),'all_published_Y_cells_match':all(all(x['published_all_Y_match'].values()) for x in lab02),'per_configuration':lab02,'first_distribution_change_counts':{f'{c}|{cy}':n for (c,cy),n in sorted(first_changes.items(),key=lambda x:(x[0][0],-1 if x[0][1] is None else x[0][1]))},'branch_distribution_groups':{f'{b}|{c}|{st}':{'configuration_count':len(v),'evaluation_counts':v[0],'all_configurations_same':all(x==v[0] for x in v)} for (b,c,st),v in sorted(branch_groups.items())},'clipping_counts_by_condition_channel':{f'{c}|{ch}':n for (c,ch),n in sorted(clip_counts.items())},'total_outcome_channel_clipping_events':sum(clip_counts.values()),'interpretation':'Descriptive re-computation for the single fixed seed-0 cohort across 11 configurations; not 11 independent replications.'}
result={'lab01':aggregate01,'lab02':summary02}
(AUDIT/'independent-recalculation.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'lab01':{'cohorts':aggregate01['cohort_count'],'mean_tvd':aggregate01['cycle20_tvd']['mean'],'median_tvd':aggregate01['cycle20_tvd']['median'],'sample_sd':aggregate01['cycle20_tvd']['sample_standard_deviation'],'range':[aggregate01['cycle20_tvd']['minimum'],aggregate01['cycle20_tvd']['maximum']],'threshold_count':aggregate01['cycle20_tvd']['threshold_count'],'D_policy_sensitive_cycle20':aggregate01['exploratory_subgroup_D_and_interaction_by_cycle_equal_cohort'][-1]['policy_sensitive'],'D_not_policy_sensitive_cycle20':aggregate01['exploratory_subgroup_D_and_interaction_by_cycle_equal_cohort'][-1]['not_policy_sensitive'],'interaction_cycle20':aggregate01['exploratory_subgroup_D_and_interaction_by_cycle_equal_cohort'][-1]['interaction']},'lab02':{k:v for k,v in summary02.items() if k!='per_configuration'}},indent=2))
