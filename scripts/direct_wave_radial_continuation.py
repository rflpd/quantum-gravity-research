"""Outward radial ODE continuation from near-horizon MST seed data."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from pybhpt.radial import RadialTeukolsky


def continue_in(omega, lam, seed_radius, rtol):
    seed = RadialTeukolsky(-2, 2, 2, .7, omega, np.array([seed_radius]))
    seed.solve(method='MST', bc='In')
    initial = [seed.radialsolutions('In')[0], seed.radialderivatives('In')[0]]

    def rhs(r, state):
        delta = r*r-2*r+.49
        k = (r*r+.49)*omega-1.4
        potential = (k*k+4j*(r-1)*k)/delta-8j*omega*r-lam
        return [state[1], (2*(r-1)*state[1]-potential*state[0])/delta]

    result = solve_ivp(rhs, (seed_radius, 3.6), initial, method='DOP853',
                       rtol=rtol, atol=rtol*1e-3, max_step=.02, dense_output=True)
    if not result.success:
        raise RuntimeError(result.message)
    return result


def relative_columns(actual, reference):
    return (np.max(abs(actual-reference), axis=1)/np.max(abs(reference), axis=1)).tolist()


def main():
    out = Path('data/derived/direct-wave-radial-continuation-v1')
    out.mkdir(exist_ok=False)
    seeds_path = Path('data/derived/direct-wave-frequency-gate-v1/angular.json')
    seeds = json.loads(seeds_path.read_text())
    rows = []
    for omega in (-.5, .7):
        lam = next(row['high']['lam'] for row in seeds if row['omega'] == omega)
        r = np.linspace(2.2, 3.55, 51)
        variants = {}
        for seed in (1.8, 1.9, 2.):
            for tol in (1e-11, 1e-12):
                variants[f'{seed}_{tol}'] = continue_in(omega, lam, seed, tol).sol(r)
        reference = variants['1.8_1e-12']
        up = RadialTeukolsky(-2, 2, 2, .7, omega, r)
        up.solve(method='GSN', bc='Up')
        u, du = up.radialsolutions('Up'), up.radialderivatives('Up')
        w = (reference[0]*du-u*reference[1])/(r*r-2*r+.49)
        methods, arrays = {}, dict(r=r, reference=reference, wronskian=w)
        for method in ('MST', 'TEUK', 'GSN'):
            rad = RadialTeukolsky(-2, 2, 2, .7, omega, np.r_[1.8, r])
            rad.solve(method=method, bc='In')
            actual = np.array([rad.radialsolutions('In')[1:], rad.radialderivatives('In')[1:]])
            methods[method] = relative_columns(actual, reference)
            arrays[method] = actual
        checks = {key: relative_columns(value, reference) for key, value in variants.items()}
        w_error = float(np.max(abs(w/w[0]-1)))
        passed = w_error < 1e-8 and max(max(x) for x in checks.values()) < 1e-8
        row = dict(omega=omega, seed_tolerance_changes=checks, method_comparisons=methods,
                   relative_wronskian_variation=w_error, continuation_gate_passed=passed)
        filename = f'omega_{omega}.npz'
        np.savez(out/filename, **arrays)
        row.update(arrays=filename, sha256=hashlib.sha256((out/filename).read_bytes()).hexdigest())
        rows.append(row)
        (out/'report.json').write_text(json.dumps(dict(rows=rows,
            scope='Exterior radial continuation only; no new source integral',
            script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            angular_sha256=hashlib.sha256(seeds_path.read_bytes()).hexdigest()), indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    main()
