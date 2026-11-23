"""Finite-reporting wrapper for future uses of the frozen factor certificate."""
import math

from holographic_bulk_spectral_factor_bound import certificate


def finite_certificate(matrix, left, right):
    result = certificate(matrix, left, right)
    relative = result['relative_frobenius_upper']
    if relative is None:
        status = 'zero_target_norm_lower_bound'
    elif not math.isfinite(relative):
        result['relative_frobenius_upper'] = None
        status = 'relative_bound_overflow'
    else:
        status = 'finite'
    result['relative_bound_status'] = status
    return result
