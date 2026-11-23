"""Test whether a constant radion is sourced by a toy GB correction."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-omitted-field-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_omitted_field_protocol.json'
GRID = ROOT/'data/derived/sgb-native-paired-design-v1/design.npz'


def kerr_gb(a, r, u):
    sigma = r*r + a*a*u*u
    return 48*(r**6 - 15*a*a*r**4*u*u + 15*a**4*r*r*u**4 - a**6*u**6) / sigma**6


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    phi, b, lam, GB4, R4 = s.symbols('phi b lambda GB4 R4')
    a, b_exp = s.symbols('a b_exp')
    einstein_relation = 2*a + 7*b_exp
    eh_density = s.exp((2*a + 7*b_exp)*phi) * R4
    gb_density = s.exp(7*b_exp*phi) * GB4
    radion_source = s.diff(gb_density, phi)
    assert s.simplify(einstein_relation.subs(a, -s.Rational(7, 2)*b_exp)) == 0
    assert s.simplify(eh_density.subs(a, -s.Rational(7, 2)*b_exp).diff(phi)) == 0
    assert s.simplify(radion_source.subs(phi, 0) - 7*b_exp*GB4) == 0
    with np.load(GRID) as saved:
        points = saved['points']
    indices = protocol['points']
    assert all(0 <= i < len(points) for i in indices)
    with mp.workdps(100):
        spin = mp.mpf('0.85')
        p = 1 + mp.sqrt(1-spin*spin)
        values = []
        for index in indices:
            x = mp.mpf(float(points[index, 0]))
            u = mp.mpf(float(points[index, 1]))
            r = p / x
            gb = kerr_gb(spin, r, u)
            values.append(dict(index=index, x=mp.nstr(x, 30), u=mp.nstr(u, 30),
                              r=mp.nstr(r, 30), kerr_gb=mp.nstr(gb, 50),
                              radion_source_per_b_lambda=mp.nstr(7*gb, 50),
                              nonzero=bool(gb != 0)))
        assert all(row['nonzero'] for row in values)
    result = dict(passed=True, symbolic=dict(einstein_frame='2a+7b=0',
                                               EH_constant_radion_source='0',
                                               toy_GB_radion_source='7*b*GB4 at phi=0',
                                               implication='constant radion is inconsistent wherever b*lambda*GB4 is nonzero unless another term cancels it'),
                  points=values, hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                                         for path in (Path(__file__), PROTOCOL, GRID)},
                  sympy=s.__version__, scope='Toy flat-T7 breathing-mode obstruction only; Kerr GB values are background source diagnostics, not a full compactification or physical discovery.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=False)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
