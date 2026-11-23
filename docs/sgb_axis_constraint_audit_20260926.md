# Axis constraint leakage audit

## Scope

Evaluate H3-H4 on u=+/-1 for the two frozen degree26/26 fits: Chebyshev
angular boundaries and the subsequent coefficient-space kappa variant.
Since every retained angular Legendre mode is even, P_l(+/-1)=1, so the
constraint collapses to a degree26 radial Chebyshev polynomial. Collapse
coefficients in high precision, not by subtracting rounded double sums.

The audit evaluates values and first/second compact-radius x derivatives on
1001 points, checks the original radial nodes, and evaluates the horizon.
Independent mpmath Chebyshev evaluation/differentiation checks the recurrence.
Runs at 70 and 90 digits agree exactly after conversion to reported floats.

## Evidence

| Quantity | Angular Chebyshev fit | Coefficient-kappa fit |
|---|---:|---:|
| Max value at original radial nodes | 3.69381e-15 | 4.16155e-15 |
| Max value on dense grid | 1.32645e-11 | 1.98753e-11 |
| Location of grid maximum, x | .991 | .991 |
| Max absolute first x derivative | 3.65377e-9 | 5.52477e-9 |
| Max absolute second x derivative | 6.96967e-7 | 1.06491e-6 |

Both derivative maxima occur at x=1, the horizon. For the latest fit, the
grid value is about 4776 times the original-node maximum. The degree26
Chebyshev evaluation matrix has condition number 386154 with equispaced
nodes versus 1.55967 with Chebyshev-Lobatto nodes.

For the latest fit, whole-interval upper bounds on absolute value, dx and dxx
are respectively 2.53011e-11, 6.13269e-9 and 1.07526e-6. These follow from
the triangle inequality and |T_i|<=1, |T_i'|<=i^2,
|T_i''|<=(i^4-i^2)/3 on [-1,1], with factors 2 and 4 for x derivatives.
They are high-precision evaluations of analytic bounds, not outward-rounded
interval-arithmetic certificates. They apply to the saved polynomial only.

## Decision

This identifies another weakly enforced numerical boundary condition, not new
physics. Its contribution to the ingoing residual has NOT been isolated.
The residual components and x derivatives have different meanings/scalings;
their raw magnitudes cannot establish causation.

Next: change ONLY radial axis collocation from equispaced to Chebyshev-Lobatto
in the coefficient-kappa fit. Keep cached source/operators, degree, weights,
rank threshold and other boundary conditions fixed. Repeat this axis audit,
the horizon audit and the ingoing scan. Retain both old fits as controls.
Do not infer regularity or proceed to ringdown until convergence is demonstrated.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_constraint_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_axis_constraint_audit.py --verify
```

Output: `data/derived/sgb-axis-constraint-audit-v1/report.json`, including
collapsed coefficients, bounds, sampled errors, condition numbers and hashes
of inputs and directly used local scripts. No existing fits were modified.
Numerical replay passed the existing comparison tolerance unchanged.
