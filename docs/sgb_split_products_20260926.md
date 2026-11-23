# Summation Controls and Split Products

## Fixed experiment

Keep the same16prescribed scalar rows, binary64 multiplicands, captured
alpha, physical scaling, and MP product fingerprints. Compare sequential
extended accumulation, explicit pairwise-tree accumulation and Neumaier
compensated accumulation. Gates stay relative entry<1e-12 and scaled
action<1e-9. No field-equation fit is run.

| Method | Passing rows | Worst relative entry error | Worst action error |
| --- | --- | --- | --- |
| Sequential extended | 7/16 | 2.07379e-11 | 8.86916e-11 |
| Pairwise extended | 7/16 | 3.56346e-11 | 1.38940e-10 |
| Compensated extended | 8/16 | 5.96931e-12 | 4.23179e-11 |

Changing only summation is insufficient on this sample. All three controls
and their saved product arrays reproduce exactly on audit replay.

## Split-product construction

Split each binary64 number into a high part with at most27significant
bits and its exact low remainder. `frexp`, integer-valued truncation and
`ldexp` form the high part without a large splitter multiplication.
The high and low parts reconstruct the input exactly. Each of the four
partial products requires at most54significant bits, fitting within the
63-bit-mantissa extended type on this machine. Accumulate all partial
products with Neumaier compensation.

This method addresses rounding in the products as well as in their sum.
The final result remains extended precision, not arbitrary precision.

Result on the same16rows:

- Passing rows:16/16, unchanged gates.
- Worst relative entry error:5.40051e-20.
- Worst scaled action error:1.19252e-14.

The complete split-product audit replay passes, including exact equality
of every saved product vector and all64identity checks.

Additional checks reconstruct8inputs exactly and verify all64ordered
product pairs at800decimal digits. Inputs include zero, signed values,
adjacent floating values, smallest normal, smallest subnormal and largest
finite binary64 numbers. These identity cases supplement the actual
matrix-row MP comparisons; they are not exhaustive formal verification.

## Decision and next action

Retain all failed controls. Use the split-product method for a separately
versioned full design rebuild, not a patch of only the tested entries.
Cache matrix splits per worker to avoid unnecessary repeated conversions.
Then repeat full reconstruction and MP validation of both the products
and final normalized solver rows, before fitting. Apply accurate parameter
recovery after any subsequent solve. Keep equations, physical weights,
coverage and rcond unchanged.

Passing16rows is not a full-design qualification. No new solve, converged
metric, physical departure from GR or new physics is claimed.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_product_summation_audit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_product_audit.py --verify
```

Artifacts: `data/derived/sgb-product-summation-audit-v1/` and
`data/derived/sgb-split-product-audit-v1/`. Both retain signed worst errors,
MP-reference hashes, source/input hashes and saved product vectors.
Helpers: `scripts/sgb_product_summation.py`, `scripts/sgb_split_product.py`.
