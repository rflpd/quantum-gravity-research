"""Stable log-source derivative supplement; failed ratio-based reports retained."""
import json
import numpy as np
from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_metric import source_grid
from holographic_bulk_source_functional_derivatives import source_derivative
from holographic_bulk_source_ward_diagnostic import diagnostic


def log_gradient(x,y):
    rp,rm=x*x+(y+1)**2,x*x+(y-1)**2
    s=.5*np.log(rm/rp)-.5
    if np.any((s<=0)|(s>=2)):
        raise ValueError('Log derivative is defined only inside source support')
    slope=-1+s**-2-(2-s)**-2
    return (x/rp+x/rm+slope*(-x/rp+x/rm),
            (y+1)/rp+(y-1)/rm+slope*(-(y+1)/rp+(y-1)/rm))


def stable_diagnostic(source,size):
    # Retain the frozen Cartesian/mask calculation; replace its underflowing J'/J.
    with np.errstate(invalid='ignore',divide='ignore'):
        row=diagnostic(source,size)
    row['old_ratio_finite']=bool(np.isfinite(row['source_term']))
    bx,by,w=source_grid(source,2*source)
    score=log_gradient(bx,by)[1]
    point=source_derivative(by,size,10.)
    v=by*np.exp(-by*by/(2*.5**2))
    row['source_term']=float(2*np.sum(w*point*v*score))
    row['quadrature_total']=row['source_term']+row['mask_term']
    return row


if __name__=='__main__':
    rows=[stable_diagnostic(s,n) for s,n in ((48,769),(48,1025),(48,1537),(32,1537))]
    fine,previous=rows[2],rows[1]
    changes={key:abs(fine[key]/previous[key]-1)
             for key in ('source_term','mask_term','quadrature_total','cartesian_total')}
    source_changes={key:abs(rows[3][key]/fine[key]-1) for key in ('source_term','mask_term')}
    mismatch=abs(fine['quadrature_total']/fine['cartesian_total']-1)
    gates=dict(mixed_source=bool(mismatch<1e-3),spatial_components=bool(max(changes.values())<1e-3),
               source_components=bool(max(source_changes.values())<1e-3))
    paths=['scripts/holographic_bulk_source_ward_stable.py',
           'scripts/holographic_bulk_source_ward_diagnostic.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_source_density.py',
           'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py']
    report=dict(runs=rows,spatial_changes=changes,source_changes=source_changes,
                pairing_discrepancy=mismatch,gates=gates,
                provenance={p:sha(ROOT/p) for p in paths},
                scope='One weak y-vector pairing, log-source derivative evaluated without underflow ratio')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-source-ward-stable-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not all(gates.values()):
        raise SystemExit('Stable refinement gate failed; evidence retained')
