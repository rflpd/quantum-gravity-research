#!/usr/bin/env python3
"""Match the local principal R4 phase coefficient, not a full causal kernel."""

import argparse
from datetime import datetime, timezone
from fractions import Fraction as F
import fcntl
import itertools
import json
import math
from pathlib import Path
import shutil
import signal
import time

from audit_discovery_sources import retained_bytes
from geometry_bridge_benchmark import ROOT, check_budget, digest, source_records
from plane_wave_vertex import CROSS, PLUS, exact_series
from scalar_loop_normalization import serial

CONFIG = ROOT/'config/discovery_quartic_matching_v1.json'
CONTRACT = ROOT/'docs/quartic_matching_contract_20260918.md'
CONFIG_HASH = 'c953e1036f442dc333b64e3a4d1353a8caaed47a8d0c199f57d2a5923fba9c18'
CONTRACT_HASH = '44043adcad717163ba49df3f2fccb1b3877309ea27b75f25066acd1c373178bd'
RAW = ROOT/'data/raw/physics-bridge-references/quartic-matching-v1'
OUTPUT = ROOT/'data/derived/quartic-matching-v1'
RAISE = (1, 0, 2, 3)


def load_config():
    for path, expected in ((CONFIG, CONFIG_HASH), (CONTRACT, CONTRACT_HASH)):
        if digest(path.read_bytes()) != expected:
            raise ValueError('Frozen quartic-matching inputs changed')
    config = json.loads(CONFIG.read_text())
    check_budget(config, shutil.disk_usage(ROOT).free-config['resources']['additional_metadata_reserve_bytes'])
    for name, expected in config['dependencies'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen dependency changed: {name}')
    retained_bytes(config, RAW)
    return config


def epsilon(indices):
    if len(indices) != 4 or any(type(v) is not int or not 0 <= v < 4 for v in indices):
        raise ValueError('Require four integer spacetime indices')
    if len(set(indices)) < 4:
        return 0
    inversions = sum(indices[i] > indices[j] for i in range(4) for j in range(i+1, 4))
    return (-1)**inversions


def rotate(matrix, cosine, sine):
    c, s = F(cosine), F(sine)
    if c*c+s*s != 1:
        raise ValueError('Require exact unit screen rotation')
    r = [[c, -s], [s, c]]
    return [[sum(r[i][a]*F(matrix[a][b])*r[j][b] for a, b in itertools.product(range(2), repeat=2))
             for j in range(2)] for i in range(2)]


def null_riemann(screen, null_index):
    if type(null_index) is not int or null_index not in (0, 1):
        raise ValueError('Null index must be u or v')
    if len(screen) != 2 or any(len(row) != 2 for row in screen) or screen[0][1] != screen[1][0]:
        raise ValueError('Require symmetric 2x2 screen tensor')
    tensor = {}
    for i, j in itertools.product(range(2), repeat=2):
        value = F(screen[i][j])
        if not value:
            continue
        for a, b, left in ((null_index, i+2, 1), (i+2, null_index, -1)):
            for c, d, right in ((null_index, j+2, 1), (j+2, null_index, -1)):
                tensor[a, b, c, d] = left*right*value
    return tensor


def add(a, b, factor=F(1)):
    result = a.copy()
    for key, value in b.items():
        result[key] = result.get(key, F(0))+factor*value
    return {key: value for key, value in result.items() if value}


def contract(a, b):
    return sum((value*b.get(tuple(RAISE[i] for i in key), F(0)) for key, value in a.items()), F(0))


def dual(tensor):
    result = {}
    for a, b, c, d in itertools.product(range(4), repeat=4):
        value = sum(F(epsilon((a, b, RAISE[e], RAISE[f])), 2)*tensor.get((e, f, c, d), F(0))
                    for e, f in itertools.product(range(4), repeat=2))
        if value:
            result[a, b, c, d] = value
    return result


def cubic(tensor):
    matrix = {((a, b), (RAISE[c], RAISE[d])): value for (a, b, c, d), value in tensor.items()}
    result = F(0)
    for (i, j), first in matrix.items():
        for k in itertools.product(range(4), repeat=2):
            result += first*matrix.get((j, k), F(0))*matrix.get((k, i), F(0))
    return result


def tensor_checks(tensor):
    symmetry = True
    for a, b, c, d in itertools.product(range(4), repeat=4):
        value = tensor.get((a, b, c, d), F(0))
        symmetry &= (value == -tensor.get((b, a, c, d), F(0))
                     and value == -tensor.get((a, b, d, c), F(0))
                     and value == tensor.get((c, d, a, b), F(0))
                     and value+tensor.get((a, c, d, b), F(0))+tensor.get((a, d, b, c), F(0)) == 0)
    ricci = [[sum(tensor.get((a, b, RAISE[a], d), F(0)) for a in range(4)) for d in range(4)] for b in range(4)]
    twice = dual(dual(tensor))
    return {'Riemann_symmetries_and_Bianchi': symmetry,
            'Ricci_flat': all(v == 0 for row in ricci for v in row),
            'dual_squared_equals_minus_one': add(tensor, twice) == {},
            'C': contract(tensor, tensor), 'Cdual': contract(tensor, dual(tensor)),
            'R3': cubic(tensor)}


def variation(background, perturbation):
    return [2*contract(background, perturbation),
            contract(background, dual(perturbation))+contract(perturbation, dual(background))]


def source_coefficients():
    data = json.loads((ROOT/'data/index/plane_wave_vertex_sources_v1.json').read_text())['bern_kosmopoulos_zhiboedov']['fields']
    plus, minus = F(data['beta_R4_plus_over_common_prefactor']), F(data['beta_R4_minus_over_common_prefactor'])
    beta, beta_tilde = (plus+minus)/2, (plus-minus)/2
    # 2/kappa^4 times (kappa/2)^4/(4pi)^2, with pi^-2 stripped.
    return [beta/128, beta_tilde/128]


def setting(h, rotation, omega, amplitudes):
    h, omega = F(h), F(omega)
    if omega <= 0:
        raise ValueError('Require positive rational frequency')
    screen = rotate([[h, 0], [0, -h]], *rotation)
    polarizations = [rotate(p, *rotation) for p in (CROSS, PLUS)]
    background = null_riemann(screen, 0)
    perturbations = [null_riemann([[omega**2*value/2 for value in row] for row in p], 1) for p in polarizations]
    variations = [variation(background, perturbation) for perturbation in perturbations]
    coefficients = source_coefficients()
    quartic = [[sum(coefficients[k]*variations[i][k]*variations[j][k] for k in range(2))
                 for j in range(2)] for i in range(2)]
    norms = [sum(value**2 for row in p for value in row) for p in polarizations]
    # EH has -N/(64pi G) (d psi)^2; its Euler variation is N Box/(32pi G).
    # The quartic Euler variation is 2 B d_v^4. Box exp(iw[v+theta])=-w^2 delta_n.
    phase = [[64*quartic[i][j]/(norms[i]*omega**2) for j in range(2)] for i in range(2)]
    beta_integral = F(math.factorial(4)**2, math.factorial(9))
    reference = [[2*beta_integral*exact_series([h, -h], p, q)[2]*omega**2
                  for q in (CROSS, PLUS)] for p in (CROSS, PLUS)]
    tensor_rows = [tensor_checks(tensor) for tensor in [background]+perturbations]
    amplitude_rows = []
    for i, perturbation in enumerate(perturbations):
        for amplitude in amplitudes:
            amplitude = F(amplitude)
            total = add(background, perturbation, amplitude)
            actual = [contract(total, total)**2, contract(total, dual(total))**2]
            expected = [(amplitude*v)**2 for v in variations[i]]
            amplitude_rows.append({'polarization_index': i, 'amplitude': amplitude,
                'C2_Cdual2': actual, 'predicted_quadratic_values': expected,
                'principal_R3': cubic(total), 'pass': actual == expected and cubic(total) == 0})
    norm_omission_detected = h == 0 or any(2*phase[i][i] != reference[i][i] for i in range(2))
    dual_omission_detected = h == 0 or 4*phase[0][0] != reference[0][0]
    tensor_pass = all(row['Riemann_symmetries_and_Bianchi'] and row['Ricci_flat']
        and row['dual_squared_equals_minus_one'] and row['C'] == row['Cdual'] == row['R3'] == 0 for row in tensor_rows)
    return {'tidal_h': h, 'rotation_cos_sin': rotation, 'omega': omega,
            'rotated_H': screen, 'rotated_polarizations': polarizations,
            'tensor_checks': tensor_rows, 'first_invariant_variations': variations,
            'polarization_norms': norms, 'quadratic_R4_coefficients_times_pi2_m4': quartic,
            'phase_coefficients_times_pi_m4_over_G': phase,
            'vertex_local_Abel_reference_coefficients': reference,
            'xi_beta_integral': beta_integral, 'amplitude_checks': amplitude_rows,
            'wrong_norm_negative_control_detected_or_flat': norm_omission_detected,
            'missing_dual_half_negative_control_detected_or_flat': dual_omission_detected,
            'pass': tensor_pass and phase == reference and all(row['pass'] for row in amplitude_rows)
                    and norms == [2, 2] and norm_omission_detected and dual_omission_detected}


def calculate(config):
    c = config['calculation']
    rows = [setting(h, rotation, omega, c['amplitudes']) for h, rotation, omega in
            itertools.product(c['tidal_h'], c['screen_rotation_cos_sin'], c['omega'])]
    return {'status': 'KNOWN_LOCAL_PRINCIPAL_R4_PHASE_MATCHED_NOT_FULL_CAUSAL_KERNEL',
            'settings': rows, 'action_coefficients_times_pi2_m4': source_coefficients(),
            'all_checks_pass': all(row['pass'] for row in rows),
            'full_contact_terms': None, 'full_curved_Ward_identity': None,
            'global_causal_contour': None, 'subleading_curvature_operator_matching': None,
            'physical_gravitational_QNM_shift': None,
            'limitations': ['Leading local principal symbol only, at one real-scalar loop.',
                'An Abel-regulated local Taylor term is not a full nonlocal contour prescription.',
                'R3 leading-principal contraction vanishes here; subleading R3 terms are not excluded.',
                'Published Wilson coefficients are inputs, not an independent amplitude reproduction.',
                'No observed effect, new coefficient, full-EFT error bound or black-hole QNM claim.']}


def timeout_handler(signum, frame):
    raise TimeoutError('Quartic matching arithmetic wall ceiling exceeded')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group(required=True)
    actions.add_argument('--fetch-sources', action='store_true')
    actions.add_argument('--verify-sources', action='store_true')
    actions.add_argument('--run', action='store_true')
    args = parser.parse_args()
    config = load_config()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.acquisition.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report, failure = {}, None
        try:
            sources = source_records(config, fetch=args.fetch_sources, raw=RAW)
            if args.run:
                signal.signal(signal.SIGALRM, timeout_handler)
                signal.alarm(config['resources']['numerical_wall_seconds_max'])
                report = serial(calculate(config))
                if not report['all_checks_pass']:
                    failure = ValueError('Quartic matching checks failed; ledger retained')
            else:
                report = {'status': 'SOURCES_VERIFIED_NOT_SCIENCE'}
            report['sources'] = sources
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
        pdf, receipts = retained_bytes(config, RAW)
        report.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
            contract_sha256=CONTRACT_HASH, script_sha256=digest(Path(__file__).read_bytes()),
            dependencies=config['dependencies'], elapsed_seconds=time.monotonic()-started,
            workers=1, retained_pdf_bytes=pdf, retained_receipt_bytes=receipts,
            cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf+receipts)
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Quartic matching ledger ceiling exceeded')
        prefix = 'matching' if args.run else 'sources'
        path = OUTPUT/f'{prefix}_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
            'bytes': path.stat().st_size, 'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
            'retained_bytes': pdf+receipts, 'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes']}, indent=2))
        if failure:
            raise failure


if __name__ == '__main__':
    main()
