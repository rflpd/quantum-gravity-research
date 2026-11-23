# Physical RHS Rounding Defect

Previous goal turn: progress, measuring corrected-design singular directions
and their native horizon sensitivities. This batch measures an actual complete
input defect instead of multiplying gains by an assumed error scale.

## Reference and Decomposition

For every one of18504entries, let S be the retained60digit model source, b its
binary64 conversion, sf the exact value of the binary64 frame weight, sm the
high-precision weight at exact binary64 training r,u, n the exact stored
component normalization, and y the exact stored binary64 weighted RHS.

```text
source_conversion = (b-S)*sf/n
scale_rounding = S*(sf-sm)/n
rhs_arithmetic = y-b*sf/n
total = y-S*sm/n
```

Their algebraic closure is checked below1e-80 in both precision runs. The
source-conversion vector is confirmed nonzero. The reference keeps production
r=round_binary64(p/x), not the off-grid convention r=p/x at working precision.
Frame weights are recomputed analytically from r and sqrt(1-u^2).
The existing component norms are fixed exact stored values, not recalculated
or claimed free of prior approximation. Scalar truncation, source-model errors,
and the finite60digit source serialization are not bounded by this experiment.

The sign is stored-minus-reference. Projection uses the three saved left
singular vectors interpreted as exact binary64 values. Projected defects times
the corresponding horizon gains estimate stored-minus-reference output bias
in that selected frozen-matrix subspace. To replace the stored RHS with the
reference would reverse the sign. No actual fit was changed.

## Results

| Term | Maximum absolute | L2 |
| --- | --- | --- |
| Source conversion | 9.62630e-20 | 8.25385e-19 |
| Frame-weight rounding | 3.73798e-19 | 2.47071e-18 |
| RHS arithmetic | 5.41974e-20 | 7.51383e-19 |
| Total | 3.73799e-19 | 2.64909e-18 |

Total left-vector projections, ascending singular-value order:
1.75283e-22,1.37436e-21,4.84363e-21.

| Output | Direction0 contribution | Direction1 | Direction2 | Selected sum |
| --- | --- | --- | --- | --- |
| c | 1.77810e-17 | -9.41056e-19 | -5.12149e-18 | 1.17184e-17 |
| kappa1 | 6.70120e-19 | -5.19943e-19 | -5.52219e-19 | -4.02043e-19 |
| Omega1 | -1.80736e-18 | -3.48592e-19 | 1.59112e-18 | -5.64839e-19 |

The tested rounding mechanism contributes very little through these three
directions. This is NOT a proof that the total physical error is tiny or that
all omitted singular directions are negligible. There is no total output error
bar here, and no connection is asserted between scalar PDE remainder and
weighted-source uncertainty. The stored40digit singular-response gains and
approximate singular pairs also limit interpretation of the printed digits.

## Verification

All defect arrays and summaries agree at40digits between100/120digit evaluation.
Build38732 and full reconstruction replay5398 exit0; arrays and report exactly
match. Source/fit/matrix/singular-vector/response hashes are checked before and
after computation. Source model, weights, fit and reserved24points unchanged.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_rhs_defect.py --verify
```

Initial command omitted `--verify`; outputs are create-only. SHA256:

```text
script 1cb5b123b0fec47a07791f56efb53cc7f35667f51c628c245683ca904e843373
report 4db24fae016c9e0cdfaf08ec76bf0854e337b1c465bfe69123a9a7e474bdb9e8
archive 1e775aab22ea7aceecdf798531335de8fd728fe4142db587e203e3cee2a7000f
```

## Next Test

Measure full native-action versus frozen-matrix-action defects for the saved
corrected physical fit on all2313training points, at their exact stored binary64
radius and angle conventions. Use unchanged weights/norms and retain the actual
solve residual separately. Project only the complete18504entry defect onto
the saved left vectors. Small source-rounding contributions make operator
action/assembly and approximation errors the next concrete issues to examine;
they are not yet diagnosed or bounded. No further source precision increase,
blind refinement, cutoff tuning or degree sweep is motivated by this result.
No physical metric qualification, observation, new physics or GR/quantum bridge.
