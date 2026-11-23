"""Interval majorant for the ideal omitted |kx|>K strip, with all qy included."""
import hashlib
import json

import numpy as np
from mpmath.ctx_iv import MPIntervalContext

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_source_bound import exact_float, encode_interval, source_grid
from holographic_bulk_exterior_atomic_tail_bridge import certify

ATOMS = 'data/derived/holographic-bulk-exterior-atomic-tail-bridge-v1/report.json'


def bound(ctx, z, cutoff, mass, nodes, atoms, depth_damping=False):
    radius, ell = exact_float(ctx, .4), exact_float(ctx, .16)
    if z.a < radius.b or cutoff.a <= 0 or mass.a < 0 or len(nodes) != len(atoms) or not nodes:
        raise ValueError('Require exterior z, positive cutoff, nonnegative mass and a nonempty measure.')
    if any(r.a < 0 or r.b >= radius.a or a.a < 0 for r, a in zip(nodes, atoms)):
        raise ValueError('Invalid positive radial measure or support.')
    n = ctx.sqrt(2*ctx.pi)
    b1 = ctx.exp(-ell**2*cutoff**2/2)/ell**2
    b0 = b1/cutoff
    s0 = sum((a*ctx.sqrt(2)/ctx.pi*(1/(z-r)+1/(z+r)) for r, a in zip(nodes, atoms)), ctx.mpf(0))
    s1 = sum((a*2/ctx.pi*((z-r)**-2+(z+r)**-2) for r, a in zip(nodes, atoms)), ctx.mpf(0))
    if depth_damping:
        dpsi, dx, dy = ctx.mpf(0), ctx.mpf(0), ctx.mpf(0)
        for r, a in zip(nodes, atoms):
            for h in (z-r, z+r):
                c = h/ctx.sqrt(2)
                exponential = ctx.exp(-ell**2*cutoff**2/2-c*cutoff)
                d0, d1 = exponential/(ell**2*cutoff+c), exponential/ell**2
                a0, a1 = ctx.sqrt(2)/(ctx.pi*h), 2/(ctx.pi*h*h)
                dpsi += n*a*d0*a0/(2*ctx.pi)
                dx += n*a*d1*a0/(2*ctx.pi)
                dy += n*a*d0*a1/(2*ctx.pi)
    else:
        dpsi = n*b0*s0/(2*ctx.pi)
        dx, dy = n*b1*s0/(2*ctx.pi), n*b0*s1/(2*ctx.pi)
    dz = dx+dy
    df = ctx.sqrt(z)*dpsi
    dg = ctx.sqrt(z)*ctx.sqrt((dz+dpsi/(2*z))**2+dx**2+dy**2)
    m2 = sum((a/(z-r)**2 for r, a in zip(nodes, atoms)), ctx.mpf(0))
    m3 = sum((a/(z-r)**3 for r, a in zip(nodes, atoms)), ctx.mpf(0))
    psi = n*m2/(2*ctx.pi)
    gradpsi = ctx.sqrt(2)*n*m3/ctx.pi
    f = ctx.sqrt(z)*psi
    g = ctx.sqrt(z)*(gradpsi+psi/(2*z))
    stress = ctx.sqrt(2)*mass*((1+ctx.sqrt(3)/2)*(2*g+dg)*dg
                              +3*ctx.sqrt(3)/(8*z*z)*(2*f+df)*df)
    square = ctx.sqrt(2)*mass*(2*f+df)*df
    return dict(B0=b0, B1=b1, delta_psi=dpsi, delta_psi_x=dx, delta_psi_y=dy,
                delta_psi_z=dz, delta_field=df, delta_gradient_norm=dg,
                full_field_bound=f, full_gradient_norm_bound=g,
                covariant_stress_difference_bound=stress, scalar_square_difference_bound=square)


def evaluate(certificate, dps=50):
    if isinstance(dps, bool) or not isinstance(dps, int) or dps < 20:
        raise ValueError('Require integer interval precision >=20.')
    ctx = MPIntervalContext()
    ctx.dps = dps
    nodes = [exact_float(ctx, x) for x in certificate['nodes']]
    atoms = [exact_float(ctx, x) for x in certificate['atomic_weights']]
    rows, source_inputs = [], {}
    for ns in (48, 64):
        weights = source_grid(ns, 2*ns)[2]
        if np.any(weights < 0) or not np.all(np.isfinite(weights)):
            raise ValueError('Source weights invalid.')
        mass = 2*sum((exact_float(ctx, x) for x in weights), ctx.mpf(0))
        source_inputs[str(ns)] = dict(mass=encode_interval(mass), onecap_weights_sha256=hashlib.sha256(weights.tobytes()).hexdigest())
        if ns == 64 and source_inputs['64']['onecap_weights_sha256'] != certificate['source64_array_sha256']['weights']:
            raise ValueError('Source64 weights differ from atomic certificate.')
        for z in (.4, .401, .8, 1., 2., 10.):
            for cutoff in (48., 64.):
                for damping in (False, True):
                    result = bound(ctx, exact_float(ctx, z), exact_float(ctx, cutoff), mass, nodes, atoms, damping)
                    rows.append(dict(source=ns, z=z, cutoff=cutoff, depth_damping=damping,
                                     bounds={k: encode_interval(v) for k, v in result.items()}))
    return dict(interval_dps=dps, source_inputs=source_inputs, rows=rows,
                uniform_exterior_rows='z=.4 rows bound all z>=.4 by the reviewed monotonicity argument.',
                scope='Ideal continuous capped-Gaussian transform of frozen radial atoms with exact sqrt(2*pi). '
                      'Difference full kx versus |kx|<=K, qy over the entire real line in BOTH. '
                      'Not finite q cutoff, cap/momentum quadrature, float arithmetic, full finite-ball error, '
                      'continuous radial/source equivalence, metric or entropy certificate.')


def main():
    certificate = json.loads((ROOT/ATOMS).read_text())
    validate_hashes(ROOT, certificate['sha256'])
    q = certificate['normalization']['lower']
    normalization = int(q['numerator'])/int(q['denominator'])
    replay = certify(certificate['nodes'], certificate['atomic_weights'], normalization, certificate['interval_dps'])
    if replay != {k: certificate[k] for k in replay} or not all(certificate['gates'].values()):
        raise ValueError('Atomic certificate replay failed.')
    result = evaluate(certificate)
    hashes = dict(certificate['sha256'])
    for name in (ATOMS, 'scripts/holographic_bulk_exterior_k_tail_bound.py',
                 'tests/test_holographic_bulk_exterior_k_tail_bound.py',
                 'docs/holographic_bulk_exterior_k_tail_review_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    result['sha256'] = hashes
    out = ROOT/'data/derived/holographic-bulk-exterior-k-tail-bound-v1'
    out.mkdir(parents=True, exist_ok=False)
    write_json(out/'report.json', result)
    for row in result['rows']:
        if row['source'] == 64 and row['z'] == .4:
            print(row['cutoff'], row['depth_damping'], row['bounds']['covariant_stress_difference_bound']['display'], flush=True)


if __name__ == '__main__':
    main()
