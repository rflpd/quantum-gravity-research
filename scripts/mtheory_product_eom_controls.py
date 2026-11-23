"""Derive independent external and internal scale equations for the product EFT."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-product-eom-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_product_eom_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    A, B, a, b = s.symbols('A B a b')
    lam, gamma, q_in, q_ext = s.symbols('lambda gamma q_in q_ext')
    R4, R7, G4, G7, P4, P7 = s.symbols('R4 R7 GB4 GB7 P4 P7')
    C4, C7 = s.Integer(9216), s.Integer(80640)

    # A and B are independent logarithmic scale factors. This keeps the
    # external and internal metric equations separate before Einstein-frame
    # projection.
    density = (
        s.exp(2*A + 7*B)*R4 + s.exp(4*A + 5*B)*R7
        + lam*(s.exp(7*B)*G4
              + 2*s.exp(2*A + 5*B)*R4*R7
              + s.exp(4*A + 3*B)*G7)
        + gamma*(C4*s.exp(-4*A + 7*B)*P4
                 + C7*s.exp(4*A - B)*P7)
        + q_in*s.exp(4*A - B) + q_ext*s.exp(-4*A + 7*B))
    external_eom = s.simplify(s.diff(density, A).subs({A: 0, B: 0}))
    internal_eom = s.simplify(s.diff(density, B).subs({A: 0, B: 0}))
    expected_external = (
        2*R4 + 4*R7 + lam*(4*R4*R7 + 4*G7)
        + gamma*(-4*C4*P4 + 4*C7*P7) + 4*q_in - 4*q_ext)
    expected_internal = (
        7*R4 + 5*R7 + lam*(7*G4 + 10*R4*R7 + 3*G7)
        + gamma*(7*C4*P4 - C7*P7) - q_in + 7*q_ext)
    assert s.simplify(external_eom - expected_external) == 0
    assert s.simplify(internal_eom - expected_internal) == 0

    einstein = {a: -s.Rational(7, 2)*b}
    radial_projection = s.simplify((a*external_eom + b*internal_eom).subs(einstein))
    expected_radial = b*(
        -9*R7 + lam*(7*G4 - 4*R4*R7 - 11*G7)
        + gamma*(21*C4*P4 - 15*C7*P7)
        - 15*q_in + 21*q_ext)
    assert s.simplify(radial_projection - expected_radial) == 0

    # On a Ricci-flat external background with constant internal data, point
    # differences remove every constant internal/flux contribution.
    P1, P2, G1, G2 = s.symbols('P1 P2 G1 G2')
    point_data = {R4: 0, R7: s.Symbol('R7c'), G7: s.Symbol('G7c'),
                  P7: s.Symbol('P7c')}
    e_a_difference = s.simplify(
        external_eom.subs(point_data).subs({P4: P1})
        - external_eom.subs(point_data).subs({P4: P2}))
    e_b_difference = s.simplify(
        internal_eom.subs(point_data).subs({P4: P1, G4: G1})
        - internal_eom.subs(point_data).subs({P4: P2, G4: G2}))
    assert s.simplify(e_a_difference + 4*C4*gamma*(P1 - P2)) == 0
    assert s.simplify(e_b_difference - (7*lam*(G1 - G2)
                                       + 7*C4*gamma*(P1 - P2))) == 0

    result = dict(
        passed=True,
        equations=dict(
            external_scale='2R4 + 4R7 + lambda(4R4R7 + 4GB7) + gamma(-36864P4 + 322560P7) + 4q_in - 4q_ext',
            internal_scale='7R4 + 5R7 + lambda(7GB4 + 10R4R7 + 3GB7) + gamma(64512P4 - 80640P7) - q_in + 7q_ext',
            einstein_frame_radion='b[-9R7 + lambda(7GB4 - 4R4R7 - 11GB7) + gamma(193536P4 - 1209600P7) - 15q_in + 21q_ext]'
        ),
        point_difference_controls=dict(
            external_scale='-36864 gamma (P1-P2)',
            internal_scale='7 lambda (G1-G2) + 64512 gamma (P1-P2)',
            implication='If gamma is nonzero, the external scale equation requires P to be constant across points; if gamma is zero, the internal scale equation still requires GB4 to be constant when lambda is nonzero.'
        ),
        constants=dict(named_R4_external=9216, named_R4_internal=80640),
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        sympy=s.__version__,
        scope='Independent product scale-EOM control; no full internal shape equations, flux quantization, or physical black-hole qualification.'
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
