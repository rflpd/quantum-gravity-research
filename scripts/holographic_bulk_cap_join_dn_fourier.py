"""Continuous x Fourier response with finite y Dirichlet boundaries."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.special import erfc

from entropy_remainder_bounds import ROOT,sha
import holographic_bulk_cap_join_dn as dn
from holographic_bulk_cap_join_dn_radial import decay,tail_bound
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-cap-join-dn-fourier-v1/report.json'
CASES=[(256,96,48.,192,64,768),(256,128,48.,192,64,768),
       (256,96,64.,192,64,768),(320,96,48.,192,64,768),
       (256,96,48.,256,64,768),(256,96,48.,192,80,768),
       (256,96,48.,192,64,1024)]


def prepare_form(my,order,radius=10.):
    ky,A,B=dn.bump_matrices(my)
    z,w=dn.quadrature(0.,radius,order)
    return ky,A,B,z,w


def form_at(k,prepared):
    ky,A,B,z,w=prepared
    p,dp=decay(np.hypot(k,ky),z)
    g=z*z*np.exp(-z*z)
    potential=-.5*(1-z*z)*np.exp(-z*z)
    gradient=(p*(w*g/2))@p.T
    normal=(dp*(w*g/2))@dp.T
    zero=(p*(w*potential))@p.T
    return A*(normal-k*k*gradient+zero)+B*gradient


def fourier_tail(cutoff):
    cstar=np.sqrt(np.pi)/2*(np.exp(-2)+.75)
    return float(261*cstar/(2*dn.ELL**2)*erfc(dn.ELL*cutoff))


def integrate_even(values,k,weights):
    return float(-2*np.dot(weights*np.exp(-dn.ELL**2*k*k),values))


def calculate(config):
    my,korder,cutoff,radial,source,projection=config
    previous=dn.T
    try:
        dn.T=8.
        # Only fy and sw are used: x is handled exactly by its Fourier transform.
        _,_,fy,sw=dn.source_coefficients(1,my,source,projection)
        parity=(-1.)**(np.arange(1,my+1)+1)
        covariance=((fy*sw)@fy.T)*(1+parity[:,None]*parity[None,:])
        prepared=prepare_form(my,radial)
        k,w=dn.quadrature(0.,cutoff,korder)
        values=np.array([np.einsum('ij,ji->',covariance,form_at(wave,prepared)) for wave in k])
        return dict(config=list(config),response=integrate_even(values,k,w),
                    fourier_tail_bound=fourier_tail(cutoff))
    finally:
        dn.T=previous


def make_report():
    completed={}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(calculate,c):c for c in CASES}
        for future in as_completed(futures):
            c=futures[future]
            completed[c]=future.result()
            print(json.dumps(completed[c]),flush=True)
    runs=[completed[c] for c in CASES]
    base=runs[0]['response']
    changes={name:abs(run['response']/base-1) for name,run in zip(
        ('k_quadrature','k_cutoff','y_modes','radial','source','projection'),runs[1:])}
    gates={name:value<1e-3 for name,value in changes.items()}
    previous='data/derived/holographic-bulk-cap-join-dn-lateral-v1/report.json'
    old=json.loads((ROOT/previous).read_text())
    finite=old['runs'][3]['response']
    paths=list(old['provenance'])+[previous,
        'scripts/holographic_bulk_cap_join_dn_fourier.py',
        'tests/test_holographic_bulk_cap_join_dn_fourier.py',
        'docs/holographic_bulk_cap_join_dn_fourier_argument_20261014.md',
        'docs/holographic_bulk_cap_join_dn_fourier_protocol_20261014.md']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                finite_L6_relative_difference=abs(finite/base-1),
                absolute_radial_tail_bound=261*tail_bound(10.)/(2*dn.ELL**2),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Infinite x and radial decay, finite y box T=8; not entropy.')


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
        raise SystemExit('Failed Fourier gates retained')
