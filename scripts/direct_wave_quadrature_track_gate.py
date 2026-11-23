"""Compare direct trajectory quadrature with DOP853 and source coefficients."""
import hashlib
import json
from pathlib import Path

import numpy as np

from direct_wave_generic_plunge import setup, trajectory
from direct_wave_regular_integral import calculate
from direct_wave_quadrature_track import QuadratureTrack


def main():
    out = Path('data/derived/direct-wave-quadrature-track-v1')
    out.mkdir(exist_ok=False)
    c = setup(.7)
    end, ode = trajectory(c, endpoint=-80, rtol=3e-14)
    y = np.linspace(0, end, 4001)
    rows, tracks = [], []
    for step, order in ((.01, 16), (.005, 32)):
        track = QuadratureTrack(c, end, step, order)
        values = track.sol(y)
        tracks.append(values)
        row, arrays = calculate(-.5, -75, .01, 12, 128, track, c)
        path = out/f'case_{order}.npz'
        np.savez(path, **arrays, track_y=y, track_values=values)
        row.update(step=step, track_order=order,
                   ode_max_difference=np.max(abs(values-ode.sol(y)), axis=1).tolist(),
                   arrays=str(path), arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        rows.append(row)
        print(json.dumps(row), flush=True)
    previous = Path('data/derived/direct-wave-regular-integral-v1/report.json')
    old = json.loads(previous.read_text())['rows'][4]
    z0, z1 = [complex(*r['integral']) for r in rows]
    zold = complex(*old['integral'])
    report = dict(rows=rows, longdouble_bits=np.finfo(np.longdouble).nmant,
        track_refinement_difference=np.max(abs(tracks[1]-tracks[0]), axis=1).tolist(),
        coefficient_refinement_relative=abs(z1-z0)/abs(z1),
        coefficient_ode_relative=abs(z1-zold)/abs(z1),
        scope='Independent numerical trajectory method, shared physical constants and radial source',
        hashes={str(p): hashlib.sha256(p.read_bytes()).hexdigest() for p in
                [Path(__file__), Path('scripts/direct_wave_quadrature_track.py'),
                 Path('scripts/direct_wave_regular_integral.py'), previous]})
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: v for k, v in report.items() if k not in ('rows', 'hashes')}), flush=True)


if __name__ == '__main__':
    main()
