"""Local resolution pilot only; no new independent radial validation."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

from direct_wave_generic_plunge import rhs
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_quadrature_track import QuadratureTrack
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced


def main():
    out = Path('data/derived/direct-wave-interval-quadrature-pilot-v1')
    out.mkdir(exist_ok=False)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    parent = Path('data/derived/direct-wave-interval-local-v1/report.json')
    old = json.loads(parent.read_text())
    for name,digest in old['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    y_at = lambda r: np.sqrt(np.log(c['distance']/(r-c['rp'])))
    track = QuadratureTrack(c,y_at(1.8)+.01,.005,32)
    ramp = brentq(lambda r: track.sol(y_at(r))[0]-60,1.8,3.5,xtol=5e-15)
    edges = np.sort(np.append(np.linspace(1.8,3.5,35),ramp))
    all_r,all_weights,all_orders = [],[],[]
    for order in (32,64):
        nodes,weights = roots_legendre(order)
        for lo,hi in zip(edges[:-1],edges[1:]):
            all_r.extend((lo+hi)/2+(hi-lo)/2*nodes)
            all_weights.extend((hi-lo)/2*weights)
            all_orders.extend([order]*order)
    r,weights,orders = np.array(all_r),np.array(all_weights),np.array(all_orders)
    y = y_at(r)
    t,phi,_ = track.sol(y)
    jacobian = np.array([rhs(z,None,c)[0] for z in y])/(2*y*(r-c['rp']))
    root = np.sqrt(.51)
    star = r+c['rp']/root*np.log((r-c['rp'])/2)-(2-c['rp'])/root*np.log((r-(2-c['rp']))/2)
    win = window(t,star)
    sort = np.argsort(r)
    unsort = np.argsort(sort)
    rows = []
    paths = [Path(__file__),cpath,parent]
    for omega in (.5,-.5):
        angular = angular_for(omega)
        radial,derivative = PiecewiseIn(omega,angular['lam']).evaluate(r[sort])[:,unsort]
        refpath = Path(f'data/derived/direct-wave-interval-local-v1/{omega}.npz')
        paths.append(refpath)
        w = complex(np.load(refpath)['wronskian'])
        source = np.array([apply_reduced(coefficients(x,.7,c['energy'],c['angular'],omega,2,
                          angular['lam'],angular['s0'],angular['s1']),v,dv)
                          for x,v,dv in zip(r,radial,derivative)])
        integrand = source*jacobian*win*np.exp(1j*(omega*t-2*phi))/w
        values = [np.sum(weights[orders==order]*integrand[orders==order]) for order in (32,64)]
        change = float(abs(values[1]-values[0])/abs(values[1]))
        row = dict(omega=omega,integrals=[[z.real,z.imag] for z in values],
                   quadrature_relative_change=change,gate_pass=bool(np.isfinite(change) and change<1e-6))
        arrays = out/f'{omega}.npz'
        np.savez(arrays,radii=r,weights=weights,orders=orders,integrand=integrand)
        paths.append(arrays)
        rows.append(row)
        print(json.dumps(row),flush=True)
    paths.extend(Path('scripts')/name for name in ('direct_wave_quadrature_track.py',
        'direct_wave_generic_plunge.py','direct_wave_piecewise_integral.py',
        'direct_wave_source_integral_gate.py','direct_wave_source_operator.py'))
    report = dict(rows=rows,gate_pass=all(r['gate_pass'] for r in rows),ramp_endpoint_radius=ramp,
                  panels=len(edges)-1,edges=edges.tolist(),orders=[32,64],relative_threshold=1e-6,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Local-only quadrature pilot for a bounded exterior interval; independent comparison remains required.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    main()
