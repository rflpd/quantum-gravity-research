"""Joined radial evaluator and bounded source-frequency regression batch."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate import solve_ivp, simpson
from pybhpt.radial import RadialTeukolsky

from direct_wave_generic_plunge import setup, geometry, trajectory, rhs as trajectory_rhs
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_radial_gate import pair


class PiecewiseIn:
    """Restricted to a=.7,s=-2,l=m=2 and nonzero real frequencies."""
    def __init__(self, omega, lam, join=1.9):
        self.omega, self.lam, self.join = omega, lam, join
        if omega == 0 or not 1.8 < join <= 2.:
            raise ValueError('Unsupported zero frequency or join radius')
        initial = self.mst(np.array([1.8]))[:, 0]

        def ode(r, state):
            delta = r*r-2*r+.49
            k = (r*r+.49)*omega-1.4
            potential = (k*k+4j*(r-1)*k)/delta-8j*omega*r-lam
            return [state[1], (2*(r-1)*state[1]-potential*state[0])/delta]

        self.solution = solve_ivp(ode, (1.8, 3.6), initial, method='DOP853',
                                  rtol=1e-12, atol=1e-15, max_step=.02, dense_output=True)
        assert self.solution.success
        checks = np.array([1.82, 1.86, 1.9, 2.])
        direct, continued = self.mst(checks), self.solution.sol(checks)
        self.join_errors = (np.max(abs(direct-continued), axis=1)/np.max(abs(continued), axis=1)).tolist()
        assert max(self.join_errors) < 1e-8

    def mst(self, radii):
        m = 2 if self.omega > 0 else -2
        rad = RadialTeukolsky(-2, 2, m, .7, abs(self.omega), np.asarray(radii))
        rad.solve(method='MST', bc='In')
        assert abs(rad.eigenvalue-self.lam) < 1e-10
        value = np.array([rad.radialsolutions('In'), rad.radialderivatives('In')])
        return value if self.omega > 0 else value.conj()

    def evaluate(self, radii):
        radii = np.asarray(radii)
        if np.any(radii > 3.6) or np.any(radii <= 1+np.sqrt(.51)):
            raise ValueError('Outside validated radial domain')
        result = np.empty((2, len(radii)), complex)
        mask = radii < self.join
        if np.any(mask):
            result[:, mask] = self.mst(radii[mask])
        if np.any(~mask):
            result[:, ~mask] = self.solution.sol(radii[~mask])
        return result


def angular_for(omega):
    if omega == .5:
        d = json.loads(Path('data/derived/direct-wave-angular-gate-v1/report.json').read_text())
        return next(r['runs'][-1] for r in d['rows'] if r['c'] == .35)
    d = json.loads(Path('data/derived/direct-wave-frequency-gate-v1/angular.json').read_text())
    return next(r['high'] for r in d if r['omega'] == omega)


def worker(omega, endpoint, samples, output, join=1.9):
    angular, c = angular_for(omega), setup(.7)
    radial = PiecewiseIn(omega, angular['lam'], join)
    overlap = np.array([2.2, 2.5, 3.])
    h, dh = radial.evaluate(overlap)
    up = RadialTeukolsky(-2, 2, 2, .7, omega, overlap)
    up.solve(method='GSN', bc='Up')
    u, du = up.radialsolutions('Up'), up.radialderivatives('Up')
    w = (h*du-u*dh)/(overlap**2-2*overlap+.49)
    error = float(np.max(abs(w/w[0]-1)))
    assert error < 1e-8
    end, track = trajectory(c, endpoint=endpoint)
    y = np.linspace(0, end, samples)
    r, _, rstar = geometry(y, c)
    t, phi, _ = track.sol(y)
    assert np.all(np.diff(r) < 0)
    h, dh = radial.evaluate(r[::-1])[:, ::-1]
    factor = np.array([trajectory_rhs(z, None, c)[0] for z in y])*window(t, rstar)*np.exp(1j*(omega*t-2*phi))/np.mean(w)
    integrand = np.zeros(samples, complex)
    for j in range(1, samples):
        cs = coefficients(r[j], .7, c['energy'], c['angular'], omega, 2,
                          angular['lam'], angular['s0'], angular['s1'])
        integrand[j] = apply_reduced(cs, h[j], dh[j])*factor[j]
    value = simpson(integrand, x=y)
    np.savez(output.with_suffix('.npz'), y=y, r=r, rstar=rstar, integrand=integrand)
    row = dict(omega=omega, endpoint=endpoint, samples=samples, join=join,
               integral=pair(value), join_errors=radial.join_errors, overlap_w_error=error,
               arrays_sha256=hashlib.sha256(output.with_suffix('.npz').read_bytes()).hexdigest())
    output.write_text(json.dumps(row, indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-piecewise-integral-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for omega in (-.5, .5, .7):
        for endpoint in (-40., -50.):
            for samples in (2049, 4097):
                path = out/f'case_{omega}_{int(-endpoint)}_{samples}.json'
                row = dict(omega=omega, endpoint=endpoint, samples=samples)
                try:
                    result = subprocess.run([sys.executable, __file__, '--omega', str(omega),
                        '--endpoint', str(endpoint), '--samples', str(samples), '--output', str(path)],
                        timeout=30, capture_output=True, text=True,
                        env={**os.environ, 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1'})
                    row.update(status='complete' if result.returncode == 0 else 'failed',
                               exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)
                    if result.returncode == 0:
                        row.update(json.loads(path.read_text()))
                except subprocess.TimeoutExpired:
                    row['status'] = 'timeout_child_killed_and_reaped'
                rows.append(row)
                (out/'report.json').write_text(json.dumps(dict(rows=rows,
                    scope='Three one-spin frequency controls, raw convention, no waveform',
                    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
                print(json.dumps(row), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--omega', type=float)
    parser.add_argument('--endpoint', type=float)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--join', type=float, default=1.9)
    args = parser.parse_args()
    if args.omega is None:
        main()
    else:
        worker(args.omega, args.endpoint, args.samples, args.output, args.join)
