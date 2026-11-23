# Necessary Rotating Boundary Subspace

Previous goal turn: progress (constrained static collocation regression).
This batch derives geometric conditions and constructs a finite coefficient
subspace. It does not establish a regular rotating solution.

## Conditions

Use M=1, r_plus=1+sqrt(1-a^2), Sigma_plus=r_plus^2+a^2*u^2,
x=r_plus/r, u=cos(theta). The four-function ansatz is archived2510.05208v2Eq21.
Even Legendre modes enforce equatorial reflection symmetry.

Axis circumference/proper-radius ratio has first-order correction H4-H3.
With the usual2*pi azimuthal period, require H3=H4 at u=+/-1.

For the fixed-coordinate horizon, contraction with the unperturbed null
generator gives

    Sigma_plus*H1 - a^2*(1-u^2)*(2*H2-H4) = 0 at x=1.

The first-order horizon angular velocity is

    Omega1 = a/(2*r_plus)*(H2-H4) at x=1.

Require it to be constant in u, but DO NOT set its constant value to zero.
The symbolic script checks the generator norm and -g_tphi/g_phiphi expansion
using a^2=r_plus*(2-r_plus). Horizon nullness and constant angular velocity
are necessary, not sufficient for smoothness in horizon-penetrating coordinates.

The asymptotic relations from paperEqs22/53 become

    H1(0,u)=0,
    H2(0,u) - r_plus*H3_x(0,u)/2 =0,
    H3(0,u) + r_plus*H3_x(0,u) =0,
    H4(0,u) + r_plus*H3_x(0,u) =0.

These follow because the1/r coefficient is r_plus*H_x(0). They match the
previous static convention; they do not independently prove global ADM
normalization for arbitrary off-shell angular functions.

## Matrix Test

`scripts/sgb_rotating_boundaries.py` exports a boundary matrix and field-row
function for Chebyshev-radial/even-Legendre-angular coefficients. It normalizes
nonzero rows, then uses SVD null_space at relative cutoff1e-11.
Boundary equations are sampled sufficiently to represent their finite
polynomial degree, including the two extra powers of u in the horizon relation.

| Radial degree/angular max | Total coefficients | Boundary rank | Remaining |
| --- | --- | --- | --- |
| 4/4 | 60 | 22 | 38 |
| 6/6 | 112 | 30 | 82 |

These ranks hold at a=.5,.85,.99 for the stated tolerance. Every null-space
vector was tested at additional19angular/17radial points not used to build the
constraints. Largest absolute boundary error1.344e-13. No random favorable
coefficient vector was selected. This proves only a consistent finite necessary
boundary subspace, not full rank of the sourced interior problem.

## Missing Before Acceptance

Surface gravity must be constant on a regular stationary horizon; its derivative
condition has NOT been imposed or validated in this matrix. Also missing are
a horizon-penetrating curvature check, complete gauge/parameter freedom audit,
the sourced interior solution, off-grid equation residuals and convergence.
Do not label any arbitrary vector from this null space a physical black hole.

Next use the exported subspace in a low-order rotating interior rank/solve pilot,
retaining unused Ricci equations and horizon surface-gravity variation as
validation diagnostics. If those fail, keep the pilot rejected and refine the
formulation rather than presenting a residual fit as a physical result.

## Replay

    env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_rotating_boundaries.py --verify

Report: `data/derived/sgb-rotating-boundaries-v1/report.json`. Existing system
NumPy/SciPy/SymPy. No new physics; no metric or QNM production fit. Ultimate
goal incomplete and earlier heavy-field falsifications remain closed.
