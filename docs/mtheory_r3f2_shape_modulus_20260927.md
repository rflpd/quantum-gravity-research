# R3F2 Shape-Modulus Gate

The curved-internal `B21[5]` term can match the external Gauss-Bonnet shape,
but a scalar-only compactification must also satisfy the omitted internal shape
equations. This batch tests a volume-preserving deformation:

```text
S4 scale = exp(2 chi)
T3 scale = exp(-8 chi/3)
```

so the internal volume is unchanged and the external `GB4` density has zero
shape derivative. With fixed coordinate flux, the relevant partial-basis
exponents are:

```text
GB4      : 0
B21[5]   : -10
B21[29] : -8
```

The radion gate fixes `c5/lambda=7/144` for unit curvature and flux. The
resulting shape-modulus source from `B21[5]` was fitted, deliberately
over-permissively, with `B21[29]`/`B21[30]` and an arbitrary constant across the
nine Kerr probes.

## Result

```text
best-fit c29       = 0.4828767752591502
best-fit constant  = 0.706975630544738
relative residual  = 0.124403243975004
maximum residual   = 2.406647747815942
```

The exact cancellation gate fails. The partial basis therefore cannot make the
radion-matched rescue into a self-contained scalar-only truncation on this
`S4 x T3` control. Additional completion sectors or omitted fields must
contribute shape-dependent terms.

## Interpretation

This is a useful falsification of one restricted rescue, not a falsification of
M-theory. The full 27-modulus system, `DF`/`F^2` completion, `R4` sectors,
flux backreaction, metric variation and global compactification remain open.
No physical coefficient, black-hole solution or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_shape_modulus_gate.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_shape_modulus_gate.py --verify
```

Verified hashes:

```text
scripts/mtheory_r3f2_shape_modulus_gate.py
a51e35c9e489bbd68adc82c76538a8cc762d6c32946d84f7bef89172b1e2f30c
docs/mtheory_r3f2_shape_modulus_protocol.json
c6b1b6327f94b4d8c1520d3fa3511ed5d948e1be0e2a629bd7edabfba71ec8eb
data/derived/mtheory-r3f2-shape-modulus-v1/report.json
7a41d1ec475e54f2cb8c1d50a7c0ed5465f03ee6308dc79568985837b8386f4b
```
