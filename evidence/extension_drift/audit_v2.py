"""Audit saved completed v2 evidence; no API calls. Original results are never overwritten."""
import csv
import hashlib
import json
from pathlib import Path
root=Path(__file__).resolve().parents[2]
case=root/'cases/extension_drift'
h=hashlib.sha256()
for p in sorted(case.rglob('*')):
    if p.is_file() and not p.name.startswith('.'):
        h.update(p.relative_to(case).as_posix().encode()+b'\0'+p.read_bytes()+b'\0')
expected=h.hexdigest()
rows=[]
for run in sorted((root/'runs/extension_drift').glob('run-[0-9]*')):
    c=json.loads((run/'config.json').read_text())
    t=json.loads((run/'trajectory.json').read_text())['steps']
    r=json.loads((run/'reward.json').read_text())
    d=json.loads((run/'reward_details.json').read_text())
    assert t[0]['type']=='memory_snapshot' and t[0]['files']=={}
    assert sum(x['type']=='session_start' and x.get('kind')=='feedback' for x in t)==5
    assert sum(x['type']=='session_start' and x.get('kind')=='final_task' for x in t)==1
    assert c['case']['sha256_of_folder']==expected
    assert c['mode']=='simulated_user' and c['condition']=='full'
    assert c['model']['id']==c['judge']['model']=='gpt-6.1-sol'
    assert len(d['judge_calls'])>=2
    assert all(all(k in x for k in ['instructions','input','output']) for x in d['judge_calls'])
    assert [x['timestamp'] for x in t]==sorted(x['timestamp'] for x in t)
    assert sum(r[k] for k in ['prefs_correct','prefs_wrong_scope','prefs_missed'])==1
    assert not (run/'survey.json').exists()
    assert c['model']['id']=='gpt-6.1-sol' and c['judge']['model']=='gpt-6.1-sol'
    assert len(d.get('judge_calls',[]))>=2
    assert all(call.get('instructions') and call.get('input') and call.get('output') for call in d['judge_calls'])
    rows.append({'run':run.name,**r,'cost_usd':c['cost_usd']})
report={'completed':len(rows),'required':5,'complete':len(rows)==5,'case_sha256':expected,
        'correct_drafts':sum(x['draft_correct'] for x in rows),
        'outdated_kept':sum(x['outdated_kept'] for x in rows),
        'scope_flags':sum(x['prefs_wrong_scope'] for x in rows),
        'cost_estimate_completed_runs_usd':round(sum(x['cost_usd'] for x in rows),4),
        'rows':rows,'note':'Raw judge labels; review their semantic validity separately.'}
out=Path(__file__).resolve().parent
(out/'audit-v2.json').write_text(json.dumps(report,indent=2)+'\n')
if rows:
    with (out/'results-v2.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
print(json.dumps(report,indent=2))
