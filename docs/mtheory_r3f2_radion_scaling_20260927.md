# R3F2 Radion Scaling Ledger

This batch converts the verified product reduction into a radion-scaling
ledger. Use the Einstein-frame product ansatz

```text
G11 = exp(2 a phi) g4 + exp(2 b phi) h7
2 a + 7 b = 0
```

and hold the coordinate harmonic flux class fixed,
`F4=f vol(h7)`. The latter means the orthonormal flux components scale with
the internal metric.

## Exponents

For a basis monomial with `p` external curvature factors and `q=3-p`
internal curvature factors, the reduced `R^3 F^2` density scales as

```text
exp[(9 p - 21) b phi]
```

The four possible exponents, in units of `b`, are:

| external curvature count `p` | exponent / `b` |
|---:|---:|
| 0 | -21 |
| 1 | -12 |
| 2 | -3 |
| 3 | 6 |

The mixed `B21[5]` term has `p=2` and the direct Kerr replay found
`B21[5]=48 K f^2 GB4`. Its radion source therefore contributes

```text
-144 c5 b K f^2 GB4
```

under this convention. Comparing with the existing toy Gauss-Bonnet source
`7 lambda b GB4` gives the conditional target

```text
c5 / lambda = 7 / (144 K f^2)
```

which is `7/144 = 0.04861111111111111` for unit `K` and `f`. The earlier raw
shape fit `c5=-7/48` was fitting `7 GB4+c5 B21[5]=0`; it omitted the radion
exponent and is not the action coefficient.

The flat-internal `B21[29]` and `B21[30]` terms have exponent `6b` and cubic
external curvature, so they do not share the Gauss-Bonnet source shape on the
flat branch.

## Status

This is a normalization and scaling ledger, not a coefficient determination.
The complete supersymmetric `R3F2` coefficients, `DF`/`F^2` completion,
metric variation, shape-modulus equations, flux quantization and global
compactification remain open. Different choices of flux variable change the
scaling and must be recorded explicitly.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_radion_scaling.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_radion_scaling.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_radion_scaling.py
5ef3cedc2f98ebf5301bf4f01da2c10fa87a26058cf3b46116a8efbd4c86373d
docs/mtheory_r3f2_radion_scaling_protocol.json
23e19c88bba3885f6030ca31c9d5436a71f4ef5384dbf6ce5781da767ed50079
data/derived/mtheory-r3f2-radion-scaling-v1/report.json
13aadddc499ebd84aac159d5ed26902df68f895ab10866d4fd6720f28e8fcb5f
```
