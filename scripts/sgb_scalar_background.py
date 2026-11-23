"""Compactified stationary scalar BVP; not metric backreaction or QNMs."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy.linalg import solve
from scipy.integrate import quad
from scipy.special import eval_legendre
from sgb_background_source_check import analytic_source, SOURCE

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/sgb-scalar-background-v1/report.json'


def source_x(a, x, ell):
    result = np.zeros_like(x)
    valid = x > 0
    result[valid] = analytic_source(a, (1+np.sqrt(1-a*a))/x[valid], ell)
    return result


def solve_mode(a, ell, degree):
    rp = 1+np.sqrt(1-a*a)
    t = -np.cos(np.pi*np.arange(degree+1)/degree)
    x = (t+1)/2
    basis = np.eye(degree+1)
    v = ch.chebvander(t, degree)
    d1 = 2*ch.chebval(t, ch.chebder(basis, axis=0)).T
    d2 = 4*ch.chebval(t, ch.chebder(basis, m=2, axis=0)).T
    aa = 1-2*x/rp+a*a*x*x/rp**2
    ap = -2/rp+2*a*a*x/rp**2
    aa[-1] = 0
    matrix = x[:, None]**2*(aa[:, None]*d2+ap[:, None]*d1)-ell*(ell+1)*v
    rhs = source_x(a, x, ell)
    # Infinity fixes the additive monopole and selects the decaying branch.
    matrix[0] = v[0]
    rhs[0] = 0
    c = solve(matrix, rhs)
    return c, float(np.max(np.abs(matrix@c-rhs)))


def evaluate(c, x, derivative=0):
    return 2**derivative*ch.chebval(2*x-1, ch.chebder(c, m=derivative))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    grid = np.linspace(.0007, .9993, 401)
    results = []
    for a in (0., .85, .9423976337094839, .99):
        rp = 1+np.sqrt(1-a*a)
        modes = {}
        checks = []
        for ell in range(0, 21, 2):
            solutions = [solve_mode(a, ell, n) for n in (40, 64, 96)]
            c = solutions[-1][0]
            y = evaluate(c, grid)
            residual = grid**2*((1-2*grid/rp+a*a*grid**2/rp**2)*evaluate(c, grid, 2)
                       +(-2/rp+2*a*a*grid/rp**2)*evaluate(c, grid, 1))-ell*(ell+1)*y-source_x(a, grid, ell)
            changes = [float(np.max(np.abs(evaluate(solutions[i][0], grid)
                       -evaluate(solutions[i+1][0], grid)))) for i in (0, 1)]
            assert changes[-1] < 1e-7, (a, ell, changes)
            assert np.max(np.abs(residual)) < 1e-7, (a, ell, np.max(np.abs(residual)))
            checks.append(dict(ell=ell, refinement_differences=changes,
                               offgrid_residual=float(np.max(np.abs(residual))),
                               collocation_residual=solutions[-1][1]))
            modes[ell] = c
        static_error = None
        if a == 0:
            r = rp/grid
            static_error = float(np.max(np.abs(evaluate(modes[0], grid)-(2/r+2/r**2+8/(3*r**3)))))
            assert static_error < 1e-10
        angles = np.linspace(-1, 1, 101)
        xprobe = np.array([.2, .5, .8, 1.])
        fields = {}
        for cutoff in (12, 16, 20):
            fields[cutoff] = sum(evaluate(c, xprobe)[:, None]*eval_legendre(ell, angles)
                                  for ell, c in modes.items() if ell <= cutoff)
        charge = float(rp*evaluate(modes[0], np.array([0.]), 1)[0])
        # Integrated monopole equation: horizon flux is zero, infinity flux=-Q.
        integral, integral_error = quad(lambda r: -analytic_source(a, r, 0), rp,
                                        np.inf, epsabs=1e-11, epsrel=1e-11)
        assert abs(charge-integral) < 1e-9
        results.append(dict(a=a, radial_checks=checks, static_error=static_error,
                            angular_12_to_16=float(np.max(np.abs(fields[12]-fields[16]))),
                            angular_16_to_20=float(np.max(np.abs(fields[16]-fields[20]))),
                            monopole_charge=charge, integrated_source_charge=integral,
                            quadrature_error_estimate=integral_error,
                            coefficients={str(k):v.tolist() for k,v in modes.items()}))
    report = dict(source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                  coordinate='x=r_plus/r in [0,1]; M=1', degrees=[40,64,96],
                  results=results, scope='Leading stationary scalar only; no backreaction, QNM or new physics')
    if args.verify:
        prior = json.loads(OUT.read_text())
        assert prior == report
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps([{k:v for k,v in row.items() if k not in ('coefficients','radial_checks')}
                      for row in results]))


if __name__ == '__main__':
    main()
