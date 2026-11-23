# 11D Omitted-Field Control: Breathing Mode

This batch tests whether the simplest scalar-only reduction can consistently
keep the seven-dimensional breathing mode constant while retaining a toy
four-dimensional Gauss–Bonnet correction.

## Controlled setup

Use the product ansatz

```text
G11 = exp(2a phi) g4 + exp(2b phi) h7
2a + 7b = 0
```

The second relation is the four-dimensional Einstein-frame condition. For a
flat internal T7 and constant `phi`, the two-derivative Einstein-Hilbert
density is independent of `phi`:

```text
sqrt(G) R11 -> exp((2a+7b) phi) R4
d/dphi |phi=0 = 0
```

The toy curvature operator instead reduces as

```text
sqrt(G) GB11 -> exp(7b phi) GB4
d/dphi |phi=0 = 7b GB4
```

Therefore a constant breathing mode is inconsistent wherever the toy
coefficient `lambda` and `GB4` are nonzero, unless another retained or omitted
term cancels the source.

## Kerr-background diagnostic

The existing spin `a=0.85` Kerr-background expression was evaluated at six
saved points from the paired physical design. All six values are nonzero:

| index | `r` | `GB4` | source divided by `b*lambda` |
|---:|---:|---:|---:|
| 0 | 148.7751216605 | `4.4264882964e-12` | `3.0985418075e-11` |
| 864 | 2.9586956824 | `7.154132646e-2` | `5.0078928521e-1` |
| 1727 | 1.5426135309 | `-1.6140180546` | `-1.1298126382e1` |
| 1989 | 15267.8268764264 | `3.7894647941e-24` | `2.6526253559e-23` |
| 2204 | 1.5269353812 | `-1.6977994792` | `-1.1884596355e1` |
| 2312 | 1.5283109986 | `-1.6903025273` | `-1.1832117694e1` |

The sign change is consistent with the angular/radial structure of the Kerr
invariant. It is a source diagnostic only, not evidence that the current
phenomenological metric is a solution of an 11D theory.

## Decision

This falsifies the naive statement that the scalar-Gauss–Bonnet model follows
from a flat-T7 reduction with a frozen breathing mode. It does **not** falsify
M-theory, string theory, or the full 11D eight-derivative completion. The toy
Gauss–Bonnet operator is not the actual 11D `R^4` combination, and a controlled
compactification may include internal curvature, fluxes, stabilized moduli,
additional fields, field redefinitions, or cancellations between operators.

The 4D numerical branch remains phenomenological. No fitted coupling or
horizon quantity is promoted to an 11D prediction by this test.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_omitted_field_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_omitted_field_controls.py --verify
```

Both build and replay passed with SymPy 1.12 and 32-worker-compatible BLAS
settings (the calculation itself is small; no parallelism is needed).

SHA256:

```text
script ab1adc509d5ab10f2f04d0a101f8794efd529de7add5e14c3a8815228e0772dc
protocol b04d9a115d47a7cd93f4ad7b7ca40d4f08ff078b93ce0db2a243a8acc37b71ae
report 1317ffe870ead810947e062ef7d1b7f3c32953e779abfdb0b154ff684b0cb5ed
```

## Next gate

Repeat the omitted-field equation test with one ingredient at a time: internal
curvature, a flux sector, and then the complete higher-curvature operator
available in the chosen 11D effective theory. Keep the flat-T7 toy result as a
falsification control; do not tune a cancellation until every contributing
field equation and boundary term is explicit.
