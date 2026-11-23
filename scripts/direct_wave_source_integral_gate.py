"""Single-frequency plunge integral with explicit convergence diagnostics."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.special import betainc
from pybhpt.radial import RadialTeukolsky

from direct_wave_generic_plunge import setup, geometry, rhs, trajectory
from direct_wave_source_operator import coefficients, apply_full, apply_reduced
from direct_wave_radial_gate import pair


def window(time, rstar):
    return betainc(4, 4, np.clip(time/60, 0, 1))*(
        1-betainc(4, 4, np.clip((-rstar-20)/55, 0, 1)))


def run(c, angular, endpoint, samples, method):
    end, track = trajectory(c, endpoint=endpoint)
    y = np.linspace(0, end, samples)
    r, gap, rstar = geometry(y, c)
    time, phi, _ = track.sol(y)
    assert np.all(np.diff(r) < 0) and np.all(r > c['rp'])
    omega = .5
    solver = RadialTeukolsky(-2, 2, 2, c['spin'], omega, r[::-1].copy())
    solver.solve(method=method)
    rin, rup = (solver.radialsolutions(bc)[::-1] for bc in ('In', 'Up'))
    din, dup = (solver.radialderivatives(bc)[::-1] for bc in ('In', 'Up'))
    ddin = solver.radialderivatives2('In')[::-1]
    delta = r*r-2*r+c['spin']**2
    w = (rin*dup-rup*din)/delta
    anchor = np.argmin(abs(r-3))
    wav = w[anchor]
    weight = window(time, rstar)
    factor = np.array([rhs(z, None, c)[0] for z in y])*weight*np.exp(1j*(omega*time-2*phi))/wav
    reduced, full = np.zeros(samples, complex), np.zeros(samples, complex)
    # The exact release endpoint has zero source window; do not evaluate a
    # roundoff-sensitive radial potential there just to multiply it by zero.
    for j in range(1, samples):
        cs = coefficients(r[j], c['spin'], c['energy'], c['angular'], omega, 2,
                          angular['lam'], angular['s0'], angular['s1'])
        reduced[j] = apply_reduced(cs, rin[j], din[j])*factor[j]
        full[j] = apply_full(cs, rin[j], din[j], ddin[j])*factor[j]
    value, full_value = simpson(reduced, x=y), simpson(full, x=y)
    row = dict(endpoint=endpoint, samples=samples, method=method, integral=pair(value),
               full_operator_integral=pair(full_value),
               relative_operator_difference=float(abs(value-full_value)/abs(value)),
               max_relative_wronskian_change=float(np.max(abs(w/wav-1))),
               endpoint_horizon_gap=float(gap[-1]), endpoint_time=float(time[-1]))
    return row, dict(y=y, r=r, gap=gap, rstar=rstar, time=time, phi=phi,
                     integrand=reduced, full_integrand=full, wronskian=w)


def main():
    c = setup(.7)
    path = Path('data/derived/direct-wave-angular-gate-v1/report.json')
    angular = next(row['runs'][-1] for row in json.loads(path.read_text())['rows'] if row['c'] == .35)
    out = Path('data/derived/direct-wave-source-integral-gate-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for endpoint in (-10., -20., -30., -40.):
        for samples in (1025, 2049, 4097):
            for method in ('TEUK', 'GSN'):
                row, arrays = run(c, angular, endpoint, samples, method)
                filename = f'{method}_{int(-endpoint)}_{samples}.npz'
                np.savez(out/filename, **arrays)
                row['arrays'] = filename
                row['arrays_sha256'] = hashlib.sha256((out/filename).read_bytes()).hexdigest()
                rows.append(row)
                report = dict(scope='One raw modal curvature coefficient per unit particle mass; not a waveform',
                              spin=.7, omega=.5, observer_angular_factor_included=False,
                              gaussian_frequency_filter_included=False,
                              initial_ramp='degree-seven smoothstep over first 60M',
                              late_window='degree-seven rolloff from rstar=-20 to -75',
                              time_origin='release, not waveform peak',
                              script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                              rows=rows, completed=len(rows)==24)
                (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
                print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
