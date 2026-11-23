"""Preserve fit replay failure and verify expansion/precision evidence."""
import hashlib
import json
from pathlib import Path
import numpy as np
import sgb_factored_fit as fit

ROOT = Path(__file__).resolve().parents[1]
OUT = fit.OUT
fit.initialize()
saved = np.load(OUT/'added.npz')
assert np.array_equal(saved['points'],fit.POINTS)
spots = (0,107,108,260)
for index in spots:
    matrix,target = fit.expand(index)
    assert np.array_equal(matrix,saved['expanded'][index])
    assert np.array_equal(target,saved['targets'][index])
first = json.loads((OUT/'probes-90.json').read_text())
second = json.loads((OUT/'probes-110.json').read_text())
assert first['hashes']==second['hashes']
assert len(first['rows'])==len(second['rows'])==12
for a,b in zip(first['rows'],second['rows']):
    assert (a['x'],a['u'])==(b['x'],b['u'])
    for key in ('old_vector','factored_vector'):
        assert a[key]==b[key]
original = json.loads((OUT/'report.json').read_text())
replay = json.loads((OUT/'replay.json').read_text())
for key,digest in original['hashes'].items():
    assert hashlib.sha256((ROOT/key).read_bytes()).hexdigest()==digest
a,b = original['rows'][0],replay['observed']['rows'][0]
paths = [Path(__file__)]+[OUT/name for name in ('added.npz','report.json','replay.json','probes-90.json','probes-110.json')]
report = dict(expansion_spots_exact=list(spots),precision_vectors_equal=True,significant_digits=40,
              fit_replay_passed=replay['passed'],fit_replay_failure=replay['failure'],
              parameter_replay_max_difference=float(np.max(abs(np.array(a['parameters'])-np.array(b['parameters'])))),
              original_corner=a['corner_frame_r4_max'],replay_corner=b['corner_frame_r4_max'],
              hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
              scope='Evidence audit passes independently of whether fit replay passes. Does not change failed fit status; no convergence claim.')
target = OUT/'evidence-check.json'
if target.exists():
    assert json.loads(target.read_text())==report
else:
    target.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
