#!/usr/bin/env python3
"""Exact first-order outgoing recurrence; no eigenfrequency is inferred."""

import json
from pathlib import Path
import platform

import sympy as sp

from geometry_bridge_benchmark import ROOT, digest
from quartic_liouville_control import operator_expressions
from quartic_sign_audit import load_matching

B = sp.Symbol('b')
T = sp.Symbol('t')


def linear(expression):
    expanded = sp.expand(expression)
    return sp.expand(expanded.coeff(B, 0) + B*expanded.coeff(B, 1))


def outgoing_coefficients(omega, ell, order=9, shifted=True):
    if omega == 0 or type(ell) is not int or ell < 2 or type(order) is not int or not 1 <= order <= 12:
        raise ValueError('Require nonzero frequency, integer ell>=2 and order 1..12')
    source = operator_expressions()
    r, M, J = (source[key] for key in ('r', 'M', 'J'))
    h = sp.Rational(5, 4)*M if shifted else 0
    speed1 = source['speed1'] + h*sp.diff(source['f'], r)
    potential1 = sum(source['pieces'].values()) + h*sp.diff(source['U0'], r)
    substitutions = {M: 1, J: ell*(ell+1)}
    a = sp.expand((source['f']+B*speed1).subs(substitutions).subs(r,1/T))
    u = sp.expand((source['U0']+B*potential1).subs(substitutions).subs(r,1/T))
    # phi=exp(i*omega*y)*F; t=1/R. Polynomial coefficients of F_tt,F_t,F.
    P = sp.Poly(linear(a*a)*T**4,T)
    Q = sp.Poly(linear(2*a*a*T**3+a*sp.diff(a,T)*T**4-2*sp.I*omega*a*T**2),T)
    V = sp.Poly(-u,T)
    coefficients = [sp.Integer(1)]
    for n in range(1,order+1):
        k = n+1
        known = sum((P.nth(k-j+2)*j*(j-1) + Q.nth(k-j+1)*j + V.nth(k-j))*value
                    for j,value in enumerate(coefficients))
        coefficients.append(sp.simplify(linear(known/(2*sp.I*omega*n))))
    F = sum(value*T**n for n,value in enumerate(coefficients))
    residual = sp.Poly(linear(P.as_expr()*sp.diff(F,T,2)+Q.as_expr()*sp.diff(F,T)+V.as_expr()*F),T)
    return coefficients, [sp.simplify(residual.nth(n)) for n in range(order+2)], residual


def calculate():
    matching = load_matching()
    omega = sp.Rational(3,8)-sp.I*sp.Rational(9,100)
    rows = []
    for ell in (2,3):
        shifted, residuals, residual = outgoing_coefficients(omega,ell)
        original, original_residuals, _ = outgoing_coefficients(omega,ell,shifted=False)
        coordinate_residuals = [sp.simplify(shifted[n]-linear(original[n]-B*sp.Rational(5,4)*(n-1)*original[n-1]))
                                for n in range(1,10)]
        physical = [sp.simplify(sp.expand(c).coeff(B,1)) for c in original]
        rows.append({'ell':ell, 'omega_M_control_not_eigenvalue':str(omega),
                     'shifted_coefficients': [str(c) for c in shifted],
                     'unshifted_first_order_coefficients': [str(c) for c in physical],
                     'equation_residuals_through_t10': [str(v) for v in residuals],
                     'coordinate_change_residuals': [str(v) for v in coordinate_residuals],
                     'first_unshifted_quartic_correction_order': next((n for n,c in enumerate(physical) if c != 0),None),
                     'first_uncontrolled_equation_coefficient': str(sp.simplify(residual.nth(11))),
                     'passed': all(v==0 for v in residuals+original_residuals+coordinate_residuals)
                               and all(v==0 for v in physical[:9]) and physical[9]!=0})
    return {'status':'QUARTIC_OUTGOING_SERIES_NOT_QNM',
            'python_version':platform.python_version(), 'sympy_version':sp.__version__,
            'source':matching['cardoso_kimura_maselli_senatore']['url'],
            'script_sha256':digest(Path(__file__).read_bytes()),
            'operator_script_sha256':digest((ROOT/'scripts/quartic_liouville_control.py').read_bytes()),
            'source_pdf_sha256':matching['artifacts']['data/raw/physics-bridge-references/quartic-sign-v1/cardoso_1808.08962v3.pdf'],
            'rows':rows, 'all_checks_pass':all(row['passed'] for row in rows),
            'physical_gravitational_QNM_shift':None,
            'limitations':['Formal outgoing asymptotic series, not a convergence or error bound.',
                           'Fixed complex frequency controls are not solved eigenvalues.',
                           'M=1 and first order in source b1; no cubic contribution or complete scalar-loop matching.',
                           'No global integration, new observation or discovery.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/quartic-outgoing-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    if not result['all_checks_pass']:
        raise AssertionError('Outgoing checks failed; report retained')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':True}))
