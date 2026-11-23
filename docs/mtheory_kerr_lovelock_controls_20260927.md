# Kerr Radion-Jet Lovelock-Tensor Control

This batch computes the metric variation of the 11D Gauss–Bonnet term directly
through its Lovelock tensor on the same local Kerr-plus-(T^7) jets:

```text
H_AB = 2(R R_AB - 2 R_AC R^C_B - 2 R^CD R_ACBD
         + R_A^CDE R_BCDE) - 1/2 G_AB GB11
```

The calculation uses the saved spin-`0.85` scalar first/second jets at nine
exterior points and the normalization controls `b=0`, `0.1`, `1/sqrt(63)` and
`1`.

## Controls

With zero scalar jets, the external 4D Lovelock block vanishes as expected for
the four-dimensional topological Gauss–Bonnet term. The largest external mixed
block norm over nine points is `9.14e-16`. The internal block does not vanish:
at zero jets its trace is `-7*GB4/2`, the omitted-field source already detected
by the radion tests.

With the saved scalar jets, the external Lovelock block is nonzero at every
point. Maximum external mixed-block 2-norms are:

| `b` control | maximum norm |
|---:|---:|
| 0 | `9.14e-16` |
| 0.1 | `3.9912` |
| `1/sqrt(63)` | `5.9818` |
| 1 | `766.9245` |

These are raw local tensor norms, not invariant error bars or physical
couplings. The `b` values are normalization controls and the scalar jets are
reused rather than solved in 11D.

## Decision

This closes the metric-variation loophole for the restricted pure-GB operator:
the dynamical scalar jet does not merely alter the reduced scalar equation; it
also activates a direct external metric source, while the internal omitted
equation remains sourced. The result is exactly the type of backreaction that
must be included before claiming an 11D origin for the current 4D model.

It is not the full 11D theory. Einstein–Hilbert, the named (R^4) completion,
flux terms, shape modes and their combined field equations are still absent.
No rotating 11D solution, observational deviation or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_lovelock_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_lovelock_controls.py --verify
```

Both build and replay passed with NumPy 1.26.4.

SHA256:

```text
script 3f937f13daef6225914c0823ea815c94a8701ee967ef4aabd79fe8e8950c31eb
protocol 6cb854735c348977db5fbd69a50a620c31619625793df6dda9e4a9d5a6c62457
report 4d177e301214b05fa50e469c6dd8af8f4b1362c8211c34c015ae900fc61ddf0d
```

## Next gate

Combine this Lovelock metric source with the 11D Einstein–Hilbert and flux
stress contributions in the same local jet, then test whether any specified
normalization and flux profile can satisfy both external and internal equations
without pointwise tuning.
