"""Frozen actual-source metric-pullback consistency experiment."""
import json
from concurrent.futures import ProcessPoolExecutor
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_direct_pullback import calculate


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs=list(pool.map(calculate,(257,769,1537)))
    residuals=[max(row['relative_balance'] for row in run['rows']) for run in runs]
    gates=dict(finest_balance=bool(residuals[-1]<1e-3),
               refinement_improves=bool(residuals[-1]<residuals[0]))
    paths=['scripts/holographic_bulk_direct_pullback.py','scripts/holographic_bulk_direct_pullback_run.py',
           'scripts/holographic_bulk_weak_vector_probes.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py']
    report=dict(runs=runs,max_balance=residuals,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Direct coordinate-kernel pullback with actual source; assumes covariant state/domain transport, not a new gravitational solution')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-direct-pullback-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Direct pullback gate failure retained')
