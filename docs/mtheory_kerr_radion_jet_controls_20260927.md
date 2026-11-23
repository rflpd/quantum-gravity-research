# Kerr Radion-Jet Gauss–Bonnet Audit

This batch evaluates the exact 11D warped-product Gauss–Bonnet density locally
on the existing spin-`0.85` Kerr background and the saved leading scalar field.
It is an operator audit, not a rotating 11D solution.

## Construction

At each of nine exterior points, use the 4D Kerr metric and its first/second
coordinate derivatives, add a flat (T^7), impose the Einstein-frame warp
relation `a=-7b/2`, set `phi=0` at the point, and retain the saved scalar's
first and second jets. The control evaluates the full 11D Christoffel,
Riemann, Ricci and Gauss–Bonnet contractions.

The zero-jet branch must reproduce the known Kerr invariant. It does: every
zero-jet error is below `1.6e-15` in the sampled set (outer points are smaller
than `1e-18`). This validates the block-product embedding and contraction path.

## Derivative correction

With `b=1`, the derivative correction is nonzero at all nine points. Because
`b` is a normalization parameter, the report also evaluates `b=0.1` and the
canonical control `b=1/sqrt(63)`:

| `r/r_plus` | `u` | relative correction at `b=0.1` | at `b=1/sqrt(63)` | at `b=1` |
|---:|---:|---:|---:|---:|
| 1.2 | 0.2 | 0.1021 | 0.1331 | 67.52 |
| 2.0 | -0.6 | 0.01233 | 0.02051 | 3.539 |
| 5.0 | 0.7 | `7.260e-5` | `1.172e-4` | 0.01181 |
| 1.35 | -0.2 | 0.04001 | 0.08460 | 58.62 |
| 2.5 | 0.6 | 0.003595 | 0.005942 | 0.9241 |
| 4.0 | -0.7 | `2.559e-4` | `4.154e-4` | 0.04701 |
| 1.6 | 0.45 | 0.06485 | 0.1093 | 22.41 |
| 3.0 | -0.35 | 0.001843 | 0.003022 | 0.4124 |
| 6.0 | 0.15 | `2.855e-5` | `4.595e-5` | 0.004276 |

The relative correction is defined against `1+abs(Kerr GB4)` and is only a
local diagnostic. The canonical column is not a fitted physical choice: the
mapping between the current normalized scalar and a compactification modulus
still contains `lambda` and field-normalization conventions.

## Decision

The saved Kerr scalar jets activate the derivative-radion terms established by
the exact flat and de Sitter controls. Therefore the isolated
`theta*GB4` leading equation is not the full nonlinear 11D toy reduction. It
may remain a controlled leading-order model when the omitted terms are
parametrically small, but that must be demonstrated in a specified
normalization and expansion, not assumed from the scalar equation alone.

This does not establish an observational effect, a new black-hole solution, or
new physics. No metric coefficients were changed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_radion_jet_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_radion_jet_controls.py --verify
```

Both build and replay passed with NumPy 1.26.4. The report hashes the saved
scalar input and the existing Kerr-source implementation.

SHA256:

```text
script 8d10436daa64cf824f7b1c21bf3b088c7ce650d28b7543cb12614707bb7b49a6
protocol 77c2844f8c1fbb7bc3baca06fe92d219549ded6daf6af08d1c6b4589fbd67244
report 3bdf8fdece4b13048a6f9bf221f0dffdaaab2508fbe3f15aa6378bd79e9ec2ff
```

## Next gate

Derive the corresponding metric variation of the derivative-radion operators,
then compare it with the existing `S_G` source convention at the same local
Kerr points. Keep the test local and linearized; do not fit or promote a
rotating metric until the full reduced action is specified.
