"""Actual preparation gap and the direct local divergent gauge collar."""
import argparse
import json

import numpy as np
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify
import holographic_bulk_metric as prepared

OUT=ROOT/'data/derived/holographic-bulk-collar-gap-v1/report.json'
GAP=float(np.tanh(.25))


def plane_density(x,eta):
    x,eta=np.broadcast_arrays(np.asarray(x,dtype=float),np.asarray(eta,dtype=float))
    w=x-1j*np.abs(eta)
    zc=(w+1j)/(1j-w)
    radius=np.abs(zc)
    with np.errstate(divide='ignore',invalid='ignore'):
        s=-np.log(radius)-.5
    result=np.zeros_like(radius)
    active=(s>0)&(s<2)
    sa=s[active]
    omega=2*radius[active]/np.abs(1+zc[active])**2
    result[active]=omega*np.exp(-sa-1/sa-1/(2-sa))/(2*np.pi)
    return result


def symbolic():
    r,c=sp.symbols('r c',real=True)
    gap_difference=(1-r*r)/(1+r*r+2*r*c)-(1-r)/(1+r)
    predicted=2*r*(1-r)*(1-c)/((1+r)*(1+r*r+2*r*c))
    z,x,y=coords=sp.symbols('z x y',positive=True)
    chi=sp.Function('chi')(z)
    sigma=sp.Function('sigma')(x,y)
    vector=[chi*z*sigma,-chi*z*z*sp.diff(sigma,x)/2,-chi*z*z*sp.diff(sigma,y)/2]
    g=sp.eye(3)/z**2
    lie=sp.Matrix(3,3,lambda a,b: sp.simplify(z*z*sum(
        vector[d]*sp.diff(g[a,b],coords[d])+g[d,b]*sp.diff(vector[d],coords[a])
        +g[a,d]*sp.diff(vector[d],coords[b]) for d in range(3))))
    expected=sp.zeros(3)
    expected[0,0]=2*z*sp.diff(chi,z)*sigma
    for i in [1,2]:
        expected[0,i]=expected[i,0]=-z*z*sp.diff(chi,z)*sp.diff(sigma,coords[i])/2
        for j in [1,2]:
            expected[i,j]=-chi*(2*int(i==j)*sigma+z*z*sp.diff(sigma,coords[i],coords[j]))
    return dict(gap_factor=sp.factor(gap_difference-predicted)==0,
        full_lie=all(sp.simplify(lie[i,j]-expected[i,j])==0 for i in range(3) for j in range(3)),
        normal_cutoff_term=bool(lie[0,0]!=0),mixed_cutoff_term=bool(lie[0,1]!=0))


def density_weights(ns,nphi):
    x,eta,reference=prepared.source_grid(ns,nphi)
    u,wu=np.polynomial.legendre.leggauss(ns)
    v,wv=np.polynomial.legendre.leggauss(nphi)
    zc=np.exp(-(u[:,None]+1)-.5+1j*np.pi*(v[None,:]+1))
    omega=2*np.abs(zc)/np.abs(1+zc)**2
    reconstructed=plane_density(x,eta)*(omega**2*wu[:,None]*np.pi*wv[None,:]).ravel()
    return float(np.sum(np.abs(reconstructed-reference))/np.sum(np.abs(reference)))


def nonlocal_sigma(ns,nphi):
    x,eta,w=prepared.source_grid(ns,nphi)
    rho2=(.2-x)**2+eta**2
    # Both reflected caps contribute equally at eta=0.
    return float(-3/np.sqrt(2)*np.pi/32*2*np.dot(w,rho2**-1.5))


def make_report():
    identities=symbolic()
    weights=[density_weights(*grid) for grid in [(32,64),(64,128)]]
    x,eta=np.meshgrid(np.linspace(-5,5,41),np.linspace(-GAP/2,GAP/2,9))
    zero=bool(np.all(plane_density(x,eta)==0))
    low,fine=[nonlocal_sigma(*grid) for grid in [(64,128),(96,192)]]
    refinement=abs(low-fine)/abs(fine)
    gates=dict(symbolic=all(identities.values()),density_weights=max(weights)<1e-11,
        gap_samples=zero,nonlocal_control=abs(fine)>1e-5,source_refinement=refinement<1e-7)
    paths=['docs/holographic_bulk_collar_gap_protocol_20261013.md',
        'scripts/holographic_bulk_collar_gap.py','tests/test_holographic_bulk_collar_gap.py',
        'scripts/holographic_bulk_metric.py']
    return dict(gap=GAP,identities=identities,weight_errors=weights,
        nonlocal_sigma=fine,nonlocal_refinement=refinement,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope='Local divergent collar has zero germ at preparation surface; finite remainder and Euclidean contacts retained.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full collar gap replay matches')
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gate retained')


if __name__=='__main__':
    main()
