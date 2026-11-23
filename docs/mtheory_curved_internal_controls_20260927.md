# Curved-Internal Omitted-Field Control

This batch extends the flat-(T^7) breathing-mode test to a seven-dimensional
constant-curvature factor. It keeps the current scalar-Gauss–Bonnet model as a
4D phenomenological branch and tests only whether a simple product reduction
can consistently freeze the internal breathing mode.

## Reduced density

For

```text
G11 = exp(2a phi) g4 + exp(2b phi) h7
2a + 7b = 0
```

and a constant `phi`, the Einstein-Hilbert plus toy Gauss–Bonnet product
density is

```text
L = R4 + exp(-9b phi) R7
    + lambda [ exp(7b phi) GB4
               + 2 exp(-2b phi) R4 R7
               + exp(-11b phi) GB7 ]
```

The constant-radion equation at `phi=0` is therefore

```text
dL/dphi = b[-9 R7 + lambda(7 GB4 - 4 R4 R7 - 11 GB7)]
```

For a Ricci-flat external background and a seven-dimensional constant-curvature
space with `R7=42k` and `GB7=840k^2`, this becomes

```text
b[-378 k + lambda(7 GB4 - 9240 k^2)]
```

## Multi-point incompatibility

The source difference between two external points is

```text
source_i - source_j = 7 b lambda (GB4_i - GB4_j)
```

The internal curvature `k` cancels from this difference. Using the six saved
spin-`0.85` Kerr-background points, the source differences relative to point 0
for `b=lambda=1` were:

| index | `GB4_i - GB4_0` contribution to source |
|---:|---:|
| 0 | `0` |
| 864 | `5.0078928518e-1` |
| 1727 | `-1.1298126382e1` |
| 1989 | `-3.0985418075e-11` |
| 2204 | `-1.1884596355e1` |
| 2312 | `-1.1832117691e1` |

All five non-reference differences are nonzero. Consequently, no single
constant `k` can make the radion equation vanish at every sampled point when
`b lambda` is nonzero. Internal curvature can balance the source at selected
locations or in an integrated approximation, but not pointwise for this
varying external invariant.

## Decision

This is a stronger falsification of the naive scalar-only product truncation:
flat or constant-curvature internal geometry does not provide a globally
constant-radion cancellation for the toy operator on the sampled Kerr
background. It does **not** falsify M-theory, string theory, or the complete
11D higher-curvature effective action. The calculation omits fluxes, shape
moduli, localized sources, higher-derivative completion, and the full internal
Einstein equations.

The result also does not qualify the current 4D black-hole fit as an 11D
solution. It tells us exactly what a successful compactification must add:
additional dynamical fields or operators whose omitted-field equations cancel
the spatially varying source without being tuned point by point.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_curved_internal_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_curved_internal_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script ade4fdd2324276b830471d8df1799b366eea77ac50f676f41a68d3c5ed40d0ce
protocol 051d62d7c1754a0aa251df8e0e6c98040f8b7420d1288ef4b5eb8c6f8b795fd2
report 79d01232eab9add85e99fde1d0265b8afafc298ac77eff04de4f36098542f52c
```

## Next gate

Add one flux sector to the same product control and derive both the radion and
flux equations. A flux contribution may supply a potential, but it cannot be
accepted as a cancellation until its own quantization, stress tensor, and
omitted-field equation are explicit.
