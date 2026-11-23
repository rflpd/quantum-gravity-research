"""Exact constant-spectrum control for oscillatory negative-band inversion."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre

from direct_wave_offgrid_time_refinement import transform


def main():
    out = Path('data/derived/direct-wave-negative-quadrature-control-v1')
    out.mkdir(exist_ok=False)
    time = np.linspace(0, 400, 1601)
    # Integral over [-1.3,-.3], using numpy's normalized sinc convention.
    exact = np.exp(.8j*time) * np.sinc(.5*time/np.pi)
    checks = []
    for panels in ([(-1.3, -.3)], [(-1.3, -.8), (-.8, -.3)]):
        for order in (32, 64, 96, 128):
            rows = []
            for panel, (left, right) in enumerate(panels):
                nodes, weights = roots_legendre(order)
                rows.extend(dict(index=panel*order+i,
                    omega=(left+right)/2+(right-left)/2*x, weight=(right-left)/2*w,
                    rows=[dict(totals=[[1., 0.]]*3)])
                    for i, (x, w) in enumerate(zip(nodes, weights)))
            result = transform(rows, time)[0]
            error = float(max(abs(result-exact)))
            checks.append(dict(panels=panels, order=order,
                max_absolute_error=error, absolute_gate=1e-8, passed=error < 1e-8))
    paths = [Path(__file__), Path('scripts/direct_wave_offgrid_time_refinement.py')]
    report = dict(checks=checks, hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest()
                                       for p in paths},
        scope='Analytic constant spectrum only, not a bound for physical source spectrum.')
    (out / 'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report))


if __name__ == '__main__':
    main()
