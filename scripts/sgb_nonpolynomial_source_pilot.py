"""Exact-rational independent source pilot for the frozen non-polynomial field."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

import sgb_pilot_exact_zeros as geometry
import sgb_nonpolynomial_target as target
from sgb_operator_precision_audit import mp_ricci
from sgb_split_radial_design import digest

ROOT = geometry.ROOT
OUT = ROOT/'data/derived/sgb-nonpolynomial-source-pilot-v1'
PROTOCOL = ROOT/'docs/sgb_nonpolynomial_target_protocol.json'
GRID = ROOT/'data/derived/sgb-combined-native-operators-v1/operators.npz'


def initialize():
    global EXPRESSIONS
    geometry.initialize()
    a, r, u = geometry.SYMBOLS
    p = s.Rational(float(1+np.sqrt(1-.85**2)))
    h1, h2, h3, h4 = target.symbolic_fields(a, r, u, p)
    sigma, delta = r*r+a*a*u*u, r*r-2*r+a*a
    h = s.zeros(4)
    h[0, 0] = h1
    h[0, 3] = h[3, 0] = -2*a*r*(1-u*u)/sigma*h2
    h[1, 1], h[2, 2] = sigma/delta*h3, sigma/(1-u*u)*h3
    h[3, 3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*h4
    EXPRESSIONS = list(h)+[s.diff(v, z) for z in (r, u) for v in h]
    EXPRESSIONS += [s.diff(v, z, w) for z in (r, u) for w in (r, u) for v in h]


def boundary_checks():
    r, u, x = s.symbols('r u x', real=True)
    a = s.Rational(float(.85))
    p = s.Rational(float(1+np.sqrt(1-.85**2)))
    delta = r*r-2*r+a*a
    fields = target.symbolic_fields(a, r, u, p)
    horizon = []
    for field in fields:
        for order in (0, 1, 2):
            numerator, denominator = s.fraction(s.cancel(s.diff(field, r, order)))
            horizon.append(s.rem(numerator, delta, r) == 0 and s.gcd(denominator, delta) == 1)
    axis = all(s.simplify((fields[3]-fields[2]).subs(u, sign)) == 0 for sign in (-1, 1))
    radial = [s.cancel(field.subs(r, p/x)) for field in fields]
    infinity = [s.limit(field/x**power, x, 0) for field, power in zip(radial, (2, 1, 2, 2))]
    rational_nonpolynomial = s.degree(s.denom(s.cancel(radial[0].subs(u, s.Rational(1, 3)))), x) > 0
    result = dict(horizon_orders_0_1_2=horizon, axis_equal=axis,
                  infinity_scaled_limits=[str(v) for v in infinity],
                  infinity_finite=all(not v.has(s.oo, -s.oo, s.zoo, s.nan) for v in infinity),
                  radial_nonpolynomial=bool(rational_nonpolynomial),
                  denominator_positive='D=1+25*(x-1/2)^2 >= 1 for real x')
    assert all(horizon) and axis and result['infinity_finite'] and rational_nonpolynomial
    return result


def evaluate(task):
    index, point = task
    p0 = float(1+np.sqrt(1-.85**2))
    values = [s.Rational(float(v)) for v in (.85, p0/point[0], point[1])]
    substitution = dict(zip(geometry.SYMBOLS, values))
    bg = [v.subs(substitution) for v in geometry.EXPRESSIONS]
    h = [v.subs(substitution) for v in EXPRESSIONS]
    assert all(v.is_Rational for v in bg+h)
    exact_matrix = geometry.linear_ricci(bg, h)
    selected = [exact_matrix[b][c] for b, c in geometry.COMPONENTS]
    pairs = {}
    for digits in (100, 120):
        with mp.workdps(digits):
            def convert(v):
                return mp.mpf(int(v.p))/int(v.q)
            a, r, u = map(convert, values)
            native = target.jets(a, r, u, mp.mpf(p0))
            mapping = np.asarray(geometry.MAPPING(a, r, u), dtype=object)
            mapped = [mp.fsum(mp.mpf(mapping[k, j])*native[j] for j in range(24)) for k in range(112)]
            direct = list(map(convert, h))
            step = mp.power(10, -digits//2)
            ricci = mp_ricci([convert(v)+mp.j*step*w for v, w in zip(bg, mapped)])
            actual = [mp.im(ricci[b, c])/step for b, c in geometry.COMPONENTS]
            exact = [mp.mpf(v.numerator)/v.denominator for v in selected]
            jet_error = max(abs(v-w)/(1+abs(w)) for v, w in zip(mapped, direct))
            source_error = max(abs(v-w)/(1+abs(w)) for v, w in zip(actual, exact))
            pairs[str(digits)] = dict(source=[mp.nstr(v, 60) for v in actual],
                                      exact=[mp.nstr(v, 60) for v in exact],
                                      relative_jet_error=mp.nstr(jet_error, 30),
                                      relative_source_error=mp.nstr(source_error, 30),
                                      passed=bool(jet_error < mp.mpf('1e-70') and source_error < mp.mpf('1e-70')))
    agreement = pairs['100']['source'] == pairs['120']['source'] == pairs['100']['exact'] == pairs['120']['exact']
    return dict(index=index, point=list(point), coordinates_rational=[str(v) for v in values],
                exact_source=[str(v) for v in selected], pairs=pairs,
                nonzero_source=any(v != 0 for v in selected),
                passed=agreement and all(v['passed'] for v in pairs.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['precision_digits'] == [100, 120] and protocol['relative_gate'] == '1e-70'
    upstream = json.loads((GRID.parent/'report.json').read_text())
    assert upstream['passed'] and digest(GRID) == upstream['array_sha256']
    with np.load(GRID) as saved:
        points = saved['points']
    checks = boundary_checks()
    paths = [Path(__file__), Path(target.__file__), Path(geometry.__file__), PROTOCOL, GRID, GRID.parent/'report.json']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_exact_tangent_ricci', 'sgb_operator_precision_audit', 'sgb_rotating_pilot', 'sgb_rotating_fit_diagnostics')]
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in paths}
    if not args.verify:
        OUT.mkdir(parents=True, exist_ok=False)
    tasks = [(i, points[i]) for i in protocol['pilot_training_indices']]
    with ProcessPoolExecutor(max_workers=len(tasks), initializer=initialize) as pool:
        rows = list(pool.map(evaluate, tasks))
    report = dict(passed=all(row['passed'] and row['nonzero_source'] for row in rows),
                  boundary_checks=checks, rows=rows, hashes=hashes,
                  scope='Six frozen training locations: exact rational direct-metric tangent source versus independent closed-form mpmath differentiation through production metric map/complex-step Ricci. Shared geometry conventions; no spectral coefficient vector, A*z source, fit, full-grid qualification or physical discovery.')
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'], boundary_checks=checks,
                         points=[dict(index=row['index'], passed=row['passed'],
                                      errors={d: {k: v for k, v in pair.items() if k.startswith('relative')}
                                              for d, pair in row['pairs'].items()}) for row in rows]), indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
