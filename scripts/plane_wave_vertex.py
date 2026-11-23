#!/usr/bin/env python3
"""Check pre-caustic graviton modes and relative separated scalar-loop vertices."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import shutil
import signal
import time

import mpmath as mp
import numpy as np

from geometry_bridge_benchmark import ROOT, check_budget, digest
from retarded_response_calibration import finite
from scalar_loop_normalization import serial

CONFIG = ROOT/'config/discovery_plane_wave_vertex_v1.json'
CONTRACT = ROOT/'docs/plane_wave_vertex_contract_20260918.md'
CONFIG_HASH = 'c558f9e3762f49dff2b864031657a6528277a8ccc6f44a3b9047fa8420142260'
CONTRACT_HASH = '4b6cc895ed1ce98d9c809c41a6d8b058a06895cb54e48f776719f0739fda228f'
OUTPUT = ROOT/'data/derived/plane-wave-vertex-v1'
CROSS = [[0, 1], [1, 0]]
PLUS = [[1, 0], [0, -1]]


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen plane-wave inputs changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    return config


def pair(values):
    if len(values) != 2:
        raise ValueError('Require two tidal eigenvalues')
    return [finite(v) for v in values]


def polarization(values):
    if len(values) != 2 or any(len(row) != 2 for row in values):
        raise ValueError('Require 2x2 polarization')
    p = [[finite(v) for v in row] for row in values]
    if p[0][1] != p[1][0] or p[0][0]+p[1][1] != 0 or not any(v for row in p for v in row):
        raise ValueError('Require nonzero symmetric traceless polarization')
    return p


def jacobi(h, u):
    if h > 0:
        r = mp.sqrt(h)
        return mp.sin(r*u)/r, mp.cos(r*u)
    if h < 0:
        r = mp.sqrt(-h)
        return mp.sinh(r*u)/r, mp.cosh(r*u)
    return u, mp.mpf(1)


def pre_caustic(h, u):
    if any(value > 0 and abs(u)*mp.sqrt(value) >= mp.pi/2 for value in h):
        raise ValueError('Outside the first Rosen pre-caustic patch')


def background(h, u):
    h, u = pair(h), finite(u)
    pre_caustic(h, u)
    e = [jacobi(v, u)[1] for v in h]
    ep = [-v*jacobi(v, u)[0] for v in h]
    epp = [-v*w for v, w in zip(h, e)]
    g, dg, ddg = (mp.zeros(4) for _ in range(3))
    g[0, 1] = g[1, 0] = 1
    for i in range(2):
        g[i+2, i+2] = e[i]**2
        dg[i+2, i+2] = 2*e[i]*ep[i]
        ddg[i+2, i+2] = 2*(ep[i]**2+e[i]*epp[i])
    inv = g**-1
    dinv = -inv*dg*inv
    gamma, dgamma = ([[[mp.mpf(0) for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(2))
    for a, b, c in itertools.product(range(4), repeat=3):
        for d in range(4):
            first = (int(b == 0)*dg[d, c]+int(c == 0)*dg[d, b]-int(d == 0)*dg[b, c])
            second = (int(b == 0)*ddg[d, c]+int(c == 0)*ddg[d, b]-int(d == 0)*ddg[b, c])
            gamma[a][b][c] += inv[a, d]*first/2
            dgamma[a][b][c] += (dinv[a, d]*first+inv[a, d]*second)/2
    riemann = [[[[mp.mpf(0) for _ in range(4)] for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for a, b, c, d in itertools.product(range(4), repeat=4):
        riemann[a][b][c][d] = (int(c == 0)*dgamma[a][d][b]-int(d == 0)*dgamma[a][c][b]
            +sum(gamma[a][c][q]*gamma[q][d][b]-gamma[a][d][q]*gamma[q][c][b] for q in range(4)))
    ricci = mp.matrix([[sum(riemann[a][b][a][d] for a in range(4)) for d in range(4)] for b in range(4)])
    return g, inv, gamma, dgamma, riemann, ricci


def mode(h, u, omega, p, longitudinal=True):
    e = [jacobi(v, u)[1] for v in h]
    expansion = [-v*jacobi(v, u)[0]/w for v, w in zip(h, e)]
    amplitude = 1/mp.sqrt(e[0]*e[1])
    tensor = mp.zeros(4)
    for i, j in itertools.product(range(2), repeat=2):
        tensor[i+2, j+2] = amplitude*p[i][j]/(e[i]*e[j])
    if longitudinal:
        tensor[1, 1] = -1j/omega*amplitude*sum(p[i][i]*expansion[i] for i in range(2))
    return tensor


def mode_residual(h, u, omega, p, longitudinal=True):
    h, u, omega, p = pair(h), finite(u), finite(omega, True), polarization(p)
    if sum(h) != 0:
        raise ValueError('Physical vacuum mode check requires Ricci-flat H')
    g, inv, gamma, dgamma, riemann, ricci = background(h, u)
    tensor = mode(h, u, omega, p, longitudinal)
    du = mp.matrix([[mp.diff(lambda v: mode(h, v, omega, p, longitudinal)[a, b], u)
                     for b in range(4)] for a in range(4)])
    duu = mp.matrix([[mp.diff(lambda v: mode(h, v, omega, p, longitudinal)[a, b], u, 2)
                      for b in range(4)] for a in range(4)])
    partial = [du, 1j*omega*tensor, mp.zeros(4), mp.zeros(4)]
    second = [[mp.zeros(4) for _ in range(4)] for _ in range(4)]
    second[0][0], second[0][1], second[1][0], second[1][1] = duu, 1j*omega*du, 1j*omega*du, -omega**2*tensor
    covariant = [mp.matrix([[partial[r][a, b]+sum(gamma[a][r][c]*tensor[c, b]+gamma[b][r][c]*tensor[a, c]
                    for c in range(4)) for b in range(4)] for a in range(4)]) for r in range(4)]
    wave = mp.zeros(4)
    for a, b, s, r in itertools.product(range(4), repeat=4):
        if not inv[s, r]:
            continue
        value = second[s][r][a, b]
        for c in range(4):
            value += (int(s == 0)*(dgamma[a][r][c]*tensor[c, b]+dgamma[b][r][c]*tensor[a, c])
                +gamma[a][r][c]*partial[s][c, b]+gamma[b][r][c]*partial[s][a, c]
                -gamma[c][s][r]*covariant[c][a, b]
                +gamma[a][s][c]*covariant[r][c, b]+gamma[b][s][c]*covariant[r][a, c])
        wave[a, b] += inv[s, r]*value
    for a, b in itertools.product(range(4), repeat=2):
        wave[a, b] += 2*sum(inv[b, e]*riemann[a][c][e][d]*tensor[c, d]
                           for c, d, e in itertools.product(range(4), repeat=3))
    divergence = [sum(covariant[a][a, b] for a in range(4)) for b in range(4)]
    trace = sum(g[a, b]*tensor[a, b] for a, b in itertools.product(range(4), repeat=2))
    norm = sum(mp.conj(tensor[a, b])*g[a, c]*g[b, d]*tensor[c, d]
               for a, b, c, d in itertools.product(range(4), repeat=4))
    expected_norm = sum(v*v for row in p for v in row)/(jacobi(h[0], u)[1]*jacobi(h[1], u)[1])
    tidal_errors = [abs(sum(g[0, a]*riemann[a][i+2][0][i+2] for a in range(4))-h[i]*g[i+2, i+2]) for i in range(2)]
    return {'trace_abs': abs(trace), 'divergence_max_abs': max(map(abs, divergence)),
            'Lichnerowicz_max_abs': max(map(abs, wave)), 'Ricci_max_abs': max(map(abs, ricci)),
            'tidal_component_max_error': max(tidal_errors), 'norm_abs_error': abs(norm-expected_norm),
            'hvv_abs': abs(tensor[1, 1])}


def mode_row(h, u, omega, p, tolerance):
    full = mode_residual(h, u, omega, p)
    omitted = mode_residual(h, u, omega, p, False)
    full_pass = all(value < tolerance for key, value in full.items() if key != 'hvv_abs')
    required = full['hvv_abs'] > tolerance
    omission_detected = max(omitted['divergence_max_abs'], omitted['Lichnerowicz_max_abs']) > tolerance
    return {'H': h, 'u': u, 'omega': omega, 'polarization': p, 'full': full,
            'without_hvv': omitted, 'omission_detection_required': required,
            'omission_detected': omission_detected,
            'pass': bool(full_pass and (not required or omission_detected))}


def polynomial_product(a, b):
    result = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            power = (i+k, j+l)
            result[power] = result.get(power, 0)+c*d
    return result


def add_polynomial(target, source, factor):
    for power, value in source.items():
        target[power] = target.get(power, 0)+factor*value


def spatial_derivative(a, c, proper_time, delta):
    result = {(0, 0): -1j*delta[a]*int(a == c)/(2*proper_time)}
    power = (int(a == 0)+int(c == 0), int(a == 1)+int(c == 1))
    result[power] = delta[a]*delta[c]/(4*proper_time**2)
    return result


def longitudinal_derivative(a, proper_time, delta, t):
    return {(int(a == 0), int(a == 1)): -t*delta[a]/(4*proper_time**2)}


def vertex_polynomial(h, t, xi, omega, p, q, longitudinal=True):
    h, t, xi, omega = pair(h), finite(t, True), finite(xi), finite(omega, True)
    p, q = polarization(p), polarization(q)
    if not 0 < xi < 1:
        raise ValueError('Require 0 < xi < 1')
    pre_caustic(h, t)
    a, b = zip(*(jacobi(v, t) for v in h))
    d = [t/v for v in a]
    delta = [v*w for v, w in zip(b, d)]
    expansion = [v*w/z for v, w, z in zip(h, a, b)]
    T = t/(2*omega*xi*(1-xi))
    T1, T2 = T*xi, T*(1-xi)
    polynomial = {}
    for i, j, k, l in itertools.product(range(2), repeat=4):
        factor = p[i][j]*q[k][l]/(b[k]*b[l])
        if factor:
            add_polynomial(polynomial, polynomial_product(spatial_derivative(i, k, T1, delta),
                spatial_derivative(j, l, T2, delta)), factor)
    if longitudinal:
        hvv = -1j/omega*sum(q[i][i]*expansion[i] for i in range(2))
        for i, j in itertools.product(range(2), repeat=2):
            add_polynomial(polynomial, polynomial_product(longitudinal_derivative(i, T1, delta, t),
                longitudinal_derivative(j, T2, delta, t)), p[i][j]*hvv)
    return polynomial, T, delta, d, b


def gaussian_expectation(polynomial, covariance):
    value = mp.mpc(0)
    for powers, coefficient in polynomial.items():
        if any(n % 2 for n in powers):
            continue
        for n, variance in zip(powers, covariance):
            coefficient *= math.prod(range(1, n, 2))*variance**(n//2)
        value += coefficient
    return value


def hermite_expectation(polynomial, T, xi, delta, order=4):
    if type(order) is not int or order < 3:
        raise ValueError('Quadrature order must resolve quartic polynomials')
    nodes, weights = np.polynomial.hermite.hermgauss(order)
    scale = [complex(mp.exp(1j*mp.pi/4)*mp.sqrt(4*T*xi*(1-xi)/v)) for v in delta]
    return sum(w1*w2*sum(complex(c)*(scale[0]*x)**i*(scale[1]*y)**j
               for (i, j), c in polynomial.items()) for x, w1 in zip(nodes, weights)
               for y, w2 in zip(nodes, weights))/math.pi


def reduced_vertex(d, b, p, q):
    return (sum(p[i][i]*b[i]*d[i] for i in range(2))*sum(q[i][i]*b[i]*d[i] for i in range(2))
            +2*sum(p[i][j]*q[i][j]*d[i]*d[j] for i, j in itertools.product(range(2), repeat=2)))


def vertex_row(h, t, xi, omega, p, q, tolerance, quadrature_tolerance, order):
    xi = finite(xi)
    polynomial, T, delta, d, b = vertex_polynomial(h, t, xi, omega, p, q)
    covariance = [2j*T*xi*(1-xi)/v for v in delta]
    wick = -4*T**2*gaussian_expectation(polynomial, covariance)
    reduced = reduced_vertex(d, b, p, q)
    quadrature = -4*float(T)**2*hermite_expectation(polynomial, T, xi, delta, order)
    omitted, _, _, _, _ = vertex_polynomial(h, t, xi, omega, p, q, False)
    omitted_value = -4*T**2*gaussian_expectation(omitted, covariance)
    scale = max(mp.mpf(1), abs(reduced))
    residual = abs(wick-reduced)/scale
    quadrature_residual = abs(quadrature-complex(reduced))/float(scale)
    a = [jacobi(value, finite(t))[0] for value in pair(h)]
    identity_error = max(abs(d[i]/b[i]-finite(t)*pair(h)[i]*a[i]/b[i]-b[i]*d[i]) for i in range(2))
    return {'H': h, 't': t, 'xi': xi, 'omega': omega, 'observer_polarization': p,
            'source_polarization': q, 'Wick_vertex': wick, 'reduced_vertex': reduced,
            'rotated_Hermite_vertex': mp.mpc(quadrature), 'without_hvv_vertex': omitted_value,
            'hvv_contribution': wick-omitted_value, 'scaled_residual': residual,
            'Hermite_scaled_residual': quadrature_residual, 'Jacobi_identity_abs_error': identity_error,
            'pass': bool(residual < tolerance and quadrature_residual < quadrature_tolerance and identity_error < tolerance)}


def series_product(a, b):
    return [sum(a[i]*b[n-i] for i in range(n+1)) for n in range(3)]


def exact_series(h, p, q):
    h = [F(v) for v in h]
    d = [[F(1), value/6, 7*value**2/360] for value in h]
    b = [[F(1), -value/2, value**2/24] for value in h]
    bd = [series_product(bi, di) for bi, di in zip(b, d)]
    pdiag = [sum(F(p[i][i])*bd[i][n] for i in range(2)) for n in range(3)]
    qdiag = [sum(F(q[i][i])*bd[i][n] for i in range(2)) for n in range(3)]
    kernel = series_product(pdiag, qdiag)
    for i, j in itertools.product(range(2), repeat=2):
        term = series_product(d[i], d[j])
        kernel = [value+2*F(p[i][j])*F(q[i][j])*addition for value, addition in zip(kernel, term)]
    determinant = series_product(d[0], d[1])
    root = [F(1), determinant[1]/2, (determinant[2]-determinant[1]**2/4)/2]
    return series_product(kernel, root)


def series_row(h, p, q, times, bound):
    coefficients = exact_series(h, p, q)
    overlap = sum(F(p[i][j])*F(q[i][j]) for i, j in itertools.product(range(2), repeat=2))/2
    controls = []
    for t in times:
        t = finite(t, True)
        hv = pair(h)
        a, b = zip(*(jacobi(v, t) for v in hv))
        d = [t/v for v in a]
        exact = reduced_vertex(d, b, p, q)*mp.sqrt(d[0]*d[1])
        truncated = sum(mp.mpf(str(coefficient))*t**(2*n) for n, coefficient in enumerate(coefficients))
        residual = abs(exact-truncated)/t**6
        controls.append({'t': t, 'exact_relative_integrand': exact, 'through_t4': truncated,
                         'residual_over_t6': residual, 'pass': bool(residual < bound)})
    return {'H': h, 'observer_polarization': p, 'source_polarization': q,
            't0_t2_t4_coefficients': coefficients, 'small_t_controls': controls,
            'pass': bool(coefficients[0] == 4*overlap and coefficients[1] == sum(F(v) for v in h)*overlap
                         and all(row['pass'] for row in controls))}


def calculate(config):
    c = config['calculation']
    mode_rows = [mode_row(h, u, omega, p, mp.mpf(c['tensor_tolerance']))
        for h, u, omega, p in itertools.product(c['vacuum_tidal_pairs'], c['mode_u'], c['mode_omega'], c['polarizations'])]
    vertices = [vertex_row(h, t, xi, c['vertex_omega'], p, q, mp.mpf(c['vertex_tolerance']),
                          c['quadrature_tolerance'], c['gauss_hermite_order'])
        for h, t, xi, p, q in itertools.product(c['vertex_tidal_pairs'], c['separations'], c['feynman_xi'],
                                               c['polarizations'], c['polarizations'])]
    series = [series_row(h, p, q, c['small_t'], mp.mpf(c['small_t_residual_over_t6_max']))
        for h, p, q in itertools.product(c['vertex_tidal_pairs'], c['polarizations'], c['polarizations'])]
    return {'status': 'RELATIVE_VERTEX_CHECKED_FULL_CAUSAL_RESPONSE_UNRESOLVED',
            'mode_cases': mode_rows, 'vertex_cases': vertices, 'series_cases': series,
            'all_checks_pass': all(row['pass'] for group in (mode_rows, vertices, series) for row in group),
            'full_contact_terms': None, 'full_curved_Ward_identity': None,
            'global_causal_contour': None, 'curvature_operator_matching': None,
            'physical_gravitational_QNM_shift': None,
            'limitations': ['Separated relative vertex in the first Rosen patch, not a causal susceptibility.',
                'Flat relative normalization fixed to 4 delta; not an author-confirmed source correction.',
                'Isotropic non-vacuum H is only an algebra control, not a physical vacuum mode.',
                't2 subtraction check does not establish local contact terms or the curved Ward identity.',
                'Unblinded development and local checks, not an external replication or novelty finding.']}


def timeout_handler(signum, frame):
    raise TimeoutError('Plane-wave numerical wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    created, started = datetime.now(timezone.utc), time.monotonic()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['numerical_wall_seconds_max'])
    failure = None
    try:
        with mp.workdps(config['calculation']['mpmath_dps']):
            result = serial(calculate(config))
        if not result['all_checks_pass']:
            failure = ValueError('Plane-wave checks failed; retain ledger')
    except Exception as error:
        failure = error
        result = {'status': 'FAILED_PRESERVED', 'error': f'{type(error).__name__}: {error}'}
    finally:
        signal.alarm(0)
    result.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH, contract_sha256=CONTRACT_HASH,
        script_sha256=digest(Path(__file__).read_bytes()), dependencies=config['dependencies'],
        elapsed_seconds=time.monotonic()-started, workers=1, new_acquisition_bytes=0,
        cumulative_counted_acquisition_bytes=2173319389,
        versions={'mpmath': mp.__version__, 'numpy': np.__version__})
    payload = json.dumps(result, indent=2, allow_nan=False)+'\n'
    if len(payload.encode()) > config['resources']['derived_bytes_max']:
        raise ValueError('Plane-wave ledger ceiling exceeded')
    path = OUTPUT/f'vertex_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
    with path.open('x') as stream:
        stream.write(payload)
    print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
        'bytes': path.stat().st_size, 'status': result['status'], 'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    if failure:
        raise failure


if __name__ == '__main__':
    main()
