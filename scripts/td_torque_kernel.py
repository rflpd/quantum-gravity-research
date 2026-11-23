"""Dimensionless rigid-rotation controls for the Gaussian TD noise kernel."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from numpy.polynomial.legendre import leggauss


def spectral(points, masses, order=32):
    """Return I in mass^2/length for sigma=1, rotation about z."""
    points = np.asarray(points, dtype=float)
    masses = np.asarray(masses, dtype=float)
    if points.shape != (len(masses), 3) or not np.isfinite(points).all() or not np.isfinite(masses).all() or np.any(masses < 0):
        raise ValueError('Finite 3D points and nonnegative masses required')
    nodes, weights = leggauss(order)
    q, wq = 4.5 * (nodes + 1), 4.5 * weights
    phi = np.arange(2 * order) * np.pi / order
    u = nodes[:, None]
    directions = np.stack(np.broadcast_arrays(np.sqrt(1-u*u)*np.cos(phi),
                          np.sqrt(1-u*u)*np.sin(phi), u), axis=-1).reshape(-1, 3)
    wa = np.repeat(weights, len(phi)) * np.pi / order
    velocities = np.column_stack([-points[:, 1], points[:, 0], np.zeros(len(points))])
    total = 0.
    for radial, weight in zip(q, wq):
        k = radial * directions
        derivative = ((k @ velocities.T) * np.exp(-1j * (k @ points.T))) @ masses
        total += weight * np.exp(-radial**2) * np.dot(wa, abs(derivative)**2)
    return float(total / (2 * np.pi**2))


def position_difference(points, masses, angle):
    """40-digit finite branch difference, independent position-space kernel."""
    with mp.workdps(40):
        theta = mp.mpf(str(angle))
        pts = [[mp.mpf(str(x)) for x in p] for p in points]
        ms = [mp.mpf(str(m)) for m in masses]
        rotated = [[mp.cos(theta)*x-mp.sin(theta)*y,
                    mp.sin(theta)*x+mp.cos(theta)*y, z] for x, y, z in pts]

        def overlap(other):
            value = mp.mpf(0)
            for i, p in enumerate(pts):
                for j, r in enumerate(other):
                    distance = mp.sqrt(sum((x-y)**2 for x, y in zip(p, r)))
                    kernel = mp.erf(distance/2)/distance if distance else 1/mp.sqrt(mp.pi)
                    value += ms[i]*ms[j]*kernel
            return value

        return float(2*(overlap(pts)-overlap(rotated))/theta**2)


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/derived/td-torque-kernel-v1'
    out.mkdir(exist_ok=False)
    fixtures = [('point', [[1., 0., 0.]], [1.]),
                ('axis', [[0., 0., .7]], [1.]),
                ('asymmetric', [[1., 0., .2], [-.4, .7, -.3]], [1., .6])]
    rows = []
    for name, points, masses in fixtures:
        low, high = spectral(points, masses, 24), spectral(points, masses, 40)
        coarse = position_difference(points, masses, .001)
        fine = position_difference(points, masses, .0005)
        extrapolated = (4*fine-coarse)/3
        rows.append(dict(name=name, points=points, masses=masses,
                         spectral24=low, spectral40=high, position_coarse=coarse,
                         position_fine=fine, position_extrapolated=extrapolated,
                         passed=abs(high-extrapolated)<1e-10 and abs(high-low)<1e-9 and high>=0))
    paths = [Path(__file__), root/'tests/test_td_torque_kernel.py',
             root/'docs/td_torque_derivation_20260925.md',
             root/'data/raw/td-original-sources-v1/receipts.json']
    result = dict(rows=rows, point_exact=1/(6*np.sqrt(np.pi)),
                  hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  passed=all(r['passed'] for r in rows), experimental_bound=False)
    (out/'checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['passed']:
        raise RuntimeError('Kernel checks failed; output retained')


if __name__ == '__main__':
    main()
