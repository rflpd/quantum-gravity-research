"""Symbolic 11D circle control and D=4 field-content inventory."""
import argparse
import hashlib
import json
from math import comb
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-reduction-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_reduction_protocol.json'


def curvature(metric, coords):
    n = len(coords)
    inverse = metric.inv()
    gamma = [[[
        s.simplify(sum(inverse[i, l] * (s.diff(metric[l, k], coords[j]) +
                                        s.diff(metric[l, j], coords[k]) -
                                        s.diff(metric[j, k], coords[l])) / 2
                        for l in range(n)))
        for k in range(n)] for j in range(n)] for i in range(n)]
    ricci = s.MutableDenseMatrix(n, n, [0] * (n * n))
    for i in range(n):
        for j in range(n):
            value = 0
            for k in range(n):
                value += s.diff(gamma[k][i][j], coords[k]) - s.diff(gamma[k][i][k], coords[j])
                value += sum(gamma[k][k][l] * gamma[l][i][j] - gamma[k][j][l] * gamma[l][i][k]
                             for l in range(n))
            ricci[i, j] = s.simplify(value)
    scalar = s.simplify(sum(inverse[i, j] * ricci[i, j] for i in range(n) for j in range(n)))
    return scalar


def circle_control():
    # Ten-dimensional diagonal string-frame base, with one varying scalar and no vector.
    x = s.symbols('x')
    base = list(s.symbols('x1:10'))
    z = s.symbols('z')
    coords = [x] + base + [z]
    phi = s.Function('phi')(x)
    metric = s.diag(*([s.exp(-2 * phi / 3)] * 10 + [s.exp(4 * phi / 3)]))
    scalar = s.factor(curvature(metric, coords))
    first, second = s.diff(phi, x), s.diff(phi, x, 2)
    expected = s.exp(2 * phi / 3) * (s.Rational(14, 3) * second - s.Rational(16, 3) * first**2)
    assert s.simplify(scalar - expected) == 0
    measure = s.exp(-s.Rational(8, 3) * phi)
    density = s.expand(measure * scalar)
    # Integral e^-2phi box(phi) = 2 integral e^-2phi (d phi)^2, modulo a boundary term.
    integrated_kinetic = s.Rational(-16, 3) + 2 * s.Rational(14, 3)
    assert integrated_kinetic == 4
    expected_density = s.exp(-2 * phi) * (4 * first**2)
    density_after_parts = s.exp(-2 * phi) * integrated_kinetic * first**2
    assert s.simplify(density_after_parts - expected_density) == 0
    return dict(metric_ansatz='exp(-2phi/3) base plus exp(4phi/3) fiber',
                determinant_sqrt_abs='exp(-8phi/3)',
                ricci_scalar=str(scalar),
                integrated_string_frame='exp(-2phi)*(R10 + 4*(dphi)^2) modulo boundary term',
                scalar_control='pass')


def inventory():
    circle = dict(metric_base_components='10D metric', kk_vector='C1',
                  scalar='phi/radion', three_form='C3_10', two_form='B2',
                  three_form_components_10d=comb(10, 3), two_form_components_10d=comb(10, 2))
    assert circle['three_form_components_10d'] == 120 and circle['two_form_components_10d'] == 45
    four = dict(external_metric=10, torus_kk_vectors=7, internal_metric_components=28,
                breathing_scalar=1, shape_moduli=27, c3_external_3form=comb(4, 3),
                c3_two_forms=7 * comb(4, 2), c3_vectors=comb(7, 2) * 4,
                c3_scalars=comb(7, 3))
    assert four == dict(external_metric=10, torus_kk_vectors=7, internal_metric_components=28,
                        breathing_scalar=1, shape_moduli=27, c3_external_3form=4,
                        c3_two_forms=42, c3_vectors=84, c3_scalars=35)
    return dict(circle= circle, torus7=four,
                scalar_only_candidate=['4D metric', 'one breathing/radion scalar'],
                omitted_if_scalar_only=['7 KK vectors', '27 shape moduli', 'one 4D three-form',
                                         '7 two-forms', '21 C3-derived vectors', '35 C3-derived scalars',
                                         'fluxes/potentials and Chern-Simons couplings'],
                scalar_only_consistency_conditions=['zero or consistently constrained fluxes',
                                                    'constant/stabilized shape moduli',
                                                    'no sourced omitted fields',
                                                    'compactification geometry admits the truncation',
                                                    'higher-derivative corrections preserve the truncation'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    circle = circle_control()
    fields = inventory()
    result = dict(passed=True, protocol=protocol, circle_control=circle,
                  field_inventory=fields, sympy=s.__version__,
                  hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in (Path(__file__), PROTOCOL)},
                  scope='Direct Einstein-Hilbert circle reduction control plus combinatorial D=4 field inventory. No Gauss-Bonnet matching or claim of consistent scalar-only truncation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=False)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
