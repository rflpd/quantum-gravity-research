"""Test fixed 4-form flux scaling in the product radion equation."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-flux-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_flux_protocol.json'
GRID = ROOT/'data/derived/sgb-native-paired-design-v1/design.npz'


def kerr_gb(a, r, u):
    sigma = r*r + a*a*u*u
    return 48*(r**6 - 15*a*a*r**4*u*u + 15*a**4*r*r*u**4 - a**6*u**6) / sigma**6


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())

    a, b, phi, lam, q_in, q_ext = s.symbols(
        'a b phi lambda q_in q_ext')
    R4, R7, GB4, GB7 = s.symbols('R4 R7 GB4 GB7')
    einstein = {a: -s.Rational(7, 2)*b}
    # q_in and q_ext are signed reduced flux densities at phi=0. Their signs
    # absorb the Lorentzian contraction convention and are not preset here.
    internal_flux = q_in*s.exp((4*a - b)*phi)
    external_flux = q_ext*s.exp((-4*a + 7*b)*phi)
    gravity = (
        s.exp((2*a + 7*b)*phi)*R4
        + s.exp((4*a + 5*b)*phi)*R7
        + lam*(s.exp(7*b*phi)*GB4
              + 2*s.exp((2*a + 5*b)*phi)*R4*R7
              + s.exp((4*a + 3*b)*phi)*GB7))
    effective = gravity + internal_flux + external_flux
    reduced = s.expand(effective.subs(einstein))
    expected_density = (
        R4 + s.exp(-9*b*phi)*R7
        + lam*(s.exp(7*b*phi)*GB4
              + 2*s.exp(-2*b*phi)*R4*R7
              + s.exp(-11*b*phi)*GB7)
        + q_in*s.exp(-15*b*phi)
        + q_ext*s.exp(21*b*phi))
    source = s.simplify(s.diff(reduced, phi).subs(phi, 0))
    expected_source = b*(-9*R7 + lam*(7*GB4 - 4*R4*R7 - 11*GB7)
                          - 15*q_in + 21*q_ext)
    assert s.simplify(reduced - expected_density) == 0
    assert s.simplify(source - expected_source) == 0
    assert s.simplify((4*a - b).subs(einstein) + 15*b) == 0
    assert s.simplify((-4*a + 7*b).subs(einstein) - 21*b) == 0
    k = s.symbols('k')
    curved_source = s.simplify(expected_source.subs({R4: 0, R7: 42*k, GB7: 840*k*k}))
    expected_curved = b*(-378*k + lam*(7*GB4 - 9240*k**2)
                         - 15*q_in + 21*q_ext)
    assert s.simplify(curved_source - expected_curved) == 0
    difference = s.simplify(
        curved_source.subs(GB4, s.Symbol('G1'))
        - curved_source.subs(GB4, s.Symbol('G2')))
    assert s.simplify(difference - 7*b*lam*(s.Symbol('G1') - s.Symbol('G2'))) == 0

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
        reference = gb_values[0]
        for row, gb in zip(rows, gb_values):
            # Constant flux and internal-curvature terms cancel in pairwise
            # source differences, leaving only the varying external invariant.
            row['source_difference_from_index_0_b1_lambda1'] = mp.nstr(7*(gb-reference), 50)
            row['nonzero_difference'] = bool(gb != reference)
        assert all(row['nonzero_difference'] for row in rows[1:])

    result = dict(
        passed=True,
        symbolic=dict(
            einstein_frame='2a+7b=0',
            internal_flux_scaling='q_in*exp(-15*b*phi)',
            external_flux_scaling='q_ext*exp(21*b*phi)',
            constant_radion_source='b*(-9*R7 + lambda*(7*GB4 - 4*R4*R7 - 11*GB7) - 15*q_in + 21*q_ext)',
            constant_curvature_ricci_flat_source='b*(-378*k + lambda*(7*GB4 - 9240*k**2) - 15*q_in + 21*q_ext)',
            source_difference_between_points='7*b*lambda*(GB4_i-GB4_j)',
            implication='Constant flux amplitudes add a spatially constant source and cannot cancel a varying GB4 source at all points.'
        ),
        field_equation_scope=dict(
            internal_flux='closed/co-closed harmonic product sector assumed; explicit internal form and quantization not constructed',
            external_flux='Freund-Rubin-type product sector assumed; explicit flux equation and backreaction not constructed'
        ),
        points=rows,
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, GRID)},
        sympy=s.__version__,
        scope='Fixed-flux product scaling control only; no full 11D R4 completion, flux quantization, or physical black-hole qualification.'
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
