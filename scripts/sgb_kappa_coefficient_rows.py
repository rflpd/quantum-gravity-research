"""Polynomial coefficient constraints for constant horizon surface gravity."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg
from scipy.linalg import null_space
import sympy as s

from sgb_chebyshev_boundary_fit import boundary_matrix
from sgb_rotating_asymptotic_fit import asymptotic_rows
from sgb_rotating_fit_diagnostics import kappa_row
from sgb_rotating_pilot import local_maps
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-kappa-coefficient-rows-v1/report.json'


def numerator_matrix(a,n,lmax):
    p = 1+np.sqrt(1-a*a)
    q = p*(2-p)
    sigma = leg.Legendre([p*p+q/3,0,2*q/3])
    sine2 = leg.Legendre([2/3,0,-2/3])
    bp = 4*p*p+2*p*sigma+2*q*sine2
    kp_sigma2 = q*sine2*(sigma*(2/p-bp/(4*p*p))-2*p)
    k_sigma2 = q*sine2*sigma
    factors = ((-p/2*sigma**2, 'r',0),
               (p*kp_sigma2,'value',1),(-p/2*kp_sigma2,'value',3),
               (p*k_sigma2,'r',1),(-p/2*k_sigma2,'r',3),
               (-(p-1)/(4*p)*sigma**3,'value',2))
    width = (n+1)*(lmax//2+1)
    matrix = np.zeros((lmax+7,4*width))
    for factor,derivative,field in factors:
        for i in range(n+1):
            radial = -2*i*i/p if derivative=='r' else 1
            for j,ell in enumerate(range(0,lmax+1,2)):
                product = factor*leg.Legendre.basis(ell)
                matrix[:len(product.coef),field*width+i*(lmax//2+1)+j] += radial*product.coef
    return matrix,sigma


def coefficient_rows(a,n,lmax):
    numerator,sigma = numerator_matrix(a,n,lmax)
    denominator = (sigma**3).coef
    difference = numerator.copy()
    difference[:len(denominator)] -= np.outer(denominator,leg.legval(0,numerator)/sigma(0)**3)
    norms = np.linalg.norm(difference,axis=1)
    return difference[norms>1e-14]/norms[norms>1e-14,None]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    p,u,r = s.symbols('p u r',positive=True)
    q = p*(2-p)
    sigma = p*p+q*u*u
    sigmar = r*r+q*u*u
    K = 4*q*r*r*(1-u*u)/(sigmar*(sigmar*(r*r+q)+2*q*r*(1-u*u)))
    bp = 4*p*p+2*p*sigma+2*q*(1-u*u)
    numerator = q*(1-u*u)*(sigma*(2/p-bp/(4*p*p))-2*p)
    assert s.factor(s.diff(K,r).subs(r,p)*sigma**2-numerator)==0
    _,kfun = local_maps()
    rows = []
    for n,lmax in ((6,6),(26,26)):
        a = .85
        matrix,poly = numerator_matrix(a,n,lmax)
        constraints = coefficient_rows(a,n,lmax)
        full = np.vstack((boundary_matrix(a,n,lmax),asymptotic_rows(a,n,lmax),constraints))
        null = null_space(full,rcond=1e-11)
        error = []
        variation = []
        ref = kappa_row(a,0,n,lmax,kfun)
        for uv in np.linspace(-.999,.999,47):
            direct = kappa_row(a,uv,n,lmax,kfun)
            reconstructed = leg.legval(uv,matrix)/poly(uv)**3
            error.append(float(np.max(abs(direct-reconstructed)/(1+abs(direct)))))
            variation.append(float(np.max(abs((direct-ref)@null))))
        assert max(error)<1e-8
        assert max(variation)<1e-8
        rows.append(dict(n=n,lmax=lmax,remaining=null.shape[1],
                         reconstruction_error=max(error),independent_kappa_nullspace_error=max(variation),
                         coefficient_constraint_error=float(np.max(abs(constraints@null)))))
    paths = [Path(__file__)]+[ROOT/'scripts'/p for p in
             ('sgb_chebyshev_boundary_fit.py','sgb_rotating_asymptotic_fit.py','sgb_rotating_fit_diagnostics.py',
              'sgb_rotating_pilot.py','sgb_rotating_clustered.py')]
    report = dict(rows=rows,derivation='Sigma_H^3*kappa1 is even polynomial degree <= lmax+6; constrain it proportional to Sigma_H^3, leaving constant kappa1 free.',
                  symbolic_Kprime_numerator=str(s.factor(numerator)),
                  scope='Algebra/subspace audit only; floating coefficient constraints, not exact-arithmetic enforcement or a refitted metric.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
