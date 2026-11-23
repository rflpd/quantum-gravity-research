# Exact-target discrete defect versus projection

## Measurement

Before any source fit, apply each stored expanded production row to the unchanged
exact dyadic manufactured coefficient vector. All2313points and8components use
exact rational dot products. Subtract the binary64-rounded source and separately
subtract the exact direct source, retaining the target-rounding contribution.
Signed closure is exact in rational arithmetic. Serialize at100/120digits and
require40digit agreement.

At the19previously selected training points, separately apply the stored rows
to the previously recovered rounded-map projection at100/120digits. The exact
target is never replaced with that projection. Expanded rows are reconstructed
from the production caches and match the previous selected-row capture exactly.

## Results

All2313target records and19projection checks pass precision comparison.
Full reconstruction replay matches all point records and report exactly.

| Quantity | Maximum absolute value | Global index | Component |
| --- | --- | --- | --- |
| Exact target minus rounded source, frame-scaled | 1.5029953572892168e-8 | 2178 | 7 |
| Source rounding contribution, frame-scaled | 1.983278442335197e-15 | 112 | 3 |
| Exact target minus direct source, frame-scaled | 1.502995357289314e-8 | 2178 | 7 |
| Exact target minus rounded source, normalized | 2.2274400750400567e-13 | 2178 | 7 |
| Projected target minus rounded source, frame-scaled | 7.666839753350511e-6 | 2204 | 4 |
| Projection minus exact-target action, frame-scaled | 7.66666946479432e-6 | 2204 | 4 |

Projection quantities cover19points, exact-target quantities all2313. Do not
compare their maxima as a pointwise ratio or add maxima as signed contributions.
Index2204 is x=.9999,u=.9895336285751103,component4 is mixed Ricci(1,2).

The discrete equations already have a nonzero defect for the exact target, but
the observed rounded-map projection produces a much larger sampled defect.
This explains why small coefficient error alone cannot certify accuracy.
It does not prove that projection error is irreducible, that the saved map
alone caused it, or that all fitted error has the same origin. Projection solve,
map rounding, boundary cancellation and representation conditioning must still
be separated. Tiny source-rounding error does not bound refit sensitivity.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_discrete_defect.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_discrete_defect.py --verify
```

Both exit0,32workers. Artifacts in
`data/derived/sgb-manufactured-discrete-defect-v1/`:2313point records and report
with source/point hashes. These are artificial benchmark quantities, not
physical-source fits or invariant continuum error estimates.

## Next

Measure exact-target versus projected-field boundary values and derivatives,
then the corresponding equation-error behavior approaching the horizon.
Separately test projection-solve accuracy using the same fixed map, retaining
all original and corrected outputs. This should determine whether tiny boundary
defects or other representation directions account for the large response.
Do not replace the benchmark source with A*z or infer new physics from this.

Both source fits remain unqualified because of the retained failed exact solve
replay.24reserved physical-validation points untouched. No qualified metric or
demonstrated continuum convergence. Overall research goal remains active.
