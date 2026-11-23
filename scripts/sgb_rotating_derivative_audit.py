"""Audit the rotating pilot's derivative map and selected cached inputs."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as s

from sgb_rotating_pilot import INPUT, OUT as PILOT, basis_jets, local_maps
from sgb_kerr_source import metric_function, source
from sgb_linear_metric_operator import compile_jets, linear_action

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/sgb-rotating-derivative-audit-v1/report.json'


def scaled_error(actual, expected):
    return float(np.max(abs(actual-expected)/(1+abs(expected))))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    pilot = json.loads((PILOT/'report.json').read_text())
    cache_path = PILOT/'operators.npz'
    assert hashlib.sha256(INPUT.read_bytes()).hexdigest() == pilot['input_sha256']
    assert hashlib.sha256(cache_path.read_bytes()).hexdigest() == pilot['cache_sha256']
    scalar = json.loads(INPUT.read_text())
    av = pilot['a']
    rp = 1+np.sqrt(1-av*av)
    coefficients = {int(k): np.array(v) for row in scalar['results'] if row['a'] == av
                    for k, v in row['coefficients128'].items()}
    points = pilot['train']+pilot['test']
    mapping, _ = local_maps()
    background = metric_function()
    cache = np.load(cache_path)
    a, r, u = s.symbols('a r u', real=True)
    x = s.Rational(str(rp))/r
    sigma, delta = r*r+a*a*u*u, r*r-2*r+a*a
    rows = []
    for n, lmax in ((4, 4), (6, 6)):
        width = (n+1)*(lmax//2+1)
        rational = [s.Rational(((i*17+3) % 29)-14, 97) for i in range(4*width)]
        vector = np.array(rational, dtype=float)
        fields = []
        for f in range(4):
            fields.append(sum(rational[f*width+j*(lmax//2+1)+k]
                              *s.chebyshevt(j, 2*x-1)*s.legendre(ell, u)
                              for j in range(n+1) for k, ell in enumerate(range(0, lmax+1, 2))))
        # Differentiate explicit polynomials, without the pilot's chain-rule map.
        field_fn = s.lambdify((r, u), [v for h in fields for v in
                              (h, s.diff(h,r), s.diff(h,u), s.diff(h,r,2),
                               s.diff(h,r,u), s.diff(h,u,2))], 'numpy', cse=True)
        h = s.zeros(4)
        h[0,0] = fields[0]
        h[0,3] = h[3,0] = -2*a*r*(1-u*u)/sigma*fields[1]
        h[1,1], h[2,2] = sigma/delta*fields[2], sigma/(1-u*u)*fields[2]
        h[3,3] = (1-u*u)*(r*r+a*a+2*a*a*r*(1-u*u)/sigma)*fields[3]
        metric_fn = compile_jets(h, a, r, u)
        for index in (0, 59, 70):
            xv, uv = points[index]
            rv = rp/xv
            jets = basis_jets(xv, uv, n, lmax, rp)@vector
            direct_fields = np.asarray(field_fn(rv, uv), dtype=float)
            direct_metric = np.asarray(metric_fn(av, rv, uv), dtype=float)
            m = np.asarray(mapping(av, rv, uv), dtype=float)
            b = np.asarray(background(av, rv, uv), dtype=float)
            rebuilt = np.stack([linear_action(b, m[:,j]) for j in range(24)], axis=-1)
            sg = source(background, av, rv, uv, coefficients)[0]
            target = sg-.5*np.trace(sg)*np.eye(4)
            rows.append(dict(n=n, lmax=lmax, cache_index=index,
                field_jet_error=scaled_error(jets, direct_fields),
                metric_jet_error=scaled_error(m@jets, direct_metric),
                action_error=scaled_error(cache['operators'][index]@jets,
                                          linear_action(b, direct_metric)),
                cache_operator_error=scaled_error(rebuilt, cache['operators'][index]),
                cache_source_error=scaled_error(target, cache['targets'][index])))
    passed = all(value < 1e-8 for row in rows for key, value in row.items() if key.endswith('_error'))
    paths = [INPUT, cache_path, PILOT/'report.json', Path(__file__),
             ROOT/'scripts/sgb_rotating_pilot.py', ROOT/'scripts/sgb_linear_metric_operator.py',
             ROOT/'scripts/sgb_kerr_source.py']
    report = dict(rows=rows, tolerance=1e-8, passed=passed,
                  hashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Sampled polynomial derivative audit; cache rebuild shares tensor/source implementations. Not independent field-equation or boundary validation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))
    assert passed


if __name__ == '__main__':
    main()
