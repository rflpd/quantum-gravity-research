"""Independent zero-mode data and directional small-q comparisons."""
import json
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_uniform_boundary_tensor import calculate,exact
from holographic_bulk_boundary_modes import calculate as mode


def small(args):
    return mode(*args,source=16,size=1537)


if __name__=='__main__':
    uniforms=[calculate(),calculate(source=24),calculate(size=3075,length=20.)]
    base=np.array(uniforms[0]['tensor'])
    norm=np.linalg.norm(base)
    refinements=[float(np.linalg.norm(np.array(r['tensor'])-base)/norm) for r in uniforms[1:]]
    step=1e-5
    fd=[(exact(step,0)-exact(-step,0))/(2*step),
        (exact(0,step)-exact(0,-step))/(2*step)]
    fd_error=float(np.linalg.norm(np.array(fd)-2*np.diag(base))/np.linalg.norm(2*np.diag(base)))
    vectors=[(r,0.) for r in (.01,.001)]+[(0.,r) for r in (.01,.001)]+[(r/np.sqrt(2),r/np.sqrt(2)) for r in (.01,.001)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        modes=list(pool.map(small,vectors))
    errors=[float(np.linalg.norm(np.array(row['tensor_identity'])-base)/norm) for row in modes]
    gates=dict(uniform_refinement=bool(max(refinements)<1e-3),finite_metric=bool(fd_error<1e-7),
               x_scaling=bool(uniforms[0]['x_scaling_relative']<1e-8),
               directional_limit=bool(max(errors[i] for i in (1,3,5))<1e-3))
    paths=['scripts/holographic_bulk_uniform_boundary_tensor.py','scripts/holographic_bulk_uniform_tensor_run.py',
           'scripts/holographic_bulk_boundary_modes.py','scripts/holographic_bulk_boundary_reconstruction.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
           'scripts/holographic_bulk_radial_source_contraction.py','scripts/holographic_bulk_source_functional_derivatives.py',
           'tests/test_holographic_bulk_uniform_boundary_tensor.py',
           'docs/holographic_bulk_uniform_tensor_protocol_20261015.md']
    result=dict(uniforms=uniforms,uniform_refinements=refinements,finite_metric=fd,
                finite_metric_relative=fd_error,modes=modes,directional_errors=errors,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Constant tensor for declared regulated scheme and sampled directional limit, not global infrared or bulk control')
    payload=json.dumps(result,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-uniform-tensor-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Uniform/infrared gate failed; retained')
