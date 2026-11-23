# Independent Product Metric-Equation Control

The previous batches tested only the breathing-mode projection. This batch
varies the external and internal logarithmic scale factors independently:

```text
G11 = exp(2A) g4 + exp(2B) h7
```

It combines Einstein–Hilbert, toy Gauss–Bonnet, the named (R^4) product
coefficients `9216` and `80640`, and signed fixed-flux sectors.

## Independent equations

At `A=B=0`, the exact product equations are:

```text
E_A = 2R4 + 4R7 + lambda(4R4R7 + 4GB7)
      + gamma(-36864 P4 + 322560 P7) + 4q_in - 4q_ext

E_B = 7R4 + 5R7 + lambda(7GB4 + 10R4R7 + 3GB7)
      + gamma(64512 P4 - 80640 P7) - q_in + 7q_ext
```

Here `P4` and `P7` denote the reduced quartic Riemann invariants; they are not
identified with the saved Kerr Gauss–Bonnet values. Projecting with
`2a+7b=0` reproduces the radion equation:

```text
b[-9R7 + lambda(7GB4 - 4R4R7 - 11GB7)
   + gamma(193536 P4 - 1209600 P7)
   - 15q_in + 21q_ext]
```

## Point-difference obstruction

On a Ricci-flat external background with constant internal data, all constant
internal and flux terms disappear from point differences:

```text
Delta E_A = -36864 gamma Delta(P4)
Delta E_B = 7 lambda Delta(GB4) + 64512 gamma Delta(P4)
```

Therefore:

- if `gamma != 0`, the independent external metric equation requires `P4` to
  be constant across the external points;
- if `gamma == 0` but `lambda != 0`, the internal equation requires `GB4` to be
  constant;
- constant curvature, flux amplitudes, or a radion-only cancellation cannot
  hide either variation.

This is an algebraic consistency control, not a claim that the saved numerical
metric is a solution of the 11D equations.

## Decision

The simple product truncation is now rejected at both the projected radion
level and the independent external/internal scale-equation level whenever the
retained higher-curvature invariant varies. A successful compactification must
add genuinely dynamical structure: shape moduli, non-product geometry,
localized sources, additional fields, or a complete operator combination whose
field equations cancel consistently. Any such cancellation must be checked in
all field equations, not fitted point by point.

The result does not rule out M-theory or the full higher-curvature theory. It
only closes the restricted product ansatz as an explanation of the current 4D
model.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_product_eom_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_product_eom_controls.py --verify
```

Both build and replay passed with SymPy 1.12.

SHA256:

```text
script dc17f07059468e1cea4c8c3d9ea4ae08515f2222909a54903b83bf01809d08c3
protocol d0fbb64a0e2db4335f1ba75b93a227265e9150a13af7ccabe3bee38124ddd02f
report fe81d9b4a62360153be3802a6cdc96e0d0dfb1a30e0363daf58f6fd9895027c7
```

## Next gate

The remaining high-value branch is non-product structure: include at least one
shape/modulus mode or a controlled warp dependence, then repeat the independent
field equations. The (F_4)-dependent higher-derivative terms should be added
only with an explicit flux profile, because they vanish in the covariantly
constant-flux control.
