# R3F2 Product Scale Variation

This is a symbolic two-scale check for the mixed `B21[5]` term on
`M4(X) x S4(Y) x T3` with `F4=f vol(S4)`. Let `alpha` and `beta` be
independent logarithmic external and internal scale factors. With fixed
coordinate flux,

```text
GB4 density  = 24 exp(7 beta) X^2
B21[5]      = 1152 exp(-3 beta) X^2 Y f^2
```

Both densities have zero `alpha` derivative. Their `beta` derivatives at
`beta=0` are

```text
d_beta GB4   = 168 X^2
d_beta B21[5] = -3456 X^2 Y f^2
```

Thus the product-scale equation

```text
lambda*d_beta(GB4) + c5*d_beta(B21[5]) = 0
```

requires

```text
c5 / lambda = 7 / (144 Y f^2)
```

and the external-scale variations are compatible with the topological
constant-coefficient four-dimensional Gauss-Bonnet term. This is the same
conditional ratio obtained by the radion ledger, now checked with independent
external and internal scale variations.

## Boundary

This is not the full 11D metric variation. Shape moduli, flux quantization,
the remaining `R3F2` coefficients, `DF`/`F^2` completion, boundary terms and a
corrected black-hole solution remain open. It establishes compatibility of
one product shape, not a compactification or new physics.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_product_variation.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_product_variation.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_product_variation.py
9355d84ad73e01adb20536f5d40d3ec32228d04c4975056340affae4a4bf5085
docs/mtheory_r3f2_product_variation_protocol.json
d2e810431b7cea53011058f3053348918abaf6ac29ef245612eac410b8c163cc
data/derived/mtheory-r3f2-product-variation-v1/report.json
84227514a153b08ed0db6a222aebc69c86823df56efc847a0cb23a381e49a99d
```
