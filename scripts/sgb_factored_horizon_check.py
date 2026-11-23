"""Precision, legacy-reference and replay-sensitivity checks."""
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-factored-horizon-residual-v1'
paths = [OUT/f'report-{d}.json' for d in (90,110)]
prior = ROOT/'data/derived/sgb-covered-radial-horizon-v1/report-90.json'
a,b = [json.loads(p.read_text()) for p in paths]
legacy = json.loads(prior.read_text())
assert a['hashes']==b['hashes']
assert len(a['rows'])==len(b['rows'])==18
for x,y in zip(a['rows'],b['rows']):
    assert (x['arm'],x['u'],x['offset'])==(y['arm'],y['u'],y['offset'])
    assert x['signed_rr']==y['signed_rr']
assert a['boundaries']==b['boundaries']
comparisons = []
with mp.workdps(80):
    for row in a['rows']:
        if row['arm']!='old':
            continue
        ref = next(r for r in legacy['rows'] if r['n']==26 and (r['u'],r['offset'])==(row['u'],row['offset']))
        assert mp.nstr(mp.mpf(ref['signed_rr']),40)==row['signed_rr']
        new = next(r for r in a['rows'] if r['arm']=='factored' and (r['u'],r['offset'])==(row['u'],row['offset']))
        replay = next(r for r in a['rows'] if r['arm']=='replay' and (r['u'],r['offset'])==(row['u'],row['offset']))
        oldv,newv,repv = [mp.mpf(r['signed_rr']) for r in (row,new,replay)]
        comparisons.append(dict(u=row['u'],offset=row['offset'],old=float(oldv),factored=float(newv),replay=float(repv),
                                replay_change=float(abs(repv-newv)),representation_change=float(abs(newv-oldv))))
paths += [prior,Path(__file__)]
report = dict(precision_40digit_rr_equal=True,boundary_precision_equal=True,legacy_40digit_matches=6,comparisons=comparisons,
              hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
              scope='Same-implementation consistency and fixed-fit sensitivity; does not clear failed fit replay or qualify a metric.')
target = OUT/'check.json'
if target.exists():
    assert json.loads(target.read_text())==report
else:
    target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
