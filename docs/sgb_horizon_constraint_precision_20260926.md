# Horizon Constraint Leakage

## Audit

For the saved radial18/26, angular26 r^4 fits, evaluate horizon spectral
coefficients at80 digits. At x=1, Chebyshev values are1 and physical radial
derivatives are-2*n^2/r_plus. Collapse the radial sums, then evaluate angular
functions and derivatives directly at arbitrary u. No fit is recomputed.

Measure the lapse-null combination, first-order angular velocity and first-order
surface gravity, together with first/second u derivatives. Report101 positive
angular samples and specific points u=.3,.97,.998,1. The saved horizon radius
differs from the exact root for the saved spin by-6.288e-17; this is recorded,
not silently repaired in the coefficients.

## Results

| Quantity | Radial18 | Radial26 |
| --- | ---: | ---: |
| Reported normalized sampled boundary error | 4.729e-16 | 2.944e-16 |
| Maximum null-lapse defect on101-point grid | 9.264e-12 | 1.355e-10 |
| Omega1 range on101-point grid | 3.935e-13 | 1.257e-12 |
| Kappa1 range on101-point grid | 8.208e-14 | 2.593e-13 |
| Null-lapse second u derivative at axis | 1.519e-7 | 2.264e-6 |
| Omega1 second u derivative at axis magnitude | 5.861e-9 | 1.817e-8 |
| Kappa1 second u derivative at axis magnitude | 2.697e-9 | 1.286e-9 |

At u=.97, the radial26 null defect is-1.068e-10, while at the axis itself it is
only-1.21e-17. The defect is therefore not captured by checking endpoints or
the fitted equispaced boundary nodes alone. Values at moderate angle u=.3 are
also much smaller. Angular derivatives amplify the between-node leakage.

## Conditioning Check

The null-horizon numerator (Sigma_H*H1-a^2*(1-u^2)*(2H2-H4)) is an even
polynomial of degree28 for angular degree26. Compare its even-Legendre
evaluation matrix on29 nodes with identical basis and node count:

- Existing equispaced nodes: condition2.145361e6.
- Chebyshev-Lobatto nodes: condition10.4688.
- Gauss-Legendre nodes: condition9.7491.

These are boundary polynomial sampling conditions, not full PDE solver
condition numbers. The large difference demonstrates that the current
equispaced boundary representation is poorly conditioned. A small sampled
residual does not certify the polynomial between samples. Normalization and
SVD rank thresholds can compound this issue; their exact contributions have
not yet been isolated.

## Interpretation

There is a concrete boundary-enforcement defect in the numerical candidates:
the physical null-horizon condition is much less accurate between nodes than
its reported sampled residual suggests. This is consistent with the angular
location and radial-order worsening of the ingoing residual, but does NOT yet
quantitatively attribute its inverse-square-like growth to these defects.
No true singularity of a physical solution, nor new physics, is established.

Next create a controlled boundary variant using a well-conditioned grid or
coefficient-space constraints, keeping the PDE training grid, weights, degrees
and scalar source fixed. Refit and repeat the SAME80-digit constraint audit and
ingoing residual scan. Prefer exact polynomial coefficient conditions where
practical, and keep the free asymptotic scale. Retain all earlier fits and their
failed replay/convergence checks; do not overwrite them as fixed results.

## Reproduction

`env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_horizon_constraint_precision.py --verify`

Report and hashes:
`data/derived/sgb-horizon-constraint-precision-v1/report.json`.
High-precision derivative values are recorded directly. Numerical replay uses
the shared tolerance comparator and is not, by itself, a certification of
tiny boundary defects.
