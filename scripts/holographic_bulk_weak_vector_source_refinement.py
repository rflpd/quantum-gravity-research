"""Higher source order after compact-vector source-convergence failure."""
import json
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_weak_vector_probes import calculate


if __name__=='__main__':
    runs=[calculate(s,769,96) for s in (64,96)]
    keys=('x_score','x_ibp','y_score','y_ibp','mask','y_total_ibp')
    changes={k:max(abs(a[k]/b[k]-1) for a,b in zip(runs[0]['rows'],runs[1]['rows'])) for k in keys}
    consistency=max(abs(r[a]/r[b]-1) for r in runs[-1]['rows']
                    for a,b in (('x_score','x_ibp'),('y_score','y_ibp')))
    gates=dict(source=bool(max(changes.values())<1e-3),source_ibp=bool(consistency<1e-3))
    paths=['scripts/holographic_bulk_weak_vector_source_refinement.py',
           'scripts/holographic_bulk_weak_vector_probes.py',
           'scripts/holographic_bulk_source_ward_stable.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_heat_preparation.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_radial_source_contraction.py']
    report=dict(runs=runs,relative_changes=changes,source_ibp_discrepancy=consistency,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Higher source order atgrid769; must not erase separate mask-resolution requirement')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-weak-vector-source-refinement-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Source refinement failed; retained')
