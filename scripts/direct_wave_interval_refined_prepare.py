"""Common exterior quadrature and independently evaluated plunge coordinates."""
import hashlib
import json
from pathlib import Path
import sys
import warnings

import numpy as np
from scipy.optimize import brentq

from direct_wave_quadrature_track import QuadratureTrack


def main():
    raw = Path('data/raw/direct-wave-kerrgeopy-runtime-v1')
    receipt_path = raw / 'receipts.json'
    receipt = json.loads(receipt_path.read_text())
    assert receipt['commit'] == '58dac1d06edaeb6774d8e0775ead2b34bae573e1'
    for row in receipt['receipts']:
        assert hashlib.sha256((raw/row['path']).read_bytes()).hexdigest() == row['sha256']
    sys.path.insert(0, str((raw/'package').resolve()))
    out = Path('data/derived/direct-wave-interval-refined-input-v1')
    out.mkdir(exist_ok=False)
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(cpath.read_text())
    pilot = Path('data/derived/direct-wave-interval-quadrature-pilot-v1')
    pilot_report = json.loads((pilot/'report.json').read_text())
    assert pilot_report['gate_pass'] and pilot_report['orders']==[32,64]
    for path,digest in pilot_report['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==digest
    grid = np.load(pilot/'0.5.npz')
    other = np.load(pilot/'-0.5.npz')
    for key in ('radii','weights','orders'):
        assert np.array_equal(grid[key],other[key])
    radii, weights, orders = (grid[key] for key in ('radii','weights','orders'))
    assert len(radii)==3360
    y = np.sqrt(np.log(c['distance']/(radii-c['rp'])))
    local = QuadratureTrack(c, float(max(y))+.01, .005, 32).sol(y)
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter('always')
        import kerrgeopy
        from kerrgeopy.plunge import plunging_trajectory
        from kerrgeopy.frequencies import plunging_mino_frequencies
        assert Path(kerrgeopy.__file__).resolve().is_relative_to((raw/'package').resolve())
        ur, _ = plunging_mino_frequencies(c['spin'], c['energy'], c['angular'], 0.)
        t, r, theta, phi = plunging_trajectory(c['spin'], c['energy'], c['angular'], 0.,
                                              initial_phases=(0,np.pi,0,0))
        mino = np.array([brentq(lambda lam: r(lam)-radius, 0, np.pi/ur,
                               xtol=5e-15, rtol=1e-14) for radius in radii])
        times, phases = np.asarray(t(mino)), np.asarray(phi(mino))
        errors = dict(time=float(max(abs(times-local[0]))), phi=float(max(abs(phases-local[1]))),
                      radius=float(max(abs(np.asarray(r(mino))-radii))),
                      theta=float(max(abs(np.asarray(theta(mino))-np.pi/2))))
    np.savez(out/'nodes.npz', radii=radii, weights=weights, orders=orders,
             times=times, phases=phases, local_times=local[0], local_phases=local[1], y=y)
    np.savetxt(out/'radii.txt', radii, fmt='%.17g')
    paths = [Path(__file__), cpath, receipt_path, pilot/'report.json', pilot/'0.5.npz', pilot/'-0.5.npz', Path('scripts/direct_wave_quadrature_track.py'),
             out/'nodes.npz', out/'radii.txt']
    report = dict(errors=errors, nodes=len(radii), orders=[32,64], panels=35,
                  interval=[1.8,3.5], warnings=[str(w.message) for w in caught],
                  gate_pass=errors['time']<1e-7 and errors['phi']<1e-8 and
                            errors['radius']<1e-10 and errors['theta']<1e-12,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Common resolved exterior interval, not the full plunge.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__ == '__main__':
    main()
