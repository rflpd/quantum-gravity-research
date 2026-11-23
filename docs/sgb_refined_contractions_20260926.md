# Refined Fit Contraction Audit

## Frozen experiment

An instrumented replay of the refined-map fit passes the existing report
comparison. It retains the actual normalized solver-input rows, right-hand
side, solution, column scales, parameter map and final parameters. Thirteen
training points are selected as the union of the six largest scaled emitted
training residuals and fixed coverage controls. All41 cached held-out
points are retained separately. No data or weight changes, no new fit.

Freeze alpha=solution/columns as evaluated in binary64. Recompute
parameters=T*alpha with63-bit-mantissa longdouble accumulation while
retaining the binary64 map and solution. Maximum parameter difference
relative to the original recovery is1.49073e-13.

## Evidence

Maximum over the13 selected training points:

| Quantity | Maximum |
| --- | --- |
| Emitted normalized design residual, rescaled | 2.88128e-7 |
| Original recovered-parameter residual | 1.45556e-6 |
| Reassembly/scaling change | 4.12567e-7 |
| Extended association change | 2.50295e-10 |
| Parameter recovery change | 1.43407e-6 |

These are maxima of signed-vector terms and do not add. The vectors are
saved, and their telescoping closure is checked. The reassembly term
includes emitted matrix/rhs scaling and rounding, not just a single dot
product. Basis-expanded operators remain frozen binary64 arrays throughout.
The complete audit replay passes, including exact equality of all saved
signed arrays. This is reproducibility within the same implementation.

At training point x=.9987,u=.9963, the original recovered residual is
1.45556e-6; extended recovery gives2.14878e-8. The emitted-design residual
there is2.88128e-7. Thus parameter recovery is not the only arithmetic
issue: the emitted design also differs from the reassociated equations.

Across all41 cached holdouts, the worst original residual is2.60098e-5
at x=.9997,u=-.998. Extended recovery lowers it to4.46445e-6. The change
is2.15454e-5, about83percent of the original magnitude. Both values use
extended contractions of frozen cached operators for a controlled comparison;
the original fit's fully binary64 reported maximum was2.60080e-5.

This directly supports a significant recovery-arithmetic contribution to
the regression, but does not qualify the recovered metric. The remaining
residual still exceeds the unconditioned factored fit's earlier corner
maximum; comparisons across different arithmetic policies need care.

## Next action

Recover all parameters from the captured T and alpha at arbitrary
precision, retain decimal precision without converting through binary64,
then evaluate the same fresh exterior and true-horizon probes with native
factored jets. Separately audit selected emitted design rows against
arbitrary-precision products before rebuilding the design. Do not infer
that a higher-precision evaluation repairs a rounded solve or input matrix.
Preserve original, replay and recovery-only variants as distinct outcomes.
No global convergence, qualified metric or new physics.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refined_contraction_audit.py --verify
```

Capture: `data/derived/sgb-refined-solve-capture-v1/`, produced by
`scripts/sgb_refined_solve_capture.py`. It uses exclusive directory creation
and must not overwrite the retained replay.

Audit: `data/derived/sgb-refined-contraction-audit-v1/`. It retains input
hashes, source hashes, selected diagnostics and signed arrays. The scope is
selected training rows and all cached holdouts, not all training rows or
fresh physical residuals.
