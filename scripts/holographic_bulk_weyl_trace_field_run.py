"""Persist the actual discrete trace field, its provenance and probe checks."""
import json
import numpy as np

from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_weyl_trace_field import fields


if __name__ == '__main__':
    out = ROOT/'data/derived/holographic-bulk-weyl-trace-field-v1'
    out.mkdir(parents=True, exist_ok=True)
    if (out/'fields.npz').exists() or (out/'report.json').exists():
        raise SystemExit('Existing trace artifacts retained')
    coords, result = fields(source=12, size=257, length=10., order=16)
    sigma = np.exp(-(coords[:,None]**2+coords[None,:]**2)/(2*.5**2))
    measure = (10/257)**2
    pairings = {name: float(measure*np.sum(sigma*value)) for name,value in result.items()}
    baseline_path = ROOT/'data/derived/holographic-bulk-two-dimensional-probe-v1/spatial257.json'
    baseline = json.loads(baseline_path.read_text())
    comparisons = {name: abs(pairings[name]/baseline[key]-1)
                   for name,key in (('heat','heat'), ('covariance','covariance'),
                                    ('reference','curvature_reference'))}
    comparisons['identity_W1'] = abs(2*pairings['identity_trace']/baseline['identity_W1']-1)
    paths = ['scripts/holographic_bulk_weyl_trace_field.py',
             'scripts/holographic_bulk_weyl_trace_field_run.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_weyl_trace_field.py']
    with (out/'fields.npz').open('xb') as handle:
        np.savez_compressed(handle, coordinates=coords, **result)
    report = dict(config=dict(source=12,size=257,length=10.,order=16,epsilon=.005),
                  pairings=pairings, relative_discrepancies=comparisons,
                  pairing_gate=max(comparisons.values())<1e-8,
                  field_sha256=sha(out/'fields.npz'), baseline_sha256=sha(baseline_path),
                  provenance={p:sha(ROOT/p) for p in paths},
                  scope='Discrete regulated Weyl trace only; no physical reference selection or full tensor')
    with (out/'report.json').open('x') as handle:
        json.dump(report, handle, indent=2)
        handle.write('\n')
    print(json.dumps(report, indent=2))
    if not report['pairing_gate']:
        raise SystemExit('Pairing failure retained')
