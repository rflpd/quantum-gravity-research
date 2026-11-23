#!/usr/bin/env python3
"""Compare source master potentials and local phase signs, without QNM solves."""

from datetime import datetime, timezone
from fractions import Fraction as F
import fcntl
import json
from pathlib import Path
import signal
import time

from numpy.polynomial import Polynomial

from audit_discovery_sources import retained_bytes
from audit_quartic_sign_sources import CONFIG_HASH, CONTRACT_HASH, OUTPUT, RAW, load_config
import eikonal_hierarchy as hierarchy
from geometry_bridge_benchmark import ROOT, digest, source_records
from scalar_loop_normalization import serial

INDEX = ROOT/'data/index/quartic_sign_matching_v1.json'
INDEX_HASH = '0cd09b410e47affbd2410405552a50f6528c99efd50c2bc27052fd3cc69f883e'


def load_matching():
    if digest(INDEX.read_bytes()) != INDEX_HASH:
        raise ValueError('Frozen quartic-sign extraction changed')
    matching = json.loads(INDEX.read_text())
    for name, expected in matching['artifacts'].items():
        if digest((ROOT/name).read_bytes()) != expected:
            raise ValueError(f'Frozen quartic-sign artifact changed: {name}')
    hierarchy.load_config()
    hierarchy.load_matching()
    return matching


def even_numerator(J, M, r, omega2):
    n = J-2
    denominator_base = n*r+6*M
    return (-126*r**4*omega2*denominator_base**3
        + 230688*M**5 + 144*(1984*J-4643)*M**4*r
        + 36*n*(2249*J-10132)*M**3*r**2
        + 18*n*(J*(321*J-4982)+10696)*M**2*r**3
        - 10*n**2*(J*(13*J+469)-2502)*M*r**4
        + 9*n**3*(J*(J+14)+144)*r**5)


def odd_bracket(J, M, r, omega2):
    return 15561*M**2+M*r*(146*J-13509)+9*r**2*(324-8*J+7*r**2*omega2)


def potentials(M, r, ell, omega2):
    M, r = hierarchy.positive(M), hierarchy.positive(r)
    if r <= 2*M or type(ell) is not int or ell < 2 or isinstance(omega2, bool):
        raise ValueError('Require exterior radius, integer ell>=2 and rational omega squared')
    omega2 = F(omega2)
    J = F(ell*(ell+1))
    return {'C2_polar': 128*M**8*even_numerator(J, M, r, omega2)/(r**12*((J-2)*r+6*M)**3),
            'C2_axial': -256*M**8*odd_bracket(J, M, r, omega2)/r**12,
            'Cdual2_axial': 4608*M**8*J*(J-2)/r**10, 'Cdual2_polar': F(0)}


def leading_coefficients():
    # Exact polynomial degree extraction with omega0^2=J/27, M=1 and r=3.
    J = Polynomial([F(0), F(1)])
    M, r = F(1), F(3)
    numerator = even_numerator(J, M, r, J/27)
    denominator = ((J-2)*r+6*M)**3
    axial = -256*M**8*odd_bracket(J, M, r, J/27)/r**12
    dual_axial = 4608*M**8*J*(J-2)/r**10
    even_lead = 128*M**8/r**12*numerator.coef[-1]/denominator.coef[-1]
    return {'even_numerator_coefficients_ascending_J': numerator.coef.tolist(),
            'even_denominator_coefficients_ascending_J': denominator.coef.tolist(),
            'even_numerator_degree': int(numerator.degree()),
            'even_denominator_degree': int(denominator.degree()),
            'C2_axial_degree': int(axial.degree()),
            'C2_polar_leading_J2_coefficient': even_lead,
            'Cdual2_axial_leading_J2_coefficient': dual_axial.coef[-1],
            'C2_axial_leading_J2_coefficient': F(0)}


def source_to_canonical_couplings(epsilon1, epsilon2, M, dual_ratio):
    M, dual_ratio = hierarchy.positive(M), hierarchy.positive(dual_ratio)
    return [-F(epsilon1)/M**6, -F(epsilon2)/(dual_ratio**2*M**6)]


def leading_sign_check(matching):
    leading = leading_coefficients()
    dual_ratio = F(matching['cardoso_kimura_maselli_senatore']['dual_ratio_to_canonical_half_epsilon'])
    b1, b2 = source_to_canonical_couplings(1, 1, 1, dual_ratio)
    f, omega2 = F(1, 3), F(1, 27)
    shifts = [f*b1*leading['C2_polar_leading_J2_coefficient']/(2*omega2),
              f*b2*leading['Cdual2_axial_leading_J2_coefficient']/(2*omega2)]
    old = hierarchy.load_matching()['cano_david']
    ref = hierarchy.circular_reference(1, 1)
    local = hierarchy.phase_shift(ref, 1, old['local_phase_prefactor_per_epsilon'])
    literal = hierarchy.peak_shift(ref, hierarchy.quartic_potential(ref, 1, 1, 1,
        matching['official_cano_david']['equation_11_prefactor']))
    wrong_b2 = source_to_canonical_couplings(1, 1, 1, 1)[1]
    wrong_dual_shift = f*wrong_b2*leading['Cdual2_axial_leading_J2_coefficient']/(2*omega2)
    # The 4D vacuum algebraic identity R_muabc R_nu^abc=g_munu*C/4 is an input.
    a = F(-1)
    rhs_algebraic = -4*a*F(1, 4)+a/2
    rhs_derivative = -2*4*a
    return {'polynomial_extraction': leading,
            'canonical_unit_couplings_in_source_convention': [b1, b2],
            'master_polar_axial_shift_per_epsilon_L2_over_M6': shifts,
            'local_phase_shift_per_epsilon_L2_over_M6': local,
            'literal_journal_shift_per_epsilon_L2_over_M6': literal,
            'independent_master_matches_local_phase': shifts == [local, local],
            'literal_journal_matches_independent_master': shifts == [literal, literal],
            'wrong_action_sign_negative_control_detected': [-s for s in shifts] != [local, local],
            'wrong_dual_normalization_negative_control_detected': wrong_dual_shift != local,
            'wrong_dual_normalization_ratio': wrong_dual_shift/local,
            'C2_action_to_EOM_rhs_gC2_coefficient': rhs_algebraic,
            'C2_action_to_EOM_rhs_R_hessian_C_coefficient': rhs_derivative,
            'checks_pass': leading['even_numerator_degree']-leading['even_denominator_degree'] == 2
                and leading['C2_axial_degree'] == 1 and shifts == [local, local] == [F(-64, 729)]*2
                and literal == -local and wrong_dual_shift == 4*local
                and rhs_algebraic == F(1, 2) and rhs_derivative == 8}


