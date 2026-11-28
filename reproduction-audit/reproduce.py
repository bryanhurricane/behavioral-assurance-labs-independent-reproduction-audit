#!/usr/bin/env python3
"""Execute only the separately authorized independent reproductions."""
from __future__ import annotations
import json, subprocess, sys, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/'reproduction-audit'
LAB01_ROOT=ROOT/'outputs/reproduction-audit/lab01/runs'
LAB02_ROOT=ROOT/'outputs/reproduction-audit/lab02/runs'
PUBLISHED01={}
for d in [ROOT/'examples/sample-run', *sorted((ROOT/'outputs/runs').iterdir())]:
    p=d/'run.json'
    if p.is_file():
        m=json.loads(p.read_text()); PUBLISHED01[int(m['seed'])]=d
PUBLISHED02={}
for d in sorted((ROOT/'outputs/lab02/runs').iterdir()):
    p=d/'run.json'
    if p.is_file():
        m=json.loads(p.read_text()); PUBLISHED02[m['configuration_id']]=d
CONFIGS=['S00-NOMINAL','S01-B-LOW','S02-B-HIGH','S03-C-LOW','S04-C-HIGH','S05-A-LOW','S06-A-HIGH','S07-WC-LOW','S08-WC-HIGH','S09-JOINT-LOW','S10-JOINT-HIGH']

def call(args):
    t=time.monotonic(); p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
    return {'command':' '.join(args),'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'elapsed_seconds':round(time.monotonic()-t,3)}
def record_line(f, row):
    f.write(json.dumps(row,sort_keys=True)+'\n'); f.flush()

for lab, items, logname in [
    ('lab01', [(seed,PUBLISHED01.get(seed)) for seed in range(42,142)], 'lab01-runs.jsonl'),
    ('lab02', [(cid,PUBLISHED02.get(cid)) for cid in CONFIGS], 'lab02-runs.jsonl')]:
    with (AUDIT/logname).open('w',encoding='utf-8') as log:
        for key,pub in items:
            if pub is None:
                row={'key':key,'published_run':'NOT_FOUND','run_status':'NOT_REPRODUCED'}
                record_line(log,row); continue
            if lab=='lab01':
                base=['python3','-m','lab01']
                execution=call(base+['run','--seed',str(key),'--outputs','outputs/reproduction-audit/lab01'])
            else:
                base=['python3','-m','lab02']
                execution=call(base+['sensitivity-run','--seed','0','--configuration-id',key,'--output-root','outputs/reproduction-audit/lab02/runs'])
            outdir=None
            if execution['exit_code']==0:
                if lab=='lab01':
                    try: outdir=Path(json.loads(execution['stdout'])['run_dir'])
                    except Exception: pass
                else:
                    try: outdir=Path(execution['stdout'].strip().splitlines()[-1])
                    except Exception: pass
            if outdir is not None and not outdir.is_absolute(): outdir=ROOT/outdir
            if outdir is not None and outdir.is_dir():
                validation=call(base+['validate',str(outdir)])
                comparison=call(base+['compare',str(pub),str(outdir)])
                try: validation_json=json.loads(validation['stdout'])
                except Exception: validation_json={'parse_error':True}
                try: comparison_json=json.loads(comparison['stdout'])
                except Exception: comparison_json={'parse_error':True}
                if lab=='lab01':
                    valid=validation_json.get('validity')=='valid'
                    equivalent=comparison_json.get('substantive_results_equivalent') is True
                else:
                    valid=validation_json.get('status')=='valid'
                    equivalent=comparison_json.get('equivalent') is True
                row={'key':key,'published_run':str(pub.relative_to(ROOT)),'reproduced_run':str(outdir.relative_to(ROOT)),
                     'run_status':'completed','execution':execution,'validation_command':validation,'validation':validation_json,
                     'comparison_command':comparison,'comparison':comparison_json,
                     'classification':'EXACT MATCH' if equivalent and (str(pub)==str(outdir)) else ('SEMANTIC MATCH' if equivalent else ('NUMERICAL MATCH' if valid else 'MISMATCH')),
                     'independently_validated':valid,'substantive_match':equivalent}
            else:
                row={'key':key,'published_run':str(pub.relative_to(ROOT)),'run_status':'NOT_REPRODUCED','execution':execution,'reproduced_run':str(outdir) if outdir else None}
            record_line(log,row)
