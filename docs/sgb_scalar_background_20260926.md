# Stationary Scalar Background Solver

Previous goal turn: progress (source identity and supplement access check).
Implemented `scripts/sgb_scalar_background.py`, using published scalar equations
from archived2510.05208v2. This reproduces known leading-order stationary
scalar physics on Kerr, not new physics or a gravitational spectrum.

## Boundary-Value Problem

M=1, r_plus=1+sqrt(1-a^2), compact coordinate x=r_plus/r on[0,1].
The source comes from the separately checked hypergeometric projection.
Each even ell solves

    x^2 [A(x) theta_l'' + A'(x) theta_l'] - ell(ell+1) theta_l = s_l,
    A(x)=1-2x/r_plus+a^2*x^2/r_plus^2.

At infinity x=0 impose theta_l=0. At the horizon x=1, A=0 and the
equation's first-derivative limit imposes regularity. Smooth finite Chebyshev
representations exclude the logarithmically singular horizon branch. No finite
outer radius or artificial outer-boundary approximation was introduced.
This endpoint treatment applies to subextremal spins, not exactly a=1.

Chebyshev coefficient collocation at degrees40,64,96; scipy.linalg.solve.
Angular Legendre modes ell0,2,...,20. Spins0,.85,.9423976337094839,.99.
Saved all degree96coefficients and per-mode checks. Tiny linear systems ran
single-threaded to avoid overhead; not a32thread workload.

## Executed Validation

At a=0 the monopole matches theta=2/r+2/r^2+8/(3r^3), with maximum absolute
error1.77636e-15 at401off-grid radii. Higher multipoles vanish.
Across all44radial problems, maximum degree64to96field change2.88658e-15;
maximum differential-equation residual at401off-grid points4.97380e-14.
These are sampled numerical diagnostics, not rigorous global error bounds.

Independent monopole flux check integrates -s_0 from r_plus to infinity with
scipy.integrate.quad. Since Delta*theta' vanishes at a regular horizon and tends
to -Q at infinity, Q=-integral s_0 dr. This does not use the collocation matrix.
Compared with Q=r_plus*d_x(theta_0)(0), agreement is within4e-15; quadrature's
own error estimates are larger, up to7.7e-12, and must not be suppressed.

| Spin | Scalar charge Q | Field change ell16 to20 |
| --- | --- | --- |
| 0 | 2.0000000000 | 0 |
| .85 | 1.3801117655 | 3.23454e-8 |
| .9423976337 | 1.0026107863 | 1.40568e-6 |
| .99 | .4945101920 | 3.07580e-5 |

Angular changes sampled at x=.2,.5,.8,1 and101angles. They are differences
between truncated solutions, not bounds on the remaining tail. The high-spin
full field is NOT qualified at the radial solver's tiny residual level.
No coupling-to-observed-units conversion or physical coupling constraint made.

## Next Required Work

Increase angular cutoff with independent source checks for newly used modes;
evaluate the reconstructed two-dimensional PDE at off-grid points against the
unprojected curvature source. Check derivatives, not just field values, because
metric backreaction uses them. Do not polish monopole precision further.
Only after full-field/derivative convergence should metric backreaction assembly
begin. Gravitational perturbation operators and QNMs remain missing, so existing
observational holds remain in force. Previously closed heavy-field routes remain
closed.

## Replay

    env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/sgb_scalar_background.py --verify

Offline exact report replay passes. Report and coefficients:
`data/derived/sgb-scalar-background-v1/report.json`.
All jobs terminal; broad goal active/incomplete; no discovery claimed.
