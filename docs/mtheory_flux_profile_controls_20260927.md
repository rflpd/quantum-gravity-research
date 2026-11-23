# Spatially Varying Flux Control on Flat T7

The constant-flux trace repair failed, so this batch tests whether an arbitrary
spatially varying internal 4-form could be used instead. The answer is sharply
constrained by the source-free equations:

```text
dF4 = 0
d(*7 F4) = 0
```

For every 4-form Fourier mode with nonzero wavevector `k`, the flat-torus
exterior-algebra identity is:

```text
|k wedge F|^2 + |i_k F|^2 = |k|^2 |F|^2
```

The control verifies this on all 35 basis 4-forms of T7 for `k=e0`.
Therefore a nonzero Fourier mode cannot satisfy both Bianchi and source-free
Maxwell equations. The only source-free harmonic modes in this flat control are
the constant ones.

## Explicit Profile Controls

For `F=f(y) dy0^dy1^dy2^dy3`:

```text
f(y0)=f0+f1 sin(k y0): dF=0, d(*F)=f1 k cos(k y0)
f(y4)=f0+f1 sin(k y4): dF=f1 k cos(k y4), d(*F)=0
```

Each nonconstant profile violates one source-free equation. The constant
profile passes both.

## Decision

A spatially varying flux cannot be inserted as a free tuning function on flat
T7. To pursue that repair, the model must explicitly add nontrivial geometry,
localized source currents, boundary conditions, or coupled form components and
then solve their equations together. This closes the simplest constant-flux
and arbitrary-profile rescue routes without making a no-go claim about general
flux compactifications.

No flux profile was fitted to the Kerr trace residuals. No black-hole solution
or new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_profile_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_flux_profile_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script 4ea65b6aa302d6b2a06e96ec6fd000926ead346e6910c5a133df6aad8a9edf53
protocol c8480bdaea4b0f274d8ac58e2a9d9aef1c94db3ea723136ebf21179f0df49b95
report 9b57bfc5648c934c40a117fe7bea11b66efab1a951121d1eb9e9841aa77c6599
```

## Next Gate

Choose one explicit non-flat internal geometry or localized source model, write
its metric/form equations, and rerun the combined EH, GB, flux and omitted-field
checks. Keep the flat-T7 obstruction as the baseline control.
