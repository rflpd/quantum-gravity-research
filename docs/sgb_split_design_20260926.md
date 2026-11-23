# Full Split-Product Design

## Construction

The batched kernel evaluates all eight equation components at each point
with the same split-product and compensated accumulation order as the
audited scalar-row implementation. Matrix high/low splits are cached per
worker. Before the full build, all16prescribed product arrays match the
independently tested scalar implementation exactly.

The full15912x1543build completed successfully. All13captured basis-expanded
point arrays match the retained inputs exactly. The final artifact hash is
recorded in `report.json`; no older design was overwritten.

The full build reuses `sgb_extended_design.compute` with only its product
worker replaced. It retains the same1989training points,1592native
parameters,1543allowed coordinates, binary64 basis-expanded operators,
map, physical weights and extended scaling/column-norm calculation.
Only normalized solver inputs are rounded to binary64. No model change,
additional observations or new boundary constraints are introduced.

Sixteen workers build every product, not merely corrected test entries.
The prior failed extended design remains unchanged. New artifacts use
`data/derived/sgb-split-design-v1/`.

## Verification and fit gate

`sgb_split_design_check.py` applies the unchanged16row MP product and final
solver-input checks, with relative entry gate1e-12 and action gate1e-9.
It compares a fixed old alpha so column rescaling does not change the
field being tested. Passing selected rows is not full-matrix MP proof.

All16rows PASS the unchanged gates in the completed full-design check:

| Metric | Maximum error | Gate |
| --- | --- | --- |
| Relative product entry | 5.40051e-20 | 1e-12 |
| Scaled product action | 1.19252e-14 | 1e-9 |
| Final solver-input action | 1.94453e-11 | 1e-9 |

The final-input error includes rounding the normalized design and rhs to
binary64. It is larger than the product error but below the unchanged
gate. These selected action checks use the old field, not an as-yet
uncomputed new solution.
The complete16-row MP validation replay passes, including source/input
hashes and every saved metric. This is not the pending full reconstruction.

`sgb_split_design.py --verify` independently reconstructs the entire
design and compares all saved arrays. This is distinct from product
identity tests, spot checks or merely verifying a file hash.
The full reconstruction subsequently PASSED, with exact equality of every
saved array and matching hashes. The paired solve was run provisionally in
parallel and accepted numerically only after this check completed; see
`sgb_split_fit_20260926.md` for its mixed residual outcome and recovery failure.

The prepared `sgb_split_design_fit.py` requires the saved MP gate to pass,
checks its dependencies, and retains the solve vectors. It performs a
binary64 least-squares solve at unchanged rcond1e-11, then recovers native
parameters at80/100digits using the exact stored extended column scales.
It saves70-digit decimal parameters; it does not claim a high-precision
solve. No fit may be called qualified without fresh residual and replay
checks. The script's presence is not evidence that it has run.

All three original scripts pass Python compilation. The first solver later
failed its80/100-digit recovery agreement check; its replacement and full
numerical outcomes are documented in `sgb_split_fit_20260926.md`.

## Commands

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_design.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_design_check.py --verify
```

Initial construction/check omit --verify and create separate artifacts.
No old failed fit or audit has been removed. No new physics is claimed.
