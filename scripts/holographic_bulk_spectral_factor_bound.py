"""Outward-rounded residual enclosure for finite binary64 spectral matrices.

This bounds P_float - A_float B_float, not continuum quadrature, the state,
field evaluation rounding, or gravitational response error.
"""
import ctypes
import json

import numpy as np
from scipy.linalg import svd

from holographic_bulk_cached_collar_integral import ROOT, sha256, validate_hashes, write_json
from holographic_bulk_exterior_fourier_ring import ExteriorFourierRing


def require_ieee_rounding():
    runtime = ctypes.CDLL(None)
    runtime.fegetround.restype = ctypes.c_int
    if runtime.fegetround() != 0:
        raise ValueError('Require Linux FE_TONEAREST arithmetic.')
    smallest = np.nextafter(np.float64(0.), np.float64(1.))
    if np.float64(smallest)*np.float64(1.) != smallest or smallest <= 0:
        raise ValueError('Gradual underflow required.')


def residual_interval(matrix, left, right):
    require_ieee_rounding()
    matrix, left, right = map(np.asarray, (matrix, left, right))
    if any(a.dtype != np.float64 or a.ndim != 2 or not np.all(np.isfinite(a)) for a in (matrix, left, right)):
        raise ValueError('Require finite binary64 matrices.')
    if not matrix.size or left.shape[0] != matrix.shape[0] or right.shape[1] != matrix.shape[1] or left.shape[1] != right.shape[0]:
        raise ValueError('Incompatible nonempty matrix shapes.')
    lower, upper = np.zeros_like(matrix), np.zeros_like(matrix)
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        for index in range(left.shape[1]):
            product = left[:, index, None]*right[None, index, :]
            lower = np.nextafter(lower+np.nextafter(product, -np.inf), -np.inf)
            upper = np.nextafter(upper+np.nextafter(product, np.inf), np.inf)
        lo = np.nextafter(matrix-upper, -np.inf)
        hi = np.nextafter(matrix-lower, np.inf)
    if not np.all(np.isfinite(lo)) or not np.all(np.isfinite(hi)):
        raise ValueError('Finite interval arithmetic overflowed.')
    return lo, hi


def norm_interval(matrix):
    """Enclose the Frobenius norm of an exact binary64 matrix, without BLAS."""
    require_ieee_rounding()
    matrix = np.asarray(matrix)
    if matrix.dtype != np.float64 or matrix.ndim != 2 or not matrix.size or not np.all(np.isfinite(matrix)):
        raise ValueError('Require a finite nonempty binary64 matrix.')
    low = np.zeros(matrix.shape[0])
    high = np.zeros_like(low)
    with np.errstate(over='ignore', under='ignore', invalid='ignore'):
        for column in matrix.T:
            square = column*column
            low = np.maximum(0., np.nextafter(low+np.maximum(0., np.nextafter(square, -np.inf)), -np.inf))
            high = np.nextafter(high+np.nextafter(square, np.inf), np.inf)
        lo, hi = np.float64(0.), np.float64(0.)
        for a, b in zip(low, high, strict=True):
            lo = np.maximum(0., np.nextafter(lo+a, -np.inf))
            hi = np.nextafter(hi+b, np.inf)
        lo = np.maximum(0., np.nextafter(np.sqrt(lo), -np.inf))
        hi = np.nextafter(np.sqrt(hi), np.inf)
    if not np.isfinite(hi):
        raise ValueError('Finite norm arithmetic overflowed.')
    return float(lo), float(hi)


def certificate(matrix, left, right):
    lo, hi = residual_interval(matrix, left, right)
    radius = np.maximum(np.abs(lo), np.abs(hi))
    residual_upper = norm_interval(radius)[1]
    target_lower, target_upper = norm_interval(matrix)
    relative_upper = float(np.nextafter(residual_upper/target_lower, np.inf)) if target_lower > 0 else None
    return dict(residual_frobenius_upper=residual_upper, target_frobenius_lower=target_lower,
                target_frobenius_upper=target_upper, relative_frobenius_upper=relative_upper,
                maximum_entry_upper=float(radius.max()))


def main():
    inherited = json.loads((ROOT/'data/derived/holographic-bulk-exterior-spatial-run-v1/manifest.json').read_text())
    hashes = dict(inherited['sha256'])
    for name in ('scripts/holographic_bulk_spectral_factor_bound.py',
                 'tests/test_holographic_bulk_spectral_factor_bound.py',
                 'docs/holographic_bulk_spectral_factor_protocol_20261015.md'):
        hashes[name] = sha256(ROOT/name)
    validate_hashes(ROOT, hashes)
    out = ROOT/'data/derived/holographic-bulk-spectral-factor-bound-v1'
    out.mkdir(parents=True, exist_ok=False)
    rows, artifacts = [], {}
    for order in (24, 32):
        calc = ExteriorFourierRing(source=2, order=order, cutoff=128., radial_order=36, transition=64)
        for index, z in enumerate((.4106592704278897, .8, 2., 7.351557289164234)):
            p, pz = calc.multipliers(z)
            for name, matrix in (('P', p), ('Pz', pz)):
                u, s, vh = svd(matrix, full_matrices=False, check_finite=True)
                rank = 64
                left = np.ascontiguousarray(u[:, :rank]*s[:rank])
                right = np.ascontiguousarray(vh[:rank])
                bound = certificate(matrix, left, right)
                file = f'order{order}-z{index}-{name}.npz'
                np.savez(out/file, matrix=matrix, left=left, right=right, singular_values=s)
                artifacts[file] = sha256(out/file)
                row = dict(order=order, z=z, matrix=name, shape=list(matrix.shape), rank=rank,
                           numerical_singular_tail=float(np.linalg.norm(s[rank:])/np.linalg.norm(s)),
                           certificate=bound, artifact=file)
                rows.append(row)
                print(json.dumps(row), flush=True)
    validate_hashes(ROOT, hashes)
    validate_hashes(out, artifacts)
    write_json(out/'report.json', dict(sha256=hashes, checkpoint_sha256=artifacts, rows=rows,
        assumptions='IEEE754 binary64 round-to-nearest for NumPy elementwise multiply/add/subtract/sqrt, gradual underflow and nextafter adjacency. No overflow allowed. No BLAS reductions in interval arithmetic.',
        scope='Enclosures of finite stored P/Pz minus exact products of stored rank64 factors at four depths and two orders. No continuum, source, field/gradient/response or factorized-evaluation rounding certificate; not adopted in production.'))


if __name__ == '__main__':
    main()
