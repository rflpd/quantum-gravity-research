# Controlled Boundary Sampling Fix

## Single Change

At radial26/angular26, replace the29 equispaced angular nodes in the ORIGINAL
boundary matrix with29 Chebyshev-Lobatto nodes. Preserve the scalar source,
1152 training points,41 validation points, polynomial orders, row normalization,
column equilibration, rank threshold and r^4 fit objective. Axis radial nodes,
kappa sampling and the extra asymptotic rows are unchanged. Thus the altered
factor is the sampling representation of the original angular boundary rows,
not the physical boundary conditions or number of coefficients.

## Fit Comparison

| Diagnostic | Original nodes | Chebyshev nodes |
| --- | ---: | ---: |
| Free coefficients / rank | 1347/1347 | 1347/1347 |
| Condition | 3.926e6 | 3.915e6 |
| Interior raw residual | 1.323e-7 | 6.808e-9 |
| Interior r^4-frame residual | 1.686e-5 | 3.508e-7 |
| Corner raw residual | 2.016e-4 | 4.308e-7 |
| Corner r^4-frame residual | 0.0100002 | 2.344e-6 |
| Free asymptotic scale | -1.118738003085 | -1.118737725606 |

The scaled corner residual improves by approximately4267 times on the SAME
development points. Full-rank status and global condition number change little:
they did not reveal this boundary-interpolation problem by themselves.

## Unchanged High-Precision Audits

Reuse the prior80-digit horizon and70-digit ingoing audit programs verbatim,
changing only their input/output paths in a documented runner. Preserve old
artifacts. Results:

- 101-point null-horizon defect:1.355e-10 ->4.401e-15.
- Omega1 angular range:1.257e-12 ->4.106e-16.
- At u=.998, offset1e-4, ingoing covariant rr residual:3.60159 ->1.07459e-4.
- At that angle, offsets1e-3/3e-4/1e-4 now give8.801e-5/9.455e-5/1.075e-4,
  instead of0.03745/0.40156/3.60159.

This controlled comparison strongly supports boundary interpolation leakage
as the dominant cause of the previous severe near-polar residual growth.
It is a numerical diagnosis and fix candidate, NOT a discovery about gravity.

The problem is not fully solved. Kappa's101-point range is7.271e-13 and its
second u derivative at the axis is1.798e-8, worse than in the old fit. Kappa
sampling was deliberately left unchanged. At u=.3 the ingoing residual grows
again at the smallest offsets, consistent with a remaining sensitivity that
must be diagnosed rather than ignored. No global error bound, regularity proof,
or prediction error budget has been established.

## Next

Use a similarly controlled test of the remaining kappa boundary representation,
preferably polynomial coefficient constraints after clearing known nonzero
denominators. Audit angular derivatives as well as values. Also test radial
axis-node conditioning. Once these constraints are robust, repeat a small
cross-resolution sweep and fresh-point regular-coordinate residual checks.
Do not continue using the old equispaced angular boundary representation for
production candidates; retain it as the rejected control.

## Reproduction

- `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_chebyshev_boundary_fit.py --verify`
- `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_chebyshev_boundary_audits.py --verify`

The fit numerical replay passed at the unchanged tolerances. The audit runner
stores a manifest linking unchanged audit code, its own code, the new fit and
the two audit outputs. Artifacts:
`sgb-chebyshev-boundary-fit-v1`, `sgb-chebyshev-horizon-audit-v1`,
`sgb-chebyshev-ingoing-audit-v1`, `sgb-chebyshev-boundary-audits-v1`, all under
`data/derived/`. Earlier failed fits and failed replays remain untouched.

Status: improved diagnostic candidate, not a qualified rotating metric or QNM.
