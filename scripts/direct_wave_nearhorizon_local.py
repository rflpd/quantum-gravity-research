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
from direct_wave_regular_source import regular_source
from direct_wave_horizon_series import series


def main():
    inp = Path('data/derived/direct-wave-nearhorizon-input-v1')
    receipt = json.loads((inp/'report.json').read_text())
    assert receipt['gate_pass']
    for path,digest in receipt['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    out = Path('data/derived/direct-wave-nearhorizon-local-v1')
    out.mkdir(exist_ok=False)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    data = np.load(inp/'nodes.npz')
    r, weights, orders = (data[k] for k in ('radii','weights','orders'))
    y = data['y']
    gap = data['gaps']
    star = data['rstar']
    jacobian = np.array([rhs(z,None,c)[0] for z in y])/(2*y)
    win = window(data['local_times'],star)
    rows = []
    paths = [Path(__file__),inp/'report.json',inp/'nodes.npz',cpath,Path(cybhpt_full.__file__)]
    for omega in (.5,-.5):
        angular = angular_for(omega)
        solver = PiecewiseIn(omega,angular['lam'])
        far = gap>=.01
        radial,derivative = np.empty(len(r),complex),np.empty(len(r),complex)
        sorting = np.argsort(r[far])
        radial[far],derivative[far] = solver.evaluate(r[far][sorting])[:,np.argsort(sorting)]
        poly = series(.7,omega,2,angular['lam'],12)
        h,hp = poly(gap[~far]),poly.deriv()(gap[~far])
        delta = gap[~far]*(2*np.sqrt(1-.7**2)+gap[~far])
        kh = omega-2*c['omega_h']
        phase = np.exp(-1j*kh*star[~far])
        radial[~far] = delta**2*phase*h
        derivative[~far] = phase*delta*((4*(r[~far]-1)-1j*kh*(r[~far]**2+.49))*h+delta*hp)
        anchor = np.array([2.2,2.5,3.])
        v,dv = solver.evaluate(anchor)
        up = RadialTeukolsky(-2,2,2,.7,omega,anchor)
        up.solve(method='GSN',bc='Up')
        wronskians = (v*up.radialderivatives('Up')-up.radialsolutions('Up')*dv)/(anchor**2-2*anchor+.49)
        assert np.max(abs(wronskians/wronskians[0]-1))<1e-8
        wronskian = np.mean(wronskians)
        source = np.empty(len(r),complex)
        args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
        for i in range(len(r)):
            if far[i]:
                source[i] = apply_reduced(coefficients(r[i],*args),radial[i],derivative[i])
            else:
                source[i] = regular_source(gap[i],*args,poly(gap[i]),poly.deriv()(gap[i]))
        integrand = source*jacobian*win*np.exp(1j*(omega*data['local_times']-2*data['local_phases']))/wronskian
        values = [np.sum(weights[orders==order]*integrand[orders==order]) for order in (16,32)]
        path = out/f'{omega}.npz'
        np.savez(path,integrand=integrand,radial=radial,derivative=derivative,source=source,
                 jacobian=jacobian,window=win,wronskian=wronskian)
        paths.append(path)
        rows.append(dict(omega=omega,integrals=[[z.real,z.imag] for z in values],
                         quadrature_relative_change=float(abs(values[1]-values[0])/abs(values[1]))))
    paths.extend(Path('scripts')/name for name in ('direct_wave_generic_plunge.py',
        'direct_wave_piecewise_integral.py','direct_wave_source_integral_gate.py','direct_wave_source_operator.py',
        'direct_wave_regular_source.py','direct_wave_horizon_series.py'))
    paths.extend([Path('data/derived/direct-wave-angular-gate-v1/report.json'),
                  Path('data/derived/direct-wave-frequency-gate-v1/angular.json')])
    report = dict(status='complete',rows=rows,gap_interval=[1e-5,1.8-c['rp']],measure='log gap',horizon_series_order=12,switch_gap=.01,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
