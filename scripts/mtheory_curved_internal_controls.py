"""Test curved-internal-space contributions to the constant-radion equation."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-curved-internal-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_curved_internal_protocol.json'
GRID = ROOT/'data/derived/sgb-native-paired-design-v1/design.npz'


def kerr_gb(a, r, u):
    sigma = r*r + a*a*u*u
    return 48*(r**6 - 15*a*a*r**4*u*u + 15*a**4*r*r*u**4 - a**6*u**6) / sigma**6


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    a, b, phi, lam, R4, R7, GB4, GB7 = s.symbols(
        'a b phi lambda R4 R7 GB4 GB7')
    einstein = {a: -s.Rational(7, 2)*b}
    # Constant-product densities: the external and internal EH terms are kept
    # separately because only the external term is Einstein-frame normalized.
    eh_external = s.exp((2*a + 7*b)*phi) * R4
    eh_internal = s.exp((4*a + 5*b)*phi) * R7
    gb_external = s.exp(7*b*phi) * GB4
    gb_cross = 2*s.exp((2*a + 5*b)*phi) * R4*R7
    gb_internal = s.exp((4*a + 3*b)*phi) * GB7
    effective = eh_external + eh_internal + lam*(gb_external + gb_cross + gb_internal)
    reduced = s.expand(effective.subs(einstein))
    source = s.simplify(s.diff(reduced, phi).subs(phi, 0))
    expected = b*(-9*R7 + lam*(7*GB4 - 4*R4*R7 - 11*GB7))
    assert s.simplify(reduced - (
        R4 + s.exp(-9*b*phi)*R7
        + lam*(s.exp(7*b*phi)*GB4
              + 2*s.exp(-2*b*phi)*R4*R7
              + s.exp(-11*b*phi)*GB7))) == 0
    assert s.simplify(source - expected) == 0
    k = s.symbols('k')
    curved_source = s.factor(source.subs({R4: 0, R7: 42*k, GB7: 840*k*k}))
    assert s.simplify(curved_source - b*(-378*k + lam*(7*GB4 - 9240*k**2))) == 0
    difference = s.factor(curved_source.subs(GB4, s.Symbol('G1'))
                          - curved_source.subs(GB4, s.Symbol('G2')))
    assert difference == 7*b*lam*(s.Symbol('G1') - s.Symbol('G2'))

    with np.load(GRID) as saved:
        points = saved['points']
    indices = protocol['points']
    assert all(0 <= i < len(points) for i in indices)
    with mp.workdps(100):
        spin = mp.mpf('0.85')
        p = 1 + mp.sqrt(1-spin*spin)
        rows = []
        for index in indices:
            x = mp.mpf(float(points[index, 0]))
            u = mp.mpf(float(points[index, 1]))
            r = p / x
            gb = kerr_gb(spin, r, u)
            rows.append(dict(index=index, x=mp.nstr(x, 30), u=mp.nstr(u, 30),
                             r=mp.nstr(r, 30), kerr_gb=mp.nstr(gb, 50)))
        gb_values = [mp.mpf(row['kerr_gb']) for row in rows]
        # With lambda=1 and b=1, source differences are 7*(GB_i-GB_j),
        # independent of k. This is an exact incompatibility control.
        reference = gb_values[0]
        for row, gb in zip(rows, gb_values):
            row['source_difference_from_index_0_b1_lambda1'] = mp.nstr(7*(gb-reference), 50)
            row['nonzero_difference'] = bool(gb != reference)
        assert all(row['nonzero_difference'] for row in rows[1:])

    result = dict(
        passed=True,
        symbolic=dict(
            einstein_frame='2a+7b=0',
            reduced_density='R4 + exp(-9*b*phi)*R7 + lambda*(exp(7*b*phi)*GB4 + 2*exp(-2*b*phi)*R4*R7 + exp(-11*b*phi)*GB7)',
            constant_radion_source='b*(-9*R7 + lambda*(7*GB4 - 4*R4*R7 - 11*GB7))',
            constant_curvature_ricci_flat_source='b*(-378*k + lambda*(7*GB4 - 9240*k**2))',
            source_difference_between_points='7*b*lambda*(GB4_i-GB4_j)',
            implication='No single constant k can cancel the source at all sampled points when lambda and GB4 vary.'
        ),
        points=rows,
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, GRID)},
        sympy=s.__version__,
        scope='Curved-internal product control only; no full 11D R4 completion, flux sector, or physical black-hole qualification.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=False)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
