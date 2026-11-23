# Rotating Derivative Audit

## Question

Does the rejected rotating pilot contain a demonstrable error in its spectral
chain rule, product-rule metric mapping, or cached local operator/source inputs?

## Method

Run `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_rotating_derivative_audit.py`.
Use `--verify` to recompute and compare the saved report exactly.

For degrees (4,4) and (6,6), construct deterministic rational coefficients for
all four fields. Differentiate the explicit Chebyshev/Legendre expressions
symbolically after substituting x=r_plus/r, independently of the pilot's
hand-coded radial chain rule. Differentiate the resulting explicit metric
perturbation, independently of its generic function-to-jet mapping.

Compare field derivatives, metric derivatives and their linear Ricci actions
at original cache indices 0, 59 and 70 (two training points and one test point).
Rebuild all 24 local operator columns and the source at those same points.
Check the input/cache hashes against the original pilot report. Save hashes of
the scripts and inputs in the audit report.

The predetermined error gate is 1e-8 using max(abs(actual-expected)/
(1+abs(expected))) for each comparison. This is a mixed absolute/relative
coordinate diagnostic, not a physical error bound.

## Results

- Maximum field-derivative error: 7.561e-15.
- Maximum metric-derivative error: 9.625e-15.
- Maximum linear Ricci action difference: 9.727e-15.
- Selected rebuilt operator and source cache entries: exact numerical matches.
- All six degree/point combinations passed.

Report: `data/derived/sgb-rotating-derivative-audit-v1/report.json`.

## Interpretation And Limits

No sampled chain-rule or metric product-rule defect was found. This is not an
exhaustive basis-column test. Cache reconstruction shares the original tensor
and source implementations, so it establishes reproducibility rather than
independent correctness of those equations. These exterior samples do not test
axis/horizon limits or full global convergence.

The rotating pilot remains UNQUALIFIED_PILOT. No observational fit, new physics,
or valid rotating metric follows from this audit.

Next compare equation subsets and weights on the same points, explicitly test
the constant-surface-gravity constraint, then refine radial and angular orders
separately with fresh off-grid residual checks. Keep the original rejected fit
and do not relax acceptance criteria to promote an improved residual fit.
