# Benchmark audit and exact rotating test field

## Existing coverage inspected

Searched sGB scripts/docs for manufactured/known/synthetic/injection tests and
reviewed the static collocation implementation and operator-test documentation.
Relevant existing coverage:

- `sgb_static_collocation.py`: known static solution recovered with its own
  spherical two-field basis, row normalization and withheld angular equation.
  It does not exercise the current rotating four-field map and full design.
- `sgb_linear_metric_operator.py`: documented Kerr parameter tangent, pure-gauge,
  static-source, linearity and finite-difference local checks. The documented
  points exclude horizon/axis/infinity and do not test the global fit.
- Current exact-row, recovery and precision checks validate numerical stages,
  but do not independently prescribe and recover a known rotating field.

No end-to-end known rotating field test of the current constrained fit was
identified in this audit. This is a bounded repository audit, not a claim that
all historical artifacts have been re-executed. Existing static/operator tests
were inspected, not newly rerun here.

## New field definition

Let q=(1-x)^3 and P_l be Legendre polynomials. Fix c=0 and define:

```text
H1 = x^2 q P2(u)
H2 = 2 x q P4(u)
H3 = -x^2 q P2(u)
H4 = H3 + x^2 (1-u^2) q P4(u)
```

All four fields are nonzero away from boundaries. They decay at infinity,
H4-H3 vanishes at the axis, and all fields and first radial derivatives vanish
at x=1. Their factored radial coefficient polynomial has exact Chebyshev
coefficients [5/16,-15/32,3/16,-1/32]. Thus there is no fitting/interpolation
error in defining the target coefficients. The field deliberately leaves c=0;
it does not exercise nonzero asymptotic charges or nonzero horizon values.

At n26,L30, the production normalized boundary matrix acting on these exact
dyadic coefficients has maximum1.2793585635328952e-17, below the prespecified
1e-12check. Exact symbolic identities check boundary values and first derivatives.
Representability through the saved rounded constrained map remains to be tested.

## Derivative verification

Constructed independent symbolic expressions for all24native value/r/u/rr/ru/uu
entries, using dr=-x^2/p times dx. Evaluated exact rational expressions at all
18previously inspected decimal coordinates, with p matching the existing saved
binary64 horizon scale. Compared against production factored jets at90/110digits.
All40digit strings agree, and full replay matches exactly.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_field.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_field.py --verify
```

Both exit0. Artifact: `data/derived/sgb-manufactured-field-v1/report.json`, with
exact rational coefficients, field expressions, all precision pairs and hashes.
Script:`scripts/sgb_manufactured_field.py`.

## Next benchmark stage

Construct the artificial source from direct metric perturbation derivatives,
independently of the fitted design matrix; do NOT manufacture rhs as A times
the target solver vector and call that independent validation. First compare
direct exact-tangent source evaluations at a bounded set of coordinates with
the production local-map action. Then check representation in the constrained
map, assemble the source on training points, fit and evaluate fresh residuals
against the known field. Preserve coordinate-rounding policies explicitly.

This is an artificial numerical benchmark, not a physical scalar-Gauss-Bonnet
source, new solution of the target theory, discovery, or current fit acceptance.
The24reserved physical validation points remain untouched; failed coverage fits
remain unqualified and the unsuccessful intervention remains documented.
