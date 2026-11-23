"""Relative DN metric variation via exact finite-box harmonic extensions."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_metric import source_grid
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_cap_join_variation import bump
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-cap-join-dn-v1/report.json'
L,T,Z,ELL = 3.,4.,2.,.16


def quadrature(a,b,order):
    nodes,weights = leggauss(order)
    return (a+b)/2+(b-a)*nodes/2,weights*(b-a)/2


def radial(energy,z):
    energy = np.asarray(energy)[:,None]
    z = np.asarray(z)[None,:]
    denominator = -np.expm1(-2*energy*Z)
    first = np.exp(-energy*z)
    image = np.exp(-energy*(2*Z-z))
    value = first*(-np.expm1(-2*energy*(Z-z)))/denominator
    derivative = -energy*(first+image)/denominator
    return value,derivative


def bump_matrices(my,order=192):
    y,wy = quadrature(-.6,.6,order)
    ky = np.arange(1,my+1)*np.pi/(2*T)
    basis = np.sin(ky[:,None]*(y+T))/np.sqrt(T)
    derivative = ky[:,None]*np.cos(ky[:,None]*(y+T))/np.sqrt(T)
    weight = wy*bump(y)
    return ky,(basis*weight)@basis.T,(derivative*weight)@derivative.T


def form_matrix(kx,my,order):
    ky,A,B = bump_matrices(my)
    z,wz = quadrature(0.,Z,order)
    p,dp = radial(np.hypot(kx,ky),z)
    g = z*z*np.exp(-z*z)
    potential = -.5*(1-z*z)*np.exp(-z*z)
    gradient = (p*(wz*g/2))@p.T
    normal = (dp*(wz*g/2))@dp.T
    zero = (p*(wz*potential))@p.T
    return A*(normal-kx*kx*gradient+zero)+B*gradient


def source_coefficients(mx,my,source,projection):
    bx,by,sw = source_grid(source,2*source)
    x,wx = quadrature(-L,L,projection)
    kx = np.arange(1,mx+1)*np.pi/(2*L)
    basis_x = np.sin(kx[:,None]*(x+L))/np.sqrt(L)
    gaussian_x = np.exp(-(x[:,None]-bx)**2/(2*ELL**2))/(np.sqrt(2*np.pi)*ELL)
    fx = (basis_x*wx)@gaussian_x
    ys,weights = [],[]
    for a,b in ((-T,-GAP),(-GAP,-GAP/2)):
        y,wy = quadrature(a,b,projection)
        ys.append(y); weights.append(wy*cap_filter(y))
    y,wy = np.concatenate(ys),np.concatenate(weights)
    ky = np.arange(1,my+1)*np.pi/(2*T)
    basis_y = np.sin(ky[:,None]*(y+T))/np.sqrt(T)
    gaussian_y = np.exp(-(y[:,None]-by)**2/(2*ELL**2))/(np.sqrt(2*np.pi)*ELL)
    fy = (basis_y*wy)@gaussian_y
    return kx,fx,fy,sw


def calculate(config):
    mx,my,order,source,projection = config
    kx,fx,fy,sw = source_coefficients(mx,my,source,projection)
    parity = (-1.)**(np.arange(1,my+1)+1)
    per_mode = []
    for mode,wave in enumerate(kx):
        covariance = (fy*(sw*fx[mode]**2))@fy.T
        # Reflection y->-y acts by sine-mode parity; no extra source copy.
        covariance = covariance*(1+parity[:,None]*parity[None,:])
        form = form_matrix(wave,my,order)
        per_mode.append(float(-2*np.pi*np.einsum('ij,ji->',covariance,form)))
    return dict(config=list(config),response=float(sum(per_mode)),mode_responses=per_mode)


def make_report():
    configs = [(16,32,64,32,128),(24,48,96,48,192),(32,48,96,48,192),
               (24,64,96,48,192),(24,48,128,48,192),(24,48,96,64,192),(24,48,96,48,256)]
    completed = {}
    with ProcessPoolExecutor(max_workers=3) as pool:
        futures = {pool.submit(calculate,c):c for c in configs}
        for future in as_completed(futures):
            c = futures[future]
            completed[c] = future.result()
            print(json.dumps(dict(config=c,response=completed[c]['response'])),flush=True)
    runs = [completed[c] for c in configs]
    fine = runs[1]['response']
    changes = {name:abs(runs[index]['response']/fine-1) for name,index in
               [('x',2),('y',3),('radial',4),('source',5),('projection',6)]}
    gates = {name:value<1e-3 for name,value in changes.items()}
    paths = ['scripts/holographic_bulk_cap_join_dn.py','tests/test_holographic_bulk_cap_join_dn.py',
             'docs/holographic_bulk_cap_join_dn_protocol_20261014.md',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_cap_join_variation.py']
    return dict(runs=runs,changes=changes,gates=gates,all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Fixed-prescription relative finite-box DN response, not entropy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full relative DN replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['changes'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
