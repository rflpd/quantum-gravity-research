"""Coupled full-plane Fourier pilot; q-tail control remains separate."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn as dn
from holographic_bulk_cap_join_dn_radial import decay
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-plane-v1/report.json'
CASES=[(128,48.,96,192,64,768),(160,48.,96,192,64,768),
       (192,64.,96,192,64,768),(128,48.,128,192,64,768),
       (128,48.,96,256,64,768),(128,48.,96,192,80,768),
       (128,48.,96,192,64,1024)]


def momentum_grid(order,cutoff):
    q,w=dn.quadrature(0.,cutoff,order)
    return np.r_[-q[::-1],q],np.r_[w[::-1],w]


def source_covariance(q,source,projection):
    _,by,sw=dn.source_grid(source,2*source)
    ys,ws=[],[]
    for a,b in ((-8.,-dn.GAP),(-dn.GAP,-dn.GAP/2)):
        y,w=dn.quadrature(a,b,projection)
        ys.append(y);ws.append(w*dn.cap_filter(y))
    y,w=np.concatenate(ys),np.concatenate(ws)
    gaussian=np.exp(-(y[:,None]-by)**2/(2*dn.ELL**2))/(np.sqrt(2*np.pi)*dn.ELL)
    h=(np.exp(-1j*q[:,None]*y)*w)@gaussian
    return 2*((h*sw)@h.conj().T).real


def prepare(q,order):
    y,wy=dn.quadrature(-.6,.6,192)
    difference=q[:,None]-q[None,:]
    A=np.einsum('ijr,r->ij',np.cos(difference[:,:,None]*y),wy*dn.bump(y))
    z,wz=dn.quadrature(0.,10.,order)
    return A,z,wz


def kernel(k,q,prepared):
    A,z,w=prepared
    energy=np.hypot(k,q)
    p,_=decay(energy,z)
    gradient=(p*(w*z*z*np.exp(-z*z)/2))@p.T
    zero=(p*(-w*(1-z*z)*np.exp(-z*z)/2))@p.T
    return A*((energy[:,None]*energy[None,:]+q[:,None]*q[None,:]-k*k)*gradient+zero)


def calculate(config):
    order,cutoff,korder,radial,source,projection=config
    q,w=momentum_grid(order,cutoff)
    covariance=source_covariance(q,source,projection)
    weighted=covariance*(w[:,None]*w[None,:])/(2*np.pi)**2
    prepared=prepare(q,radial)
    k,wk=dn.quadrature(0.,48.,korder)
    values=np.array([np.einsum('ij,ji->',weighted,kernel(wave,q,prepared)) for wave in k])
    response=float(-2*np.dot(wk*np.exp(-dn.ELL**2*k*k),values))
    return dict(config=list(config),response=response)


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(calculate,c):c for c in CASES}
        for future in as_completed(futures):
            c=futures[future]
            completed[c]=future.result()
            print(json.dumps(completed[c]),flush=True)
    runs=[completed[c] for c in CASES]
    changes={name:abs(run['response']/runs[0]['response']-1) for name,run in zip(
        ('q_quadrature','q_cutoff_and_order','k_quadrature','radial','source','projection'),runs[1:])}
    gates={name:value<1e-3 for name,value in changes.items()}
    previous='data/derived/holographic-bulk-cap-join-dn-fourier-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_join_dn_plane.py',
        'tests/test_holographic_bulk_cap_join_dn_plane.py',
        'docs/holographic_bulk_cap_join_dn_plane_protocol_20261014.md']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                finite_T8_relative_difference=abs(old['runs'][0]['response']/runs[0]['response']-1),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Coupled full-plane pilot; q-tail and low-energy control pending, not entropy.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
    else:
        payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['changes'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed full-plane pilot gates retained')
