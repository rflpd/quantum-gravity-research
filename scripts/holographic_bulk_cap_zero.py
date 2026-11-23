"""Cartesian zero-momentum cap tensor and its continuous positive-p limit."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_cap_loop import CapWeight,C
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-zero-v1/report.json'


def integrate(config):
    momentum,radial,angular,source = config
    e = np.array([1.,.7])/np.hypot(1.,.7)
    P = momentum*e
    nodes,weights = leggauss(radial)
    theta = (np.arange(angular)+.5)*2*np.pi/angular
    edges = sorted(set([0.,1.,2.,4.,8.,16.,32.,64.,128.,192.]+
                       ([momentum/2,momentum,2*momentum] if momentum else [])))
    rho = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a,b in zip(edges[:-1],edges[1:])])
    wr = np.concatenate([(b-a)*weights/2 for a,b in zip(edges[:-1],edges[1:])])
    u = np.stack((rho[:,None]*np.cos(theta),rho[:,None]*np.sin(theta)),axis=-1).reshape(-1,2)
    rad = np.repeat(rho,angular)
    measure = np.repeat(wr*rho/(2*np.pi*angular),angular)
    cap = CapWeight(P,.16,source=source)
    if momentum == 0:
        W = np.empty(len(u))
        for start in range(0,len(u),48):
            v = u[start:start+48]
            profile = cap.temporal(v[:,1])
            W[start:start+48] = 2*np.exp(-.16**2*v[:,0]**2)*(np.abs(profile)**2@cap.source.real)
        n = u/rad[:,None]
        nn = n[:,:,None]*n[:,None,:]
        common = C*W*np.exp(-2*rad*.08)
        c0 = common[:,None,None]*(np.eye(2)/(2*rad[:,None,None])-(.08+1/(2*rad))[:,None,None]*nn)
        c2 = np.zeros_like(c0)
        pi = common[:,None,None]*(np.eye(2)-2*.08*rad[:,None,None]*nn)
    else:
        adapted = np.stack((u@e,u@np.array([-e[1],e[0]])),axis=1)
        W = cap.values(adapted)
        k,l = u+P/2,u-P/2
        r,s = np.linalg.norm(k,axis=1),np.linalg.norm(l,axis=1)
        Q = r+s
        B = np.eye(2)*(np.sum(k*l,axis=1)-r*s)[:,None,None]-(k[:,:,None]*l[:,None,:]+l[:,:,None]*k[:,None,:])
        common = C*W*np.exp(-Q*.08)
        a = u@e
        sigma = common*(.08*(.5-2*a*a/Q**2)-2*a*a/Q**3)
        c2 = (momentum**2*sigma)[:,None,None]*np.outer(e,e)
        R = -common[:,None,None]*(B*(2*.08/Q**2+2/Q**3)[:,None,None]+np.eye(2)/Q[:,None,None])
        c0 = -.08**2*c2-R
        pi = 2*.08*c2+common[:,None,None]*(2*.08*B/Q[:,None,None]+np.eye(2))
    summed = [np.einsum('n,nij->ij',measure,v) for v in (c0,c2,pi)]
    return dict(config=list(config),C0=summed[0].real.tolist(),C2=summed[1].real.tolist(),Pi=summed[2].real.tolist(),
                imaginary=max(float(np.linalg.norm(v.imag)) for v in summed))


def make_report():
    configs = [(0.,16,48,24),(0.,24,64,24),(0.,24,64,32),(.1,24,64,24),(.05,24,64,24)]
    with ProcessPoolExecutor(max_workers=3) as pool:
        runs = list(pool.map(integrate,configs))
    tensors = [np.array(r['C0']) for r in runs]
    norm = np.linalg.norm(tensors[1])
    quadrature = float(np.linalg.norm(tensors[0]-tensors[1])/norm)
    source = float(np.linalg.norm(tensors[2]-tensors[1])/norm)
    limits = [float(np.linalg.norm(t-tensors[1])/norm) for t in tensors[3:]]
    diag = float(tensors[1][0,0]-tensors[1][1,1])
    diag_error = sum(abs((t[0,0]-t[1,1])-diag) for t in (tensors[0],tensors[2]))
    gates = dict(quadrature=quadrature<1e-4,source_refinement=source<1e-4,
                 continuity=limits[1]<limits[0] and limits[1]<.1,
                 reflection=abs(tensors[1][0,1])/norm<1e-10)
    paths = ['scripts/holographic_bulk_cap_zero.py','scripts/holographic_bulk_cap_loop.py',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_cap_zero_protocol_20261013.md','tests/test_holographic_bulk_cap_zero.py']
    return dict(runs=runs,quadrature_refinement=quadrature,source_refinement=source,limit_errors=limits,
                diagonal_difference=diag,diagonal_error_estimate=float(diag_error),anisotropy_resolved=bool(abs(diag)>10*diag_error),
                gates={k:bool(v) for k,v in gates.items()},all_gates_pass=bool(all(gates.values())),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full zero-momentum cap replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
