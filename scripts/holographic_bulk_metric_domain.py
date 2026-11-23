#!/usr/bin/env python3
"""All radial families, uniform analytic series, and complete lower moments."""

import argparse
from functools import lru_cache
import json

import mpmath as mp
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
import holographic_bulk_metric_boundary as boundary
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-metric-domain-v1/report.json'


@lru_cache(maxsize=1)
def exact_algebra():
    w,z,u=sp.symbols('w Z u',positive=True)
    root=sp.sqrt(1-w*w)
    g=(3*w*w*(1-2*w)/((1+w)**2*root)-3*w*w*(1+2*w*w)/root**4
       +9*w**4*sp.log((1+root)/w)/root**5)/(4*sp.pi)
    series=sp.series(g,w,0,9).removeO()
    gz=series.subs(w,1/z)
    raw=boundary.raw_coefficients(z,gz,2*sp.diff(gz,z),4*sp.diff(gz,z,2))
    actual=boundary.combinations(z,raw)
    rows=[]
    d=z*z-1
    reflected=(-3*z*d*d,-15*z*(2*z*z+5),-3*z*d*d,15*z*d,3*d*(3*z*z+2))
    polynomials=[sp.expand(p/8) for p in boundary.combinations(z,reflected)]
    functions=[]
    for index,(row,f,poly) in enumerate(zip(boundary.asymptotic()['families'],actual,polynomials)):
        power=row['leading_power']
        expansion=sp.expand(f.subs(z,1/w))
        target=sp.sympify(row['leading_coefficient'],locals={'w':w,'pi':sp.pi})
        residuals=[sp.simplify(expansion.coeff(w,n)-(target if n==power else 0))
                   for n in range(power+1)]
        tail_power=9-sp.degree(poly,z)
        rows.append(dict(name=row['name'],power=power,tail_power=int(tail_power),
            polynomial=str(poly),series_residuals=[str(r) for r in residuals]))
        # C_earlier=-C_upper; dZ=du/u^2 under Z=-1/u.
        funcs=[]
        for n in range(power-1):
            numerator=sp.expand(-poly.subs(z,-1/u)*(-1)**n*u**(7-n))
            if min(sp.Poly(numerator,u).monoms())[0]<0:
                raise AssertionError('Tail moment does not have an integrable threshold')
            funcs.append(sp.lambdify(u,numerator/(1-u*u)**sp.Rational(9,2),'mpmath'))
        functions.append(funcs)
    t=sp.Symbol('t',real=True)
    source_integrals=[sp.integrate((1+t*t)**-sp.Rational(5,2),(t,-sp.oo,sp.oo)),
        sp.integrate((1+t*t)**-sp.Rational(3,2),(t,-sp.oo,sp.oo)),
        sp.integrate(t*t*(1+t*t)**-sp.Rational(5,2),(t,-sp.oo,sp.oo))]
    return dict(series=str(series),families=rows,source_majorants=[str(v) for v in source_integrals]),functions


def all_lower_moments(radius=3):
    algebra,tail_functions=exact_algebra()
    radius=mp.mpf(radius)
    @lru_cache(maxsize=4096)
    def at(theta):
        z=radius*mp.exp(1j*theta)
        return z,boundary.combinations(z,boundary.coefficients(z))
    rows=[]
    for index,family in enumerate(algebra['families']):
        for n in range(family['power']-1):
            contour=-mp.quad(lambda theta:at(theta)[0]**(n+1)*at(theta)[1][index],
                             [-mp.pi,-mp.pi/2,0,mp.pi/2,mp.pi])
            tail=mp.quad(tail_functions[index][n],[0,1/radius])
            rows.append(dict(name=family['name'],n=n,radius=float(radius),
                contour=float(mp.re(contour)),tail=float(tail),absolute_error=float(abs(contour+tail))))
    return rows


def make_report():
    with mp.workdps(60):
        algebra,_=exact_algebra()
        moments=all_lower_moments()
    gates=dict(exact_full_series=all(all(v=='0' for v in r['series_residuals']) for r in algebra['families']),
        all_reflected_tail_orders=all(r['tail_power']>=r['power'] for r in algebra['families']),
        leading_tail_orders=all(r['tail_power']>=r['power']+1 for r in algebra['families'][:2]),
        all_lower_moments=max(r['absolute_error'] for r in moments)<1e-30,
        source_majorants=algebra['source_majorants']==['4/3','2','2/3'])
    paths=['scripts/holographic_bulk_metric_domain.py','tests/test_holographic_bulk_metric_domain.py',
        'docs/holographic_bulk_metric_domain_protocol_20261004.md',
        'scripts/holographic_bulk_metric_boundary.py','data/derived/holographic-bulk-metric-boundary-v1/report.json',
        'scripts/holographic_report_replay.py']
    return dict(schema='holographic-bulk-metric-domain-v1',algebra=algebra,moments=moments,
        gates=gates,all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(all_frozen_radial_families=True,analytic_domain_and_source_bounds_in_protocol=True,
            local_inverse_cauchy_map_requires_review=True,physical_kernel_identified=False,
            complete_prepared_pairing=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args=parser.parse_args()
    report=make_report()
    payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full metric distribution-domain replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
