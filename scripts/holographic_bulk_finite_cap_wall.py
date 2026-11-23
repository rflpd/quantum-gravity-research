"""Finite-heat cap collar energy and necessary integrated wall metric."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import k0,k1

from entropy_remainder_bounds import ROOT,sha
from holographic_bulk_heat_preparation import GAP,cap_filter
from holographic_bulk_metric import source_grid
from holographic_bulk_prepared_energy import density
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-finite-cap-wall-v1/report.json'
CONFIGS = ((24,8,32,96,120.,12),(32,8,32,96,120.,12),
           (24,12,48,96,120.,12),(24,8,32,144,120.,12),
           (24,8,32,96,180.,12),(24,8,32,96,120.,20))


def gauss(lo,hi,n):
    x,w = leggauss(n)
    return (lo+hi)/2+(hi-lo)*x/2,w*(hi-lo)/2


def kernel(k,z,a):
    k,a = np.asarray(k)[:,None],np.asarray(a)[None,:]
    b2 = z*z+a*a
    b = np.sqrt(b2)
    U = np.sqrt(2/np.pi)*k*k1(k*b)/b
    extra = np.sqrt(2/np.pi)*k*k*k0(k*b)/b2
    return U,-2*z*U/b2-z*extra,-2*a*U/b2-a*extra


def unsmeared_density(z,a,order=192,cutoff=180.):
    k,kw = gauss(0,cutoff,order)
    U,Uz,Ua = (v[:,0] for v in kernel(k,z,[a]))
    return float(np.dot(kw,(1.5*U+z*Uz)**2+(z*z*k*k-.75)*U*U-z*z*Ua*Ua)/(2*np.pi))


def calculate(config):
    source,panel,transition,korder,cutoff,radial = config
    ell,wall = .16,.08
    _,eta,source_weights = source_grid(source,2*source)
    centers = np.abs(eta)
    top = float(np.max(centers)+10*ell)
    edges = np.linspace(GAP,top,int(np.ceil((top-GAP)/ell))+1)
    panels = [gauss(GAP/2,GAP,transition)]
    panels.extend(gauss(lo,hi,panel) for lo,hi in zip(edges[:-1],edges[1:]))
    a,aw = (np.concatenate([p[i] for p in panels]) for i in range(2))
    temporal = (aw*cap_filter(-a))[:,None]*np.exp(-.5*((a[:,None]-centers)/ell)**2)/(np.sqrt(2*np.pi)*ell)
    k,kw = gauss(0,cutoff,korder)
    spatial = np.exp(-.5*(ell*k)**2)[:,None]
    zz,zw = gauss(0,wall,radial)
    energies = []
    for z in zz:
        U,Uz,Ua = (spatial*(v@temporal) for v in kernel(k,z,a))
        integrand = (1.5*U+z*Uz)**2+((z*k)**2-.75)[:,None]*U*U-z*z*Ua*Ua
        per_source = kw@integrand/(2*np.pi)
        energies.append(float(-2*np.sqrt(2)*np.dot(source_weights,per_source)))
    energies = np.asarray(energies)
    return dict(config=list(config),wall=wall,ell=ell,temporal_top=top,
                temporal_nodes=len(a),collar_energy=float(np.dot(zw,energies)),
                necessary_wall_offset=float(-8*np.pi*np.dot(zw*(wall*wall-zz*zz),energies)),
                density_min=float(np.min(energies)),density_max=float(np.max(energies)))


def make_report():
    controls = []
    for a in (.3,.6,1.2):
        for z in (.02,.08):
            actual = unsmeared_density(z,a)
            expected = float(density(z,a))
            controls.append(dict(a=a,z=z,fourier=actual,analytic=expected,
                                 relative_error=abs(actual-expected)/abs(expected)))
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(calculate,CONFIGS))
    baseline = rows[0]
    changes = []
    for name,row in zip(('source','temporal','momentum_order','momentum_cutoff','radial'),rows[1:]):
        changes.append(dict(name=name,energy=abs(row['collar_energy']/baseline['collar_energy']-1),
                            wall_offset=abs(row['necessary_wall_offset']/baseline['necessary_wall_offset']-1)))
    gates = dict(unsmeared_normalization=max(r['relative_error'] for r in controls)<1e-7,
                 refinements=max(max(r['energy'],r['wall_offset']) for r in changes)<.005,
                 nonzero_wall=all(r['necessary_wall_offset']>0 and r['collar_energy']<0 for r in rows))
    paths = ['scripts/holographic_bulk_finite_cap_wall.py','scripts/holographic_bulk_heat_preparation.py',
             'scripts/holographic_bulk_metric.py','scripts/holographic_bulk_prepared_energy.py',
             'docs/holographic_bulk_finite_cap_wall_protocol_20261013.md',
             'tests/test_holographic_bulk_finite_cap_wall.py']
    return dict(controls=controls,rows=rows,changes=changes,gates=gates,
                all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
                scope='Necessary integrated wall datum under stated boundary assumptions; not full prepared metric or entropy.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full finite-cap wall replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')
