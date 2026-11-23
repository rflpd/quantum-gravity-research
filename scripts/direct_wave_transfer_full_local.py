"""Fresh local source references at the two predeclared transfer frequencies."""
import hashlib
import json
from pathlib import Path

import cybhpt_full
import numpy as np
from scipy.special import betainc
from pybhpt.radial import RadialTeukolsky

from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_horizon_series import series
from direct_wave_regular_source import regular_source


def main():
    grid = Path('data/derived/direct-wave-consistent-dense-track-v1')
    report = json.loads((grid/'report.json').read_text())
    assert report['gate_pass']
    for name,digest in report['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    out = Path('data/derived/direct-wave-transfer-full-local-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),grid/'report.json',cpath,Path(cybhpt_full.__file__),
             Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    paths.extend(Path('scripts')/p for p in ('direct_wave_piecewise_integral.py','direct_wave_source_operator.py',
                                           'direct_wave_horizon_series.py','direct_wave_regular_source.py'))
    rows = []
    for omega in (.2,.7):
        angular = angular_for(omega)
        solver = PiecewiseIn(omega,angular['lam'])
        anchor = np.array([2.2,2.5,3.])
        v,dv = solver.evaluate(anchor)
        up = RadialTeukolsky(-2,2,2,.7,omega,anchor)
        up.solve(method='GSN',bc='Up')
        ws = (v*up.radialderivatives('Up')-up.radialsolutions('Up')*dv)/(anchor**2-2*anchor+.49)
        werror = float(np.max(abs(ws/ws[0]-1)))
        assert werror<1e-8
        w = np.mean(ws)
        for segment in ('startup','exterior','nearhorizon','tail'):
            path = grid/f'{segment}.npz'
            paths.append(path)
            nodes = np.load(path)
            args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
            series_error = 0.
            window = betainc(4,4,np.clip(nodes['states'][0]/60,0,1))
            if segment in ('startup','exterior'):
                r = nodes['radii'].astype(float)
                sorting = np.argsort(r)
                v,dv = solver.evaluate(r[sorting])[:,np.argsort(sorting)]
                source = np.array([apply_reduced(coefficients(x,*args),z,dz) for x,z,dz in zip(r,v,dv)])
            else:
                gap = nodes['gaps'].astype(float)
                sources = []
                for order in (12,16):
                    h = series(.7,omega,2,angular['lam'],order)
                    sources.append(np.array([regular_source(g,*args,h(g),h.deriv()(g)) for g in gap]))
                source = sources[-1]
                series_error = float(np.max(abs(sources[0]-source)/np.maximum(abs(source),1e-100)))
                root = np.sqrt(1-.7**2)
                rp,rm = 1+root,1-root
                star = rp+gap+rp/root*np.log(gap/2)-rm/root*np.log((gap+2*root)/2)
                window *= betainc(4,4,np.clip((75+star)/55,0,1))
            integrand = source*nodes['jacobian']*window*np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))/w
            vals = [complex(np.sum(nodes['weights'][nodes['orders']==o]*integrand[nodes['orders']==o])) for o in sorted(set(nodes['orders']))]
            arr = out/f'{segment}_{omega}.npz'
            np.savez(arr,integrand=integrand,source=source,wronskian=w)
            paths.append(arr)
            rows.append(dict(segment=segment,omega=omega,series_refinement=series_error,wronskian_constancy=werror,
                             integrals=[[z.real,z.imag] for z in vals],
                             reference_integrity_pass=bool(series_error<1e-6)))
    result = dict(status='complete',rows=rows,reference_integrity_pass=all(r['reference_integrity_pass'] for r in rows),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Fresh local radial/source/normalization at0.2/0.7 on the shared consistent trajectory. Series12/16 checked; source quadrature and independent implementation comparison still required.')
    (out/'report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
