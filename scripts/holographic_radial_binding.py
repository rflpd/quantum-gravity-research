#!/usr/bin/env python3
"""Provisional connected scalar binding from the reduced radial ADM Hamiltonian."""

import argparse
from fractions import Fraction
import json
import math
import warnings

import numpy as np
from scipy.integrate import IntegrationWarning, quad

from entropy_remainder_bounds import ROOT, sha
from holographic_static_adm import background, integrate
from holographic_static_frequency import verify

OUT = ROOT / 'data/derived/holographic-radial-binding-v1/report.json'
METHOD = ROOT / 'data/raw/holographic-binding-audit-v1/1104.5013v2.pdf'
PRIOR = ROOT / 'data/derived/holographic-scalar-log-v1/report.json'


def validate_h(h):
    if not math.isfinite(h) or h <= 0.5:
        raise ValueError('Require finite h>1/2 on the standard branch')


def radial_channels(r, h):
    F, f, derivative, *_ = background(r, h)
    velocity = 2*h*f/F
    xn, xp = derivative**2+velocity**2, derivative**2-velocity**2
    mn = -h*math.expm1((1-2*h)*math.log(F))
    mpair = -h*r*r*F**(-2*h)
    return xn, xp, mn, mpair


def binding(h):
    validate_h(h)
    number_integral, number_error = integrate(lambda r: r*radial_channels(r, h)[0]*radial_channels(r, h)[2])
    pair_integral, pair_error = integrate(lambda r: r*radial_channels(r, h)[1]*radial_channels(r, h)[3])
    static = -64*math.pi*number_integral
    pair = -32*math.pi*pair_integral
    analytic = -8*h*h*(32*h*h-4*h-7)/(16*h*h-1)
    result = dict(h=h, number_integral=number_integral, pair_integral=pair_integral,
                  static_channel_G=static, pair_channel_G=pair,
                  connected_binding_G=static+pair, analytic_binding_G=analytic,
                  formal_VMFT_binding_G=-16*h*h,
                  discrepancy_G=static+pair+16*h*h,
                  quadrature_error_estimates=[number_error, pair_error])
    if not math.isclose(static+pair, analytic, rel_tol=2e-9, abs_tol=2e-10):
        raise ArithmeticError('Direct radial coefficient and analytic integral disagree')
    return result


def oscillator_connected(number_integral, pair_integral, dimension=10, linear=0, constant=0):
    if dimension < 7:
        raise ValueError('Need enough states to avoid truncating the tested quartic matrix elements')
    a = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    number = a.T @ a
    pair = a @ a + a.T @ a.T
    identity = np.eye(dimension)
    # Ordering-dependent quadratic and constant terms drop out of E2-2E1+E0.
    operator = -8*math.pi*(pair_integral*(pair @ pair)
                           + number_integral*((2*number+identity) @ (2*number+identity)))
    operator += linear*number+constant*identity
    energies = np.diag(operator)
    return float(energies[2]-2*energies[1]+energies[0])


def canonical_mass(G, h, q, p):
    """Exact classical radial constraint at fixed trial data, not an eigenstate."""
    validate_h(h)
    if not all(math.isfinite(x) for x in (G, q, p)) or abs(G)*(q*q+p*p) > 0.01:
        raise ValueError('Use finite, small diagnostic amplitudes/coupling')

    def integrand(y):
        tail = h*h*(q*q/(2*h)*y**(2*h)+(p*p-q*q)/(2*h+1)*y**(2*h+1))
        return (h*(2*h-1)*q*q+h*h*(p*p-q*q)*y)*math.exp(-8*G*tail)

    # Algebraic quadrature resolves the slow AdS tail near h=1/2.
    with warnings.catch_warnings():
        warnings.simplefilter('error', IntegrationWarning)
        value, error = quad(integrand, 0, 1, weight='alg', wvar=(2*h-2, 0),
                            epsabs=2e-13, epsrel=2e-13, limit=300)
    if not math.isfinite(value) or not math.isfinite(error):
        raise ArithmeticError('Non-finite fixed-data mass integral')
    return value


def classical_quartic(h, q, p):
    validate_h(h)

    def integrand(r):
        xn, xp, mn, mpair = radial_channels(r, h)
        X = (xn*(q*q+p*p)+xp*(q*q-p*p))/2
        m0 = (mn*(q*q+p*p)+mpair*(q*q-p*p))/2
        return -8*math.pi*r*X*m0

    return integrate(integrand)[0]


def exact_special_case():
    h = Fraction(3, 4)
    connected = -8*h*h*(32*h*h-4*h-7)/(16*h*h-1)
    gamma = 3*connected/2
    mass1 = Fraction(-9, 4)
    q = gamma+3*mass1
    return dict(h=h, radial_binding_G=connected, radial_gamma_1c=gamma,
                formal_VMFT_binding_G=-16*h*h,
                endpoint_ADM_G_input=mass1, composite_shift_1c_if_adopted=q,
                entropy_log_if_radial_input_adopted=-q/105,
                prior_conditional_entropy_log=Fraction(27, 140))


def build():
    rows = [binding(h) for h in (0.6, 0.75, 1, 1.25, 2)]
    for row in rows:
        row['oscillator_connected_G'] = oscillator_connected(row['number_integral'], row['pair_integral'])
        if not math.isclose(row['oscillator_connected_G'], row['connected_binding_G'], rel_tol=2e-10, abs_tol=2e-10):
            raise AssertionError('Fock matrix and contraction result disagree')
    diagnostics = []
    for h in (0.6, 0.75, 1.25):
        for q, p in ((1, 0), (0, 1), (0.6, 0.8)):
            direct = classical_quartic(h, q, p)
            finite = []
            for step in (1e-4, 5e-5):
                finite.append((canonical_mass(step, h, q, p)-canonical_mass(-step, h, q, p))/(2*step))
            diagnostics.append(dict(h=h, q=q, p=p, radial_quartic=direct,
                                    fixed_data_mass_derivatives=finite))
            if not all(math.isclose(value, direct, rel_tol=2e-7, abs_tol=2e-9) for value in finite):
                raise ArithmeticError('Fixed-data nonlinear constraint derivative disagrees')
    return dict(rows=rows, fixed_data_checks=diagnostics,
                special_case={key: str(value) for key, value in exact_special_case().items()},
                method_source_sha256=sha(METHOD), prior_conditional_report_sha256=sha(PRIOR),
                scope='Reduced circular Einstein-scalar tree quartic Hamiltonian; physical completion under review',
                contact_scheme='No added scalar quartic; subtract constants and one-body terms in connected difference',
                changed_prior_report=False, discrepancy_with_formal_VMFT=True,
                full_gravity_equivalence_established=False, bulk_entropy_log_reproduced=False,
                physical_CFT_completion_established=False, full_order_G_entropy=False,
                certified_quadrature=False, novelty_established=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = build()
    if args.verify:
        verify(json.loads(OUT.read_text()), result)
        print('Radial binding replay NUMERICAL (not bitwise)')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['special_case'], indent=2))
    print('Discrepancy with formal VMFT: True; full gravity equivalence established: False')


if __name__ == '__main__':
    main()
