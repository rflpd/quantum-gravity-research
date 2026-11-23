#!/usr/bin/env python3
"""Fixed-grid finite-mass separated stress response, not black-hole ringdown."""

from datetime import datetime, timezone
import fcntl
import itertools
import json
from pathlib import Path
import signal
import time

import mpmath as mp
import numpy as np
from scipy import special

from audit_separated_response_sources import (CONFIG_HASH, CONTRACT_HASH, OUTPUT,
                                              load_config)
from geometry_bridge_benchmark import ROOT, digest
from scalar_loop_normalization import serial

INDEX = ROOT/'data/index/separated_response_sources_v1.json'
INDEX_HASH = '351f5ae59c2f5a446ce602bdeed4eddf438f8d765ee1d2f6a6bc05391bae02da'
DERIVATION = ROOT/'docs/separated_response_derivation_20260918.md'
DERIVATION_HASH = 'debcd5779437514263a9f5222b26f078e046b90d77f3e541856d357d96a943be'
POLARIZATIONS = {'cross': ((0, 1), (1, 0)), 'plus': ((1, 0), (0, -1))}


def load_sources():
    for path, expected in ((INDEX, INDEX_HASH), (DERIVATION, DERIVATION_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen separated response derivation or index changed')
    records = json.loads(INDEX.read_text())['sources']
    for row in records:
        if digest((ROOT/row['path']).read_bytes()) != row['sha256']:
            raise ValueError('Frozen separated response source changed')
    return records


def finite(value):
    if isinstance(value, bool):
        raise ValueError('Boolean is not a physical parameter')
    try:
        number = mp.mpf(value)
    except (ValueError, TypeError) as error:
        raise ValueError('Expected finite real parameter') from error
    if not mp.isfinite(number):
        raise ValueError('Expected finite real parameter')
    return number


def mass_value(value):
    value = finite(value)
    if value < 0:
        raise ValueError('Mass must be nonnegative')
    return value


def geometry(h, U):
    h, U = finite(h), finite(U)
    if h < 0 or U == 0 or mp.sqrt(h)*abs(U) >= mp.pi:
        raise ValueError('Require h>=0 and nonzero separation before first conjugate point')
    if h == 0:
        a, b = (U, U), (mp.mpf(1), mp.mpf(1))
    else:
        k = mp.sqrt(h)
        a = (mp.sin(k*U)/k, mp.sinh(k*U)/k)
        b = (mp.cos(k*U), mp.cosh(k*U))
    d = tuple(U/v for v in a)
    D = tuple(d[i]*b[i] for i in range(2))
    dp = tuple(d[i]*(1/U-b[i]/a[i]) for i in range(2))
    Dp = tuple(b[i]/a[i]-U/a[i]**2 for i in range(2))
    Delta = d[0]*d[1]
    R = mp.sqrt(Delta)
    return {'a': a, 'b': b, 'd': d, 'D': D, 'dp': dp, 'Dp': Dp,
            'Delta': Delta, 'R': R, 'Rp': R*sum(dp[i]/d[i] for i in range(2))/2}


def scalar_jet(z, mass, future=True):
    """Upper timelike boundary and its first two z derivatives, away from z=0."""
    z, mass = finite(z), mass_value(mass)
    if z == 0:
        raise ValueError('Light-cone distributions are not defined by this point function')
    if mass == 0:
        values = (1/(4*mp.pi**2*z), -1/(4*mp.pi**2*z**2), 1/(2*mp.pi**2*z**3))
    else:
        root = mp.sqrt(z)
        values = (mass*mp.besselk(1, mass*root)/(4*mp.pi**2*root),
                  -mass**2*mp.besselk(2, mass*root)/(8*mp.pi**2*z),
                  mass**3*mp.besselk(3, mass*root)/(16*mp.pi**2*root**3))
    return values if future else tuple(mp.conj(v) for v in values)


def world(h, observer, source=(0, 0, 0, 0)):
    if len(observer) != 4 or len(source) != 4:
        raise ValueError('Expected four coordinates at each event')
    u, v, x, y = map(finite, observer)
    up, vp, xp, yp = map(finite, source)
    g = geometry(h, u-up)
    z = 2*(u-up)*(v-vp)+sum(g['D'][i]*(a*a+b*b)-2*g['d'][i]*a*b
                           for i, (a, b) in enumerate(((x, xp), (y, yp))))
    return z, g


def wightman(h, mass, observer, source=(0, 0, 0, 0)):
    z, g = world(h, observer, source)
    return g['R']*scalar_jet(z, mass, observer[0] > source[0])[0]


def source_jet(h, mass, observer):
    """Source transverse gradient and mixed derivative before on-axis restriction."""
    u, v, x, y = map(finite, observer)
    z, g = world(h, (u, v, x, y))
    _, fp, fpp = scalar_jet(z, mass, u > 0)
    pos = (x, y)
    za = (2*v+sum(g['Dp'][i]*pos[i]**2 for i in range(2)),
          2*u, 2*g['D'][0]*x, 2*g['D'][1]*y)
    zc = tuple(-2*g['d'][i]*pos[i] for i in range(2))
    mixed_z = ((-2*g['dp'][0]*x, -2*g['dp'][1]*y), (0, 0),
               (-2*g['d'][0], 0), (0, -2*g['d'][1]))
    Q = [[(g['Rp'] if a == 0 else 0)*fp*zc[c]
          + g['R']*(fpp*za[a]*zc[c]+fp*mixed_z[a][c])
          for c in range(2)] for a in range(4)]
    B = [g['R']*fp*w for w in zc]
    return Q, B


def stress_source_projection(h, mass, observer, polarization, omit_trace=False):
    if polarization not in POLARIZATIONS:
        raise ValueError('Unknown shear polarization')
    mass = mass_value(mass)
    Q, B = source_jet(h, mass, observer)
    P = POLARIZATIONS[polarization]
    x, y = map(finite, observer[2:])
    potential = finite(h)*(x*x-y*y)
    metric = ((-potential, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))
    trace = sum(P[c][d]*(Q[0][c]*Q[1][d]+Q[1][c]*Q[0][d]
                +potential*Q[1][c]*Q[1][d]+Q[2][c]*Q[2][d]+Q[3][c]*Q[3][d]
                +mass**2*B[c]*B[d]) for c, d in itertools.product(range(2), repeat=2))
    return [[sum(P[c][d]*Q[a][c]*Q[b][d] for c, d in itertools.product(range(2), repeat=2))
             -(0 if omit_trace else metric[a][b]*trace/2)
             for b in range(4)] for a in range(4)]


def shear_complex(h, mass, tau):
    tau, mass = finite(tau), mass_value(mass)
    g = geometry(h, tau/mp.sqrt(2))
    fp = scalar_jet(-tau**2, mass, tau > 0)[1]
    correlations = {'cross': 4*g['Delta']**2*fp**2,
                    'plus': 2*g['Delta']*sum(d*d for d in g['d'])*fp**2}
    return {key: -2*mp.im(value) if tau > 0 else mp.mpf(0)
            for key, value in correlations.items()}


def shear_real(h, mass, tau):
    """Separate vectorized double-precision J/Y implementation; no complex K."""
    h, mass = float(finite(h)), float(mass_value(mass))
    t = np.asarray(tau, dtype=float)
    if h < 0 or not np.all(np.isfinite(t)) or np.any(t == 0) or np.any(np.sqrt(h)*np.abs(t)/np.sqrt(2) >= np.pi):
        raise ValueError('Invalid separation or caustic outside the normal neighborhood')
    if h == 0:
        d1 = d2 = np.ones_like(t)
    else:
        q = np.sqrt(h)*t/np.sqrt(2)
        d1, d2 = q/np.sin(q), q/np.sinh(q)
    Delta = d1*d2
    flat = np.zeros_like(t) if mass == 0 else -mass**4*special.jv(2, mass*np.abs(t))*special.yv(2, mass*np.abs(t))/(16*np.pi**2*t**4)
    flat = np.where(t > 0, flat, 0.)
    return {'cross': flat*Delta**2, 'plus': flat*Delta*(d1*d1+d2*d2)/2}


def scaled_error(a, b):
    return abs(a-b)/max(mp.mpf(1), abs(a), abs(b))


def point_row(h, mass, tau, tolerance):
    h, mass, tau = map(finite, (h, mass, tau))
    c, r = shear_complex(h, mass, tau), shear_real(h, mass, float(tau))
    err = max(scaled_error(c[p], float(r[p])) for p in POLARIZATIONS)
    g = geometry(h, tau/mp.sqrt(2))
    return {'h': h, 'mass': mass, 'tau': tau, 'complex_K_retarded': c,
            'real_JY_retarded': {p: float(r[p]) for p in POLARIZATIONS},
            'double_scaled_error': err, 'checks_pass': bool(err < tolerance),
            'curvature_factors': {'cross': g['Delta']**2,
                                 'plus': g['Delta']*sum(d*d for d in g['d'])/2}}


def control_row(h, mass, tau, tolerance):
    h, mass, tau = map(finite, (h, mass, tau))
    observer = (tau/mp.sqrt(2), -tau/mp.sqrt(2), mp.mpf(0), mp.mpf(0))
    g = geometry(h, observer[0])
    f, fp, fpp = scalar_jet(-tau**2, mass)
    ode = 4*(-tau**2)*fpp+8*fp-mass**2*f
    wf = lambda *coordinates: wightman(h, mass, coordinates)
    # Differentiate the unrestricted function, then evaluate on the geodesic.
    kg = (2*mp.diff(wf, observer, (1, 1, 0, 0))+mp.diff(wf, observer, (0, 0, 2, 0))
          +mp.diff(wf, observer, (0, 0, 0, 2))-mass**2*wf(*observer))
    jet_errors = [scaled_error(mp.diff(lambda zz: scalar_jet(zz, mass)[0], -tau**2), fp),
                  scaled_error(mp.diff(lambda zz: scalar_jet(zz, mass)[1], -tau**2), fpp)]
    Q, _ = source_jet(h, mass, observer)
    for i in range(2):
        def mixed(a, b):
            obs, src = list(observer), [0, 0, 0, 0]
            obs[i+2], src[i+2] = a, b
            return wightman(h, mass, obs, src)
        jet_errors.append(scaled_error(mp.diff(mixed, (0, 0), (1, 1)), Q[i+2][i]))
    ward, wrong = {}, {}
    for polarization in POLARIZATIONS:
        for omit_trace, target in ((False, ward), (True, wrong)):
            vector = []
            for b in range(4):
                total = mp.mpc(0)
                for a, e in ((0, 1), (1, 0), (2, 2), (3, 3)):
                    def component(value):
                        coordinates = list(observer)
                        coordinates[e] = value
                        return stress_source_projection(h, mass, coordinates, polarization, omit_trace)[a][b]
                    total += mp.diff(component, observer[e])
                vector.append(total)
            target[polarization] = vector
    # Rotate the p contour for z>0; both endpoints then decay exponentially.
    U, z_space = observer[0], tau**2
    integral = mp.quad(lambda s: mp.exp(-z_space*s/(2*U)-mass**2*U/(2*s)), [0, 1, mp.inf])
    mode_sum = integral/(8*mp.pi**2*mp.sqrt(g['a'][0]*g['a'][1]))
    space = (observer[0], -observer[1], 0, 0)
    scalar_ret = -2*mp.im(wf(*observer))
    harte_tail = -g['R']*mass*mp.besselj(1, mass*tau)/(4*mp.pi*tau)
    space_tensor = stress_source_projection(h, mass, space, 'plus')
    spacelike_comm = max(abs(2*mp.im(v)) for row in space_tensor for v in row)
    reverse = wightman(h, mass, (0, 0, 0, 0), observer)
    residuals = {'scalar_ode': abs(ode), 'curved_KG': abs(kg),
                 'derivative_comparison': max(jet_errors),
                 'separated_stress_Ward': max(abs(v) for vec in ward.values() for v in vec),
                 'spacelike_mode_normalization': scaled_error(mode_sum, wf(*space)),
                 'Harte_scalar_tail': scaled_error(scalar_ret, harte_tail),
                 'spacelike_commutator': spacelike_comm,
                 'Wightman_reversal': scaled_error(reverse, mp.conj(wf(*observer))),
                 'past_retarded': max(abs(v) for v in shear_complex(h, mass, -tau).values())}
    wrong_max = max(abs(v) for vec in wrong.values() for v in vec)
    return {'h': h, 'mass': mass, 'tau': tau, 'residuals': residuals,
            'ward_vectors': ward, 'omitted_trace_vectors': wrong,
            'omitted_trace_max_absolute_residual': wrong_max,
            'omitted_trace_detected': bool(wrong_max > mp.mpf('1e-10')),
            'checks_pass': bool(max(residuals.values()) < tolerance)}


def smear_row(h, mass, setting):
    center, width = float(finite(setting['center_separation'])), float(finite(setting['half_width']))
    if not 0 < 2*width < center:
        raise ValueError('Require disjoint nonzero-width time supports')
    rows = []
    for order in setting['orders']:
        if type(order) is not int or order < 2:
            raise ValueError('Quadrature order must be an integer >=2')
        s, weights = np.polynomial.legendre.leggauss(order)
        bump = np.exp(-1/(1-s*s))
        normalization = float(np.dot(weights, bump))
        weights = weights*bump/normalization
        difference = center+width*(s[:, None]-s[None, :])
        values = shear_real(h, mass, difference)
        rows.append({'order': order, 'bump_normalization': normalization,
                     'retarded': {p: float(np.einsum('i,ij,j->', weights, values[p], weights)) for p in POLARIZATIONS}})
    if len(rows) < 2:
        raise ValueError('At least two quadrature orders required')
    floor = float(setting['scale_floor'])
    errors = {p: abs(rows[-1]['retarded'][p]-rows[-2]['retarded'][p])/max(
        floor, abs(rows[-1]['retarded'][p]), abs(rows[-2]['retarded'][p])) for p in POLARIZATIONS}
    return {'h': finite(h), 'mass': finite(mass), 'rows': rows,
            'last_pair_relative_errors': errors,
            'checks_pass': bool(max(errors.values()) < float(setting['relative_tolerance'])),
            'separation_interval': [center-2*width, center+2*width],
            'full_physics_error_bound': None}


def calculate(config):
    c = config['calculation']
    with mp.workdps(c['dps']):
        points = [point_row(h, m, t, finite(c['double_residual_tolerance']))
                  for h, m, t in itertools.product(c['tidal_h'], c['mass'], c['proper_separation'])]
        controls = [control_row(h, c['ward_mass'], c['ward_proper_separation'], finite(c['mp_residual_tolerance']))
                    for h in c['ward_tidal_h']]
        smears = [smear_row(h, m, c['smearing']) for h, m in itertools.product(c['smearing']['tidal_h'], c['smearing']['mass'])]
        negative_detected = any(row['omitted_trace_detected'] for row in controls)
        massless_zero = all(v == 0 for row in points if row['mass'] == 0 for v in row['complex_K_retarded'].values())
        return {'point_rows': points, 'control_rows': controls, 'smearing_rows': smears,
                'omitted_trace_negative_control_detected': negative_detected,
                'massless_strict_timelike_tail_zero': massless_zero,
                'all_checks_pass': negative_detected and massless_zero and all(row['checks_pass'] for row in points+controls+smears),
                'full_distributional_contact_terms': None, 'full_gravitational_response': None,
                'black_hole_QNM_shift': None, 'novelty_claim': False,
                'state': 'Chosen p_v>0 quasifree light-front state, before conjugate points',
                'observable': 'Separated local stress shears, not full external graviton projection'}


def deadline(signum, frame):
    raise TimeoutError('Frozen arithmetic wall-time budget exceeded')


def main():
    config, sources = load_config(), load_sources()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.calculation.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report = {'created_utc': created.isoformat(), 'config_sha256': CONFIG_HASH,
                  'contract_sha256': CONTRACT_HASH, 'script_sha256': digest(Path(__file__).read_bytes()),
                  'index_sha256': INDEX_HASH, 'derivation_sha256': DERIVATION_HASH,
                  'dependencies': config['dependencies'], 'sources': sources, 'workers': 1}
        previous_handler = signal.signal(signal.SIGALRM, deadline)
        signal.alarm(config['resources']['numerical_wall_seconds_max'])
        try:
            report['result'] = calculate(config)
            report['status'] = 'SEPARATED_CONTROL_PASSED_NOT_DISCOVERY' if report['result']['all_checks_pass'] else 'CHECK_FAILURES_PRESERVED'
        except Exception as error:
            report.update(status='ARITHMETIC_FAILURE_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
            signal.signal(signal.SIGALRM, previous_handler)
        report['elapsed_seconds'] = time.monotonic()-started
        payload = json.dumps(serial(report), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Ledger exceeds frozen size budget')
        path = OUTPUT/f'response_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'path': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
                          'error': report.get('error')}, indent=2))
        if report['status'] != 'SEPARATED_CONTROL_PASSED_NOT_DISCOVERY':
            raise SystemExit(1)


if __name__ == '__main__':
    main()
