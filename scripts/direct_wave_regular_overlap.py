"""Physical overlap check for the explicitly factored horizon source."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_generic_plunge import setup
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_regular_source import regular_source
from direct_wave_source_operator import coefficients, apply_reduced


def main():
    out = Path('data/derived/direct-wave-regular-overlap-v1')
    out.mkdir(exist_ok=False)
    c = setup(.7)
    rows = []
    for omega in (-.5, .5, .7):
        angular = angular_for(omega)
        requested = np.geomspace(1e-5, 1e-2, 13)
        radii = c['rp']+requested
        # Use the represented radius for both expressions in this overlap test.
        gaps = radii-c['rp']
        delta = gaps*(2*np.sqrt(.51)+gaps)
        star = radii+c['rp']/np.sqrt(.51)*np.log(gaps/2)-(2-c['rp'])/np.sqrt(.51)*np.log((2*np.sqrt(.51)+gaps)/2)
        kh = omega-.7/c['rp']
        phase = np.exp(-1j*kh*star)
        radial, derivative = PiecewiseIn(omega, angular['lam']).mst(radii)
        h = radial/(delta**2*phase)
        hp = derivative/(delta**2*phase)-(4*(radii-1)-1j*kh*(radii**2+.49))/delta*h
        for j, gap in enumerate(gaps):
            args = (.7, c['energy'], c['angular'], omega, 2,
                    angular['lam'], angular['s0'], angular['s1'])
            original = apply_reduced(coefficients(radii[j], *args), radial[j], derivative[j])
            regular = regular_source(gap, *args, h[j], hp[j])
            leading = regular_source(gap, *args, 1., 0.)
            row = dict(omega=omega, gap=float(gap),
                       overlap_relative_error=float(abs(regular/original-1)),
                       leading_source_relative_error=float(abs(leading/regular-1)),
                       h_minus_one=float(abs(h[j]-1)),
                       hp=[float(hp[j].real), float(hp[j].imag)])
            assert row['overlap_relative_error'] < 1e-8
            assert all(np.isfinite(x) for x in row['hp'])
            rows.append(row)
    sources = [Path(__file__), Path('scripts/direct_wave_regular_source.py'),
               Path('scripts/direct_wave_piecewise_integral.py'),
               Path('scripts/direct_wave_source_operator.py'),
               Path('scripts/direct_wave_generic_plunge.py'),
               Path('data/derived/direct-wave-angular-gate-v1/report.json'),
               Path('data/derived/direct-wave-frequency-gate-v1/angular.json')]
    report = dict(scope='Physical radial overlap only; no integrated tail bound or discovery',
                  rows=rows, hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in sources})
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    for omega in (-.5, .5, .7):
        group = [r for r in rows if r['omega'] == omega]
        print(json.dumps(dict(omega=omega, maximum_overlap_error=max(r['overlap_relative_error'] for r in group),
                              smallest_gap=group[0], largest_gap=group[-1])), flush=True)


if __name__ == '__main__':
    main()
