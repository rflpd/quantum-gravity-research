# R3F2 To Gauss-Bonnet Shape Match

This batch directly recomputes the partial 30-term `R^3 F^2` basis from
Hyakutake's Noether analysis
([primary source](https://arxiv.org/html/hep-th/0703154)) on the fixed
spin-`0.85` Kerr probes used by the local controls. The internal control is
`S4 x T3` with unit `S4` curvature and `F4=f vol(S4)`, `f=1`. The external
Gauss-Bonnet scalar is computed from the fixed Kerr metric.

## Result

After subtracting the internal-only baseline, the mixed basis term `B21[5]`
matches the external Kerr Gauss-Bonnet invariant:

```text
B21[5] = 48 K f^2 GB4
maximum relative replay error = 1.448543e-10
```

The error is the measured double-precision/sparse-replay tolerance, not a
claim of an exact global identity. The flat-internal branch retains only
`B21[29]` and `B21[30]`, with ratio 2 and maximum relative ratio error
`7.26e-15`.

Using arbitrary coefficients for the two independent curved-branch shapes
(`B21[5]` and `B21[29]`) plus an arbitrary constant, the deliberately
over-permissive equation

```text
7 GB4 + c5 B21[5] + c29 B21[29] + C = 0
```

fits nine probes with:

```text
c5  = -0.14583333333333032  (close to -7/48)
c29 = -1.7895370482435982e-14
C   =  9.796042660884344e-15
relative residual = 1.212001e-14
```

For comparison, the flat-internal shape plus a constant leaves a `12.44%`
relative residual. The curved internal sector therefore supplies a shape
that can reproduce the external Gauss-Bonnet source in this restricted test.

## Meaning

This changes the next question. The partial `R^3 F^2` sector is not ruled out
by external shape mismatch once internal curvature and flux are allowed. The
result points to a concrete coefficient test: determine whether the complete
supersymmetric action produces the required effective coefficient and whether
the flux, radion, shape-modulus and metric equations are solved together.

It does **not** establish that coefficient. Hyakutake's basis is partial; the
`DF`/`F^2` completion, metric variation, flux quantization, global
compactification and corrected black-hole solution remain absent. The fit is
more permissive than a physical compactification and uses a fixed Kerr probe.
No new physics or theory of quantum gravity is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_gb_shape_match.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_gb_shape_match.py --verify
```

The verified build used these SHA-256 inputs and output:

```text
scripts/mtheory_r3f2_gb_shape_match.py
7c2167ffad0e0934ade47cd675fd921c21b3762e355e0d78bdfa455f3642b129
docs/mtheory_r3f2_gb_shape_match_protocol.json
dd41794b9f1b7f0e7e968694af09cb6c50a72e6939240794f93a04dd1a6c2595
data/derived/mtheory-r3f2-gb-shape-match-v1/report.json
1841ca15ac8234f2830cc21cd27b5939ec65a72b7a9094ce9017d7464a5fe217
```
