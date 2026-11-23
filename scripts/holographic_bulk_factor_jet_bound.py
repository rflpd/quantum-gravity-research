"""Exact-arithmetic factor-truncation bounds for frozen finite field coefficients."""
import json

import numpy as np

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing
from holographic_bulk_spectral_factor_bound import require_ieee_rounding


def upper(value):
    result = np.nextafter(value, np.inf)
    if not np.all(np.isfinite(result)) or np.any(result < 0):
        raise ValueError('Nonnegative finite upper arithmetic required.')
    return result


def mul(a, b):
    if np.any(np.asarray(a) < 0) or np.any(np.asarray(b) < 0):
        raise ValueError('Nonnegative factors required.')
    return upper(np.asarray(a)*b)


def add(a, b):
    if np.any(np.asarray(a) < 0) or np.any(np.asarray(b) < 0):
        raise ValueError('Nonnegative summands required.')
    return upper(np.asarray(a)+b)


def row_norms(matrix):
    require_ieee_rounding()
    matrix = np.asarray(matrix)
    if matrix.dtype != np.float64 or matrix.ndim != 2 or not matrix.size or not np.all(np.isfinite(matrix)):
        raise ValueError('Require nonempty finite binary64 rows.')
    total = np.zeros(len(matrix))
    for column in matrix.T:
        total = add(total, mul(np.abs(column), np.abs(column)))
    return upper(np.sqrt(total))


def positive_sum(values):
    result = np.float64(0.)
    for value in np.asarray(values).ravel():
        result = add(result, value)
    return float(result)


def stress_error(z, field, gradient, delta_field, delta_gradient):
    """Frobenius T and scalar-square bounds for each leg; all arguments are upper bounds."""
    if not np.isfinite(z) or z <= .4:
        raise ValueError('Require finite exterior depth.')
    sqrt2, sqrt3 = upper(np.sqrt(2.)), upper(np.sqrt(3.))
    gradient_square = mul(add(mul(2., gradient), delta_gradient), delta_gradient)
    field_square = mul(add(mul(2., field), delta_field), delta_field)
    denominator = np.nextafter(8*np.nextafter(z*z, -np.inf), -np.inf)
    if denominator <= 0 or not np.isfinite(denominator):
        raise ValueError('Invalid lower stress denominator.')
    gradient_factor = add(1., mul(.5, sqrt3))
    field_factor = upper(mul(3., sqrt3)/denominator)
    tensor = mul(sqrt2, add(mul(gradient_factor, gradient_square), mul(field_factor, field_square)))
    square = mul(sqrt2, field_square)
    return tensor, square


def propagate(z, norms, weights, pnorm, pznorm, perror, pzerror):
    require_ieee_rounding()
    norms, weights = np.asarray(norms), np.asarray(weights)
    if norms.ndim != 2 or norms.shape[1] != 4 or weights.shape != (len(norms),) or not len(norms):
        raise ValueError('Require four coefficient norms and one weight per leg.')
    if not np.all(np.isfinite(norms)) or np.any(norms < 0) or not np.all(np.isfinite(weights)) or np.any(weights < 0):
        raise ValueError('Invalid norms or original nonnegative weights.')
    if not np.isfinite(z) or z <= .4:
        raise ValueError('Require finite exterior depth.')
    c0, c1, d0, d1 = norms.T
    pairs = (mul(c0, d0), mul(c1, d0), mul(c0, d1))
    root = upper(np.sqrt(z))
    inverse = upper(1./np.nextafter(2*z, -np.inf))
    def jets(p, pz):
        psi = mul(pairs[0], p)
        field = mul(root, psi)
        dz = mul(root, add(mul(pairs[0], pz), mul(psi, inverse)))
        dx, dy = mul(root, mul(pairs[1], p)), mul(root, mul(pairs[2], p))
        return field, row_norms(np.column_stack((dz, dx, dy)))
    field, gradient = jets(pnorm, pznorm)
    df, dg = jets(perror, pzerror)
    tensor, square = stress_error(z, field, gradient, df, dg)
    return dict(field_error_max=float(df.max()), gradient_error_max=float(dg.max()),
                weighted_tensor_frobenius_upper=positive_sum(mul(weights, tensor)),
                weighted_square_absolute_upper=positive_sum(mul(weights, square)),
                field_majorant_max=float(field.max()), gradient_majorant_max=float(gradient.max()))


def coefficient_norms(calc, point, batch=128):
    k, q = calc.pk, calc.pq
    density = np.exp(-.5*.16**2*k*k)*calc.wk[calc.ik]/np.pi
    yphase = np.exp(1j*point[1]*q)*calc.wq[calc.iq]/np.pi
    output = []
    for start in range(0, len(calc.bx), batch):
        sl = slice(start, start+batch)
        phase = (point[0]-calc.bx[sl, None])*k
        c0, c1 = np.cos(phase)*density, -k*np.sin(phase)*density
        dy = calc.fy[sl][:, calc.iq]*yphase
        d0, d1 = np.ascontiguousarray(dy.real), np.ascontiguousarray((dy*(1j*q)).real)
        output.append(np.column_stack([row_norms(a) for a in (c0, c1, d0, d1)]))
    return np.concatenate(output)


def main():
    name = 'data/derived/holographic-bulk-spectral-factor-bound-v1/report.json'
    path = ROOT/name
    prior = json.loads(path.read_text())
    validate_hashes(ROOT, prior['sha256'])
    validate_hashes(path.parent, prior['checkpoint_sha256'])
    hashes = dict(prior['sha256'])
    for item in (name, 'scripts/holographic_bulk_factor_jet_bound.py',
                 'tests/test_holographic_bulk_factor_jet_bound.py',
                 'docs/holographic_bulk_factor_jet_protocol_20261015.md'):
        hashes[item] = sha256(ROOT/item)
    cases = {(r['order'], r['z'], r['matrix']): r['certificate'] for r in prior['rows']}
    out = ROOT/'data/derived/holographic-bulk-factor-jet-bound-v1'
    out.mkdir(parents=True, exist_ok=False)
    rows, artifacts = [], {}
    for source in (48, 64):
        for order in (24, 32):
            calc = ExteriorFourierRing(source=source, order=order, cutoff=128., radial_order=36, transition=64)
            for index, point in enumerate(((.3, .4), (0., 0.))):
                norms = coefficient_norms(calc, point)
                artifact = f's{source}-order{order}-xy{index}.npz'
                np.savez(out/artifact, norms=norms, weights=calc.weights, point=point)
                artifacts[artifact] = sha256(out/artifact)
                for z in sorted({r['z'] for r in prior['rows']}):
                    p, pz = cases[order, z, 'P'], cases[order, z, 'Pz']
                    result = propagate(z, norms, calc.weights, p['target_frobenius_upper'], pz['target_frobenius_upper'],
                                       p['residual_frobenius_upper'], pz['residual_frobenius_upper'])
                    rows.append(dict(source=source, order=order, point=list(point), z=z, artifact=artifact, bounds=result))
                print(f'Completed coefficient set {len(artifacts)}/8', flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, artifacts)
    write_json(out/'report.json', dict(sha256=hashes, checkpoint_sha256=artifacts, rows=rows,
        scope='Exact-arithmetic factor-truncation bounds for frozen finite coefficient vectors, full original nonnegative source weights, four depths and two planar points. Excludes coefficient construction error, rounded BLAS association/evaluation, continuum quadrature and Green-function/integrated metric error. No production adoption.'))


if __name__ == '__main__':
    main()
