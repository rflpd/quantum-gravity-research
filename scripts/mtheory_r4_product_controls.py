"""Reduce a named 11D Riemann-quartic representative on a 4+7 product."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-r4-product-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_r4_product_protocol.json'


def product_riemann(p, q, x, y):
    """All-lowered Euclidean-frame product Riemann tensor, exact integer data."""
    n = p + q
    tensor = np.zeros((n, n, n, n), dtype=np.int64)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for ell in range(n):
                    external = i < p and j < p and k < p and ell < p
                    internal = i >= p and j >= p and k >= p and ell >= p
                    if external or internal:
                        curvature = x if external else y
                        tensor[i, j, k, ell] = curvature * (
                            int(i == k)*int(j == ell) - int(i == ell)*int(j == k))
    return tensor


def invariants(tensor):
    i1 = np.einsum('abce,adcg,bfdh,efgh->', tensor, tensor, tensor, tensor,
                   optimize=True)
    i2 = np.einsum('abce,abdf,cdgh,efgh->', tensor, tensor, tensor, tensor,
                   optimize=True)
    return int(i1), int(i2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    checks = {}
    for x, y in ((1, 0), (0, 1), (1, 1), (2, 3)):
        tensor = product_riemann(4, 7, x, y)
        i1, i2 = invariants(tensor)
        r4 = 32*(4*i1 - i2)
        checks[f'x={x},y={y}'] = dict(I1=i1, I2=i2, R4=r4)
    assert checks['x=1,y=0'] == {'I1': 84, 'I2': 48, 'R4': 9216}
    assert checks['x=0,y=1'] == {'I1': 672, 'I2': 168, 'R4': 80640}
    assert checks['x=1,y=1'] == {'I1': 756, 'I2': 216, 'R4': 89856}
    assert checks['x=2,y=3']['R4'] == 16*9216 + 81*80640

    a, b, phi, gamma, X, Y, P = s.symbols('a b phi gamma X Y P')
    einstein = {a: -s.Rational(7, 2)*b}
    measure = s.exp((4*a + 7*b)*phi)
    external = 9216*measure*s.exp(-8*a*phi)*X**4
    internal = 80640*measure*s.exp(-8*b*phi)*Y**4
    reduced = s.simplify((external + internal).subs(einstein))
    expected = 9216*s.exp(21*b*phi)*X**4 + 80640*s.exp(-15*b*phi)*Y**4
    source = s.simplify(s.diff(gamma*reduced, phi).subs(phi, 0))
    expected_source = gamma*b*(21*9216*X**4 - 15*80640*Y**4)
    assert s.simplify(reduced - expected) == 0
    assert s.simplify(source - expected_source) == 0
    formal_external_source = s.simplify(s.diff(gamma*P*s.exp(21*b*phi), phi).subs(phi, 0))
    assert formal_external_source == 21*b*gamma*P
    formal_difference = s.simplify(
        formal_external_source.subs(P, s.Symbol('P1'))
        - formal_external_source.subs(P, s.Symbol('P2')))
    assert formal_difference == 21*b*gamma*(s.Symbol('P1') - s.Symbol('P2'))

    result = dict(
        passed=True,
        tensor_checks=checks,
        symbolic=dict(
            source_reference='arXiv:1711.11313v2 Eq. (2.2), on-shell field-redefinition basis',
            external_constant_curvature_coefficient='9216',
            internal_constant_curvature_coefficient='80640',
            reduced_density='gamma*(9216*exp(21*b*phi)*X^4 + 80640*exp(-15*b*phi)*Y^4)',
            constant_radion_source='gamma*b*(193536*X^4 - 1209600*Y^4)',
            formal_external_source_difference='21*b*gamma*(P1-P2)',
            implication='The named R4 representative has a different external radion exponent from the toy GB term; constant internal terms still cannot cancel a varying external R4 invariant pointwise.'
        ),
        caveats=[
            'The cited representative is fixed only in an on-shell field-redefinition basis.',
            'F4-dependent higher-derivative terms are not included in this zero/derivative-free-flux control.',
            'The formal external invariant P is not identified with the saved Kerr GB4 samples.',
            'No full compactification or physical black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        numpy=np.__version__,
        sympy=s.__version__,
        scope='Exact constant-curvature product reduction of one named R4 representative; no full 11D effective action.'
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
