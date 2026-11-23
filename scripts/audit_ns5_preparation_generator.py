#!/usr/bin/env python3
"""Reduced preparation-generator algebra and alternate complement quadrature."""

import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
import sympy as sp

import ns5_quantum_response_map as main


OUT = main.OUT.with_name('preparation_audit_20260930.json')
PARENT_SHA = '617e15f4fb8b5938b72e83bb6f622f7d975cdbad294299c97050c27ec2558e7e'


def generator_identity():
    a, b, kaa, kab, kbb, e = sp.symbols('a b Kaa Kab Kbb e', real=True)
    c = sp.Matrix([a, b])
    matrix = sp.Matrix([[kaa, kab], [kab, kbb]])
    k = (c.T*matrix*c)[0]
    pi0 = sp.Matrix([[0, -1], [1, 0]])
    inverse_chart = c*(1+k/4)
    generators = pi0*inverse_chart
    poisson = pi0/(1+k)
    flows = poisson*generators.jacobian((a, b)).T
    expected = (1-k/4)*sp.eye(2)-c*(matrix*c).T/2
    brackets = generators.jacobian((a, b))*poisson*generators.jacobian((a, b)).T
    def low_order(expression):
        return sp.simplify(sp.series(expression.subs({a: e*a, b: e*b}, simultaneous=True), e, 0, 3).removeO())
    residuals = {f'flow_{i}{j}': low_order(flows[i, j]-expected[i, j]) for i in range(2) for j in range(2)}
    residuals.update({f'bracket_{i}{j}': low_order(brackets[i, j]-pi0[i, j]) for i in range(2) for j in range(2)})
    return dict(generators=[str(g) for g in generators],
                residuals={key: str(value) for key, value in residuals.items()},
                all_zero=all(value == 0 for value in residuals.values()),
                scope='Reduced preparation submanifold through quadratic flow order, not full gravitational constraint algebra.')


def gauss_pairings(order):
    nodes, weights = leggauss(order)
    s, w = .25+.15*nodes, .15*weights
    g, dg = main.complement(s)
    p, dp = main.cubic.profiles(s, 0)
    x = main.cubic.base.vacuum(s, 0)[0]
    return [float(w@(x*(dp[:, i]*g-dg*p[:, i]))) for i in (0, 1)]


def calculate():
    if main.cubic.base.sha(main.OUT) != PARENT_SHA:
        raise ValueError('Quantum-map report changed')
    parent = json.loads(main.OUT.read_text())
    if main.cubic.base.sha(Path(main.__file__)) != parent['script_sha256']:
        raise ValueError('Quantum-map implementation changed')
    algebra = generator_identity()
    rows = [dict(order=n, pairings=gauss_pairings(n)) for n in (128, 256)]
    checks = dict(generator=algebra['all_zero'],
                  complement=all(abs(value) < 1e-10 for row in rows for value in row['pairings']))
    return dict(parent_sha256=PARENT_SHA, script_sha256=main.cubic.base.sha(Path(__file__)),
                symbolic=algebra, gauss=rows, checks=checks, all_checks_pass=all(checks.values()),
                reason='Primary adaptive complement quadrature reported roundoff at requested1e-13; unchanged1e-10 gate checked with fixed Gaussian quadrature.',
                limitation='Generators on the selected classical input family have not been extended to full physical NS5 operators.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = calculate()
    if args.verify:
        if result != json.loads(OUT.read_text()):
            raise AssertionError('Preparation audit replay differs')
    else:
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
    if not result['all_checks_pass']:
        raise AssertionError('Preparation audit failed; report retained')
