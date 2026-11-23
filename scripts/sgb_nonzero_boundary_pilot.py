"""Symbolic identities and high-precision boundary checks of a nonzero target."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as s

import sgb_nonzero_boundary_target as target
import sgb_native_horizon as native
from sgb_nonpolynomial_qr import digest, ROOT

PROTOCOL = ROOT/'docs/sgb_nonzero_boundary_target_protocol.json'
OUT = ROOT/'data/derived/sgb-nonzero-boundary-pilot-v1'


def symbolic():
    r, u, root, a, c, k = s.symbols('r u R a c k', real=True, nonzero=True)
    field = target.fields(r, u, a, root, c, k)
    sigma, delta = r*r+a*a*u*u, r*r-2*r+a*a
    K = 4*a*a*r*r*(1-u*u)/(sigma*(sigma*(r*r+a*a)+2*a*a*r*(1-u*u)))
    def horizon(expr):
        return s.factor(expr.subs(r, root).subs(a*a, root*(2-root)))
    combo = 2*field[1]-field[3]
    null = horizon(-field[0]+K*combo)
    a1 = horizon(-s.diff(field[0], r)+s.diff(K, r)*combo+K*s.diff(combo, r))
    a0 = (root*root+root*(2-root)*u*u)*(root-1)/(2*root*root)
    kappa = s.factor((root-1)/(4*root)*(a1/a0-horizon(field[2])))
    omega = horizon(field[1]-field[3])
    expected_omega = -c*(1-1/root)/2
    limits = [s.limit(r*field[0], r, s.oo), s.limit(field[1], r, s.oo),
              s.limit(field[2], r, s.oo), s.limit(r*(field[2]-c), r, s.oo)]
    x, p = s.symbols('x p', nonzero=True)
    # These are the unfitted A/B/C/E blocks of the implemented field layout.
    blocks = [s.cancel((field[0]+c/r)/x**2).subs(r, p/x),
              s.cancel((field[1]+c/2)/x).subs(r, p/x),
              s.cancel((field[2]-c*(1-1/r))/x**2).subs(r, p/x), s.Integer(0)]
    blocks = [s.cancel(value) for value in blocks]
    polynomial = all(s.denom(value).has(x, u) is False for value in blocks)
    checks = dict(null_zero=null == 0, kappa_equals_k=s.simplify(kappa-k) == 0,
                  omega_expected=s.simplify(omega-expected_omega) == 0,
                  axis_equal=s.simplify(field[3]-field[2]) == 0,
                  asymptotic_limits=limits == [-c, -c/2, c, -c],
                  polynomial_coordinate_blocks=polynomial)
    assert all(checks.values())
    return dict(checks=checks, null=str(null), kappa=str(kappa), omega=str(omega),
                limits=[str(value) for value in limits], blocks=[str(value) for value in blocks],
                scope='Exact identities with a^2=R(2-R), subextremal R>1. Polynomial unconstrained field layout only, not exact membership of rounded constrained map.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['c'] == '1' and protocol['k'] == '1/10'
    identities = symbolic()
    rows = []
    for angle in protocol['angles_decimal']:
        pairs = {}
        for digits in (100, 120):
            with mp.workdps(digits):
                a, c, k, u = mp.mpf(float(.85)), mp.mpf(1), mp.mpf(1)/10, mp.mpf(angle)
                root = 1+mp.sqrt(1-a*a)
                values = native.quantities(target.jets(root, u, a, root, c, k), a, root, u)
                expected = [mp.mpf(0), k, -c*(1-1/root)/2]
                errors = [abs(v-w) for v, w in zip(values, expected)]
                pairs[str(digits)] = dict(nonzero_values=[mp.nstr(v, 40) for v in values[1:]],
                                          errors=[mp.nstr(v, 30) for v in errors],
                                          passed=all(error < mp.mpf('1e-80') for error in errors))
        rows.append(dict(u=angle, pairs=pairs,
                         passed=all(pair['passed'] for pair in pairs.values()) and pairs['100']['nonzero_values'] == pairs['120']['nonzero_values']))
    paths = [Path(__file__), Path(target.__file__), Path(native.__file__), PROTOCOL,
             ROOT/'scripts/sgb_factored_infinity.py', ROOT/'scripts/sgb_factored_map.py',
             ROOT/'scripts/sgb_contracted_boundary.py', ROOT/'scripts/sgb_stable_boundary_profiles.py']
    result = dict(passed=all(row['passed'] for row in rows), symbolic=identities, rows=rows,
                  hashes={str(path.relative_to(ROOT)): digest(path) for path in paths},
                  scope='Independent analytic target with c=1,k=1/10, nonzero constant native omega. Exact symbolic boundary/infinity checks and six numerical angles. No source, fit, constrained-map representation proof or physical-charge determination.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True, exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2), flush=True)
    assert result['passed']


if __name__ == '__main__':
    main()
