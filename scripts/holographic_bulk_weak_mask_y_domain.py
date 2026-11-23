"""Isolated y-image audit with exactly fixed interior grid and continuous kx."""
import json
import numpy as np
from scipy.fft import fft,ifft,fftfreq
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_weak_vector_probes import bump,effective
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_metric import source_grid


def calculate(size,source=48):
    d=10/1537
    L=d*size
    y=(np.arange(size)-size/2)*d
    q=2*np.pi*fftfreq(size,d)
    vector=y*bump(y)[0]*mask_gradient(y)
    bx,by,w=source_grid(source,2*source)
    transfers=(2*np.pi/10,4*np.pi/10)
    multipliers=[effective(q,Q) for Q in transfers]
    totals=np.zeros(2)
    for start in range(0,len(w),128):
        sl=slice(start,start+128)
        G=ifft(np.exp(-1j*(by[sl,None]+L/2)*q)*np.exp(-.16**2*q*q/2),axis=1).real/d
        fh=fft(cap_filter(y)*G,axis=1)
        for index,(Q,multiplier) in enumerate(zip(transfers,multipliers)):
            shifted=ifft(multiplier*fh,axis=1).real
            totals[index]+=-2*np.sqrt(2)*d*np.sum(w[sl,None]*np.cos(Q*bx[sl,None])*G*shifted*vector)
    return dict(size=size,length=L,spacing=d,source=source,transfers=list(transfers),mask=totals.tolist())


if __name__=='__main__':
    rows=[calculate(n) for n in (1537,3075,4611)]
    changes=[max(abs(a/b-1) for a,b in zip(rows[i]['mask'],rows[i+1]['mask'])) for i in range(2)]
    paths=['scripts/holographic_bulk_weak_mask_y_domain.py',
           'scripts/holographic_bulk_weak_vector_probes.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py',
           'scripts/holographic_bulk_radial_source_contraction.py']
    report=dict(runs=rows,successive_changes=changes,finest_gate=bool(changes[-1]<1e-3),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Two mixed mask pairings, fixed dy and interior nodes; not full Ward tensor control')
    payload=json.dumps(report,indent=2,allow_nan=False)+'\n'
    out=ROOT/'data/derived/holographic-bulk-weak-mask-y-domain-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        handle.write(payload)
    print(payload)
    if not report['finest_gate']:
        raise SystemExit('Y-domain refinement failed; retained')
