"""Check published stationary scalar source, not gravitational QNM response."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.special import eval_legendre, gammaln, hyp2f1, roots_legendre

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'data/raw/metrics-high-spin-feasibility-v1/2510.05208v2.html'
OUT = ROOT / 'data/derived/sgb-background-source-check-v1/report.json'


def projected_source(a, r, ell, order):
    x, weights = roots_legendre(order)
    sigma = r*r + a*a*x*x
    invariant = 48*(r**6-15*a*a*r**4*x*x+15*a**4*r*r*x**4-a**6*x**6)/sigma**6
    return -(2*ell+1)/2*np.dot(weights, sigma*invariant*eval_legendre(ell, x))


def analytic_source(a, r, ell):
    if ell % 2:
        return 0.0
    prefactor = 4*(-1)**(ell//2)*np.exp(gammaln(.5)+gammaln(ell+4)
                   -ell*np.log(2)-gammaln(ell+.5))*a**ell/r**(ell+4)
    z = -a*a/r**2
    return prefactor*(3*hyp2f1((ell+4)/2, (ell+5)/2, ell+1.5, z)
                      -(ell+5)*hyp2f1((ell+4)/2, (ell+7)/2, ell+1.5, z))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    rows = []
    for a in (0., .5, .85, .9423976337094839, .97, .99):
        horizon = 1+np.sqrt(1-a*a)
        for factor in (1., 1.1, 2., 5.):
            r = horizon*factor
            for ell in range(21):
                closed = analytic_source(a, r, ell)
                q128 = projected_source(a, r, ell, 128)
                q256 = projected_source(a, r, ell, 256)
                tolerance = 1e-10+1e-7*abs(closed)
                assert abs(q256-closed) < tolerance, (a, r, ell, closed, q256)
                assert abs(q128-q256) < tolerance
                rows.append(dict(a=a, r=float(r), ell=ell, closed=float(closed),
                                 q128=float(q128), q256=float(q256)))
    report = dict(source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                  equations='2510.05208v2 Eqs20,28,29; M=1; sGB stationary scalar',
                  rows=rows, tests=len(rows),
                  max_absolute_difference=max(abs(v['closed']-v['q256']) for v in rows),
                  max_quadrature_difference=max(abs(v['q128']-v['q256']) for v in rows),
                  limitations='Known source identity only. No field solution, metric backreaction, gravitational operator or QNM.',
                  tolerance='1e-10 + 1e-7*abs(closed)')
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k != 'rows'}))


if __name__ == '__main__':
    main()
