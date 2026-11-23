"""Run and preserve weak x/y probe consistency and refinement comparisons."""
import json
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_weak_vector_probes import calculate


if __name__=='__main__':
    configs=((32,769,96),(48,769,96),(48,1025,96),(48,1537,96),(48,1537,144))
    runs=[calculate(*config) for config in configs]
    fine=runs[-1]['rows']
    consistency=max(abs(r[a]/r[b]-1) for r in fine
                    for a,b in (('x_score','x_ibp'),('y_score','y_ibp')))
    keys=('x_ibp','y_ibp','mask','y_total_ibp')
    def change(a,b):
        return max(abs(x[k]/y[k]-1) for x,y in zip(runs[a]['rows'],runs[b]['rows']) for k in keys)
    differences=dict(source=change(0,1),spatial=change(2,3),transverse=change(3,4))
    gates={k:bool(v<1e-3) for k,v in differences.items()}
    gates['source_ibp']=bool(consistency<1e-3)
    paths=['scripts/holographic_bulk_weak_vector_probes.py','scripts/holographic_bulk_weak_vector_probe_run.py',
           'tests/test_holographic_bulk_weak_vector_probes.py','scripts/holographic_bulk_source_ward_stable.py',
           'scripts/holographic_bulk_source_functional_derivatives.py','scripts/holographic_bulk_heat_preparation.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_radial_source_contraction.py']
    result=dict(runs=runs,source_ibp_discrepancy=consistency,refinements=differences,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Four weak vector probes; no full tensor or independent metric Ward claim')
    payload=json.dumps(result,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-weak-vector-probes-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Weak vector gate failure retained')
