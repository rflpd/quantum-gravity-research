"""Off-shell and stored-scalar Bianchi/Noether source identity at fixed Kerr points."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_source_precision_audit as source
from sgb_nonpolynomial_qr import digest

ROOT = source.ROOT
OUT = ROOT/'data/derived/sgb-source-identity-v1'
PROTOCOL = ROOT/'docs/sgb_source_identity_protocol.json'


def initialize():
    global FN, MATRIX, ELLS
    FN = source.metric_function()
    data = json.loads(source.SCALAR.read_text())
    selected = [row for row in data['results'] if row['a'] == .85]
    assert len(selected) == 1
    coefficients = {int(k): np.array(v) for k, v in selected[0]['coefficients128'].items()}
    ELLS = sorted(coefficients)
    MATRIX = np.array([coefficients[ell] for ell in ELLS]).T


def jets(case, r, u, p):
    if case == 'off_shell':
        return [1/r+u*u/r**2, -1/r**2-2*u*u/r**3, 2*u/r**2,
                2/r**3+6*u*u/r**4, -4*u/r**3, 2/r**2]
    return source.spectral_jets(MATRIX, ELLS, p/r, u, p)


def einstein(case, a, r, u, p):
    ricci, _, _ = source.source_at(FN, a, r, u, jets(case, r, u, p))
    return ricci-mp.eye(4)*mp.fsum(ricci[i, i] for i in range(4))/2


def evaluate(task):
    case, xs, us = task
    pairs = {}
    for digits in (80, 100):
        with mp.workdps(digits):
            a, p = mp.mpf(float(.85)), mp.mpf(float(1+np.sqrt(1-.85**2)))
            r, u = p/mp.mpf(xs), mp.mpf(us)
            gi, gamma, _ = source.geometry(list(map(mp.mpf, FN(a, r, u))))
            scalar = jets(case, r, u, p)
            grad = [mp.mpf(0), scalar[1], scalar[2], mp.mpf(0)]
            partial = mp.matrix(4)
            partial[1, 1], partial[1, 2], partial[2, 1], partial[2, 2] = scalar[3], scalar[4], scalar[4], scalar[5]
            box = mp.fsum(gi[i, j]*(partial[i, j]-mp.fsum(gamma[k, i, j]*grad[k] for k in range(4)))
                          for i in range(4) for j in range(4))
            gb = 48*(r**6-15*a*a*r**4*u*u+15*a**4*r*r*u**4-a**6*u**6)/(r*r+a*a*u*u)**6
            tensor = einstein(case, a, r, u, p)
            divergence = []
            for mu in range(4):
                derivative = mp.diff(lambda rv: einstein(case, a, rv, u, p)[mu, 1], r)
                derivative += mp.diff(lambda uv: einstein(case, a, r, uv, p)[mu, 2], u)
                connection = mp.fsum(gamma[nu, nu, lam]*tensor[mu, lam]-gamma[lam, nu, mu]*tensor[lam, nu]
                                      for nu in range(4) for lam in range(4))
                divergence.append(derivative+connection)
            predicted = [v*(box+gb)/2 for v in grad]
            error = max(abs(v-w)/(1+abs(w)) for v, w in zip(divergence, predicted))
            zero_control = max(abs(v) for v in divergence)
            doubled_control = max(abs(2*v-w) for v, w in zip(divergence, predicted))
            controls_pass = case != 'off_shell' or (zero_control > mp.mpf('1e-30') and doubled_control > mp.mpf('1e-30'))
            pairs[str(digits)] = dict(divergence=[mp.nstr(v, 60) for v in divergence],
                                      predicted=[mp.nstr(v, 60) for v in predicted],
                                      scalar_equation_residual=mp.nstr(box+gb, 60),
                                      normalized_identity_error=mp.nstr(error, 40),
                                      zero_prediction_error=mp.nstr(zero_control, 40),
                                      doubled_source_error=mp.nstr(doubled_control, 40),
                                      passed=bool(error < mp.mpf('1e-55') and controls_pass))
    with mp.workdps(100):
        cross = max(abs(mp.mpf(v)-mp.mpf(w))/(1+abs(mp.mpf(w)))
                    for key in ('divergence', 'predicted') for v, w in zip(pairs['80'][key], pairs['100'][key]))
    return dict(case=case, x=xs, u=us, pairs=pairs, cross_precision=mp.nstr(cross, 40),
                passed=all(row['passed'] for row in pairs.values()) and cross < mp.mpf('1e-50'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['precision_digits'] == [80, 100]
    paths = [Path(__file__), PROTOCOL, Path(source.__file__), source.SCALAR,
             ROOT/'scripts/sgb_kerr_source.py', ROOT/'scripts/sgb_spectral_precision_audit.py',
             ROOT/'docs/sgb_static_metric_source_20260926.md', ROOT/'docs/sgb_kerr_source_20260926.md',
             ROOT/'docs/heavy_curvature_results_20260918.md']
    scalar = json.loads(source.SCALAR.read_text())
    for name, value in scalar.get('hashes', {}).items():
        assert digest(ROOT/name) == value
        paths.append(ROOT/name)
    hashes = {str(path.relative_to(ROOT)): digest(path) for path in paths}
    tasks = [(case, *point) for case in ('off_shell', 'stored_scalar') for point in protocol['points_decimal']]
    with ProcessPoolExecutor(max_workers=6, initializer=initialize) as pool:
        rows = list(pool.map(evaluate, tasks))
    assert hashes == {name: digest(ROOT/name) for name in hashes}
    report = dict(passed=all(row['passed'] for row in rows), rows=rows, hashes=hashes,
                  scope=protocol['limits'])
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == report
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(report, indent=2)+'\n')
    print(json.dumps({key: value for key, value in report.items() if key != 'hashes'}, indent=2), flush=True)
    assert report['passed']


if __name__ == '__main__':
    main()
