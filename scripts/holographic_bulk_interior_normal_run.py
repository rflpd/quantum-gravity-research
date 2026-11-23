"""Finite-coordinate tests of the candidate interior normal-operator vertex."""
import json
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_interior_normal_transport import exact_operator,predicted


if __name__=='__main__':
    rows=[]
    for epsilon in (.08,.04,.02,.01):
        prediction=predicted(epsilon=epsilon)
        coarse=predicted(epsilon=epsilon,order=40)
        derivatives=[(exact_operator(step,epsilon=epsilon)[0]-exact_operator(-step,epsilon=epsilon)[0])/(2*step)
                     for step in (1e-4,1e-5)]
        base=exact_operator(0,epsilon=epsilon)[0]
        joint=[exact_operator(amp,epsilon=epsilon,joint=True)[0] for amp in (-.01,.01)]
        rows.append(dict(epsilon=epsilon,prediction=prediction,coarse_prediction=coarse,
                         derivatives=derivatives,relative_errors=[abs(v/prediction-1) for v in derivatives],
                         joint_max_error=max(abs(v-base) for v in joint)))
    gates=dict(variation=bool(max(max(r['relative_errors']) for r in rows)<1e-6),
               joint_covariance=bool(max(r['joint_max_error'] for r in rows)<1e-11),
               quadrature=bool(max(abs(r['coarse_prediction']/r['prediction']-1) for r in rows)<1e-10))
    paths=['scripts/holographic_bulk_interior_normal_transport.py','scripts/holographic_bulk_interior_normal_run.py',
           'scripts/holographic_bulk_collar_smear_transport.py',
           'tests/test_holographic_bulk_interior_normal_transport.py',
           'docs/holographic_bulk_interior_normal_transport_protocol_20261015.md']
    report=dict(runs=rows,gates=gates,provenance={p:sha(ROOT/p) for p in paths},
                scope='Candidate geodesic extension tested on geometry/off-shell fields; no actual-source Wick contraction')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-interior-normal-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Interior normal variation gate failed; retained')
