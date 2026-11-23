"""Time-limited independent boundary-condition solver diagnostics."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

import numpy as np
from scipy.optimize import brentq
from pybhpt.radial import RadialTeukolsky

from direct_wave_generic_plunge import setup, geometry
from direct_wave_radial_gate import tortoise


def radii():
    c = setup(.7)
    points = [geometry(brentq(lambda y: geometry(y, c)[2]-target, 0., 10.), c)[0]
              for target in (-10., -20., -30., -40.)]
    return np.sort(np.array(points+[2.2, 3., 3.5]))


def worker(method, bc, output):
    r = radii()
    solver = RadialTeukolsky(-2, 2, 2, .7, .5, r)
    solver.solve(method=method, bc=bc)
    np.savez(output, r=r, value=solver.radialsolutions(bc), derivative=solver.radialderivatives(bc))


def main():
    out = Path('data/derived/direct-wave-radial-isolation-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for method in ('MST', 'TEUK', 'GSN'):
        for bc in ('In', 'Up'):
            path = out/f'{method}_{bc}.npz'
            started = time.monotonic()
            row = dict(method=method, bc=bc, timeout_seconds=15)
            try:
                result = subprocess.run([sys.executable, __file__, '--method', method, '--bc', bc,
                                         '--output', str(path)], capture_output=True, text=True, timeout=15,
                                        env={**os.environ, 'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'})
                row.update(status='complete' if result.returncode == 0 else 'failed',
                           exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)
                if result.returncode == 0:
                    row['sha256'] = hashlib.sha256(path.read_bytes()).hexdigest()
            except subprocess.TimeoutExpired:
                # subprocess.run kills and reaps its child before raising here.
                row['status'] = 'timeout_child_killed_and_reaped'
            row['elapsed_seconds'] = time.monotonic()-started
            rows.append(row)
            (out/'status.json').write_text(json.dumps(rows, indent=2)+'\n')
            print(json.dumps(row), flush=True)
    successful = {(row['method'], row['bc']): np.load(out/f"{row['method']}_{row['bc']}.npz")
                  for row in rows if row['status'] == 'complete'}
    comparisons = {}
    for bc in ('In', 'Up'):
        if ('MST', bc) not in successful:
            continue
        ref = successful['MST', bc]
        for method in ('TEUK', 'GSN'):
            if (method, bc) in successful:
                actual = successful[method, bc]
                comparisons[method+'_'+bc] = {
                    key: (abs(actual[key]-ref[key])/np.maximum(abs(ref[key]), 1e-300)).tolist()
                    for key in ('value', 'derivative')}
    near_control = {}
    r = radii()
    rp = 1+np.sqrt(1-.7**2)
    leading = ((r-rp)*(r-(2-rp)))**2*np.exp(-1j*(.5-.7/rp)*tortoise(r, .7))
    for (method, bc), data in successful.items():
        if bc == 'In':
            near_control[method] = abs(data['value']/leading-1).tolist()
    report = dict(scope='Single frequency boundary isolation; MST is a comparator, not assumed truth',
                  script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  radii=r.tolist(), rstar=tortoise(r, .7).tolist(), runs=rows,
                  relative_to_mst=comparisons, ingoing_leading_asymptote_error=near_control)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--method')
    parser.add_argument('--bc')
    parser.add_argument('--output')
    args = parser.parse_args()
    if args.method:
        worker(args.method, args.bc, args.output)
    else:
        main()
