"""Boundary primary conformal-orbit heat response, not finite-wall matching."""
import argparse
import json

import numpy as np
from scipy.special import i0, roots_genlaguerre
from numpy.polynomial.legendre import leggauss
import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT / 'data/derived/holographic-bulk-conformal-heat-v1/report.json'


def response(v, order=80, angular=False):
    x, weights = roots_genlaguerre(order, .5)
    t, w = leggauss(order)
    t, w = (t+1)/2, w/2
    argument = np.sqrt(x)[:, None]*t[None, :]*v
    if angular:
        theta = 2*np.pi*np.arange(128)/128
        angular_mean = np.exp(argument[:, :, None]*np.cos(theta)).mean(axis=2)
        final_mean = np.exp(np.sqrt(x)[:, None]*v*np.cos(theta)).mean(axis=1)
    else:
        angular_mean = i0(argument)
        final_mean = i0(np.sqrt(x)*v)
    heat = x*((angular_mean*np.exp(-t*v*v/2)) @ w)
    primary = 1.5*np.exp(-v*v/2)*final_mean
    return float(-np.dot(weights, heat-primary))


def coefficients():
    k, v, t = sp.symbols('k v t')
    series = sp.series(sp.exp(-t*v*v/2)*sp.besseli(0,t*k*v),v,0,6).removeO()
    bracket = sp.expand(k*k*sp.integrate(series,(t,0,1))-sp.Rational(3,2)*series.subs(t,1))
    return [sp.simplify(-2*sp.integrate(k*k*sp.exp(-k*k)*bracket.coeff(v,n),
                                     (k,0,sp.oo))) for n in (0,2,4)]


def make_report():
    cs = coefficients()
    points = [.1,.3,.7,1.3]
    rows = [dict(v=v, bessel=response(v), angular=response(v,angular=True),
                 coarse=response(v,order=48)) for v in points]
    target = float(sp.sqrt(sp.pi)/256)
    remainder = [dict(v=v, scaled=(response(v)+np.sqrt(np.pi)*v*v/16)/v**4)
                 for v in (.2,.1,.05)]
    zero = response(0)
    gates = dict(symbolic_coefficients=cs==[0,-sp.sqrt(sp.pi)/16,sp.sqrt(sp.pi)/256],
                 constant_mode=abs(zero)<2e-13,
                 angular_route=max(abs(r['bessel']-r['angular']) for r in rows)<2e-11,
                 refinement=max(abs(r['bessel']-r['coarse']) for r in rows)<2e-11,
                 renormalized_limit=abs(remainder[-1]['scaled']/target-1)<.002,
                 omission_control=abs(rows[0]['bessel'])>1e-4)
    gates = {key: bool(value) for key, value in gates.items()}
    paths = ['scripts/holographic_bulk_conformal_heat.py',
             'tests/test_holographic_bulk_conformal_heat.py',
             'docs/holographic_bulk_conformal_heat_protocol_20261013.md']
    return dict(coefficients=[str(c) for c in cs], rows=rows, zero=zero,
                remainder=remainder, gates=gates, all_gates_pass=all(gates.values()),
                provenance={p:sha(ROOT/p) for p in paths},
                scope='Conformal boundary candidate only; finite-wall matching unproved.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()), report)
        print('Full conformal heat replay matches')
    else:
        payload = json.dumps(report, indent=2, sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'], indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
