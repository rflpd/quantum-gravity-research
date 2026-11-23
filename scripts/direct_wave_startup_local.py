"""Existing reduced-source path on the predeclared exterior radial interval."""
import hashlib
import json
from pathlib import Path

import cybhpt_full
import numpy as np
from pybhpt.radial import RadialTeukolsky

from direct_wave_generic_plunge import rhs
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced


def main():
    inp = Path('data/derived/direct-wave-startup-geometry-v1')
    receipt = json.loads((inp/'report.json').read_text())
    assert receipt['gate_pass']
    for path,digest in receipt['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    out = Path('data/derived/direct-wave-startup-local-v1')
    out.mkdir(exist_ok=False)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    data = np.load(inp/'nodes.npz')
    r, weights, orders = (data[k] for k in ('local_radii','weights','orders'))
    y = data['y']
    gap = r-c['rp']
    star = r+c['rp']/np.sqrt(.51)*np.log(gap/2)-(2-c['rp'])/np.sqrt(.51)*np.log((r-(2-c['rp']))/2)
    rates = np.array([rhs(z,None,c) for z in y])
    jacobian = r*r*rates[:,0]/rates[:,2]
    win = window(data['local_times'],star)
    sorting = np.argsort(r)
    reverse = np.argsort(sorting)
    rows = []
    paths = [Path(__file__),inp/'report.json',inp/'nodes.npz',cpath,Path(cybhpt_full.__file__)]
    for omega in (.5,-.5):
        angular = angular_for(omega)
        solver = PiecewiseIn(omega,angular['lam'])
        radial, derivative = solver.evaluate(r[sorting])[:,reverse]
        anchor = np.array([2.2,2.5,3.])
        v,dv = solver.evaluate(anchor)
        up = RadialTeukolsky(-2,2,2,.7,omega,anchor)
        up.solve(method='GSN',bc='Up')
        wronskians = (v*up.radialderivatives('Up')-up.radialsolutions('Up')*dv)/(anchor**2-2*anchor+.49)
        assert np.max(abs(wronskians/wronskians[0]-1))<1e-8
        wronskian = np.mean(wronskians)
        source = np.array([apply_reduced(coefficients(radius,.7,c['energy'],c['angular'],omega,2,
                   angular['lam'],angular['s0'],angular['s1']),v,dv)
                   for radius,v,dv in zip(r,radial,derivative)])
        integrand = source*jacobian*win*np.exp(1j*(omega*data['local_times']-2*data['local_phases']))/wronskian
        values = [np.sum(weights[orders==order]*integrand[orders==order]) for order in (32,64)]
        path = out/f'{omega}.npz'
        np.savez(path,integrand=integrand,radial=radial,derivative=derivative,source=source,
                 jacobian=jacobian,window=win,wronskian=wronskian)
        paths.append(path)
        rows.append(dict(omega=omega,integrals=[[z.real,z.imag] for z in values],
                         quadrature_relative_change=float(abs(values[1]-values[0])/abs(values[1]))))
    paths.extend(Path('scripts')/name for name in ('direct_wave_generic_plunge.py',
        'direct_wave_piecewise_integral.py','direct_wave_source_integral_gate.py','direct_wave_source_operator.py'))
    paths.extend([Path('data/derived/direct-wave-angular-gate-v1/report.json'),
                  Path('data/derived/direct-wave-frequency-gate-v1/angular.json')])
    report = dict(status='complete',rows=rows,interval=[3.5,c['rt']],measure='Mino time, dt/dlambda=r^2 dt/dtau',
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
