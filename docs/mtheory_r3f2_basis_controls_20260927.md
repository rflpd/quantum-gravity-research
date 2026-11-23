# Sparse R3F2 Basis Reduction

Hyakutake's partial Noether analysis lists 30 independent bosonic terms
`B21[1]` through `B21[30]` of schematic type `R^3 F^2`:

<https://arxiv.org/abs/hep-th/0703154>

This batch transcribes those contractions and evaluates them exactly with
sparse support on the Euclidean product

```text
M4(X) x S4(Y) x T3
F4 = f vol(S4)
```

Repeated local-frame labels are contracted with the Euclidean metric. The
controls `(X,Y)=(1,0)`, `(0,1)`, `(1,1)`, `(1,-1)`, and `(2,3)` recover
the complete homogeneous cubic polynomial in `X,Y` without numerical
quadrature or an expensive dense tensor contraction.

## Exact Reduction

For the external-curvature-only control `(X,Y)=(1,0)`, 28 of the 30 terms
vanish. The only external terms are:

```text
B21[29] = 1152 X^3 f^2
B21[30] =  576 X^3 f^2
```

They therefore provide one external shape on the flat-internal product. When
the `S4` curvature is nonzero, one mixed term appears:

```text
B21[5] = 1152 X^2 Y f^2
```

The full sparse result is homogeneous cubic: the `(1,1)`, `(1,-1)`, and
`(2,3)` controls reconstruct `a X^3+b X^2Y+c XY^2+d Y^3` term by term. Here
`c=0` for every basis term; the curved product therefore has two external
shapes, `X^3` and `X^2Y`.

## Meaning

This is a genuine reduction of the published partial basis, not a fitted
coefficient. It says exactly which external curvature monomials are available
to this simple harmonic product. It does **not** evaluate Kerr curvature,
determine the missing coefficients, or vary the action with respect to the
metric.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_basis_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_r3f2_basis_controls.py --verify
```

The verified build used these SHA-256 inputs and output:

```text
scripts/mtheory_r3f2_basis_controls.py
27b12d62c0ad1b38d85c769b19dc52688e1486dc2dc26d4114e91b658dde6b4d
docs/mtheory_r3f2_basis_protocol.json
4b324bbd73df60d4566d7b25772c0a67fe3adb6b989c933f221f19aa26a16005
data/derived/mtheory-r3f2-basis-controls-v1/report.json
a6c65489a48787fba504fdbdd60b16698d015a772153e449e37bd3d897f86808
```
