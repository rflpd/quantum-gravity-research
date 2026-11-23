"""Supplement finite jet certificates with depth guards and independent coefficient checks."""
from fractions import Fraction
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_factor_jet_bound import propagate
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_metric import source_grid

TARGET = 'data/derived/holographic-bulk-factor-jet-bound-v1/report.json'
MATRICES = 'data/derived/holographic-bulk-spectral-factor-bound-v1/report.json'


def checked_propagate(z, *args):
    depth = np.asarray(z, dtype=np.float64)
    if depth.shape != () or not np.isfinite(depth) or depth <= .4:
        raise ValueError('Require a finite scalar exterior depth.')
    try:
        with np.errstate(over='raise', invalid='raise'):
            twice = np.multiply(2., depth)
            square = np.multiply(depth, depth)
            stress = np.multiply(8., np.nextafter(square, -np.inf))
    except FloatingPointError as exc:
        raise ValueError('Depth denominator intermediate overflow.') from exc
    if not np.all(np.isfinite([twice, square, stress])):
        raise ValueError('Depth denominator intermediate overflow.')
    return propagate(z, *args)


def coefficient_oracle(calc, point, norms):
    # Mirror the frozen evaluator's paired-point axes, then use rational norms.
    xy = np.asarray([point], dtype=float)
    k, q = calc.pk, calc.pq
    indices = [0, len(calc.weights)//2, len(calc.weights)-1]
    density = np.exp(-.5*.16**2*k*k)*calc.wk[calc.ik]/np.pi
    yphase = np.exp(1j*xy[:, 1, None]*q)*calc.wq[calc.iq]/np.pi
    phase = (xy[None, :, 0, None]-calc.bx[indices, None, None])*k
    c0, c1 = np.cos(phase)*density, -k*np.sin(phase)*density
    dy = calc.fy[indices][:, calc.iq][:, None, :]*yphase
    arrays = (c0, c1, dy.real, (dy*(1j*q)).real)
    for number, index in enumerate(indices):
        for column, array in enumerate(arrays):
            exact = sum(Fraction(float(x))**2 for x in array[number, 0])
            if Fraction(float(norms[index, column]))**2 < exact:
                raise ValueError('Stored coefficient norm fails rational oracle.')
    return len(indices)*4


def main():
    path = ROOT/TARGET
    report = json.loads(path.read_text())
    matrices = json.loads((ROOT/MATRICES).read_text())
    validate_hashes(ROOT, report['sha256'])
    validate_hashes(path.parent, report['checkpoint_sha256'])
    validate_hashes(ROOT, matrices['sha256'])
    cases = {(r['order'], r['z'], r['matrix']): r['certificate'] for r in matrices['rows']}
    depths = sorted({r['z'] for r in matrices['rows']})
    expected = {(s, o, xy, z) for s in (48, 64) for o in (24, 32) for xy in ((.3, .4), (0., 0.)) for z in depths}
    seen, outputs, coefficient_checks = set(), [], []
    for source in (48, 64):
        original = np.tile(source_grid(source, 2*source)[2], 2)
        for order in (24, 32):
            calc = ExteriorFourierRing(source=source, order=order, cutoff=128., radial_order=36, transition=64)
            for index, point in enumerate(((.3, .4), (0., 0.))):
                artifact = f's{source}-order{order}-xy{index}.npz'
                if artifact not in report['checkpoint_sha256']:
                    raise ValueError('Missing coefficient artifact.')
                with np.load(path.parent/artifact, allow_pickle=False) as saved:
                    norms, weights = saved['norms'], saved['weights']
                    np.testing.assert_array_equal(saved['point'], point)
                np.testing.assert_array_equal(weights, original)
                if norms.shape != (len(weights), 4) or not np.all(np.isfinite(norms)) or np.any(norms < 0):
                    raise ValueError('Invalid stored coefficient norms.')
                checked = coefficient_oracle(calc, point, norms)
                coefficient_checks.append(dict(source=source, order=order, point=point, oracle_norms=checked,
                    original_weights_exact=True, zero_weights=int(np.count_nonzero(weights == 0))))
                for row in (r for r in report['rows'] if r['artifact'] == artifact):
                    key = row['source'], row['order'], tuple(row['point']), row['z']
                    if key not in expected or key in seen or key[:3] != (source, order, point):
                        raise ValueError('Unexpected or duplicate jet case.')
                    seen.add(key)
                    p, pz = cases[order, row['z'], 'P'], cases[order, row['z'], 'Pz']
                    result = checked_propagate(row['z'], norms, weights, p['target_frobenius_upper'], pz['target_frobenius_upper'],
                                               p['residual_frobenius_upper'], pz['residual_frobenius_upper'])
                    if result != row['bounds']:
                        raise ValueError('Jet bounds fail exact replay.')
                    outputs.append(dict(source=source, order=order, point=point, z=row['z'], exact_replay=True))
    if seen != expected or len(report['rows']) != 32 or len(report['checkpoint_sha256']) != 8:
        raise ValueError('Incomplete or extra jet-bound cases.')
    hashes = dict(report['sha256'])
    for name in (TARGET, 'scripts/holographic_bulk_factor_jet_audit.py',
                 'tests/test_holographic_bulk_factor_jet_audit.py',
                 'docs/holographic_bulk_factor_jet_review_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    out = ROOT/'data/derived/holographic-bulk-factor-jet-audit-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', dict(sha256=hashes, rows=outputs, coefficient_checks=coefficient_checks,
        scope='All32 saved propagation bounds exactly replayed; all8 weight arrays match original source including zeros;96 sampled coefficient norms independently checked using rational sums. Not a full coefficient regeneration or floating field/Green response certificate.'))
    print(json.dumps(dict(cases=len(outputs), coefficient_norms=sum(r['oracle_norms'] for r in coefficient_checks))), flush=True)


if __name__ == '__main__':
    main()
