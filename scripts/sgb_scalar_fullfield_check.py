"""Off-grid full PDE and derivative convergence of stationary sGB scalar."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import legendre as leg
from sgb_scalar_background import solve_mode, evaluate
from sgb_background_source_check import analytic_source, projected_source, SOURCE

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/sgb-scalar-fullfield-v1/report.json'
DERIVATIVES = ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def fields(coefficients, cutoff, x, mu):
    answer = {}
    for dx, dm in DERIVATIVES:
        result = np.zeros((len(x), len(mu)))
        for ell, c in coefficients.items():
            if ell > cutoff:
                continue
            polynomial = np.zeros(ell+1)
            polynomial[-1] = 1
            angular = leg.legval(mu, leg.legder(polynomial, m=dm))
            result += evaluate(c, x, dx)[:, None]*angular
        answer[f'{dx},{dm}'] = result
    return answer


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    x = np.r_[np.linspace(.0013,.9987,151), 1.]
    mu = np.linspace(-1,1,123)
    results = []
    for a in (.85,.9423976337094839,.99):
        rp = 1+np.sqrt(1-a*a)
        source_checks = []
        for ell in range(22,65,2):
            for factor in (1.,1.3,2.):
                r = rp*factor
                closed = analytic_source(a,r,ell)
                q = projected_source(a,r,ell,256)
                error = abs(closed-q)
                assert error < 1e-9+1e-7*abs(closed)
                source_checks.append(error)
        coefficients = {ell:solve_mode(a,ell,96)[0] for ell in range(0,65,2)}
        refined = {ell:solve_mode(a,ell,128)[0] for ell in range(0,65,2)}
        rr = rp/x[:,None]
        mm = mu[None,:]
        sigma = rr**2+a*a*mm**2
        curvature = 48*(rr**6-15*a*a*rr**4*mm**2+15*a**4*rr**2*mm**4-a**6*mm**6)/sigma**6
        summaries = []
        previous = None
        for cutoff in (20,32,48,64):
            f = fields(coefficients,cutoff,x,mu)
            aa = 1-2*x/rp+a*a*x*x/rp**2
            ap = -2/rp+2*a*a*x/rp**2
            radial = x[:,None]**2*(aa[:,None]*f['2,0']+ap[:,None]*f['1,0'])
            angular = (1-mm**2)*f['0,2']-2*mm*f['0,1']
            residual = (radial+angular)/sigma+curvature
            summaries.append(dict(cutoff=cutoff, max_pde_residual=float(np.max(abs(residual))),
                derivative_changes=None if previous is None else {
                    k:float(np.max(abs(f[k]-previous[k]))) for k in f}))
            previous = f
        fine = fields(refined,64,x,mu)
        radial_changes = {k:float(np.max(abs(fine[k]-previous[k]))) for k in fine}
        results.append(dict(a=a, source_max_absolute_error=float(max(source_checks)),
                            cutoffs=summaries, radial_96_to_128=radial_changes,
                            coefficients128={str(k):v.tolist() for k,v in refined.items()}))
    passed = all(r['cutoffs'][-1]['max_pde_residual'] < 1e-7
                 and max(r['cutoffs'][-1]['derivative_changes'].values()) < 1e-7
                 and max(r['radial_96_to_128'].values()) < 1e-7 for r in results)
    report = dict(source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
                  x_grid=x.tolist(), mu_grid=mu.tolist(), results=results,
                  sampled_absolute_1e7_gate_passed=passed,
                  scope='Stationary scalar only; derivatives in x=r_plus/r and mu=cos(theta); sampled errors, not certified bounds')
    if args.verify:
        assert json.loads(OUT.read_text()) == report
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(passed=passed,results=[{k:v for k,v in r.items()
                            if k != 'coefficients128'} for r in results]),indent=2))


if __name__ == '__main__':
    main()
