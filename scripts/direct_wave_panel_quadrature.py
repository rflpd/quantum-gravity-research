"""Window-aware Gauss quadrature of the same raw source coefficient."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre
from pybhpt.radial import RadialTeukolsky

from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_generic_plunge import setup, geometry, trajectory, rhs
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_radial_gate import pair


def panel_grid(breaks, panels, order):
    nodes, weights = roots_legendre(order)
    grid, quadrature = [], []
    for left, right in zip(breaks, breaks[1:]):
        edges = np.linspace(left, right, panels+1)
        for a, b in zip(edges, edges[1:]):
            grid.extend((a+b)/2+(b-a)*nodes/2)
            quadrature.extend((b-a)*weights/2)
    return np.asarray(grid), np.asarray(quadrature)


def worker(omega, endpoint, panels, order, output):
    angular, c = angular_for(omega), setup(.7)
    radial = PiecewiseIn(omega, angular['lam'])
    rr = np.array([2.2, 2.5, 3.])
    h, dh = radial.evaluate(rr)
    up = RadialTeukolsky(-2, 2, 2, .7, omega, rr)
    up.solve(method='GSN', bc='Up')
    w = (h*up.radialderivatives('Up')-up.radialsolutions('Up')*dh)/(rr*rr-2*rr+.49)
    assert np.max(abs(w/w[0]-1)) < 1e-8
    end, track = trajectory(c, endpoint=endpoint)
    breaks = sorted([0., end,
        brentq(lambda y: track.sol(y)[0]-60, 0., end),
        brentq(lambda y: geometry(y, c)[2]+20, 0., end),
        brentq(lambda y: geometry(y, c)[0]-radial.join, 0., end)])
    y, weights = panel_grid(breaks, panels, order)
    r, _, rstar = geometry(y, c)
    assert np.all(np.diff(r) < 0)
    t, phi, _ = track.sol(y)
    h, dh = radial.evaluate(r[::-1])[:, ::-1]
    factor = np.array([rhs(z, None, c)[0] for z in y])*window(t, rstar)*np.exp(1j*(omega*t-2*phi))/np.mean(w)
    integrand = np.empty(len(y), complex)
    for j in range(len(y)):
        source = coefficients(r[j], .7, c['energy'], c['angular'], omega, 2,
                              angular['lam'], angular['s0'], angular['s1'])
        integrand[j] = apply_reduced(source, h[j], dh[j])*factor[j]
    value = np.sum(weights*integrand)
    absolute = float(np.sum(weights*abs(integrand)))
    np.savez(output.with_suffix('.npz'), y=y, weights=weights, rstar=rstar, integrand=integrand)
    result = dict(omega=omega, endpoint=endpoint, panels_per_segment=panels, order=order,
                  evaluations=len(y), breaks=breaks, integral=pair(value), absolute_integrand_norm=absolute,
                  cancellation_ratio=absolute/abs(value),
                  arrays_sha256=hashlib.sha256(output.with_suffix('.npz').read_bytes()).hexdigest())
    output.write_text(json.dumps(result, indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-panel-quadrature-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for omega in (-.5, .7):
        for endpoint in (-50., -60.):
            for panels, order in ((8, 16), (16, 32), (32, 32)):
                path = out/f'case_{omega}_{int(-endpoint)}_{panels}_{order}.json'
                row = dict(omega=omega, endpoint=endpoint, panels=panels, order=order)
                try:
                    run = subprocess.run([sys.executable, __file__, '--omega', str(omega),
                        '--endpoint', str(endpoint), '--panels', str(panels), '--order', str(order),
                        '--output', str(path)], timeout=30, capture_output=True, text=True,
                        env={**os.environ, 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1'})
                    row.update(status='complete' if run.returncode == 0 else 'failed',
                               exit_code=run.returncode, stdout=run.stdout, stderr=run.stderr)
                    if run.returncode == 0:
                        row.update(json.loads(path.read_text()))
                except subprocess.TimeoutExpired:
                    row['status'] = 'timeout_child_killed_and_reaped'
                rows.append(row)
                (out/'report.json').write_text(json.dumps(dict(rows=rows,
                    scope='Quadrature control; shared radial/trajectory inputs, no waveform',
                    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
                print(json.dumps(row), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--omega', type=float)
    parser.add_argument('--endpoint', type=float)
    parser.add_argument('--panels', type=int)
    parser.add_argument('--order', type=int)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.omega is None:
        main()
    else:
        worker(args.omega, args.endpoint, args.panels, args.order, args.output)
