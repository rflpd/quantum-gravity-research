"""Explicit-gap source integration with a checked local horizon expansion."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from pybhpt.radial import RadialTeukolsky

from direct_wave_generic_plunge import setup, geometry, trajectory, rhs
from direct_wave_panel_quadrature import panel_grid
from direct_wave_piecewise_integral import PiecewiseIn, angular_for
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_regular_source import regular_source
from direct_wave_horizon_series import series


def calculate(omega, endpoint, join_gap, degree, panels, track, c):
    angular = angular_for(omega)
    radial = PiecewiseIn(omega, angular['lam'])
    rr = np.array([2.2, 2.5, 3.])
    rin, dr = radial.evaluate(rr)
    up = RadialTeukolsky(-2, 2, 2, .7, omega, rr)
    up.solve(method='GSN', bc='Up')
    w = (rin*up.radialderivatives('Up')-up.radialsolutions('Up')*dr)/(rr*rr-2*rr+.49)
    assert max(abs(w/w[0]-1)) < 1e-8
    end = brentq(lambda y: geometry(y, c)[2]-endpoint, 0, 20)
    breaks = sorted([0., end,
        brentq(lambda y: track.sol(y)[0]-60, 0, end),
        brentq(lambda y: geometry(y, c)[2]+20, 0, end),
        np.sqrt(np.log(c['distance']/join_gap)),
        np.sqrt(np.log(c['distance']/(radial.join-c['rp'])))])
    y, weights = panel_grid(breaks, panels, 32)
    r, gap, star = geometry(y, c)
    t, phi, _ = track.sol(y)
    near = gap < join_gap
    assert np.all(np.diff(r[~near]) < 0)
    rv, rd = radial.evaluate(r[~near][::-1])[:, ::-1]
    source = np.empty(len(y), complex)
    args = (.7, c['energy'], c['angular'], omega, 2,
            angular['lam'], angular['s0'], angular['s1'])
    for index, v, dv in zip(np.flatnonzero(~near), rv, rd):
        source[index] = apply_reduced(coefficients(r[index], *args), v, dv)
    poly = series(.7, omega, 2, angular['lam'], degree)
    for index in np.flatnonzero(near):
        x = gap[index]
        source[index] = regular_source(x, *args, poly(x), poly.deriv()(x))
    factor = np.array([rhs(z, None, c)[0] for z in y])*window(t, star)*np.exp(1j*(omega*t-2*phi))/np.mean(w)
    integrand = source*factor
    value = np.sum(weights*integrand)
    late = star < -60
    return dict(omega=omega, endpoint=endpoint, join_gap=join_gap, degree=degree,
                panels=panels, integral=[float(value.real), float(value.imag)],
                late_absolute_norm=float(np.sum(weights[late]*abs(integrand[late]))),
                minimum_gap=float(min(gap)), evaluations=len(y)), dict(
                y=y, weights=weights, gap=gap, rstar=star, integrand=integrand)


def main():
    out = Path('data/derived/direct-wave-regular-integral-v1')
    out.mkdir(exist_ok=False)
    c = setup(.7)
    _, track = trajectory(c, endpoint=-80, rtol=3e-14)
    rows = []
    cases = [(-.5, -60, .01, 12, 64), (-.5, -75, .01, 12, 64),
             (-.5, -75, .02, 12, 64), (-.5, -75, .01, 8, 64),
             (-.5, -75, .01, 12, 128), (.7, -75, .01, 12, 64)]
    for i, case in enumerate(cases):
        row, arrays = calculate(*case, track, c)
        path = out/f'case_{i}.npz'
        np.savez(path, **arrays)
        row.update(arrays=str(path), arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        rows.append(row)
        print(json.dumps(row), flush=True)
        paths = [Path(__file__), *[Path('scripts')/name for name in (
            'direct_wave_generic_plunge.py', 'direct_wave_panel_quadrature.py',
            'direct_wave_piecewise_integral.py', 'direct_wave_source_integral_gate.py',
            'direct_wave_source_operator.py', 'direct_wave_regular_source.py',
            'direct_wave_horizon_series.py')]]
        report = dict(rows=rows, complete=len(rows)==len(cases),
                      scope='Windowed raw coefficients; no waveform or quantum-gravity result',
                      trajectory_rtol=3e-14, trajectory_endpoint=-80,
                      hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')


if __name__ == '__main__':
    main()