def diagnostic(ell):
    J, L = F(ell*(ell+1)), F(2*ell+1, 2)
    values = potentials(1, 3, ell, J/27)
    zero_frequency = potentials(1, 3, ell, 0)
    difference = values['C2_polar']-values['C2_axial']
    ratio1 = difference/(F(1152, 3**10)*L**4)
    ratio2 = values['Cdual2_axial']/(F(4608, 3**10)*L**4)
    common = -F(16128, 3**8)*J/27
    return {'ell': ell, 'J': J, 'L': L, 'source_potentials_at_GR_frequency': values,
            'C2_polar_minus_axial_potential': difference,
            'common_omega_squared_term_cancels': difference == zero_frequency['C2_polar']-zero_frequency['C2_axial'],
            'frequency_term_check': all(values[k]-zero_frequency[k] == common for k in ('C2_polar', 'C2_axial')),
            'C2_potential_difference_over_leading_L4': ratio1,
            'Cdual2_potential_over_leading_L4': ratio2,
            'dual_angular_polynomial_identity': J*(J-2) == L**4-F(5, 2)*L**2+F(9, 16),
            'source_potential_difference_at_equal_canonical_couplings': -difference+values['Cdual2_axial']/4,
            'full_finite_ell_frequency_shift': None, 'full_finite_ell_error_bound': None}


def calculate(config, matching):
    check = leading_sign_check(matching)
    rows = [diagnostic(ell) for ell in config['calculation']['ell']]
    return {'status': 'INDEPENDENT_STATIC_MASTER_SUPPORTS_LOCAL_SIGN_JOURNAL_LITERAL_CONFLICT_RETAINED',
            'leading_sign_check': check, 'diagnostics': rows,
            'all_arithmetic_checks_pass': check['checks_pass'] and all(r['common_omega_squared_term_cancels']
                and r['frequency_term_check'] and r['dual_angular_polynomial_identity'] for r in rows),
            'preprint_only_hypothesis_falsified': matching['official_cano_david']['preprint_only_hypothesis_falsified'],
            'literal_journal_formula_adopted': False,
            'full_literature_sign_consistency': False,
            'confirmed_author_erratum': False,
            'combined_physical_QNM_shift': None, 'full_causal_response': None,
            'novelty_claim': False,
            'limitations': [
                'Independent author-team master equations are inputs; no complete perturbation derivation reproduced.',
                'Agreement establishes a leading static sign/normalization check, not a finite-ell QNM solution.',
                'Potential diagnostics omit background times GR-potential differences and higher WKB orders.',
                'Official source disagreement remains documented; no author-confirmed erratum or silent repair.',
                'A broader cutoff argument for algebraic curvature actions is not a full scalar-loop derivative-expansion theorem.',
            ]}


def timeout_handler(signum, frame):
    raise TimeoutError('Quartic sign audit arithmetic wall ceiling exceeded')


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
                failure = ValueError('Quartic sign arithmetic failed; ledger retained')
        except Exception as error:
            failure = error
            report.update(status='FAILED_PRESERVED', error=f'{type(error).__name__}: {error}')
        finally:
            signal.alarm(0)
        pdf, receipts = retained_bytes(config, RAW)
        report.update(created_utc=created.isoformat(), config_sha256=CONFIG_HASH,
            contract_sha256=CONTRACT_HASH, matching_index_sha256=INDEX_HASH,
            script_sha256=digest(Path(__file__).read_bytes()), dependencies=config['dependencies'],
            elapsed_seconds=time.monotonic()-started, workers=1, retained_pdf_bytes=pdf,
            retained_receipt_bytes=receipts,
            cumulative_counted_acquisition_bytes=config['resources']['previous_counted_acquisition_bytes']+pdf+receipts)
        payload = json.dumps(report, indent=2, allow_nan=False)+'\n'
        if len(payload.encode()) > config['resources']['derived_bytes_max']:
            raise ValueError('Quartic sign ledger ceiling exceeded')
        path = OUTPUT/f'sign_{created.strftime("%Y%m%dT%H%M%S%fZ")}.json'
        with path.open('x') as stream:
            stream.write(payload)
        print(json.dumps({'report': str(path.relative_to(ROOT)), 'sha256': digest(path.read_bytes()),
            'bytes': path.stat().st_size, 'status': report['status'], 'elapsed_seconds': report['elapsed_seconds'],
            'retained_bytes': pdf+receipts, 'cumulative_counted_acquisition_bytes': report['cumulative_counted_acquisition_bytes']}, indent=2))
        if failure:
            raise failure


if __name__ == '__main__':
    main()
