#!/usr/bin/env python3
"""Check the retained and omitted NS-NS equations in the fixed-radius sector."""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import sympy as sp

import ns5_tensor_interaction as reduction


MAIN = reduction.OUT
MAIN_SHA = '365603ea1369428c0aba81b84707303fcbc0a14e117022fb19a96d0bef1b8a1c'
OUT = MAIN.with_name('equation_audit_20260930.json')


@lru_cache(maxsize=1)
def equation_check():
    t, r, chi, theta, psi = sp.symbols('t r chi theta psi', real=True)
    flat = sp.symbols('y0:5', real=True)
    length = sp.symbols('L', positive=True)
    a = sp.Function('A')(r)
    q, phi = sp.Function('q')(t, r), sp.Function('phi')(t, r)
    coordinates = (t, r, *flat, chi, theta, psi)
    diagonal = [-a, sp.Integer(1), sp.exp(q), sp.exp(-q), sp.Integer(1), sp.Integer(1), sp.Integer(1),
                length**2, length**2*sp.sin(chi)**2, length**2*sp.sin(chi)**2*sp.sin(theta)**2]
    scalar, _, connection = reduction.diagonal_geometry(diagonal, coordinates)
    base_scalar = -sp.diff(a, r, 2)/a+sp.diff(a, r)**2/(2*a*a)

    def hessian(field, i, j):
        return sp.diff(field, coordinates[i], coordinates[j])-sum(
            connection(c, i, j)*sp.diff(field, coordinates[c]) for c in range(10))

    def box(field):
        return -sp.diff(field, t, 2)/a+sp.diff(field, r, 2)+sp.diff(a, r)*sp.diff(field, r)/(2*a)

    def dot(first, second):
        return -sp.diff(first, t)*sp.diff(second, t)/a+sp.diff(first, r)*sp.diff(second, r)

    q_equation = box(q)-2*dot(phi, q)
    h_component = 2*length**2*sp.sin(chi)**2*sp.sin(theta)

    def flux(i, j, k):
        if {i, j, k} != {7, 8, 9}:
            return sp.Integer(0)
        return sp.LeviCivita(i-7, j-7, k-7)*h_component

    residuals = {}
    for i in range(10):
        for j in range(i, 10):
            ricci = sum(sp.diff(connection(c, i, j), coordinates[c])
                        -sp.diff(connection(c, i, c), coordinates[j])
                        +sum(connection(c, i, j)*connection(d, c, d)
                             -connection(d, i, c)*connection(c, j, d) for d in range(10))
                        for c in range(10))
            h_contraction = sum(flux(i, c, d)*flux(j, c, d)/(diagonal[c]*diagonal[d])
                                for c in (7, 8, 9) for d in (7, 8, 9))
            equation = ricci+2*hessian(phi, i, j)-h_contraction/4
            if i < 2 and j < 2:
                expected = (base_scalar*diagonal[i]/2 if i == j else 0)
                expected += 2*hessian(phi, i, j)-sp.diff(q, coordinates[i])*sp.diff(q, coordinates[j])/2
            elif i == j == 2:
                expected = -diagonal[i]*q_equation/2
            elif i == j == 3:
                expected = diagonal[i]*q_equation/2
            else:
                expected = 0
            residuals[f'{i},{j}'] = reduction.clean(equation-expected)
    full_box_phi = sum(hessian(phi, i, i)/diagonal[i] for i in range(10))
    full_dilaton = scalar+4*full_box_phi-4*dot(phi, phi)-2/length**2
    expected_dilaton = base_scalar+4*box(phi)-4*dot(phi, phi)+4/length**2-dot(q, q)/2
    dilaton_error = reduction.clean(full_dilaton-expected_dilaton)
    measure = sp.sqrt(a)*length**3*sp.sin(chi)**2*sp.sin(theta)*sp.exp(-2*phi)
    flux_errors = []
    for i, j in ((7, 8), (7, 9), (8, 9)):
        divergence = sum(sp.diff(measure*flux(c, i, j)/(diagonal[c]*diagonal[i]*diagonal[j]), coordinates[c])
                         for c in (7, 8, 9))
        flux_errors.append(reduction.clean(divergence))
    return dict(metric_equation_residuals={key: str(value) for key, value in residuals.items()},
                metric_components_checked=len(residuals), dilaton_equation_residual=str(dilaton_error),
                flux_equation_residuals=[str(value) for value in flux_errors],
                q_equation=str(q_equation),
                all_zero=all(value == 0 for value in list(residuals.values())+[dilaton_error]+flux_errors),
                scope='Direct coordinate check on static diagonal base with arbitrary q(t,r),phi(t,r); covariant reduced action supplies the general base form')


def calculate():
    if reduction.sha(MAIN) != MAIN_SHA:
        raise ValueError('Parent report changed')
    parent = json.loads(MAIN.read_text())
    if reduction.sha(Path(reduction.__file__)) != parent['script_sha256']:
        raise ValueError('Imported geometry implementation changed')
    return dict(status='NS5_RETAINED_AND_OMITTED_CLASSICAL_EQUATIONS_AUDIT',
                parent_sha256=MAIN_SHA, script_sha256=reduction.sha(Path(__file__)),
                imported_script_sha256=parent['script_sha256'], sympy_version=sp.__version__,
                equations=equation_check(),
                limitations=['Same Christoffel implementation as main report; independent equation-level target, not independent software.',
                             'No higher-derivative, quantum, nonsinglet or nonzero brane-momentum completion.',
                             'No boundary Green function or connected scattering amplitude.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Equation audit replay differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['equations'], indent=2))
    if not result['equations']['all_zero']:
        raise AssertionError('Equation audit failed; report retained')
