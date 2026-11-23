# 11D Curvature-Operator Control

This batch tests the operator-level link between compactification and the
current scalar-Gauss-Bonnet model. It is an exact product-geometry control,
not a full M-theory reduction.

## Setup

Use a 4D external space and a 7D internal space with constant breathing field
phi:

```text
G11 = exp(2a phi) g4 + exp(2b phi) h7
2a + 7b = 0       (4D Einstein-frame condition)
```

For a toy higher-curvature Gauss-Bonnet density, product curvature gives:

```text
sqrt(G) GB11 -> exp(7b phi) GB4
  + 2 exp(-2b phi) R4 R7
  + exp(-11b phi) GB7
```

For a flat internal T7, `R7=GB7=0`, and expansion around phi=0 gives

```text
exp(7b phi) GB4 = GB4 + 7b phi GB4 + O(phi^2)
```

So a radion can produce a scalar-times-four-dimensional-Gauss-Bonnet term at
linear order. But the coefficient depends on the warp/radion normalization,
and a curved internal space adds radion-dependent `R4` and potential-like
terms. Derivative radion terms and shape moduli have not been reduced here.

For constant-curvature K7, the control uses `R7=42 k` and `GB7=840 k^2`.

## Decision

This supports a precise statement: the current operator is compatible with a
possible compactification mechanism, but is not uniquely selected by “11
dimensions.” A genuine match must specify the internal geometry, canonical
scalar normalization, fluxes, field redefinitions, boundary terms and omitted
field equations. The actual higher-derivative 11D theory also contains
eight-derivative structures such as `R^4`; the toy Gauss-Bonnet reduction does
not identify that completion.

The current scalar-Gauss-Bonnet black-hole computation remains a phenomenological
4D branch. No compactification has yet justified reusing its fitted source or
horizon quantities as M-theory predictions.

## Verification

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/mtheory_curvature_operator_controls.py --verify
```

Build and replay passed with SymPy1.12. SHA256:

```text
script eb488019817408fac279eb114adb645e2ced031df32453cfa989843458fd2e03
protocol 453042d502d7de99814ea2876776e7d0e31147da4f28921acc36c1578a97d753
report cfabb43c15f85b1943a757dacee6b6a9e8730898132450bc04233e86ec245834
```

## Next Gate

The zero-flux flat and constant-curvature product omitted-field controls are
now complete. Both obstruct a globally frozen radion for the toy operator on a
varying Kerr invariant. Add flux one ingredient at a time, deriving its own
equation and stress tensor before treating it as a possible cancellation.
