# Fixed-Flux Omitted-Field Control

This batch adds two restricted four-form sectors to the product radion test:
an internal closed/co-closed 4-form and an external Freund–Rubin-type 4-form.
The amplitudes are kept symbolic and signed, so no Lorentzian sign convention
is hidden in the cancellation test.

## Scaling

For fixed coordinate flux components, the 11D flux density scales as

```text
internal 4-form: q_in  exp((4a-b) phi)  -> q_in  exp(-15b phi)
external 4-form: q_ext exp((-4a+7b) phi) -> q_ext exp(21b phi)
```

after imposing the four-dimensional Einstein-frame condition `2a+7b=0`.
Here `q_in` and `q_ext` are signed reduced Lagrangian densities at `phi=0`.

Added to the curved-product control, the constant-radion source is

```text
b[-9 R7 + lambda(7 GB4 - 4 R4 R7 - 11 GB7)
   - 15 q_in + 21 q_ext]
```

For Ricci-flat external geometry and `R7=42k`, `GB7=840k^2`, this becomes

```text
b[-378 k + lambda(7 GB4 - 9240 k^2)
   - 15 q_in + 21 q_ext]
```

## Multi-point control

Any constant values of `k`, `q_in`, and `q_ext` disappear from pairwise source
differences:

```text
source_i - source_j = 7 b lambda (GB4_i - GB4_j)
```

Relative to saved point 0, the `b=lambda=1` source differences were:

| index | source difference |
|---:|---:|
| 0 | `0` |
| 864 | `5.0078928518e-1` |
| 1727 | `-1.1298126382e1` |
| 1989 | `-3.0985418075e-11` |
| 2204 | `-1.1884596355e1` |
| 2312 | `-1.1832117691e1` |

Thus constant flux energy can change the background balance or help stabilize a
radion at an integrated level, but it cannot cancel the varying external
Gauss–Bonnet source pointwise on these samples.

## Decision and limitations

Under this product and fixed-flux control, adding flux does not rescue the
globally frozen scalar-only truncation. This is not a no-go theorem for flux
compactifications: the calculation does not construct explicit harmonic forms,
flux quantization, localized sources, backreaction, shape moduli, or the full
11D field equations. It is a falsification of one proposed cancellation
mechanism under clearly stated assumptions.

The 4D numerical model remains phenomenological and no flux parameter has been
fit to its data.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script f9547f39e28928a9427a87671096c9905f1fee4c41fab7088a1e9841410e364e
protocol f853eec34102eb52ade1930068b4e23c51ace1ab81fed636df498d7e0fc7b302
report 09ec00a93a4a350aa8c4021f1cd6725aea2a065ca5a2683631616d431a6c5b53
```

## Next gate

Replace the toy Gauss–Bonnet term with an explicitly specified higher-
derivative invariant from the 11D effective action, then repeat the omitted
radion and internal-field equations. The operator must be stated before any
coefficient matching or cancellation is attempted.
