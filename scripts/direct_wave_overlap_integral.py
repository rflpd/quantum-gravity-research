"""Bounded source integration with MST In and validated overlap W."""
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

from direct_wave_generic_plunge import setup, geometry, rhs, trajectory
from direct_wave_source_integral_gate import window
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_radial_gate import pair, tortoise


def overlap():
    path = Path('data/derived/direct-wave-radial-isolation-v1')
    status = json.loads((path/'status.json').read_text())
    inputs = {}
    for name in ('MST_In', 'GSN_Up'):
        file = path/(name+'.npz')
        digest = hashlib.sha256(file.read_bytes()).hexdigest()
        expected = next(row['sha256'] for row in status if row['method']+'_'+row['bc'] == name)
        assert digest == expected
        inputs[name] = np.load(file)
    h, u = inputs['MST_In'], inputs['GSN_Up']
    r = h['r']
    mask = (r >= 2.2) & (r <= 3.)
    w = ((h['value']*u['derivative']-u['value']*h['derivative'])/(r*r-2*r+.49))[mask]
    assert len(w) == 2 and np.max(abs(w/w[0]-1)) < 1e-11
    return np.mean(w)


def worker(endpoint, samples, output):
    c = setup(.7)
    angular_report = json.loads(Path('data/derived/direct-wave-angular-gate-v1/report.json').read_text())
    angular = next(row['runs'][-1] for row in angular_report['rows'] if row['c'] == .35)
    end, track = trajectory(c, endpoint=endpoint)
    y = np.linspace(0, end, samples)
    r, gap, rstar = geometry(y, c)
    t, phi, _ = track.sol(y)
    assert np.all(np.diff(r) < 0) and np.all(r > c['rp'])
    radial = RadialTeukolsky(-2, 2, 2, .7, .5, r[::-1].copy())
    radial.solve(method='MST', bc='In')
    h = radial.radialsolutions('In')[::-1]
    dh = radial.radialderivatives('In')[::-1]
    w = overlap()
    factor = np.array([rhs(z, None, c)[0] for z in y])*window(t, rstar)*np.exp(1j*(.5*t-2*phi))/w
    integrand = np.zeros(samples, complex)
    for j in range(1, samples):
        cs = coefficients(r[j], .7, c['energy'], c['angular'], .5, 2,
                          angular['lam'], angular['s0'], angular['s1'])
        integrand[j] = apply_reduced(cs, h[j], dh[j])*factor[j]
    value = simpson(integrand, x=y)
    delta = (r-c['rp'])*(r-(2-c['rp']))
    leading = delta**2*np.exp(-1j*(.5-.7/c['rp'])*tortoise(r, .7))
    lead_derivative = leading*(4*(r-1)/delta-1j*(.5-.7/c['rp'])*(r*r+.49)/delta)
    np.savez(output.with_suffix('.npz'), y=y, r=r, rstar=rstar, t=t, phi=phi,
             integrand=integrand, rin=h, derivative=dh)
    row = dict(endpoint=endpoint, samples=samples, integral=pair(value), overlap_w=pair(w),
               endpoint_asymptote_value_error=float(abs(h[-1]/leading[-1]-1)),
               endpoint_asymptote_derivative_error=float(abs(dh[-1]/lead_derivative[-1]-1)),
               arrays_sha256=hashlib.sha256(output.with_suffix('.npz').read_bytes()).hexdigest())
    output.write_text(json.dumps(row, indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-overlap-integral-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for endpoint in (-20., -30., -40.):
        for samples in (1025, 2049, 4097):
            path = out/f'case_{int(-endpoint)}_{samples}.json'
            row = dict(endpoint=endpoint, samples=samples)
            try:
                result = subprocess.run([sys.executable, __file__, '--endpoint', str(endpoint),
                                         '--samples', str(samples), '--output', str(path)],
                                        capture_output=True, text=True, timeout=30,
                                        env={**os.environ, 'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1'})
                row.update(status='complete' if result.returncode == 0 else 'failed',
                           exit_code=result.returncode, stderr=result.stderr, stdout=result.stdout)
                if result.returncode == 0:
                    row.update(json.loads(path.read_text()))
            except subprocess.TimeoutExpired:
                row['status'] = 'timeout_child_killed_and_reaped'
            rows.append(row)
            (out/'report.json').write_text(json.dumps(dict(rows=rows, cases_attempted=len(rows),
                scope='One raw modal curvature coefficient; not waveform or new physics',
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
            print(json.dumps(row), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--endpoint', type=float)
    parser.add_argument('--samples', type=int)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.endpoint is None:
        main()
    else:
        worker(args.endpoint, args.samples, args.output)
