"""Separate periodic mask algebra from continuous-transverse domain error."""
import json
import numpy as np
from scipy.fft import fft,ifft,fft2,ifft2,fftfreq
from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_weak_vector_probes import bump,effective
from holographic_bulk_source_functional_derivatives import mask_gradient
from holographic_bulk_heat_preparation import cap_filter
from holographic_bulk_metric import source_grid


def audit(n,L):
    d=L/n
    z=np.arange(n)*d-L/2
    q=2*np.pi*fftfreq(n,d)
    p=np.hypot(q[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    bx,by,w=source_grid(3,6)
    Q=2*np.pi/10
    yvector=z*bump(z)[0]*mask_gradient(z)
    direction=np.cos(Q*z[:,None])*yvector[None,:]
    direct=0.
    step=1e-4
    for b,y,weight in zip(bx,by,w):
        phases=np.exp(-1j*((b+L/2)*q[:,None]+(y+L/2)*q[None,:]))
        G=ifft2(phases*np.exp(-.16**2*p*p/2)).real/d**2
        values=[]
        for amp in (step,-step):
            f=(cap_filter(z)[None,:]+amp*direction)*G
            values.append(-2*d*d*weight*np.sum(f*ifft2(C*fft2(f)).real)/np.sqrt(2))
        direct+=(values[0]-values[1])/(2*step)
    Gy=ifft(np.exp(-1j*(by[:,None]+L/2)*q)*np.exp(-.16**2*q*q/2),axis=1).real/d
    fh=fft(cap_filter(z)*Gy,axis=1)
    def pair(multiplier):
        shifted=ifft(multiplier*fh,axis=1).real
        return float(-2*np.sqrt(2)*d*np.sum(w[:,None]*np.cos(Q*bx)[:,None]*Gy*shifted*yvector))
    periodic=pair(np.exp(-.16**2/2*(q*q+(q+Q)**2))@C/L)
    continuous=pair(effective(q,Q))
    return dict(size=n,length=L,transfer=Q,direct=float(direct),periodic=periodic,
                continuous=continuous,periodic_discrepancy=abs(periodic/direct-1),
                domain_discrepancy=abs(continuous/direct-1))


if __name__=='__main__':
    rows=[audit(n,L) for n,L in ((257,10.),(513,20.),(769,30.))]
    gates=dict(periodic_algebra=bool(max(r['periodic_discrepancy'] for r in rows)<1e-6),
               finest_domain=bool(rows[-1]['domain_discrepancy']<1e-3))
    paths=['scripts/holographic_bulk_weak_mask_domain_audit.py',
           'scripts/holographic_bulk_weak_vector_probes.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_heat_preparation.py','scripts/holographic_bulk_metric.py',
           'scripts/holographic_bulk_radial_source_contraction.py']
    report=dict(runs=rows,gates=gates,provenance={p:sha(ROOT/p) for p in paths},
                scope='Matched mask algebra and transverse-domain audit; no production full-vector y-domain control')
    out=ROOT/'data/derived/holographic-bulk-weak-mask-domain-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        json.dump(report,handle,indent=2,allow_nan=False)
        handle.write('\n')
    print(json.dumps(report,indent=2))
    if not all(gates.values()):
        raise SystemExit('Mask domain gate failed; retained')
