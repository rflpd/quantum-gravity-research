"""Separate Cartesian and source-quadrature terms after a failed Ward pairing."""
import json
import numpy as np
from scipy.fft import fft, ifft, fftfreq
from entropy_remainder_bounds import ROOT, sha
from holographic_bulk_source_functional_derivatives import source_derivative, mask_gradient
from holographic_bulk_source_density import ket_density
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import cap_filter


def diagnostic(source,size=257):
    if size%2==0:
        raise ValueError('Odd grid required for real off-grid profiles')
    L=10.
    d=L/size
    z=np.arange(size)*d-L/2
    q=2*np.pi*fftfreq(size,d)
    p=np.hypot(q[:,None],q[None,:])
    C=-np.pi*p*(2+.005*p)/(1+.005*p)**2
    effective=np.exp(-.16**2*q*q)@C/L
    v=lambda y:y*np.exp(-y*y/(2*.5**2))
    bx,by,w=source_grid(source,2*source)
    J,_,Jy=ket_density(bx,by)
    point=source_derivative(by,size,L)
    source_term=float(2*np.sum(w*point*v(by)*Jy/J))
    gridW=source_derivative(z,size,L)
    gridJy=ket_density(z[:,None],z[None,:])[2]
    cartesian=float(2*d*d*np.sum(gridW[None,:]*v(z)[None,:]*gridJy))
    phases=np.exp(-1j*(by[:,None]+L/2)*q)
    G=ifft(phases*np.exp(-.16**2*q*q/2),axis=1).real/d
    f=cap_filter(z)*G
    cf=ifft(effective*fft(f,axis=1),axis=1).real
    mask=float(-2*np.sqrt(2)*d*np.sum(w[:,None]*G*cf*(v(z)*mask_gradient(z))))
    return dict(source=source,size=size,source_term=source_term,
                cartesian_source_term=cartesian,mask_term=mask,
                quadrature_total=source_term+mask,cartesian_total=cartesian+mask)


if __name__=='__main__':
    rows=[diagnostic(s) for s in (12,16,24,32)]+[diagnostic(32,513)]
    paths=['scripts/holographic_bulk_source_ward_diagnostic.py',
           'scripts/holographic_bulk_source_functional_derivatives.py',
           'scripts/holographic_bulk_source_density.py',
           'scripts/holographic_bulk_metric.py', 'scripts/holographic_bulk_heat_preparation.py']
    report=dict(runs=rows,provenance={p:sha(ROOT/p) for p in paths},
                scope='Failure diagnosis for one y-vector probe; not full local Ward validation')
    out=ROOT/'data/derived/holographic-bulk-source-ward-diagnostic-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('x') as handle:
        json.dump(report,handle,indent=2)
        handle.write('\n')
    print(json.dumps(report,indent=2))
