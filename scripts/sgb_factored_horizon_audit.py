"""Compare old and factored constrained spaces without solving field equations."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
from scipy.linalg import null_space,qr
from sgb_factored_map import constraints
from sgb_factored_infinity import size,jets
from sgb_axis_chebyshev_fit import boundary_matrix
from sgb_kappa_coefficient_rows import coefficient_rows
from sgb_asymptotic_coefficient_rows import asymptotic_rows
from sgb_rotating_pilot import basis_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-factored-horizon-audit-v1'


def compute(n,L):
    a = .85
    p = 1+np.sqrt(1-a*a)
    mapping,remaining = constraints(a,n,L)
    new = null_space(remaining,rcond=1e-11)
    original = np.vstack((boundary_matrix(a,n,L),coefficient_rows(a,n,L),asymptotic_rows(a,n,L)))
    old = null_space(original,rcond=1e-11)
    mapped = mapping@new
    Q,R = qr(mapped,mode='economic')
    leakage = float(np.max(abs(original@Q)))
    # Projection residuals in both directions avoid arbitrary basis-vector signs.
    forward = float(np.max(abs(Q-old@(old.T@Q))))
    reverse = float(np.max(abs(old-Q@(Q.T@old))))
    assert old.shape[1]==new.shape[1]
    assert max(leakage,forward,reverse)<1e-8
    assert np.min(abs(np.diag(R)))>1e-10
    rng = np.random.default_rng(73026)
    parameters = rng.normal(size=size(n,L))
    coeff = mapping@parameters
    jet_errors = []
    with mp.workdps(80):
        for x,u in ((.0003,.997),(.37,-.41),(.9993,.9346353082573287)):
            direct = np.array(list(map(float,jets(parameters,n,L,mp.mpf(x),mp.mpf(u),mp.mpf(p)))))
            expanded = basis_jets(x,u,n,L,p)@coeff
            jet_errors.append(float(np.max(abs(direct-expanded)/(1+abs(direct)))))
    assert max(jet_errors)<1e-8
    paths = [Path(__file__)]+[ROOT/'scripts'/f'{name}.py' for name in
        ('sgb_factored_map','sgb_factored_infinity','sgb_axis_chebyshev_fit','sgb_chebyshev_boundary_fit',
         'sgb_kappa_coefficient_rows','sgb_asymptotic_coefficient_rows','sgb_rotating_boundaries',
         'sgb_rotating_pilot','sgb_spectral_precision_audit','sgb_rotating_clustered')]
    return dict(n=n,lmax=L,parameters=size(n,L),horizon_rank=size(n,L)-new.shape[1],old_free=old.shape[1],new_free=new.shape[1],
                old_constraint_leakage=leakage,forward_projection_error=forward,reverse_projection_error=reverse,
                map_jet_relative_error=max(jet_errors),minimum_qr_diagonal=float(np.min(abs(np.diag(R)))),
                hashes={str(v.relative_to(ROOT)):hashlib.sha256(v.read_bytes()).hexdigest() for v in paths},
                scope='Same compact-horizon constraints and rcond; floating subspace audit, not a fit, true-horizon regularity or convergence. Factored jets must remain authoritative.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(6,22,26,30),required=True)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute(args.n,6 if args.n==6 else 30)
    out = OUT/f'degree-{args.n}.json'
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Factored horizon replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=True)
        with out.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
