"""Enclose frozen radial-atom moments needed by existing ideal-leg tail bounds."""
import argparse
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
from mpmath.ctx_iv import MPIntervalContext

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_source_bound import exact_float, encode_interval, source_grid
from holographic_bulk_exterior_radial_tail_bound import radial_moment_bounds
from holographic_bulk_exterior_spatial_tail_bound import evaluate as replay_tail
from holographic_bulk_collar_smear_transport import CollarWeight

TAIL = 'data/derived/holographic-bulk-exterior-spatial-tail-bound-v1/report.json'


def certify(nodes, atoms, normalization, dps=50):
    if isinstance(dps, bool) or not isinstance(dps, int) or dps < 20:
        raise ValueError('Require integer interval precision >=20.')
    nodes, atoms = np.asarray(nodes, dtype=float), np.asarray(atoms, dtype=float)
    if nodes.ndim != 1 or nodes.shape != atoms.shape or not len(nodes):
        raise ValueError('Require equally sized nonempty vectors.')
    if not np.all(np.isfinite(nodes)) or not np.all(np.isfinite(atoms)) or np.any(atoms < 0):
        raise ValueError('Require finite positive measure.')
    if np.any(nodes <= 0) or np.any(nodes >= .4) or not np.isfinite(normalization) or normalization <= 0:
        raise ValueError('Require interior radial support and positive Q.')
    ctx = MPIntervalContext()
    ctx.dps = dps
    radius, epsilon, q = [exact_float(ctx, v) for v in (.4, .04, normalization)]
    a = [exact_float(ctx, v) for v in atoms]
    z = [exact_float(ctx, v) for v in nodes]
    mass = sum(a, ctx.mpf(0))
    moments = [sum((weight/(radius-depth)**k for weight, depth in zip(a, z)), ctx.mpf(0)) for k in (1, 2, 3)]
    bounds = radial_moment_bounds(ctx, radius, epsilon, q)
    gates = dict(mass=bool(mass.b <= (1/q).a))
    gates.update({f'J{k}': bool(value.b <= upper.a) for k, value, upper in zip((1, 2, 3), moments, bounds)})
    return dict(interval_dps=dps, mass=encode_interval(mass), mass_majorant=encode_interval(1/q),
                moments={f'J{k}': dict(value=encode_interval(value), majorant=encode_interval(upper))
                         for k, value, upper in zip((1, 2, 3), moments, bounds)}, gates=gates,
                normalization=encode_interval(q), radius=encode_interval(radius), epsilon=encode_interval(epsilon),
                nodes=nodes.tolist(), atomic_weights=atoms.tolist(),
                nodes_sha256=hashlib.sha256(nodes.tobytes()).hexdigest(),
                atoms_sha256=hashlib.sha256(atoms.tobytes()).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    old = json.loads((ROOT/TAIL).read_text())
    validate_hashes(ROOT, old['sha256'])
    rebuilt = json.loads(json.dumps(replay_tail(old['interval_dps'])))
    if rebuilt != {key: old[key] for key in rebuilt}:
        raise ValueError('Inherited ideal tail report fails exact replay.')
    weight = CollarWeight(.04, .4, 36)
    atoms = weight.measure*weight.base(weight.z)[0]
    result = certify(weight.z, atoms, weight.normalization)
    for key in ('radius', 'epsilon', 'normalization'):
        if result[key] != old[key]:
            raise ValueError('Tail parameters differ.')
    bx, by, w = source_grid(64, 128)
    if not np.all(np.isfinite(w)) or np.any(w < 0):
        raise ValueError('Source weights must be finite and nonnegative.')
    source_hashes = {name: hashlib.sha256(a.tobytes()).hexdigest() for name, a in (('bx', bx), ('by', by), ('weights', w))}
    if source_hashes != old['source64_array_sha256']:
        raise ValueError('Frozen source64 arrays differ.')
    hashes = dict(old['sha256'])
    for name in (TAIL, 'scripts/holographic_bulk_exterior_fourier_ring.py',
                 'scripts/holographic_bulk_exterior_atomic_tail_bridge.py',
                 'tests/test_holographic_bulk_exterior_atomic_tail_bridge.py',
                 'docs/holographic_bulk_exterior_atomic_tail_review_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    result.update(sha256=hashes, source64_array_sha256=source_hashes,
                  array_dtype=str(atoms.dtype), array_shape=list(atoms.shape),
                  runtime=dict(python=platform.python_version(), numpy=np.__version__),
                  inherited_tail_replayed_exactly=True,
                  certified_target='Positive frozen radial36 atomic measure, source64 frozen centers/weights, '
                                   'exact continuous capped-Gaussian boundary legs and exact sqrt(2*pi) normalization.',
                  inherited_tail_report=TAIL, inherited_tail_label='source64',
                  scope='Moment bridge only. If all gates pass and reviewed proof applies, inherited source64 tail '
                        'majorants cover the specified atomic target. Not finite Fourier/heat/cap quadrature, '
                        'floating contraction error, continuous radial-source equivalence, finite-ball/spatial/source '
                        'convergence, full metric or entropy.')
    args.output.mkdir(parents=True, exist_ok=False)
    write_json(args.output/'report.json', result)
    print(json.dumps(result['gates']))
    if not all(result['gates'].values()):
        raise SystemExit('Atomic moment bridge fails; evidence retained.')


if __name__ == '__main__':
    main()
