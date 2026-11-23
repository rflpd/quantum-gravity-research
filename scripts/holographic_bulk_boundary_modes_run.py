"""Matched mode production and explicitly bounded refinement gates."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_boundary_modes import calculate


def run(args):
    return calculate(*args)


if __name__=='__main__':
    out=ROOT/'data/derived/holographic-bulk-boundary-modes-v1'
    out.mkdir(parents=True,exist_ok=True)
    if (out/'report.json').exists():
        raise SystemExit('Existing report retained')
    Q=2*np.pi/10
    modes=((Q,0.),(0.,Q),(Q,Q))
    configs=((16,1537,10.,16,96),(24,1537,10.,16,96),(16,769,10.,16,96),
             (16,3075,20.,16,96),(16,1537,10.,24,144))
    tasks=[(*mode,*config) for config in configs for mode in modes]
    rows=[]
    with ProcessPoolExecutor(max_workers=3) as pool:
        for index,result in enumerate(pool.map(run,tasks)):
            with (out/f'case{index:02d}.json').open('x') as handle:
                json.dump(result,handle,indent=2,allow_nan=False)
                handle.write('\n')
            rows.append(result)
    comparisons=[]
    for c in range(1,len(configs)):
        changes=[]
        for m in range(3):
            base,current=rows[m],rows[3*c+m]
            trace=abs(current['identity_trace']-base['identity_trace'])/max(abs(base['identity_trace']),1e-12)
            force=np.linalg.norm(np.array(current['force_imag'])-base['force_imag'])/max(np.linalg.norm(base['force_imag']),1e-12)
            changes.append(dict(trace=float(trace),force=float(force)))
        comparisons.append(changes)
    gates={name:bool(max(max(row.values()) for row in changes)<1e-3)
           for name,changes in zip(('source','spatial','domain','quadrature'),comparisons)}
    paths=['scripts/holographic_bulk_boundary_modes.py','scripts/holographic_bulk_boundary_modes_run.py',
           'scripts/holographic_bulk_boundary_reconstruction.py','scripts/holographic_bulk_metric.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_radial_source_contraction.py',
           'tests/test_holographic_bulk_boundary_mode_kernels.py',
           'docs/holographic_bulk_boundary_modes_protocol_20261015.md']
    report=dict(configs=configs,runs=rows,comparisons=comparisons,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Three conditional nonzero boundary tensor modes; no zero-mode, full metric or entropy completion')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    with (out/'report.json').open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Mode refinement gate failed; retained')
