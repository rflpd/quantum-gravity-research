"""Explicit test-harness overrides for trajectory/radial tolerance isolation."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

from scipy.integrate import solve_ivp
from scipy.optimize import brentq

import direct_wave_panel_quadrature as panel
import direct_wave_piecewise_integral as radial
from direct_wave_generic_plunge import trajectory, geometry


CASES = [
    dict(name='shared', trajectory_rtol=1e-11, radial_rtol=1e-12, radial_step=.02, panels=32, endpoint=-50.),
    dict(name='trajectory_tight', trajectory_rtol=1e-13, radial_rtol=1e-12, radial_step=.02, panels=32, endpoint=-50.),
    dict(name='trajectory_tighter', trajectory_rtol=3e-14, radial_rtol=1e-12, radial_step=.02, panels=32, endpoint=-50.),
    dict(name='both_tight', trajectory_rtol=3e-14, radial_rtol=3e-14, radial_step=.01, panels=32, endpoint=-50.),
    dict(name='both_64', trajectory_rtol=3e-14, radial_rtol=3e-14, radial_step=.01, panels=64, endpoint=-50.),
    dict(name='both_128', trajectory_rtol=3e-14, radial_rtol=3e-14, radial_step=.01, panels=128, endpoint=-50.),
    dict(name='tail_64', trajectory_rtol=3e-14, radial_rtol=3e-14, radial_step=.01, panels=64, endpoint=-60.),
]


def worker(index, output):
    case = CASES[index]

    def common_track(c, endpoint):
        _, track = trajectory(c, endpoint=-70., rtol=case['trajectory_rtol'])
        end = brentq(lambda y: geometry(y, c)[2]-endpoint, 0., 20.)
        return end, track

    def radial_integrator(*args, **kwargs):
        kwargs.update(rtol=case['radial_rtol'], atol=case['radial_rtol']*1e-3,
                      max_step=case['radial_step'])
        return solve_ivp(*args, **kwargs)

    # Test-scoped overrides keep the earlier executable controls unchanged.
    with patch.object(panel, 'trajectory', common_track), patch.object(radial, 'solve_ivp', radial_integrator):
        panel.worker(-.5, case['endpoint'], case['panels'], 32, output)


def main():
    out = Path('data/derived/direct-wave-precision-controls-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for index, case in enumerate(CASES):
        path = out/(case['name']+'.json')
        row = dict(case)
        try:
            result = subprocess.run([sys.executable, __file__, '--case', str(index), '--output', str(path)],
                capture_output=True, text=True, timeout=45,
                env={**os.environ, 'OPENBLAS_NUM_THREADS': '1', 'OMP_NUM_THREADS': '1'})
            row.update(status='complete' if result.returncode == 0 else 'failed',
                       exit_code=result.returncode, stderr=result.stderr, stdout=result.stdout)
            if result.returncode == 0:
                row.update(json.loads(path.read_text()))
        except subprocess.TimeoutExpired:
            row['status'] = 'timeout_child_killed_and_reaped'
        rows.append(row)
        report = dict(scope='Negative-frequency numerical tolerance controls, shared trajectory endpoint -70',
                      scripts={p: hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in
                        [__file__, panel.__file__, radial.__file__]}, rows=rows)
        (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
        print(json.dumps(row), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--case', type=int)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.case is None:
        main()
    else:
        worker(args.case, args.output)
