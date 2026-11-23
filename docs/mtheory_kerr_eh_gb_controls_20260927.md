# No-Flux Einstein-plus-Gauss–Bonnet Kerr-Jet Control

This batch combines the 11D Einstein tensor and the pure Gauss–Bonnet Lovelock
tensor on the same warped Kerr scalar jets. It tests the necessary local trace
equations

```text
E_AB + lambda H_AB = 0
E_AB = R_AB - 1/2 G_AB R
```

The external and internal block traces are evaluated at nine spin-`0.85`
points for `b=0.1`, `b=1/sqrt(63)`, and `b=1`.

## Compatibility test

At each point, solve the external trace for the coefficient that would be
required locally:

```text
lambda_ext = -tr_ext(E) / tr_ext(H)
```

Do the same for the internal trace. In the canonical `b=1/sqrt(63)` control:

| equation | minimum required lambda | maximum required lambda |
|---|---:|---:|
| external trace | `-9.0630` | `16.3484` |
| internal trace | `0.7280` | `2.1357` |

Using the external value at each point leaves a maximum internal-trace residual
of `4.7503`. The required external value itself varies across radius and angle,
so it cannot be one constant coupling. The `b=0.1` and `b=1` controls show the
same incompatibility pattern.

## Decision

The restricted no-flux warped Kerr jet cannot satisfy even the necessary
external and internal trace equations with one constant Gauss–Bonnet
coefficient. This closes another simple explanation of the current 4D scalar
profile.

It does **not** rule out the full 11D theory. The test omits flux stress,
shape modes, localized sources, the named (R^4) completion, derivative form
sectors, and the full scalar/tensor equations. The scalar jets are reused
controls rather than a higher-dimensional solution, and no physical coupling
was fitted.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_eh_gb_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_eh_gb_controls.py --verify
```

Both build and replay passed with NumPy 1.26.4.

SHA256:

```text
script 01db1d0d944cb9daeaeca3064894567f186e1b67b85f65d955f774b6f2d4d586
protocol 3cd0097e0893997b0124958e6ae29b11572f53fc990958343a3933c8269e63da
report 939bff62bd9557b650e6239d3ec531a5e415c29974390c69f982f54d74c7f49a
```

## Next gate

Add an explicitly specified flux stress tensor to the same local trace system,
then test whether a constant flux amplitude can repair both traces without
pointwise tuning. Keep the full (R^4) and shape-mode branches separate.
