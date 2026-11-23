# Constrained Static Collocation Pilot

Previous goal turn: progress (static gauge/boundary contract).
This batch recovers a known static solution numerically with the intended
metric gauge. It is not a rotating solution or a discovery.

## Construction

`scripts/sgb_static_collocation.py` uses the previously checked interior
linear Ricci operator. Coordinates x=2/r, u=cos(theta). Spherical symmetry
sets H4=H3; H2 is excluded because it is undetermined at exactly zero spin.
The perturbation is diag(H1,H3/f,r^2*H3/(1-u^2),r^2*(1-u^2)*H3).

Boundary constraints are built into the polynomial bases:

- H1=x*(1-x)*sum c_k T_k(2x-1), hence H1=0 at infinity/horizon.
- H3 uses the null space of H3(0)+2*H3_x(0)=0. The factor2 converts the
  compact-coordinate derivative into the1/r coefficient of the asymptotics.
- Polynomial smoothness excludes the unwanted square-root horizon gauge mode.

Use40interior Chebyshev-Gauss points and ONLY the mixed tt/rr Ricci equations.
Normalize each matrix row by its Euclidean norm, then least-squares solve.
No exact solution values or horizon invariant values are supplied to the fit.
Validate on61different radial points, including the withheld angular equation.

## Results

| Basis parameter N | Unknowns/rank | Scaled condition | Max field error | Withheld angular residual |
| --- | --- | --- | --- | --- |
| 4 | 9/9 | 32.03 | .0198855 | .0127850 |
| 6 | 13/13 | 65.11 | 1.183e-12 | 2.682e-13 |
| 8 | 17/17 | 113.60 | 4.721e-12 | 3.477e-12 |

The coarse result is retained, not used as a successful accuracy test.
For N6/N8 all tested component residuals are below6e-12; enforced boundary
residuals below5.5e-14. The recovered areal horizon shift is -1.225=-49/40
and surface-gravity correction .1520833333=73/480, within7e-12.

Full column rank is for these finite constrained STATIC systems, not a proof
that the continuum problem or a rotating matrix is uniquely solvable. Condition
numbers refer to the explicitly row-scaled matrices and chosen bases.
N6can represent the exact polynomial solution; this sharp error drop is not
evidence that comparable low orders will work for rotating fields. N8roundoff
need not improve monotonically. No observational accuracy budget inferred.

## Next Required Step

The static boundary/gauge regression now works; no further polishing needed.
Before a rotating pilot, formulate the axis-regularity relation between H3/H4,
the horizon relation between H1/H2/H4, and the asymptotic mass/spin constraints
from the published ansatz. Retain all unused field equations as validation
residuals. Test the constrained matrix rank at nonzero spin rather than assuming
the static rank transfers. Keep scalar/source uncertainty separate from metric
collocation errors; do not treat a small fitted residual as a global solution.

## Replay

    env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_static_collocation.py --verify

Report: `data/derived/sgb-static-collocation-v1/report.json` contains source/gauge
hashes, grids, ranks, residuals and coefficients. System NumPy/SciPy/SymPy;
no environment changes. No rotating metric, QNM or new physical finding.
Broad goal remains incomplete; existing observational holds unchanged.
