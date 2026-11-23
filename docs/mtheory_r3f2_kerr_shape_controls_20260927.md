# Lorentzian R3F2 Kerr Shape Inventory

This batch evaluates the 30-term partial `R^3 F^2` basis listed by Hyakutake
on a fixed Kerr exterior with internal harmonic four-form flux:

<https://arxiv.org/abs/hep-th/0703154>

The external Kerr Riemann tensor is transformed to a local orthonormal frame.
The contractions are then performed with sparse tensor support and a diagonal
Lorentzian inverse metric. The controls use spin `a=0.85` and nine saved
exterior probes. No coefficient is fitted.

## Result

With flat internal geometry (`Kerr x T7`), only two published basis entries
survive:

```text
B21[29], B21[30]
```

Their values are one shape everywhere on the nine probes:

```text
B21[29] / B21[30] = 2
maximum relative proportionality error = 1e-14 (canonicalized diagnostic)
shape rank = 1
```

With `S4 x T3` and unit internal curvature, subtracting the internal-only
baseline leaves a second independent external shape:

```text
curved external shape rank = 2
new mixed direction = B21[5] together with B21[29] and B21[30]
```

At the first probe, the nonzero baseline-subtracted entries are

```text
B21[5]  = 50.453770844468
B21[29] =  6.412658616118
B21[30] =  3.206329308059
```

The exact Euclidean product cross-check reproduces the prior reduction:
`B21[29]=1152`, `B21[30]=576` for the flat-internal control, and the full
curved product values match the published-basis transcription batch.

## Meaning

This is a shape-space result. It says that the current partial basis has only
one Kerr curvature-cubed direction for flat internal flux, while internal
curvature can add one mixed direction in this product control. It does not
show that the correction exists in the complete theory, select its coefficient,
or construct a corrected black-hole solution.

The source calculation remains incomplete: the supersymmetric coefficient
completion, `DF`/`F^2` sectors, metric variation, Chern-Simons terms, flux
quantization, and global compactification are not available in this batch.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_kerr_shape_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_kerr_shape_controls.py --verify
```

The verified build used these SHA-256 inputs and output:

```text
scripts/mtheory_r3f2_kerr_shape_controls.py
8c882a2f53afd67564eef046fe8b89df34b1241f2945169415f7c788cd721cfb
docs/mtheory_r3f2_kerr_shape_protocol.json
66b41f573592b4e952f0dc3dbd0bbd272611937b4c518b980e9b50a00e398bc1
data/derived/mtheory-r3f2-kerr-shapes-v1/report.json
d32ed625c82a4310ed16e5b353097ebf1b76c51b3f168893a0c8588e7afebb7d
```
