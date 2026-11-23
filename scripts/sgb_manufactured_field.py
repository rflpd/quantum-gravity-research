"""Exact polynomial rotating test field; not a physical sGB solution."""
import argparse
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s
from sgb_factored_infinity import layout,size,jets
from sgb_factored_map import constraints
from sgb_split_radial_design import digest

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-manufactured-field-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    x,u,p = s.symbols('x u p',positive=True)
    q = (1-x)**3
    fields = [x*x*q*s.legendre(2,u),2*x*q*s.legendre(4,u),-x*x*q*s.legendre(2,u)]
    fields.append(fields[2]+x*x*(1-u*u)*q*s.legendre(4,u))
    expressions = []
    for f in fields:
        dr = -x*x*s.diff(f,x)/p
        expressions.extend([f,dr,s.diff(f,u),-x*x*s.diff(dr,x)/p,s.diff(dr,u),s.diff(f,u,2)])
    assert all(s.simplify(f.subs(x,1))==0 and s.simplify(s.diff(f,x).subs(x,1))==0 for f in fields)
    assert all(s.simplify(f.subs(x,0))==0 for f in fields)
    assert s.simplify((fields[3]-fields[2]).subs(u,1))==0
    coeffs = [s.Rational(0)]*size(26,30)
    radial = [s.Rational(5,16),s.Rational(-15,32),s.Rational(3,16),s.Rational(-1,32)]
    offset = 1
    for (nr,na),ell,amplitude in zip(layout(26,30),(2,4,2,4),(1,2,-1,1)):
        for i,value in enumerate(radial):
            coeffs[offset+i*na+ell//2] = value*amplitude
        offset += nr*na
    parameters = [str(c) for c in coeffs]
    binary = np.array([float(c) for c in coeffs])
    _,boundary = constraints(.85,26,30)
    boundary_error = float(np.max(abs(boundary@binary)))
    assert boundary_error<1e-12
    protocol = ROOT/'docs/sgb_angular_test_protocol.json'
    definition = json.loads(protocol.read_text())
    points = [(a,b) for a in definition['validation_x_decimal'] for b in definition['validation_u_decimal']]
    records = []
    p0 = float(1+np.sqrt(1-.85**2))
    for xs,us in points:
        exact = [v.subs({x:s.Rational(xs),u:s.Rational(us),p:s.Rational(p0)}) for v in expressions]
        pairs = {}
        for digits in (90,110):
            with mp.workdps(digits):
                native = jets(parameters,26,30,mp.mpf(xs),mp.mpf(us),mp.mpf(p0))
                independent = [mp.mpf(int(v.p))/int(v.q) for v in exact]
                pairs[str(digits)] = dict(native=[mp.nstr(v,40) for v in native],
                                          symbolic=[mp.nstr(v,40) for v in independent])
        records.append(dict(x=xs,u=us,pairs=pairs,passed=pairs['90']==pairs['110'] and pairs['110']['native']==pairs['110']['symbolic']))
    paths = [Path(__file__),protocol]+[ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_infinity','sgb_factored_map','sgb_rotating_boundaries','sgb_kappa_coefficient_rows','sgb_spectral_precision_audit')]
    report = dict(parameters=parameters,fields=[str(f) for f in fields],rows=records,
                  passed=all(r['passed'] for r in records),boundary_max=boundary_error,
                  exact_boundary_values_and_first_radial_derivatives_zero=True,
                  hashes={str(path.relative_to(ROOT)):digest(path) for path in paths},
                  scope='Known polynomial ansatz field,all4components nonzero,exact radial/angular factors.Independent symbolic derivatives versus native24jets at18inspected points. Not sourced physical solution, operator/source verification, constrained-map representability test or end-to-end fit.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text())==report
        print('Manufactured-field replay matches',flush=True)
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=report['passed'],points=len(records),boundary_max=boundary_error)),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
