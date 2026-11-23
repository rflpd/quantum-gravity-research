"""Exact spectral induced bridge supplied by independent analytic review."""
import argparse
import json

import numpy as np
import sympy as sp
from scipy.integrate import quad

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT = ROOT/'data/derived/holographic-bulk-induced-bridge-exact-v1/report.json'
PREVIOUS = 'data/derived/holographic-bulk-induced-bridge-v1/report.json'


def exact(ell,p,cutoff='heat'):
    if ell<0 or p<0 or cutoff not in ('heat','rational'):
        raise ValueError('Invalid cutoff or scale')
    def integrand(theta):
        sine = np.sin(theta)
        u = ell*ell*p*p*sine*sine/4
        chi = np.exp(-u) if cutoff=='heat' else (1+u)**-3
        return sine**4*chi
    return float(p**3/(16*np.pi)*quad(integrand,0,np.pi/2,epsabs=1e-13,epsrel=1e-13)[0])


def make_report():
    theta = sp.symbols('theta',real=True)
    leading = sp.integrate(sp.sin(theta)**4,(theta,0,sp.pi/2))/(16*sp.pi)
    next_term = sp.integrate(sp.sin(theta)**6,(theta,0,sp.pi/2))/(64*sp.pi)
    previous = json.loads((ROOT/PREVIOUS).read_text())
    cross = [dict(ell=r['ell'],direct=r['value'],exact=exact(r['ell'],1.),
                  error=abs(r['value']-exact(r['ell'],1.))) for r in previous['rows']]
    bounds = []
    for ell in (.02,.1,.3):
        for p in (.5,1.,2.):
            value = exact(ell,p)
            difference = 3*p**3/256-value
            bound = 5*ell*ell*p**5/2048
            bounds.append(dict(ell=ell,p=p,value=value,difference=difference,bound=bound))
    alternate = abs(exact(.01,1.,'rational')/(3/256)-1)
    gates = dict(symbolic_coefficients=leading==sp.Rational(3,256) and next_term==sp.Rational(5,2048),
                 independent_exact=max(r['error'] for r in cross)<1e-8,
                 bound=all(0<=r['difference']<=r['bound'] for r in bounds),
                 alternate_cutoff=alternate<1e-3)
    paths = ['scripts/holographic_bulk_induced_bridge_exact.py',
             'tests/test_holographic_bulk_induced_bridge_exact.py',
             'docs/holographic_bulk_induced_bridge_exact_protocol_20261013.md',PREVIOUS]
    return dict(leading=str(leading),next_term=str(next_term),cross=cross,bounds=bounds,
                alternate_error=alternate,gates={k:bool(v) for k,v in gates.items()},
                all_gates_pass=bool(all(gates.values())),provenance={p:sha(ROOT/p) for p in paths},
                scope='Exact raw-remainder bridge, not completed gravity boundary response.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = make_report()
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full exact induced bridge replay matches')
    else:
        payload = json.dumps(report,indent=2,sort_keys=True)+'\n'
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as handle:
            handle.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Failed gates retained')


if __name__ == '__main__':
    main()
