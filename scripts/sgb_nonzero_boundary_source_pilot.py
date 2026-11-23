"""Exact quadratic-field tangent sources versus independent numerical differentiation."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

import sgb_nonzero_boundary_target as target
import sgb_quadratic_source_algebra as algebra
import sgb_pilot_exact_zeros as geometry
from sgb_operator_precision_audit import mp_ricci
from sgb_nonpolynomial_qr import ROOT, digest

OUT = ROOT/'data/derived/sgb-nonzero-boundary-source-pilot-v1'
PROTOCOL = ROOT/'docs/sgb_nonzero_boundary_source_protocol.json'
GRID = ROOT/'data/derived/sgb-combined-native-operators-v1/operators.npz'
PRIOR = ROOT/'data/derived/sgb-nonzero-boundary-pilot-v1/report.json'


def initialize():
    global EXPRESSIONS, T, D
    geometry.initialize()
    a, r, u = geometry.SYMBOLS
    T = s.Symbol('t')
    D = 1-s.Rational(float(.85))**2
    h1, h2, h3, h4 = target.fields(r, u, a, 1+T, s.Integer(1), s.Rational(1, 10))
    sigma, delta = r*r+a*a*u*u, r*r-2*r+a*a
    h = s.zeros(4)
    h[0, 0] = h1
    h[0, 3] = h[3, 0] = -2*a*r*(1-u*u)/sigma*h2
    h[1, 1], h[2, 2] = sigma/delta*h3, sigma/(1-u*u)*h3
    h[3, 3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*h4
    EXPRESSIONS = list(h)+[s.diff(v, z) for z in (r, u) for v in h]
    EXPRESSIONS += [s.diff(v, z, w) for z in (r, u) for w in (r, u) for v in h]


def evaluate(task):
    index, point = task
    p0 = float(1+np.sqrt(1-.85**2))
    values = [s.Rational(float(v)) for v in (.85, p0/point[0], point[1])]
    substitution = dict(zip(geometry.SYMBOLS, values))
    bg = [v.subs(substitution) for v in geometry.EXPRESSIONS]
    pairs = [algebra.split(v.subs(substitution), T, D) for v in EXPRESSIONS]
    h0, h1 = [v[0] for v in pairs], [v[1] for v in pairs]
    zero, radical = geometry.linear_ricci(bg, h0), geometry.linear_ricci(bg, h1)
    sources = [(zero[b][c], radical[b][c]) for b, c in geometry.COMPONENTS]
    evaluations = {}
    for digits in (100, 120):
        with mp.workdps(digits):
            def convert(value):
                value = s.Rational(value)
                return mp.mpf(int(value.p))/int(value.q)
            a, r, u = map(convert, values)
            t = mp.sqrt(convert(D))
            native = target.jets(r, u, a, 1+t, mp.mpf(1), mp.mpf(1)/10)
            mapping = np.asarray(geometry.MAPPING(a, r, u), dtype=object)
            mapped = [mp.fsum(mp.mpf(mapping[i, j])*native[j] for j in range(24)) for i in range(112)]
            direct = [convert(v)+t*convert(w) for v, w in pairs]
            step = mp.power(10, -digits//2)
            ricci = mp_ricci([convert(v)+mp.j*step*w for v, w in zip(bg, mapped)])
            actual = [mp.im(ricci[b, c])/step for b, c in geometry.COMPONENTS]
            exact = [convert(v)+t*convert(w) for v, w in sources]
            jet_error = max(abs(v-w)/(1+abs(w)) for v, w in zip(mapped, direct))
            source_error = max(abs(v-w)/(1+abs(w)) for v, w in zip(actual, exact))
            evaluations[str(digits)] = dict(source=[mp.nstr(v, 60) for v in actual],
                                             exact=[mp.nstr(v, 60) for v in exact],
                                             normalized_jet_error=mp.nstr(jet_error, 30),
                                             normalized_source_error=mp.nstr(source_error, 30),
                                             passed=bool(jet_error < mp.mpf('1e-70') and source_error < mp.mpf('1e-70')))
    agreement = evaluations['100']['source'] == evaluations['120']['source'] == evaluations['100']['exact'] == evaluations['120']['exact']
    return dict(index=index, point=list(point), coordinates_rational=[str(v) for v in values],
                exact_metric_pairs=[[str(v), str(w)] for v, w in pairs],
                exact_source_pairs=[[str(v), str(w)] for v, w in sources], radicand=str(D),
                pairs=evaluations, reconstruction_entries=len(pairs),
                nonzero_source=any(v != 0 or w != 0 for v, w in sources),
                passed=agreement and all(value['passed'] for value in evaluations.values()))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['precision_digits'] == [100, 120] and protocol['normalized_gate'] == '1e-70'
    prior = json.loads(PRIOR.read_text())
    assert prior['passed']
    paths = {Path(__file__), Path(target.__file__), Path(algebra.__file__), Path(geometry.__file__), PROTOCOL, GRID, PRIOR}
    for name, value in prior['hashes'].items():
        assert digest(ROOT/name) == value
        paths.add(ROOT/name)
    grid_report = GRID.parent/'report.json'
    assert digest(GRID) == json.loads(grid_report.read_text())['array_sha256']
    paths.add(grid_report)
    for name in ('sgb_exact_tangent_ricci', 'sgb_operator_precision_audit', 'sgb_rotating_pilot', 'sgb_rotating_fit_diagnostics'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in sorted(paths)}
    controls = algebra.controls(1-s.Rational(float(.85))**2)
    with np.load(GRID) as saved:
        points = saved['points']
    tasks = [(index, points[index]) for index in protocol['pilot_training_indices']]
    with ProcessPoolExecutor(max_workers=6, initializer=initialize) as pool:
        rows = list(pool.map(evaluate, tasks))
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    result = dict(passed=all(row['passed'] and row['nonzero_source'] for row in rows),
                  controls=controls, rows=rows, hashes=hashes,
                  scope='Six exact quadratic-field direct-metric tangent sources using true horizon. Exact reconstruction of112 entries per point; independent numerical differentiation/production-map/complex-step checks. No fitted source, rounded-horizon substitution, full-grid qualification or physical discovery.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(dict(passed=result['passed'], controls=controls,
                         points=[dict(index=row['index'], passed=row['passed'],
                                      errors={d: {k: v for k, v in pair.items() if k.startswith('normalized')}
                                              for d, pair in row['pairs'].items()}) for row in rows]), indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
