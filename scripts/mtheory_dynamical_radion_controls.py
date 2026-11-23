"""Derive the Einstein-frame dynamical breathing-mode normalization control."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-dynamical-radion-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_dynamical_radion_protocol.json'
CURRENT_DOC = ROOT/'docs/sgb_scalar_fullfield_20260926.md'
CURRENT_SOURCE = ROOT/'scripts/sgb_kerr_source.py'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    d, n = s.Integer(4), s.Integer(7)
    a, b, lam = s.symbols('a b lambda')
    phi, box_phi, GB4, R4, R7 = s.symbols('phi box_phi GB4 R4 R7')
    einstein_constraint = s.expand((d - 2)*a + n*b)
    a_einstein = -s.Rational(n, d - 2)*b
    kinetic_coefficient = s.simplify(
        (d - 1)*(d - 2)*a*a + n*(n + 1)*b*b + 2*n*(d - 2)*a*b)
    kinetic_einstein = s.simplify(kinetic_coefficient.subs(a, a_einstein))
    internal_exponent = s.simplify((d*a + (n - 2)*b).subs(a, a_einstein))
    assert einstein_constraint.subs(a, a_einstein) == 0
    assert kinetic_einstein == s.Rational(63, 2)*b*b
    assert internal_exponent == -9*b

    # This is the external, zero-gradient part already isolated by the product
    # control. Derivative-radion terms are deliberately not inferred here.
    gb_external = lam*s.exp(7*b*phi)*GB4
    linear_gb = s.simplify(s.diff(gb_external, phi).subs(phi, 0))
    assert linear_gb == 7*b*lam*GB4
    canonical = s.sqrt(63)*b*phi
    canonical_exponent = s.simplify((7*b*phi).subs(phi, canonical/(s.sqrt(63)*b)))
    canonical_coupling = s.simplify(7*b*lam*phi*GB4).subs(phi, canonical/(s.sqrt(63)*b))
    assert canonical_exponent == s.sqrt(7)*canonical/3
    assert s.simplify(canonical_coupling - lam*s.sqrt(7)*canonical*GB4/3) == 0

    scalar_equation_phi = s.simplify(2*kinetic_einstein*box_phi + linear_gb)
    scalar_equation_canonical = s.simplify(
        scalar_equation_phi.subs(box_phi, s.Symbol('box_varphi')/(s.sqrt(63)*b)))
    box_varphi = s.Symbol('box_varphi')
    assert s.simplify(scalar_equation_phi
                      - (63*b*b*box_phi + 7*b*lam*GB4)) == 0
    assert s.simplify(scalar_equation_canonical - (
        s.sqrt(63)*b*box_varphi + 7*b*lam*GB4)) == 0
    theta_scale = s.simplify(3/(lam*s.sqrt(7)))
    theta_from_phi = s.simplify(theta_scale*canonical)
    assert theta_from_phi == 9*b*phi/lam
    normalized_equation_coefficient = s.simplify(theta_scale*lam*s.sqrt(7)/3)
    assert normalized_equation_coefficient == 1
    metric_coupling_in_theta = s.simplify(
        (lam*s.sqrt(7)/3)*(lam*s.sqrt(7)/3))
    assert metric_coupling_in_theta == s.Rational(7, 9)*lam*lam

    result = dict(
        passed=True,
        reduction=dict(
            dimensions='d=4,n=7',
            einstein_frame='a=-7b/2',
            einstein_hilbert_density='R4 - (63/2)b^2 (partial phi)^2 + exp(-9b phi) R7 + boundary',
            canonical_field='varphi=sqrt(63)*b*phi',
            canonical_kinetic='-1/2 (partial varphi)^2',
            zero_gradient_external_coupling='lambda*exp((sqrt(7)/3)varphi)*GB4',
            linear_external_coupling='lambda*(sqrt(7)/3)*varphi*GB4'
        ),
        scalar_normalization=dict(
            phi_equation='63*b^2 box(phi) + 7*b*lambda GB4 = 0',
            canonical_equation='box(varphi) + lambda*(sqrt(7)/3) GB4 = 0',
            current_normalized_equation='box(theta) + GB4 = 0',
            theta_map='theta = 3*varphi/(lambda*sqrt(7)) = 9*b*phi/lambda'
        ),
        conditional_metric_relation=dict(
            linear_action_in_theta='(7 lambda^2 / 9) theta GB4',
            source_prefactor_relative_to_theta_GB_variation='7 lambda^2 / 9',
            interpretation='This relation is conditional on the current theta normalization and the restricted zero-gradient reduction; it is not a fitted or independently observed coupling.'
        ),
        caveats=[
            'Derivative-radion terms from the full Gauss-Bonnet reduction are omitted.',
            'Internal curvature, fluxes, shape moduli, localized sources and the full R4 completion are omitted.',
            'The current scalar equation is a known leading-order normalized equation, not new physics.',
            'No metric backreaction or black-hole solution is promoted by this map.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, CURRENT_DOC, CURRENT_SOURCE)},
        sympy=s.__version__,
        scope='Einstein-frame kinetic and zero-gradient linear-coupling normalization control; not a full compactification.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
