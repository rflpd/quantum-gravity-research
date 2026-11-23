# Curvature-Plus-Gradient Gauss–Bonnet Control

This batch extends the exact derivative-radion calculation to a constant-(H)
four-dimensional de Sitter flat-slicing jet:

```text
ds4^2 = -dt^2 + exp(2 H t)(dx^2+dy^2+dz^2)
G11 = exp(-7b phi(t)) ds4^2 + exp(2b phi(t)) h7
z = exp(b phi), p=dot(phi), q=ddot(phi)
```

The full 11D Christoffel, Riemann, Ricci and Gauss–Bonnet contractions are
computed symbolically at `t=0`.

## Exact density

The result is

```text
sqrt(|G|) GB11 = 3 z^7 [
    8 H^4 + 84 H^3 b p - 154 H^2 b^2 p^2 + 28 H^2 b q
  - 441 H b^3 p^3 - 252 H b^2 p q
  + 168 b^4 p^4 + 231 b^3 p^2 q
]
```

At zero radion gradient this reduces exactly to

```text
24 H^4 z^7 = z^7 GB4
```

After exact integration by parts, the boundary term is

```text
d/dt [ z^7 (36 H^3 + 84 H^2 b p - 378 H b^2 p^2 + 231 b^3 p^3) ]
```

and the surviving local terms are

```text
z^7 [24 H^4 - 1050 H^2 b^2 p^2
      + 1323 H b^3 p^3 - 1113 b^4 p^4]
```

## Decision

Curvature and radion gradients generate genuine operators beyond the isolated
`exp(7b phi) GB4` coupling. The current normalized scalar equation can remain a
leading-order control in a small-field/slow-gradient regime, but it is not the
complete nonlinear equation of this 11D toy reduction.

This is a local de Sitter-jet identity, not a Kerr reduction. It does not
establish a physical black-hole solution, a full compactification, or new
physics. Spatial gradients, internal shape modes, fluxes, and the full 11D
higher-curvature completion remain to be included.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_dynamical_gb_curvature_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_dynamical_gb_curvature_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script 0f352d15fea8243f41863ad4b6485bca3e12761bbad1842396ec47896fcb8b31
protocol 8c52a0ade5f3510113fc0a00a2fe9ea0bffc5df06b74472a353f1a5049bd6dc2
report 27f7827b3676881a1e990160dc73e452957c1490294de593e83269ce78e9fea4
```

## Next gate

Use a Ricci-flat rotating external jet rather than de Sitter, retaining the
radion gradient terms, and compare the resulting source structure with the
current Kerr scalar and metric-source conventions. Treat that as a local
operator audit, not as a global rotating solution.
