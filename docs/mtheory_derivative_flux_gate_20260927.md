# Derivative-Flux Sector Gate

On the curved harmonic branch

```text
internal = S4_K x T3
F4 = f vol(S4), f constant
```

the Levi-Civita volume forms are parallel, so

```text
DF4 = 0, dF4 = 0, d(*7 F4) = 0.
```

Consequently, the known derivative-flux sectors `(DF)^2 R^2` and `(DF)^4`
vanish identically on this branch. They cannot repair the curved harmonic-flux
trace result. This does not determine the no-derivative `R3 F2` terms; those
remain a literature/derivation gate. The earlier sinusoidal source profile has
`DF4 != 0` and is a separate, source-supported branch.

Deser and Seminara explicitly display ten linearized `R^2 F^2` combinations,
but also state that the curvature and four-form are on their linearized mass
shells and that the form-graviton covariantization is unresolved:
<https://arxiv.org/abs/hep-th/0506073>. The local zero test therefore uses
that work as provenance, not as a nonlinear action.

No coefficients were guessed and no new physics is claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_derivative_flux_gate.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_derivative_flux_gate.py --verify
```

Build, replay, and an independent JSON check passed.

SHA256:

```text
script ee25b35fb50ef1cd0917db78a2fb88a62502663bdc33080dc57e52566c521e60
protocol 3fa21df51be8c9cade93fdfd2b19d0e464563d6e408aa49f69e277353331b256
report feec40c5aa827674dfd8e563ba13e861e9aa84acd77004ad7aafa2f5eccc8617
```
