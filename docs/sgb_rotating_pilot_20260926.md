# Rotating Metric Pilot: Rejected

Previous goal turn: progress (necessary boundary subspace).
This batch executes a sourced rotating collocation pilot and retains its failure.
It is NOT a usable black-hole metric, GR deviation or novel physical result.

## Setup

Spin.85, validated stationary scalar degree128/angular64 source. Published
four-function ansatz, necessary boundary null space from the prior batch.
Analytic metric jet maps convert Hvalues and first/second r,u derivatives to
metric derivatives. Interior mixed Ricci operator uses the previously tested
complex-step method. The source is converted from Einstein to Ricci form.

Train60interior points, x=.06through.94 and u=.07through.93, in a10by6grid.
Fit mixed components tt,tphi,rr,uu, with each matrix row normalized by its
Euclidean norm. Least-squares rcond1e-11. Test20distinct interior points and
retain ru,ur,phiphi,phit as withheld equation diagnostics.
Horizon angular velocity constraint is already in the boundary subspace;
surface-gravity constancy is NOT fitted and is measured at31horizon angles.

## Executed Results

| Radial/angular degree | Free coefficients/rank | Scaled condition | Max withheld residual | Horizon kappa1 variation |
| --- | --- | --- | --- | --- |
| 4/4 | 38/38 | 1369.90 | 4.84801 | .165593 |
| 6/6 | 82/82 | 9460.04 | 3.84054 | .111011 |

Imposed boundary residuals are below2.6e-16, demonstrating that tiny boundary
residuals and full column rank DO NOT imply a physical solution. Off-grid
all-component maxima equal the withheld maxima here. These are coordinate
component absolute residuals, not observational significance or invariant norms.
Two low-order jointly refined runs are insufficient to infer convergence; the
remaining violations are large. The specific cause is not yet isolated.

Surface gravity is evaluated from the lapse N^2=-gtt+gtphi^2/gphiphi and
g^rr at the fixed horizon:

    kappa0=(r_plus-1)/(2*r_plus),
    kappa1=kappa0/2*[ (partial_r N1^2)/(partial_r N0^2) - H3 ],
    N1^2=-H1+(gtphi0^2/gphiphi0)*(2H2-H4).

This diagnostic assumes the imposed null/constant-angular-velocity relations.
Its angular variation is a rejection flag, not a proof that adding this one
condition would repair the whole solution. No inference from mean kappa1 made.

## Decision And Next Diagnostic

UNQUALIFIED_PILOT. Do not use the coefficients for QNMs, observational fitting
or claims about black-hole properties. Keep the saved arrays as failed tests.

Next compare equation subsets and weighting, add an explicitly derived constant
surface-gravity condition, and refine radial/angular orders separately while
increasing training nodes. Before expensive refinements, validate the new
four-function metric-jet map against direct symbolic perturbations at selected
points. That map is additional code beyond the earlier general operator tests.
If rank/constraint changes improve fitted residuals but not held-out equations,
keep the result rejected. No return to generic searches or scalar polishing.

## Reproducibility

    env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_rotating_pilot.py --verify

Artifacts under `data/derived/sgb-rotating-pilot-v1/`: report, coefficients,
local operator/source cache and its SHA256. Replay regenerates basis/matrices,
solves and diagnostics from the frozen cache; it does not independently rebuild
the cache's tensor assembly. Scalar input hash is retained. This distinction
must remain explicit when describing verification. No environment changes.
All jobs terminal; ultimate research goal incomplete, observational holds intact.
