#!/usr/bin/env python3
"""Principal-symbol/contact control, not a physical AdS self-energy."""
from pathlib import Path
import hashlib

import mpmath as mp
import sympy as sp

from holographic_json_records import write, show


def main():
    root = Path(__file__).resolve().parents[1]
    u, v = (sp.Matrix(sp.symbols(prefix+'0:3')) for prefix in ('u', 'v'))
    identity = sp.eye(3)
    def vertex(vector, axis):
        e = identity[:, axis]
        return (vector*e.T+e*vector.T-identity*vector[axis])/2
    full = sp.zeros(3)
    no_trace = sp.zeros(3)
    residuals = []
    for mu in range(3):
        for nu in range(3):
            a, b = vertex(u, mu), vertex(v, nu)
            no_trace[mu, nu] = sp.trace(a*b)
            full[mu, nu] = no_trace[mu, nu]-sp.trace(a)*sp.trace(b)
            target = (u.dot(v)*identity[mu, nu]+u[nu]*v[mu]-u[mu]*v[nu])/2
            residuals.append(sp.simplify(full[mu, nu]-target))
    substitution = dict(zip(list(u)+list(v), [1, 2, 3, -2, 1, 4]))
    n = sp.Matrix([1, 2, 2])/3
    w = identity-3*n*n.T
    correct = sp.simplify(sp.trace(full.subs(substitution)*w))
    omitted = sp.simplify(sp.trace(no_trace.subs(substitution)*w))
    mp.mp.dps = 50
    integrals = []
    for epsilon in map(mp.mpf, ('.04', '.01', '.0025')):
        def radial(r):
            if r == 0:
                return mp.mpf(0)
            c = mp.erf(r/(2*mp.sqrt(epsilon)))/(4*mp.pi*r)
            delta = mp.exp(-r*r/(4*epsilon))/(4*mp.pi*epsilon)**mp.mpf('1.5')
            return 4*mp.pi*r*r*c*delta
        numerical = mp.quad(radial, [0, mp.sqrt(epsilon), 3*mp.sqrt(epsilon),
                                     10*mp.sqrt(epsilon), mp.inf])
        exact = 1/(4*mp.sqrt(2)*mp.pi**mp.mpf('1.5')*mp.sqrt(epsilon))
        integrals.append(dict(epsilon=str(epsilon), numerical=mp.nstr(numerical, 48),
                              exact=mp.nstr(exact, 48), relative_error=float(abs(numerical/exact-1))))
    scale_errors = [float(abs(mp.mpf(integrals[i+1]['numerical'])/
                             mp.mpf(integrals[i]['numerical'])-2)) for i in range(2)]
    gates = dict(symbolic_tensor_identity=all(r == 0 for r in residuals),
                 separated_cancellation_and_trace_control=correct == 0 and omitted != 0,
                 contact_integral=max(x['relative_error'] for x in integrals) < 1e-40,
                 heat_cutoff_scaling=max(scale_errors) < 1e-40)
    paths = ('scripts/holographic_bulk_two_stress_contact.py',
             'scripts/holographic_json_records.py',
             'docs/holographic_bulk_two_stress_contact_20261024.md')
    result = dict(inputs={p: hashlib.sha256((root/p).read_bytes()).hexdigest() for p in paths},
                  symbolic_residuals=[str(r) for r in residuals],
                  full_separated_contraction=str(correct),
                  omitted_trace_contraction=str(omitted), integrals=integrals,
                  cutoff_scaling_errors=scale_errors, gates=gates,
                  all_pass=all(gates.values()),
                  scope='Flat local principal-symbol/contact diagnostic; not the physical AdS TT kernel, counterterm or entropy')
    write(root/'data/derived/holographic-bulk-two-stress-v1/contact-check.json', result)
    show(result)
    return 0 if result['all_pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
