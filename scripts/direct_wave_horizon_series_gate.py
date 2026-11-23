"""Bounded physical validation of the horizon series, without waveform claims."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_generic_plunge import setup
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_regular_source import regular_source
from direct_wave_horizon_series import series


def main():
    out = Path('data/derived/direct-wave-horizon-series-v1')
    out.mkdir(exist_ok=False)
    c = setup(.7)
    rows = []
    for omega in (-.5, .5, .7):
        angular = angular_for(omega)
        r = c['rp']+np.geomspace(1e-5, .1, 17)
        gap = r-c['rp']
        delta = gap*(2*np.sqrt(.51)+gap)
        star = r+c['rp']/np.sqrt(.51)*np.log(gap/2)-(2-c['rp'])/np.sqrt(.51)*np.log((2*np.sqrt(.51)+gap)/2)
        kh = omega-.7/c['rp']
        phase = np.exp(-1j*kh*star)
        radial, derivative = PiecewiseIn(omega, angular['lam']).mst(r)
        h = radial/(delta**2*phase)
        hp = derivative/(delta**2*phase)-(4*(r-1)-1j*kh*(r*r+.49))/delta*h
        for order in (0, 1, 2, 4, 8, 12):
            poly = series(.7, omega, 2, angular['lam'], order)
            for j, x in enumerate(gap):
                args = (.7, c['energy'], c['angular'], omega, 2,
                        angular['lam'], angular['s0'], angular['s1'])
                ref = regular_source(x, *args, h[j], hp[j])
                value = regular_source(x, *args, poly(x), poly.deriv()(x))
                rows.append(dict(omega=omega, order=order, gap=float(x),
                    h_error=float(abs(poly(x)/h[j]-1)),
                    derivative_absolute_error=float(abs(poly.deriv()(x)-hp[j])),
                    source_relative_error=float(abs(value/ref-1))))
    paths = [Path(__file__), Path('scripts/direct_wave_horizon_series.py'),
             Path('scripts/direct_wave_regular_source.py'), Path('scripts/direct_wave_piecewise_integral.py'),
             Path('data/derived/direct-wave-angular-gate-v1/report.json'),
             Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    report = dict(rows=rows, scope='Local horizon series validation only',
                  hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    for order in (0, 1, 2, 4, 8, 12):
        selected = [r for r in rows if r['order'] == order]
        print(order, max(r['source_relative_error'] for r in selected), flush=True)
    assert max(r['source_relative_error'] for r in rows if r['order'] == 12) < 1e-8


if __name__ == '__main__':
    main()
