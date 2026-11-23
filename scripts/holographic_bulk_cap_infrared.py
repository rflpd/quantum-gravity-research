"""Zero-momentum anisotropy of the actual conformal-boundary cap tensor."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_cap_loop import CapWeight,C
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-infrared-v1/report.json'


def integrate(config):
    radial,angular,source,transition,cutoff = config
    nodes,weights = leggauss(radial)
    edges = [0.,1.,2.,4.,8.,16.,32.,64.,float(cutoff)]
    if cutoff>128:
        edges.insert(-1,128.)
    rho = np.concatenate([(a+b)/2+(b-a)*nodes/2 for a,b in zip(edges[:-1],edges[1:])])
    wr = np.concatenate([(b-a)*weights/2 for a,b in zip(edges[:-1],edges[1:])])
    theta = (np.arange(angular)+.5)*2*np.pi/angular
    n = np.stack((np.cos(theta),np.sin(theta)),axis=1)
    u = (rho[:,None,None]*n).reshape(-1,2)
    cap = CapWeight((0.,0.),.16,source=source,order=transition)
    W = np.empty(len(u))
    for start in range(0,len(u),48):
        v = u[start:start+48]
        temporal = cap.temporal(v[:,1])
        W[start:start+48] = 2*np.exp(-.16**2*v[:,0]**2)*(np.abs(temporal)**2@cap.source.real)
    angular_tensor = np.eye(2)-n[:,:,None]*n[:,None,:]
    c0 = C*np.einsum('r,ra,aij->ij',wr,W.reshape(-1,angular),angular_tensor)/(4*np.pi*angular)
    return dict(config=list(config),C0=c0.tolist())


def make_report():
    configs = [(16,48,24,96,192),(24,64,24,96,192),(24,64,32,96,192),
               (24,64,24,128,192),(24,64,24,96,96)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        runs = list(pool.map(integrate,configs))
    tensors = [np.array(r['C0']) for r in runs]
    fine = tensors[1]
    norm = np.linalg.norm(fine)
    changes = {name:float(np.linalg.norm(tensors[i]-fine)/norm)
               for name,i in [('quadrature',0),('source',2),('transition',3),('cutoff',4)]}
    differences = [float(t[0,0]-t[1,1]) for t in tensors]
    uncertainty = sum(abs(d-differences[1]) for i,d in enumerate(differences) if i!=1)
    gates = dict(refinements=max(changes.values())<1e-4,
                 reflection=abs(fine[0,1])/norm<1e-10)
    gates = {name:bool(value) for name,value in gates.items()}
    paths = ['scripts/holographic_bulk_cap_infrared.py','scripts/holographic_bulk_cap_loop.py',
             'scripts/holographic_bulk_cap_radial.py','scripts/holographic_bulk_metric.py',
             'scripts/holographic_bulk_heat_preparation.py',
             'docs/holographic_bulk_cap_infrared_protocol_20261014.md',
             'tests/test_holographic_bulk_cap_infrared.py']
    return dict(runs=runs,changes=changes,diagonal_difference=differences[1],
                empirical_difference_error=uncertainty,
                anisotropy_resolved=abs(differences[1])>10*uncertainty,
                gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths})


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full cap infrared replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report,indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
