# Asymptotic Coefficient Audit

## Source And Scope

Re-read archived arXiv 2510.05208v2, equations 22-23 and their surrounding
paragraph. Their peeling conditions were already implemented. The paper labels
these coefficients as angular functions; do not assume its listed conditions
alone provide all asymptotic field equations. This audit derives a spherical
leading-order charge consistency relation and evaluates diagnostic proxies on
the unvalidated rotating fits. It does not claim reliable ADM charges for them.

## Symbolic Calculation

For angle-independent leading coefficients, write

    H1=t/r+O(r^-2), H2=b+O(r^-1)
    H3=c+d/r+O(r^-2), H4=c+e/r+O(r^-2).

The asymptotic areal radial coordinate is
R=r*(1+zeta*c/2)+zeta*e/2+O(r^-1). Time normalization is unchanged. Directly
transforming the leading metric gives first-order coefficient shifts

    delta M_lapse   = (t+c)/2
    delta M_spatial = (d+c)/2
    delta J         = a*(b+c/2).

The current boundary rows enforce d=-c and b=-c/2. Thus they fix the spatial
mass and angular-momentum coefficients in this angle-independent limit, but
do not explicitly enforce t=-c. In a solution, the asymptotic equations must
supply the remaining relation.

For the spherical leading metric, direct computation gives

    delta G^R_R = (t-d)/R^3 + O(R^-4).

A decaying massless scalar's canonical stress begins at R^-4, and the
curvature-Hessian term decays faster, so a valid solution in this asymptotic
class must have t=d. This scaling follows from phi~1/R, curvature~1/R^3, and
two scalar derivatives~1/R^3; it is not an observational assumption.

The saved analytic static gauge map satisfies t+c=0 exactly. No requirement
c=0 is introduced: that would conflict with the known static solution.

## Rotating Fit Diagnostics

Use 64-point Gauss-Legendre quadrature to compute angular means and separately
measure angular variation in c. Polynomial endpoint derivatives give the
1/r coefficients exactly within each fitted basis. Because nonconstant angular
terms remain, the numerical mass/spin columns below are proxies, not a full
charge calculation. In particular, the anglewise t-d output is a diagnostic
combination, not the complete nonspherical Einstein coefficient.

| Degree | Weight | Mean lapse-mass proxy | Angular range of c |
| --- | --- | ---: | ---: |
| 14/14 | Row norm | -1.145e-5 | 6.434e-7 |
| 14/14 | Component RMS | 4.32201 | 0.008063 |
| 14/18 | Row norm | -4.001e-6 | 4.421e-8 |
| 14/18 | Component RMS | -0.0067093 | 5.243e-5 |
| 18/18 | Row norm | -6.043e-7 | 1.281e-8 |
| 18/18 | Component RMS | -0.0064431 | 8.500e-5 |

Spatial-mass and spin proxies stay near zero as imposed (largest magnitudes
across all fits approximately 4.0e-12 and 1.1e-11). At degree 14/14 the unstable
component-RMS fit instead has a lapse-mass proxy of 4.32201 and t-d angular mean
8.64401. These are perturbation coefficients, not measured masses or a claim
that a black hole has changed its mass.

## Reproduction And Next Step

Run `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_asymptotic_charge_audit.py`.
Add `--verify` for symbolic checks plus numerical report replay. Inputs and
archived source are hashed in
`data/derived/sgb-asymptotic-charge-audit-v1/report.json`.

This narrows the failure: finite-radius absolute residuals have not adequately
controlled the leading asymptotic coefficients. It does not establish the weak
direction as an admissible mass shift or pure gauge. Next derive the full
angular leading asymptotic field equations, check constant-scale and mass-balance
rows against known solutions, then test them as equation-derived boundary rows
without fixing the allowed radial scale. Keep old fits as rejected controls.
No qualified rotating metric, QNM prediction, or new physics.
