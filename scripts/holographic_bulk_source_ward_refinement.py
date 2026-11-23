"""Resolve source-gradient quadrature and cap-gradient sampling separately."""
import json
from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_source_ward_diagnostic import diagnostic


if __name__=='__main__':
    rows=[diagnostic(s,n) for s,n in ((32,769),(48,513),(48,769),(48,1025))]
    fine, previous=rows[-1],rows[-2]
    mismatch=abs(fine['quadrature_total']/fine['cartesian_total']-1)
    changes={key:abs(fine[key]/previous[key]-1)
             for key in ('source_term','mask_term','quadrature_total','cartesian_total')}
    gates=dict(mixed_source=bool(mismatch<1e-3),spatial_components=bool(max(changes.values())<1e-3))
    paths=['scripts/holographic_bulk_source_ward_refinement.py',
           'scripts/holographic_bulk_source_ward_diagnostic.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_source_density.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    report=dict(runs=rows,finest_pairing_discrepancy=mismatch,
                finest_spatial_changes=changes,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='One weak y-vector source pairing; not complete Ward or tensor validation')
    out=ROOT/'data/derived/holographic-bulk-source-ward-refinement-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        json.dump(report,handle,indent=2)
        handle.write('\n')
    print(json.dumps(report,indent=2))
    if not all(gates.values()):
        raise SystemExit('Refinement evidence retained; at least one gate failed')
