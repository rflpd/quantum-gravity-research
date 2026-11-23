#!/usr/bin/env python3
"""Audit leading real eikonal splittings; do not solve finite-ell QNMs."""

from datetime import datetime, timezone
from fractions import Fraction as F
import fcntl
import json
from pathlib import Path
import signal
import time

from audit_discovery_sources import retained_bytes
from audit_eikonal_hierarchy_sources import (
    CONFIG_HASH, CONTRACT_HASH, OUTPUT, RAW, load_config,
)
from geometry_bridge_benchmark import ROOT, digest, source_records
from quartic_phase_matching import source_coefficients
from scalar_loop_normalization import serial

INDEX = ROOT/'data/index/eikonal_hierarchy_matching_v1.json'
INDEX_HASH = '0ddab75274e156e5fb4606eb4694970382f833c3f801246c405142f149900633'


def load_matching():
    if digest(INDEX.read_bytes()) != INDEX_HASH:
        raise ValueError('Frozen eikonal matching index changed')
    matching = json.loads(INDEX.read_text())
    for name, expected in matching['artifacts'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen matching artifact changed: {name}')
    return matching


def positive(value):
    if isinstance(value, bool):
        raise ValueError('Require a positive rational parameter')
    result = F(value)
    if result <= 0:
        raise ValueError('Require a positive rational parameter')
    return result


def circular_reference(M, L):
    M, L = positive(M), positive(L)
    r = 3*M
    delta = r*(r-2*M)
    omega2 = L**2/(27*M**2)
    return {'M': M, 'L': L, 'r': r, 'Delta': delta, 'omega_squared': omega2,
            'V0': omega2*r**4-L**2*delta,
            'V0_radial_derivative': 4*omega2*r**3-L**2*(2*r-2*M),
            'frequency_response_denominator': 2*omega2*r**4}


def cubic_potential(reference, coupling, q, common, prefactor):
    if q not in (-1, 1) or isinstance(q, bool):
        raise ValueError('Parity-even q must be +1 or -1')
    M, L, r, delta = (reference[k] for k in ('M', 'L', 'r', 'Delta'))
    return F(coupling)*L**2*(F(prefactor)*M*(7*M-3*r)*delta/(q*r**6)+F(common))


def quartic_potential(reference, epsilon1, epsilon2, q, prefactor):
    if q not in (-1, 1) or isinstance(q, bool):
        raise ValueError('Parity-even q must be +1 or -1')
    M, L, r, delta = (reference[k] for k in ('M', 'L', 'r', 'Delta'))
    e1, e2 = F(epsilon1), F(epsilon2)
    return F(prefactor)*L**4*M**2*delta/r**8*((e1-e2)/q+e1+e2)


def peak_shift(reference, potential):
    return -F(potential)/reference['frequency_response_denominator']


def phase_shift(reference, epsilon, prefactor):
    M, omega2 = reference['M'], reference['omega_squared']
    h2 = F(1, 9)/M**4
    delta_n = F(prefactor)*F(epsilon)*h2*omega2
    # At r=3M, k^2=-3E^2+L^2/(9M^2)=E0^2 delta_n, so delta E/E0=-delta_n/6.
    return -delta_n/6


def scalar_coefficients():
    heavy = json.loads((ROOT/'data/index/heavy_curvature_matching_v1.json').read_text())
    c1 = F(heavy['species']['real_scalar']['goon_c1_times_16pi2'])/16
    c4 = source_coefficients()
    return {'lambda_times_pi_m2_over_G': 16*c1,
            'epsilon1_times_pi_m4_over_G': 16*c4[0],
            'epsilon2_times_pi_m4_over_G': 16*c4[1]}


def coefficient_checks(matching):
    source = matching['cano_david']
    ref = circular_reference(1, 1)
    p6 = source['cubic_potential_prefactor']
    p8 = source['quartic_potential_prefactor_literal']
    pn = source['local_phase_prefactor_per_epsilon']
    cubic = [peak_shift(ref, cubic_potential(ref, 1, q, 0, p6)) for q in (1, -1)]
    shifted = [peak_shift(ref, cubic_potential(ref, 1, q, 7, p6)) for q in (1, -1)]
    printed = [peak_shift(ref, quartic_potential(ref, 11, 1, q, p8)) for q in (1, -1)]
    local = [phase_shift(ref, e, pn) for e in (11, 1)]
    equal_printed = peak_shift(ref, quartic_potential(ref, 1, 1, 1, p8))
    equal_local = phase_shift(ref, 1, pn)
    coefficients = scalar_coefficients()
    lam, e1, e2 = (coefficients[k] for k in (
        'lambda_times_pi_m2_over_G', 'epsilon1_times_pi_m4_over_G', 'epsilon2_times_pi_m4_over_G'))
    cubic_split = cubic[0]-cubic[1]
    quartic_split_per_difference = (printed[0]-printed[1])/10
    ratio_prefactor = abs(quartic_split_per_difference/cubic_split)*(e1-e2)/lam
    return {
        'reference': ref, 'source_action_coefficients': coefficients,
        'cubic_q_dependent_unit_shifts_only': cubic,
        'cubic_splitting_per_lambda_over_M4': cubic_split,
        'common_shift_cancels': cubic_split == shifted[0]-shifted[1],
        'individual_cubic_total_shift': None,
        'quartic_literal_shifts_at_unit_M_L_epsilon_11_1': printed,
        'quartic_local_phase_shifts_at_unit_M_L_epsilon_11_1': local,
        'quartic_literal_splitting_per_epsilon_difference_L2_over_M6': quartic_split_per_difference,
        'quartic_local_phase_splitting_per_epsilon_difference_L2_over_M6': (local[0]-local[1])/10,
        'equal_coupling_literal_shift': equal_printed,
        'equal_coupling_local_phase_shift': equal_local,
        'equal_coupling_sign_disagreement': equal_printed == -equal_local and equal_local != 0,
        'source_quartic_sign_consistent': printed == local,
        'quartic_magnitudes_agree': [abs(x) for x in printed] == [abs(x) for x in local],
        'magnitude_ratio_prefactor_times_L2_over_mM2': ratio_prefactor,
        'checks_pass': ref['V0'] == ref['V0_radial_derivative'] == 0
            and cubic_split == shifted[0]-shifted[1] == F(-80, 81)
            and quartic_split_per_difference == F(64, 729)
            and printed == [-v for v in local]
            and equal_printed == -equal_local == F(64, 729)
            and ratio_prefactor == F(2, 45),
    }


def setting(mass_times_M, ell, config, matching):
    u = positive(mass_times_M)
    if type(ell) is not int or ell < 2:
        raise ValueError('Require integer gravitational ell >= 2')
    L = F(2*ell+1, 2)
    c = config['calculation']
    curvature_ceiling = positive(c['curvature_over_mass_sqrt_max'])
    geometric_ceiling = positive(c['curvature_over_frequency_sqrt_max'])
    eta_ceiling = positive(c['eta_max'])
    local_ceiling = positive(c['local_frequency_over_mass_max'])
    ref = circular_reference(1, L)
    coefficients = scalar_coefficients()
    lam = coefficients['lambda_times_pi_m2_over_G']/u**2
    e1 = coefficients['epsilon1_times_pi_m4_over_G']/u**4
    e2 = coefficients['epsilon2_times_pi_m4_over_G']/u**4
    src = matching['cano_david']
    v6 = [cubic_potential(ref, lam, q, 0, src['cubic_potential_prefactor']) for q in (1, -1)]
    v8 = [quartic_potential(ref, e1, e2, q, src['quartic_potential_prefactor_literal']) for q in (1, -1)]
    split6 = peak_shift(ref, v6[0]-v6[1])
    split8 = peak_shift(ref, v8[0]-v8[1])
    ratio = abs(split8/split6)
    geometric, eta, local = 3/L, L/(9*u**2), L/(3*u)
    curvature_squared = F(1, 3)/u**2
    screens = {
        'weak_curvature': curvature_squared <= curvature_ceiling**2,
        'geometric_optics': geometric <= geometric_ceiling,
        'small_eta': eta <= eta_ceiling,
        'conservative_local_energy': local <= local_ceiling,
    }
    return {'mM': u, 'ell': ell, 'L': L,
            'curvature_over_mass_sqrt_squared': curvature_squared,
            'curvature_over_frequency_sqrt': geometric,
            'eta': eta, 'local_frequency_over_mass': local,
            'screens': screens, 'all_declared_screens_pass': all(screens.values()),
            'cubic_splitting_divided_by_G_over_pi_M2': split6,
            'quartic_literal_splitting_divided_by_G_over_pi_M2': split8,
            'quartic_local_phase_splitting_divided_by_G_over_pi_M2': -split8,
            'absolute_quartic_over_cubic': ratio,
            'identity_pass': ratio == F(2, 45)*(L/u)**2 == F(2, 5)*local**2,
            'physical_combined_prediction': None, 'finite_ell_QNM': None}


def calculate(config, matching):
    check = coefficient_checks(matching)
    rows = [setting(u, ell, config, matching) for u in config['calculation']['mass_times_M']
            for ell in config['calculation']['ell']]
    local_ceiling = positive(config['calculation']['local_frequency_over_mass_max'])
    return {
        'status': 'KNOWN_EIKONAL_HIERARCHY_WITH_UNRESOLVED_QUARTIC_SOURCE_SIGN',
        'coefficient_checks': check, 'settings': rows,
        'all_arithmetic_checks_pass': check['checks_pass'] and all(r['identity_pass'] for r in rows),
        'common_domain_rows': [{'mM': r['mM'], 'ell': r['ell']} for r in rows if r['all_declared_screens_pass']],
        'declared_local_energy_screen_ratio_upper_bound': F(2, 5)*local_ceiling**2,
        'crossover_local_frequency_over_mass_squared': F(5, 2),
        'crossover_L_over_mM_squared': F(45, 2),
        'source_quartic_sign_consistent': check['source_quartic_sign_consistent'],
        'physical_combined_prediction': None, 'individual_cubic_total_shift': None,
        'finite_ell_physical_QNM_shift': None, 'rigorous_EFT_error_bound': None,
        'global_causal_kernel': None, 'observational_likelihood': None,
        'novelty_claim': False,
        'limitations': [
            'Known source coefficients and leading real eikonal potentials; no finite-ell QNM solution.',
            'l to L replacement is only a leading-order convention, not subleading precision.',
            'A magnitude comparison survives a sign discrepancy; a combined signed prediction does not.',
            'Common cubic shift cancels only in the polarization difference; individual shift remains unknown.',
            'Declared screens are not rigorous EFT error bounds or necessary conditions for every null observable.',
            'One real scalar loop only; other species, bare UV operators, full remainders and state are unknown.',
            'Exact GR isospectrality cancels a GR baseline, not unknown finite-ell corrections to the EFT splitting.',
        ],
    }


def timeout_handler(signum, frame):
    raise TimeoutError('Eikonal hierarchy arithmetic wall ceiling exceeded')


def main():
    config, matching = load_config(), load_matching()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    with (OUTPUT/'.acquisition.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        created, started = datetime.now(timezone.utc), time.monotonic()
        report, failure = {}, None
        try:
            sources = source_records(config, fetch=False, raw=RAW)
            signal.signal(signal.SIGALRM, timeout_handler)
            signal.alarm(config['resources']['numerical_wall_seconds_max'])
            report = serial(calculate(config, matching))
            report['sources'] = sources
            if not report['all_arithmetic_checks_pass']:
                failure = ValueError('Hierarchy arithmetic failed; ledger retained')
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
        pdf, receipts = retained_bytes(config, RAW)
        report.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
            contract_sha256=CONTRACT_HASH, matching_index_sha256=INDEX_HASH,
            script_sha256=digest(Path(__file__).read_bytes()), dependencies=config['dependencies'],
            elapsed_seconds=time.monotonic()-started, workers=1,
            retained_pdf_bytes=pdf, retained_receipt_bytes=receipts,
            cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf+receipts)
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Hierarchy ledger ceiling exceeded')
        path = OUTPUT/f'hierarchy_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
            'bytes': path.stat().st_size, 'status': report['status'],
            'elapsed_seconds': report['elapsed_seconds'], 'retained_bytes': pdf+receipts,
            'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes']}, indent=2))
        if failure:
            raise failure


if __name__ == '__main__':
    main()
