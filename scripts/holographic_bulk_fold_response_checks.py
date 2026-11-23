#!/usr/bin/env python3
"""Exact Jacobi/vertex and diagnostic fold-model controls; no actual dual bound."""
import argparse
import hashlib
import json
from pathlib import Path
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/holographic-fold-response-20261030/checks-v1.json'
INPUTS = ['docs/holographic_bulk_fold_jacobi_candidate_20261030.md',
          'docs/holographic_bulk_caustic_source_feasibility_review_20261030.md',
          'scripts/holographic_bulk_fold_response_checks.py']


def report():
    d = s.symbols('d', real=True)
    v = s.symbols('v0:3', real=True)
    b = s.symbols('b0:3', real=True)
    # Each independent derivative of a symmetric metric component.
    h = {(a, i, j): s.Symbol(f'h{a}_{i}{j}', real=True)
         for a in range(3) for i in range(3) for j in range(i, 3)}
    def dh(a, i, j):
        return h[a, min(i, j), max(i, j)]
    def Q(a, i, j):
        return b[a]*v[i]*v[j]-v[a]*(b[i]*v[j]+b[j]*v[i])
    q_pair = sum(Q(a, i, j)*dh(a, i, j)
                 for a in range(3) for i in range(3) for j in range(3))
    connection_pair = -2*sum(b[i]*v[j]*v[k]*(dh(j, i, k)-dh(i, j, k)/2)
                    for i in range(3) for j in range(3) for k in range(3))
    normal_slot = [s.expand(Q(2, i, j)).subs(dict(zip(v, [1, 0, 0])))
                   for i in range(3) for j in range(3)]
    cutoff = s.symbols('L', positive=True)
    base = cutoff/s.sqrt(1+cutoff**2)
    derivative = s.asinh(cutoff)-base
    gates = {
      'causal_jacobi_ODE_and_initial_data': all(s.simplify(x) == 0 for x in [
          s.diff(d, d, 2), s.diff(s.sinh(d), d, 2)-s.sinh(d),
          d.subs(d, 0), s.sinh(d).subs(d, 0),
          s.diff(d, d).subs(d, 0)-1, s.diff(s.sinh(d), d).subs(d, 0)-1]),
      'both_endpoint_connection_tensor_pairing': s.expand(q_pair-connection_pair) == 0,
      'half_vertex_negative_control': s.expand(q_pair-connection_pair/2) != 0,
      'normal_derivative_slot': normal_slot == [b[2], 0, 0, 0, 0, 0, 0, 0, 0],
      'normal_fold_scalar_norm_finite': s.simplify(s.diff(base, cutoff)-(1+cutoff**2)**s.Rational(-3, 2)) == 0
          and s.limit(base, cutoff, s.oo) == 1,
      'normal_fold_derivative_norm_log_divergent': s.simplify(s.diff(derivative, cutoff)-cutoff**2/(1+cutoff**2)**s.Rational(3, 2)) == 0
          and s.limit(derivative/s.log(cutoff), cutoff, s.oo) == 1,
    }
    return dict(gates={k: bool(v) for k, v in gates.items()}, all_pass=bool(all(gates.values())),
       input_sha256={p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in INPUTS},
       normal_model={'profile':'v_+^(-1/2) exp(-v)',
                     'Fourier_modulus_squared_up_to_constant':'(1+xi^2)^(-1/2)',
                     'scalar_Hminus1_normal_integral':'L/sqrt(1+L^2)',
                     'derivative_Hminus1_normal_integral':'asinh(L)-L/sqrt(1+L^2)'},
       scope='Local exact algebra and a diagnostic normal fold model. Does not establish nonzero actual center-integrated fold coefficient, complete tensor cancellations, smooth-mean differentiability, or a proper metric dual bound.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    result = report()
    if args.verify:
        if json.loads(OUT.read_text()) != result:
            raise SystemExit('Frozen response check differs from replay')
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write('\n')
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['all_pass'] else 1)
