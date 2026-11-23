# Derivative-Radion Gauss–Bonnet Control

The previous dynamical-radion batch matched only the zero-gradient external
term `lambda exp(7b phi) GB4`. This batch computes the full 11D Gauss–Bonnet
invariant for a restricted but exact local jet:

```text
G11 = diag(-z^-7, z^-7, z^-7, z^-7, z^2, ..., z^2)
z = exp(b phi(t))
p = dot(phi), q = ddot(phi)
```

This is the Einstein-frame `4+7` flat product with a time-dependent breathing
mode. All Christoffel, Riemann, Ricci and scalar contractions are evaluated
symbolically in 11 dimensions.

## Exact result

The invariant and density are:

```text
GB11 = 63 b^3 p^2 z^14 (8 b p^2 + 11 q)
sqrt(|G|) GB11 = 63 b^3 z^7 p^2 (8 b p^2 + 11 q)
```

The density decomposes exactly as

```text
sqrt(|G|) GB11
  = d/dt [231 b^3 z^7 p^3]
    - 1113 b^4 z^7 p^4
```

The second term survives integration by parts, so derivative-radion
self-interactions are not all boundary artifacts.

## Decision

The zero-gradient scalar-curvature coupling is therefore an incomplete
nonlinear reduction. A dynamical radion contains at least a quartic first-
derivative interaction in this flat control. The current normalized equation
`box(theta)+GB4=0` can still be a valid leading-order/small-field control, but
it cannot be treated as the complete 11D-derived scalar equation without
checking the derivative terms, external curvature, fluxes and the full operator
completion.

This is not a contradiction of the existing leading-order Kerr scalar solve:
the omitted term is higher order in the radion gradient and the present solve
uses a prescribed leading scalar sector. It is a constraint on any claim of a
full nonlinear compactification origin.

No Kerr metric, physical rotating solution, or new-physics discovery is
established by this flat-product calculation.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_dynamical_gb_derivative_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_dynamical_gb_derivative_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script cc43f1c20d52605267d1164b81802db77ca6d0ca8cd37efb56b674db408e6f0f
protocol 5165255204bd87c3a72bbd353a88ca80ddb6d83de2b476a5cc04b6fad36db4cb
report 027417044c9eb855315f728e6917936c13dc71e8b9688f4579db27dc0e287172
```

## Next gate

Add a nonzero external curvature sector to the same local jet and determine
which derivative terms multiply `R4`, `GB4`, and mixed curvature tensors. Then
compare the resulting metric variation with the current source convention.
