#!/usr/bin/env python3
"""Known massive scalar-loop tensor response in flat space, not black-hole QNMs."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import signal
import time

from audit_retarded_sources import (CONFIG_HASH, CONTRACT_HASH, OUTPUT, RAW, ROOT,
                                    digest, load_config, source_records)
import mpmath as mp
import numpy as np
import scipy
from scipy.integrate import quad


def finite(value, positive=False):
    if isinstance(value, bool):
        raise ValueError('Expected a finite real number, not bool')
    value = mp.mpf(value)
    if not mp.isfinite(value) or (positive and value <= 0):
        raise ValueError('Expected a finite real number in the stated domain')
    return value


def finite_complex(value):
    if isinstance(value, bool):
        raise ValueError('Expected finite complex argument')
    value = mp.mpc(value)
    if not mp.isfinite(value):
        raise ValueError('Expected finite complex argument')
    return value


def tensor_density(s, mass=1):
    """AMP B37a, dimensionful rho_T(s); not the normalized lifetime rho."""
    s, mass = finite(s), finite(mass, True)
    if s <= 4*mass**2:
        return mp.mpf(0)
    return mp.sqrt(1-4*mass**2/s)*(s/4-mass**2)**2/(60*mp.pi**2)


def fhat_closed(q, frequency_sign=1):
    """960*pi^2*F_T from AMP B44/B46/B47, with explicit real cut lips."""
    q = finite_complex(q)
    if frequency_sign not in (-1, 1) or isinstance(frequency_sign, bool):
        raise ValueError('Frequency sign must be +1 or -1')
    if q == 0:
        return mp.mpc(0)
    z2 = 1+4/q
    if q.imag == 0 and q.real == -4:
        return mp.mpc(-mp.mpf(2)/5)
    if q.imag == 0 and -4 < q.real < 0:
        b = mp.sqrt(-z2.real)
        i0 = -2+2*b*mp.atan(1/b)
    elif q.imag == 0 and q.real < -4:
        z = mp.sqrt(z2.real)
        i0 = -2+z*mp.log((1+z)/(1-z))-1j*frequency_sign*mp.pi*z
    else:
        z = mp.sqrt(z2)
        i0 = -2+z*mp.log((z+1)/(z-1))
    return -mp.mpf(2)/5-mp.mpf(2)/3*z2+z2*z2*i0


def fhat_quadrature(q):
    """Spectral integral after s/m^2=4/(1-u^2), without a real cut crossing."""
    q = finite_complex(q)
    if q.imag == 0 and q.real <= -4:
        raise ValueError('Use an explicit principal value on or above threshold')
    return 2*q*mp.quad(lambda u: u**6/(4+q*(1-u*u)), [0, mp.mpf('.5'), 1])


def principal_value(x):
    """Independent double-precision weighted quadrature of Re(Fhat(-x))."""
    x = finite(x, True)
    if x <= 4:
        raise ValueError('Principal-value routine requires x>4')
    z = float(mp.sqrt(1-4/x))
    # Factor z^2-u^2=-(u-z)(u+z) for QUADPACK's Cauchy-weight rule.
    result = quad(lambda u: -2*u**6/(u+z), 0, 1, weight='cauchy', wvar=z,
                  epsabs=1e-12, epsrel=1e-12, limit=200, full_output=1)
    if len(result) != 3 or not np.isfinite(result[0]) or not np.isfinite(result[1]):
        raise ValueError('Principal-value quadrature failed')
    return result[0], result[1], result[2]['neval']


def retarded_upper(omega, momentum):
    omega, momentum = finite_complex(omega), finite(momentum)
    if omega.imag <= 0 or momentum < 0:
        raise ValueError('Calibration requires Im(omega)>0 and |p|>=0; no QNM sheet implemented')
    q = momentum*momentum-omega*omega
    return q, fhat_closed(q), fhat_quadrature(q)


def series_coefficients(count):
    if type(count) is not int or not 1 <= count <= 64:
        raise ValueError('Series count must be an integer from 1 to 64')
    coefficient = Fraction(1, 14)
    result = [coefficient]
    for j in range(2, count+1):
        coefficient *= Fraction(-(j-1), 4*j+10)
        result.append(coefficient)
    return result


def low_energy_series(q, terms):
    q = finite(q)
    if abs(q) >= 4:
        raise ValueError('Low-energy series certified only for |q|<4')
    if type(terms) is not int or not 1 <= terms <= 63:
        raise ValueError('Series terms must be an integer from 1 to 63')
    coefficients = series_coefficients(terms+1)
    values = [mp.mpf(c.numerator)/c.denominator for c in coefficients]
    total = sum(c*q**j for j, c in enumerate(values[:-1], start=1))
    remainder_bound = abs(values[-1]*q**(terms+1))/(1-abs(q)/4)
    return total, remainder_bound


def projector_checks(vector):
    k = np.asarray(vector, dtype=float)
    if k.shape != (4,) or not np.all(np.isfinite(k)):
        raise ValueError('Expected finite four-vector')
    eta = np.diag([-1., 1., 1., 1.])
    lower = eta@k
    k2 = k@lower
    if abs(k2) <= 1e-12*max(1, float(k@k)):
        raise ValueError('Null/near-null projectors need a separate limiting prescription')
    theta = eta-np.outer(lower, lower)/k2
    scalar = np.einsum('ab,cd->abcd', theta, theta)/3
    tensor = (np.einsum('ac,bd->abcd', theta, theta)
              + np.einsum('ad,bc->abcd', theta, theta))/2-scalar
    raised = np.einsum('abef,ec,fd->abcd', tensor, eta, eta)
    scalar_raised = np.einsum('abef,ec,fd->abcd', scalar, eta, eta)
    return {'vector': vector, 'k2': float(k2),
            'transverse_max': float(np.max(np.abs(np.einsum('a,abcd->bcd', k, tensor)))),
            'traceless_max': float(np.max(np.abs(np.einsum('ab,abcd->cd', eta, tensor)))),
            'idempotent_max': float(np.max(np.abs(np.einsum('abef,efcd->abcd', raised, tensor)-tensor))),
            'orthogonal_max': float(np.max(np.abs(np.einsum('abef,efcd->abcd', raised, scalar)))),
            'tensor_trace_minus_5': float(np.einsum('abab->', raised)-5),
            'scalar_trace_minus_1': float(np.einsum('abab->', scalar_raised)-1)}


def scaling_audit():
    rows = []
    for s in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        rows.append({'s': str(s), 'L0_length_power': '-2',
                     'printed_deltaL_length_power': str(2*s-2*s),
                     'epsilon_length_power_required_by_printed_operator': '-2',
                     'mass_power_at_fixed_dimensionful_couplings': str(2-2*s),
                     'claimed_mass_power': str(-2*s),
                     'conditional_eikonal_ell_power_with_omega_proportional_to_ell': str(2*s-2),
                     'claimed_eikonal_ell_power': str(2*s)})
    return {'rows': rows, 'verdict': 'NORMALIZATION_UNRESOLVED_DO_NOT_USE_AS_MATCHED_QUANTUM_KERNEL',
            'assumptions': 'Geometric M and ell_nl are lengths; derivatives carry inverse length; fixed microscopic couplings and fixed rescaled mode profile. Eikonal inference additionally assumes k~ell/M and omega~ell/M.',
            'caveat': 'Dimensional/conditional scaling check, not a QNM solve or full refutation; an unstated rescaled coupling could change the interpretation.'}


def calculate(config):
    calc = config['calculation']
    tol = mp.mpf(calc['quadrature_closed_tolerance'])
    rows, cut_rows, complex_rows, series_rows = [], [], [], []
    for q in calc['spacelike_q']:
        closed, integral = fhat_closed(q), fhat_quadrature(q)
        rows.append({'q': q, 'closed': closed, 'spectral_integral': integral,
                     'absolute_difference': abs(closed-integral),
                     'pass': bool(abs(closed-integral) < tol)})
    for x_text in calc['timelike_s_over_m2']:
        x = mp.mpf(x_text)
        plus, minus = fhat_closed(-x, 1), fhat_closed(-x, -1)
        imag_from_density = -960*mp.pi**3*tensor_density(x)/x**2
        if x < 4:
            real_check = mp.re(fhat_quadrature(-x))
            error, evaluations, real_tol = None, None, tol
            method = 'smooth_spectral_integral'
        elif x == 4:
            real_check = -2*mp.quad(lambda u: u**4, [0, 1])
            error, evaluations, real_tol = None, None, tol
            method = 'threshold_endpoint_integral'
        else:
            real_check, error, evaluations = principal_value(x)
            real_tol = mp.mpf(calc['principal_value_tolerance'])
            method = 'QUADPACK_Cauchy_weight'
        residual = abs(mp.re(plus)-real_check)
        cut_rows.append({'s_over_m2': x_text, 'positive_frequency': plus,
                         'negative_frequency': minus, 'real_check': real_check,
                         'quadrature_error_estimate_not_bound': error, 'evaluations': evaluations,
                         'method': method, 'real_residual': residual,
                         'imaginary_part_from_spectral_density': imag_from_density,
                         'Pi_imag_over_pi_rho': -x*x*mp.im(plus)/(960*mp.pi**3*tensor_density(x)) if x>4 else None,
                         'pass': bool(residual < real_tol and abs(mp.im(plus)-imag_from_density) < tol
                                      and abs(minus-mp.conj(plus)) < tol
                                      and (error is None or error < real_tol))})
    for real, imag in calc['upper_half_omega_over_m']:
        omega = mp.mpc(real, imag)
        q, closed, integral = retarded_upper(omega, calc['spatial_momentum_over_m'])
        complex_rows.append({'omega_over_m': omega, 'q': q, 'closed': closed,
                             'spectral_integral': integral, 'absolute_difference': abs(closed-integral),
                             'pass': bool(abs(closed-integral) < tol)})
    for q_text in calc['series_q']:
        q = mp.mpf(q_text)
        exact = fhat_quadrature(q)
        for count in calc['series_terms']:
            approx, bound = low_energy_series(q, count)
            residual = abs(approx-exact)
            series_rows.append({'q': q_text, 'terms': count, 'approximation': approx,
                                'absolute_residual': residual, 'remainder_bound': bound,
                                'pass': bool(residual <= bound+tol)})
    projectors = []
    for vector in calc['projector_four_vectors']:
        row = projector_checks(vector)
        row['pass'] = all(abs(value) < calc['projector_tolerance']
                          for name, value in row.items() if name not in ('vector', 'k2'))
        projectors.append(row)
    collections = [rows, cut_rows, complex_rows, series_rows, projectors]
    passed = all(row['pass'] for collection in collections for row in collection)
    return {'status': 'FLAT_TENSOR_RESPONSE_CALIBRATED_NOT_BLACK_HOLE_PREDICTION' if passed else 'FAILED_PRESERVED',
            'all_checks_pass': passed, 'spacelike': rows, 'timelike': cut_rows,
            'upper_half_plane': complex_rows, 'low_energy': series_rows, 'projectors': projectors,
            'first_eight_series_coefficients': [str(c) for c in series_coefficients(8)],
            'fractional_operator_audit': scaling_audit(),
            'physical_gravitational_QNM_shift': None, 'heavy_cubic_matching': None,
            'limitation': 'Known scalar-loop Minkowski-vacuum tensor channel; no curved stress kernel, state/backreaction solution, QNM continuation, observational inference or independent loop derivation.'}


def serial(value):
    if isinstance(value, mp.mpc):
        return [mp.nstr(value.real, 50), mp.nstr(value.imag, 50)]
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 50)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def timeout_handler(signum, frame):
    raise TimeoutError('Retarded-response calibration wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    config = load_config()
    sources = source_records(config, raw=RAW)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    created = datetime.now(timezone.utc)
    started = time.monotonic()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['numerical_wall_seconds_max'])
    failure = None
    try:
        with mp.workdps(config['calculation']['mpmath_dps']):
            result = serial(calculate(config))
        if not result['all_checks_pass']:
            failure = ValueError('Calibration checks failed; retain ledger')
    except Exception as error:
        failure = error
        result = {'status': 'FAILED_PRESERVED', 'error': f'{type(error).__name__}: {error}'}
    finally:
        signal.alarm(0)
    result.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
                  contract_sha256=CONTRACT_HASH, script_sha256=digest(Path(__file__).read_bytes()),
                  sources=sources, elapsed_seconds=time.monotonic()-started,
                  workers=1, new_acquisition_bytes=0,
                  versions={'mpmath': mp.__version__, 'numpy': np.__version__, 'scipy': scipy.__version__})
    payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if len(payload.encode()) > config['resources']['derived_bytes_max']:
        raise ValueError('Calibration output ceiling exceeded')
    path = OUTPUT/f'calibration_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
    with path.open('x') as stream:
        stream.write(payload)
    print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                      'bytes': path.stat().st_size, 'status': result['status'],
                      'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    if failure:
        raise failure


if __name__ == '__main__':
    main()
