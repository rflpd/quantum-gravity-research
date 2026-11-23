"""Small real-frequency extension with per-case native-solver deadlines."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.integrate import simpson
from pybhpt.radial import RadialTeukolsky
from pybhpt.swsh import SpinWeightedSpheroidalHarmonic

from direct_wave_generic_plunge import setup, geometry, trajectory, rhs
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_radial_gate import pair

FREQUENCIES = (-.5, .2, .35, .7)


def worker(omega, endpoint, samples, seed_path, output):
    seeds = json.loads(seed_path.read_text())
    angular = next(s for s in seeds if s['omega'] == omega)['high']
    c = setup(.7)
    harmonic = SpinWeightedSpheroidalHarmonic(-2, 2, 2, .7*omega)
    angular_error = max(abs(angular['lam']-harmonic.eigenvalue),
                        abs(angular['s0']-harmonic(np.pi/2)*np.sqrt(2*np.pi)),
                        abs(angular['s1']-harmonic(np.pi/2, deriv=1)*np.sqrt(2*np.pi)))
    assert angular_error < 1e-10
    overlap_r = np.array([2.2, 2.5, 3.])
    ingoing = RadialTeukolsky(-2, 2, 2, .7, omega, overlap_r)
    outgoing = RadialTeukolsky(-2, 2, 2, .7, omega, overlap_r)
    ingoing.solve(method='MST', bc='In')
    outgoing.solve(method='GSN', bc='Up')
    h, dh = ingoing.radialsolutions('In'), ingoing.radialderivatives('In')
    u, du = outgoing.radialsolutions('Up'), outgoing.radialderivatives('Up')
    w = (h*du-u*dh)/(overlap_r**2-2*overlap_r+.49)
    w_error = float(np.max(abs(w/w[0]-1)))
    assert w_error < 1e-8, f'Overlap W failed: {w_error}'
    assert abs(ingoing.eigenvalue-angular['lam']) < 1e-10
    end, track = trajectory(c, endpoint=endpoint)
    y = np.linspace(0, end, samples)
    r, gap, rstar = geometry(y, c)
    assert np.all(np.diff(r) < 0)
    time, phi, _ = track.sol(y)
    radial = RadialTeukolsky(-2, 2, 2, .7, omega, r[::-1].copy())
    radial.solve(method='MST', bc='In')
    h, dh = radial.radialsolutions('In')[::-1], radial.radialderivatives('In')[::-1]
    factor = np.array([rhs(z, None, c)[0] for z in y])*window(time, rstar)*np.exp(1j*(omega*time-2*phi))/np.mean(w)
    integrand = np.zeros(samples, complex)
    for j in range(1, samples):
        src = coefficients(r[j], .7, c['energy'], c['angular'], omega, 2,
                           angular['lam'], angular['s0'], angular['s1'])
        integrand[j] = apply_reduced(src, h[j], dh[j])*factor[j]
    value = simpson(integrand, x=y)
    np.savez(output.with_suffix('.npz'), y=y, r=r, rstar=rstar, integrand=integrand)
    report = dict(omega=omega, endpoint=endpoint, samples=samples,
                  angular_crosscheck_error=float(angular_error), overlap_w_error=w_error,
                  integral=pair(value), arrays_sha256=hashlib.sha256(output.with_suffix('.npz').read_bytes()).hexdigest())
    output.write_text(json.dumps(report, indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-frequency-gate-v1')
    out.mkdir(exist_ok=False)
    env = {**os.environ, 'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'}
    code = """import sys,json
sys.path.insert(0,'scripts')
from direct_wave_angular_gate import solve
rows=[]
for omega in (-.5,.2,.35,.7):
 lo,hi=solve(.7*omega,18),solve(.7*omega,24)
 keys=('A','lam','s0','s1')
 error=max(abs(lo[k]-hi[k]) for k in keys)
 assert error<1e-11
 rows.append(dict(omega=omega,cutoff_error=error,high={k:hi[k] for k in keys}))
print(json.dumps(rows))
"""
    seeds = subprocess.run(['.tools/direct-wave/bin/python', '-c', code], capture_output=True,
                           text=True, check=True, timeout=30, env=env)
    seed_path = out/'angular.json'
    seed_path.write_text(json.dumps(json.loads(seeds.stdout), indent=2)+'\n')
    rows = []
    for omega in FREQUENCIES:
        for endpoint in (-40., -50.):
            for samples in (2049, 4097):
                path = out/f'case_{omega}_{int(-endpoint)}_{samples}.json'
                row = dict(omega=omega, endpoint=endpoint, samples=samples)
                try:
                    result = subprocess.run([sys.executable, __file__, '--omega', str(omega),
                        '--endpoint', str(endpoint), '--samples', str(samples), '--seed', str(seed_path),
                        '--output', str(path)], capture_output=True, text=True, timeout=30, env=env)
                    row.update(status='complete' if result.returncode == 0 else 'failed',
                               exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)
                    if result.returncode == 0:
                        row.update(json.loads(path.read_text()))
                except subprocess.TimeoutExpired:
                    row['status'] = 'timeout_child_killed_and_reaped'
                rows.append(row)
                (out/'report.json').write_text(json.dumps(dict(rows=rows, cases_attempted=len(rows),
                    scope='Four frequencies, one spin, raw modal convention; not an inverse-transformed waveform',
                    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
                print(json.dumps(row), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--omega', type=float)
    parser.add_argument('--endpoint', type=float)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--seed', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.omega is None:
        main()
    else:
        worker(args.omega, args.endpoint, args.samples, args.seed, args.output)
