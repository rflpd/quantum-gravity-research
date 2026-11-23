"""Arbitrary-precision fixed-input trajectory checks, not new physical inputs."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_generic_plunge import setup, trajectory
from direct_wave_quadrature_track import QuadratureTrack


def integrate(c, endpoint, digits):
    with mp.workdps(digits):
        a, e, l, rp, distance = [mp.mpf(float(c[k])) for k in
                                ('spin', 'energy', 'angular', 'rp', 'distance')]
        q = [mp.mpf(float(v)) for v in c['quotient']]

        def rate(y, component):
            gap = distance*mp.exp(-y*y)
            r = rp+gap
            b = l-a*e
            p = e*(r*r+a*a)-a*l
            regular = mp.sqrt(-mp.expm1(-y*y))/y if y else mp.mpf(1)
            prefactor = 2/(mp.sqrt(-r*distance*mp.polyval(q, r))*regular)
            outer = r-(2-rp)
            return prefactor*(gap*a*b+(r*r+a*a)*p/outer,
                              gap*b+a*p/outer, gap*r*r)[component]

        end = mp.mpf(float(endpoint))
        breaks = [mp.mpf(0)]+[mp.mpf(x) for x in ('.01', '.05', '.1', '.5', '1', '2', '4') if mp.mpf(x) < end]+[end]
        return [mp.nstr(mp.quad(lambda y: rate(y, j), breaks), digits) for j in range(3)]


def main():
    out = Path('data/derived/direct-wave-mp-track-v1')
    out.mkdir(exist_ok=False)
    c = setup(.7)
    end, ode = trajectory(c, endpoint=-80, rtol=3e-14)
    track = QuadratureTrack(c, end, .005, 32)
    rows = []
    for y in (.1, 1., 3., 5.5):
        low, high = integrate(c, y, 40), integrate(c, y, 60)
        with mp.workdps(70):
            reference = [mp.mpf(x) for x in high]
            row = dict(y=y, reference_60=high, reference_40=low,
                precision_difference=[float(abs(mp.mpf(x)-v)) for x,v in zip(low, reference)],
                quadrature_error=[float(mp.mpf(float(x))-v) for x,v in zip(track.sol(y), reference)],
                ode_error=[float(mp.mpf(float(x))-v) for x,v in zip(ode.sol(y), reference)])
        rows.append(row)
        paths = [Path(__file__), Path('scripts/direct_wave_generic_plunge.py'),
                 Path('scripts/direct_wave_quadrature_track.py')]
        report = dict(rows=rows, complete=len(rows)==4,
                      scope='Fixed binary float physical constants; selected points only',
                      constants={k: float(c[k]).hex() for k in ('spin','energy','angular','rp','distance')},
                      quotient_hex=[float(v).hex() for v in c['quotient']],
                      hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
