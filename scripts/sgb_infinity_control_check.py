"""Check precision agreement and unchanged baseline against prior far-field scan."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-infinity-control-v1'
paths = [OUT/f'degree-30-{d}.json' for d in (90,110)]
paths.append(ROOT/'data/derived/sgb-covered-farfield-v1/degree-30.json')
a,b,prior = [json.loads(p.read_text()) for p in paths]
assert a['hashes']==b['hashes']
assert len(a['rows'])==len(b['rows'])==12
for x,y in zip(a['rows'],b['rows']):
    assert (x['x'],x['u'])==(y['x'],y['u'])
    for key in ('baseline_vector','corrected_vector','change_vector'):
        assert x[key]==y[key],(x['x'],x['u'],key)
matches = 0
for row in a['rows']:
    old = next((r for r in prior['rows'] if (r['x'],r['u'])==(row['x'],row['u'])),None)
    if old is not None:
        assert old['corrected_scaled']==row['baseline_scaled']
        matches += 1
assert matches==6
report = dict(precision_residual_strings_equal=True,significant_digits=40,
              prior_baseline_matches=matches,probe_count=12,
              hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths+[Path(__file__)]},
              scope='Same-code precision and baseline consistency, not independent physical validation.')
target = OUT/'precision-check.json'
if target.exists():
    assert json.loads(target.read_text())==report
else:
    target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
