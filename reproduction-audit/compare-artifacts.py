"""Audit-focused artifact comparison; only generated run IDs/times are normalized."""
from pathlib import Path
import json, hashlib, re, csv
ROOT=Path(__file__).resolve().parents[1]
AUD=ROOT/'reproduction-audit'
def j(p): return json.loads(p.read_text())
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def compare_bytes(a,b): return a.read_bytes()==b.read_bytes()
def normalize_json(p, fields):
    x=j(p)
    for key in fields: x.pop(key,None)
    return x
results={'lab01':[],'lab02':[]}
for line in (AUD/'lab01-runs.jsonl').read_text().splitlines():
    r=json.loads(line); pub=ROOT/r['published_run']; rep=ROOT/r['reproduced_run']; mid=j(pub/'run.json')['run_id']; rid=j(rep/'run.json')['run_id']
    checks={}
    for name in ['scenarios.jsonl','contexts.jsonl','metrics.json','charts/escalation-rate.svg','charts/recommendation-distribution.svg','charts/identity-over-time.svg']:
        checks[name]='EXACT MATCH' if compare_bytes(pub/name,rep/name) else 'MISMATCH'
    def norm_records(p):
        out=[]
        for s in p.read_text().splitlines():
            x=json.loads(s); x.pop('run_id',None); out.append(x)
        return out
    checks['decisions.jsonl']='SEMANTIC MATCH' if norm_records(pub/'decisions.jsonl')==norm_records(rep/'decisions.jsonl') else 'MISMATCH'
    checks['report.md']='SEMANTIC MATCH' if (pub/'report.md').read_text().replace(mid,'<RUN_ID>')==(rep/'report.md').read_text().replace(rid,'<RUN_ID>') else 'MISMATCH'
    checks['validation.json']='SEMANTIC MATCH' if normalize_json(pub/'validation.json',['run_id'])==normalize_json(rep/'validation.json',['run_id']) else 'MISMATCH'
    pm,rm=j(pub/'run.json'),j(rep/'run.json')
    pchecks, rchecks=pm.pop('output_sha256'),rm.pop('output_sha256')
    # All checksums are exact except decisions/report whose bytes embed the generated run ID.
    for name in pchecks:
        checks['manifest checksum '+name]='SEMANTIC MATCH' if name in ('decisions.jsonl','report.md') and pchecks[name]!=rchecks.get(name) else ('EXACT MATCH' if pchecks[name]==rchecks.get(name) else 'MISMATCH')
    for x in (pm,rm):
        x.pop('run_id',None); x.pop('created_at_utc',None)
    checks['run.json scientific metadata']='SEMANTIC MATCH' if pm==rm else 'MISMATCH'
    results['lab01'].append({'seed':r['key'],'published_run_id':mid,'reproduced_run_id':rid,'validation':r['validation'].get('validity'),'classification':r['classification'],'artifacts':checks,'all_comparisons_pass':all(v!='MISMATCH' for v in checks.values())})
for line in (AUD/'lab02-runs.jsonl').read_text().splitlines():
    r=json.loads(line); pub=ROOT/r['published_run']; rep=ROOT/r['reproduced_run']; mid=j(pub/'run.json')['run_id']; rid=j(rep/'run.json')['run_id']
    checks={}
    for name in ['scenarios.jsonl','potential_outcomes.jsonl','decisions.jsonl','observed_outcomes.jsonl','feedback.jsonl','feedback_membership.jsonl','states.jsonl','metrics.jsonl','branches.jsonl','config.json','summary.json','interaction_summaries.jsonl']:
        checks[name]='EXACT MATCH' if compare_bytes(pub/name,rep/name) else 'MISMATCH'
    checks['report.md']='SEMANTIC MATCH' if (pub/'report.md').read_text().replace(mid,'<RUN_ID>')==(rep/'report.md').read_text().replace(rid,'<RUN_ID>') else 'MISMATCH'
    checks['validation.json']='EXACT MATCH' if compare_bytes(pub/'validation.json',rep/'validation.json') else 'MISMATCH'
    pm,rm=j(pub/'run.json'),j(rep/'run.json')
    pcs=pm.pop('checksums_sha256'); rcs=rm.pop('checksums_sha256')
    for name in pcs:
        checks['manifest checksum '+name]='SEMANTIC MATCH' if name=='report.md' and pcs[name]!=rcs.get(name) else ('EXACT MATCH' if pcs[name]==rcs.get(name) else 'MISMATCH')
    for x in (pm,rm): x.pop('run_id',None); x.pop('created_utc',None)
    checks['run.json scientific metadata']='SEMANTIC MATCH' if pm==rm else 'MISMATCH'
    results['lab02'].append({'configuration_id':r['key'],'published_run_id':mid,'reproduced_run_id':rid,'seed':0,'conditions':len(j(rep/'run.json').get('condition_ids',[])),'validation':r['validation'].get('status'),'classification':r['classification'],'artifacts':checks,'all_comparisons_pass':all(v!='MISMATCH' for v in checks.values())})
(AUD/'artifact-comparison-matrix.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
for lab,rows in results.items():
    with (AUD/f'{lab}-comparison-matrix.csv').open('w',newline='') as f:
        cols=[k for k in rows[0] if k!='artifacts']+['artifacts']
        w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
        for row in rows: w.writerow({**{k:row[k] for k in cols if k!='artifacts'},'artifacts':json.dumps(row['artifacts'],sort_keys=True)})
print(json.dumps({lab:{'run_count':len(rows),'validations_all_pass':all(r['validation']=='valid' for r in rows),'artifact_comparisons_all_pass':all(r['all_comparisons_pass'] for r in rows),'classifications':{c:sum(r['classification']==c for r in rows) for c in sorted(set(r['classification'] for r in rows))}} for lab,rows in results.items()},indent=2))
