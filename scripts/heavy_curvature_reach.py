#!/usr/bin/env python3
"""Match the known heavy-field cubic operator to saved vacuum QNM responses."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction
import itertools
import json
from pathlib import Path
import signal
import time

import mpmath as mp
import numpy as np

from audit_beyond_kerr_tables import shifts, verify_blob
from audit_heavy_curvature_sources import (ROOT, RAW, OUTPUT, CONFIG_HASH,
    CONTRACT_HASH, digest, load_config, source_records)

MATCHING = ROOT/'data/index/heavy_curvature_matching_v1.json'
MATCHING_HASH = '6c399d904efa2fb3519ef8dc15ed2578505ceacac266206bcecd6b967479219d'
TABLES = ROOT/'data/raw/physics-bridge-references/beyond-kerr-subset-v1'
REFERENCE = ROOT/'data/derived/rn-response-pilot-v1/run_20260918T131931992807Z/reference.json'
SIGNS = np.array([-1, 1, 1, 1], dtype=np.int64)


def finite(value, positive=False):
    result = mp.mpf(value)
    if not mp.isfinite(result) or (positive and result <= 0):
        raise ValueError('Nonfinite or nonpositive arithmetic input')
    return result


def serial(value):
    if isinstance(value, mp.mpf):
        return mp.nstr(value, 35)
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {key: serial(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [serial(item) for item in value]
    return value


def epsilon(i, j, k):
    if len({i, j, k}) < 3:
        return 0
    return ((i-j)*(j-k)*(k-i))//2


def weyl_tensor(values):
    values = np.asarray(values)
    if values.shape != (10,) or not np.issubdtype(values.dtype, np.integer) or np.max(np.abs(values)) > 100:
        raise ValueError('Require ten bounded integer electric/magnetic components')
    matrices = []
    for offset in (0, 5):
        a, b, c, d, e = map(int, values[offset:offset+5])
        matrices.append(np.array([[a, c, d], [c, b, e], [d, e, -a-b]], dtype=np.int64))
    E, B = matrices
    pairs = list(itertools.combinations(range(4), 2))
    tensor = np.zeros((4,)*4, dtype=np.int64)
    for (a, b), (c, d) in itertools.product(pairs, repeat=2):
        if a == 0 and c == 0:
            value = E[b-1, d-1]
        elif a == 0:
            value = sum(epsilon(c-1, d-1, k)*B[b-1, k] for k in range(3))
        elif c == 0:
            value = sum(epsilon(a-1, b-1, k)*B[d-1, k] for k in range(3))
        else:
            value = -sum(epsilon(a-1, b-1, i)*epsilon(c-1, d-1, j)*E[i, j]
                         for i, j in itertools.product(range(3), repeat=2))
        tensor[a, b, c, d] = tensor[b, a, d, c] = value
        tensor[b, a, c, d] = tensor[a, b, d, c] = -value
    return tensor


def invariant_pair(tensor):
    if tensor.shape != (4,)*4 or tensor.dtype != np.int64 or np.max(np.abs(tensor)) > 1000:
        raise ValueError('Require a bounded integer 4D curvature tensor')
    signs = (SIGNS,)*6
    i9 = np.einsum('a,b,c,d,e,f,abcd,cdef,efab->', *signs, tensor, tensor, tensor)
    i10 = np.einsum('a,b,c,d,e,f,abcd,bedf,eafc->', *signs, tensor, tensor, tensor)
    return int(i9), int(i10)


def check_weyl(tensor):
    identities = [tensor + tensor.swapaxes(0, 1), tensor + tensor.swapaxes(2, 3),
                  tensor - tensor.transpose(2, 3, 0, 1),
                  tensor + tensor.transpose(0, 3, 1, 2) + tensor.transpose(0, 2, 3, 1),
                  np.einsum('a,abad->bd', SIGNS, tensor)]
    if any(np.any(value) for value in identities):
        raise ValueError('Curvature symmetries, Bianchi identity or Ricci flatness failed')


def prove_cubic_identity():
    # These evaluations determine every coefficient of a homogeneous cubic in 10 variables.
    basis = np.eye(10, dtype=np.int64)
    vectors = list(basis)
    for i, j in itertools.combinations(range(10), 2):
        vectors.extend((basis[i]+basis[j], basis[i]-basis[j]))
    vectors.extend(basis[i]+basis[j]+basis[k] for i, j, k in itertools.combinations(range(10), 3))
    records = []
    for vector in vectors:
        tensor = weyl_tensor(vector)
        check_weyl(tensor)
        i9, i10 = invariant_pair(tensor)
        if 2*i10 != i9:
            raise ValueError('Vacuum cubic identity failed')
        records.append({'coordinates': vector.tolist(), 'I9': i9, 'I10': i10})
    return {'status': 'EXACT_CUBIC_POLYNOMIAL_IDENTITY_ON_4D_WEYL_SPACE',
            'evaluations': len(records), 'nonzero_I9_evaluations': sum(r['I9'] != 0 for r in records),
            'records': records, 'limitation': 'Algebraic identity only; not a field-redefinition or QNM derivation'}


def match_coefficient(row):
    goon = Fraction(row['goon_c1_times_16pi2'])/16
    maty = row['copies_of_source_field']*(Fraction(row['matyjasek_alpha9']) + Fraction(row['matyjasek_alpha10'])/2)/192
    if goon != maty:
        raise ValueError('Independent source coefficient matching failed')
    return goon


def coupling_envelope(c1_times_pi2, config):
    u = finite(config['u_mM_min'], True)
    v_cap = finite(config['v_kappa_over_M_max'], True)
    mass_cap = finite(config['kappa_m_max'], True)
    v = min(v_cap, mass_cap/u)
    c1 = mp.mpf(c1_times_pi2.numerator)/c1_times_pi2.denominator/mp.pi**2
    return {'u_at_screen_envelope': u, 'v_at_screen_envelope': v,
            'kappa_m_at_screen_envelope': u*v,
            'signed_alpha_at_screen_envelope': 2*c1*v*v/(u*u),
            'absolute_alpha_envelope': 2*abs(c1)*v*v/(u*u),
            'status': 'POWER_COUNTING_SCREEN_ENVELOPE_NOT_FULL_VALIDITY_CERTIFICATE'}


def mode_response(omega, shift, alpha, padding):
    if not mp.isfinite(omega) or not mp.isfinite(shift) or mp.re(omega) <= 0 or mp.im(omega) >= 0:
        raise ValueError('Require finite positive-frequency damped mode and finite response')
    alpha, padding = finite(alpha), finite(padding, True)
    delta = alpha*shift
    multiplier = mp.re(omega)/mp.im(omega)**2
    rho = multiplier*mp.im(delta)
    error = multiplier*abs(alpha)*padding
    return {'response_deltaOmega': [mp.re(shift), mp.im(shift)],
            'delta_Momega': [mp.re(delta), mp.im(delta)],
            'rho_leading_heavy_field': rho,
            'rho_sensitivity_interval': [rho-error, rho+error],
            'positive_rho_screen_envelope': max(mp.mpf(0), rho+error),
            'absolute_relative_complex_frequency_shift': abs(delta/omega),
            'relative_amplitude_lifetime_shift': mp.im(delta)/abs(mp.im(omega)),
            'full_EFT_shift': None, 'charged_background_shift': None,
            'rigorous_response_error_bound': False}


def load_matching():
    if digest(MATCHING.read_bytes()) != MATCHING_HASH:
        raise ValueError('Frozen matching transcription changed')
    matching = json.loads(MATCHING.read_text())
    for name, expected in matching['source_sha256'].items():
        if digest((RAW/name).read_bytes()) != expected:
            raise ValueError(f'Transcribed source bytes changed: {name}')
    return matching


def saved_responses():
    config = json.loads((ROOT/'config/beyond_kerr_subset_v1.json').read_text())
    files = {name: (size, blob) for name, size, blob in config['files']}
    rows = []
    for parity in ('minus', 'plus'):
        name = f'QNM_shifts/cubic_even_domega_{parity}_l2_m2_n0.txt'
        payload = (TABLES/name).read_bytes()
        verify_blob(payload, *files[name])
        table = shifts(payload)
        selected = table[table[:, 0] == 0]
        if len(selected) != 1:
            raise ValueError('Exactly one zero-spin source row is required')
        rows.append({'parity': parity, 'path': str((TABLES/name).relative_to(ROOT)),
                     'sha256': digest(payload), 'source_row': selected[0].tolist()})
    return rows


def calculate(config, matching):
    proof = prove_cubic_identity()
    reference = json.loads(REFERENCE.read_text())
    omega = mp.mpc(*reference['omega'])
    responses = saved_responses()
    results = []
    for name in config['calculation']['species']:
        row = matching['species'][name]
        coefficient = match_coefficient(row)
        envelope = coupling_envelope(coefficient, config['calculation'])
        alpha = envelope['signed_alpha_at_screen_envelope']
        u, v = envelope['u_at_screen_envelope'], envelope['v_at_screen_envelope']
        temperature = row['temperature_weight']*v**2/(120960*mp.pi**2*u**2*16)
        if not mp.almosteq(temperature, alpha/8, rel_eps=mp.mpf('1e-50')):
            raise ValueError('Thermal normalization identity failed')
        for response in responses:
            shift = mp.mpc(*(repr(value) for value in response['source_row'][1:3]))
            results.append({'species': name, 'parity': response['parity'],
                            'c1_times_pi2': coefficient, 'coupling': envelope,
                            'temperature_relative_shift': temperature,
                            **mode_response(omega, shift, alpha, config['calculation']['response_component_padding'])})
    return {'status': 'KNOWN_HEAVY_CURVATURE_MATCHING_COMPLETE_NOT_NEW_PHYSICS',
            'matching_sha256': MATCHING_HASH, 'weyl_identity': proof,
            'reference': reference, 'response_sources': responses, 'results': results,
            'max_positive_rho_screen_envelope': max(row['positive_rho_screen_envelope'] for row in results),
            'full_EFT_remainder': None, 'independent_RN_replication': None,
            'decision': 'RETAIN_AS_VACUUM_CALIBRATION_NOT_AN_ORDER_ONE_DISCOVERY_TARGET',
            'limitations': ['Known finite one-loop contribution only, not complete UV coefficient',
                            'No RN extrapolation, fresh QNM solve, measurement or detector forecast',
                            'Numerical padding is diagnostic; total quantum-gravity correction remains unknown']}


def timeout_handler(signum, frame):
    raise TimeoutError('Arithmetic wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', action='store_true', required=True)
    parser.parse_args()
    started = time.monotonic()
    config = load_config()
    sources = source_records(config, fetch=False, raw=RAW)
    matching = load_matching()
    signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(config['resources']['arithmetic_wall_seconds_max'])
    try:
        with mp.workdps(60):
            result = calculate(config, matching)
            result.update(config_sha256=CONFIG_HASH, contract_sha256=CONTRACT_HASH,
                          script_sha256=digest(Path(__file__).read_bytes()), sources=sources,
                          elapsed_seconds=time.monotonic()-started, workers=1,
                          numpy_version=np.__version__, mpmath_version=mp.__version__)
            payload = json.dumps(serial(result), indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Derived output ceiling exceeded')
        if time.monotonic()-started > config['resources']['arithmetic_wall_seconds_max']:
            raise TimeoutError('Audit wall ceiling exceeded')
        OUTPUT.mkdir(parents=True, exist_ok=True)
        path = OUTPUT/f'reach_{datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
                          'bytes': path.stat().st_size, 'cases': len(result['results']),
                          'exact_weyl_evaluations': result['weyl_identity']['evaluations'],
                          'max_positive_rho_screen_envelope': serial(result['max_positive_rho_screen_envelope']),
                          'elapsed_seconds': result['elapsed_seconds']}, indent=2))
    finally:
        signal.alarm(0)


if __name__ == '__main__':
    main()
