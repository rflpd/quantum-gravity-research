"""Preserve fixed-flat source derivatives and conditional Ward-force data."""
import json
import numpy as np
from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_metric import source_grid
from holographic_bulk_source_functional_derivatives import calculate, source_derivative


if __name__ == '__main__':
    out = ROOT/'data/derived/holographic-bulk-source-functional-v1'
    out.mkdir(parents=True, exist_ok=True)
    if (out/'report.json').exists() or (out/'fields.npz').exists():
        raise SystemExit('Existing artifacts retained')
    z, result, W = calculate()
    _, by, weights = source_grid(12,24)
    euler = float(weights@source_derivative(by,257,10.))
    d = 10/257
    force_integrals = [float(np.sum(result[key])*d*d) for key in ('force_x','force_y')]
    force_l1 = float(d*d*np.sum(np.hypot(result['force_x'],result['force_y'])))
    relative = abs(euler/W-1)
    balance = max(abs(v) for v in force_integrals)/force_l1
    paths = ['scripts/holographic_bulk_source_functional_derivatives.py',
             'scripts/holographic_bulk_source_functional_run.py',
             'scripts/holographic_bulk_source_density.py',
             'scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'tests/test_holographic_bulk_source_functional_derivatives.py']
    with (out/'fields.npz').open('xb') as handle:
        np.savez_compressed(handle, coordinates=z, **result)
    report = dict(config=dict(source=12,size=257,length=10.,epsilon=.005,ell=.16),
                  ket_W=W, ket_source_euler=euler, euler_relative=float(relative),
                  force_integrals=force_integrals, force_l1=force_l1,
                  relative_integrated_balance=float(balance),
                  gates=dict(euler=bool(relative<1e-10),symmetry_balance=bool(balance<1e-10)),
                  provenance={p:sha(ROOT/p) for p in paths},field_sha256=sha(out/'fields.npz'),
                  scope='Fixed-flat source derivatives; integrated balance is symmetry-controlled, not an independent local Ward test')
    with (out/'report.json').open('x') as handle:
        json.dump(report,handle,indent=2)
        handle.write('\n')
    print(json.dumps(report,indent=2))
    if not all(report['gates'].values()):
        raise SystemExit('Source functional gate failed; evidence retained')
