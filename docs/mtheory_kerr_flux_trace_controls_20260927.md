# Constant-Flux Repair Control

This batch extends the local no-flux Einstein-plus-Gauss–Bonnet trace system
with two explicit product 4-form stress controls:

```text
external F0123 Freund-Rubin-type amplitude Q_ext
internal F4567 amplitude Q_int
```

The amplitudes are treated as signed unknowns, which is more permissive than
requiring them to be positive flux squares. Their block-trace contributions
are:

```text
external trace: -2 Q_ext - 2 Q_int
internal trace:  (7/2) Q_ext + (1/2) Q_int
```

For each normalization control, fit one constant `lambda`, `Q_ext`, and
`Q_int` simultaneously to both traces at all nine Kerr-jet points.

## Results

| `b` | relative least-squares residual | maximum residual |
|---:|---:|---:|
| 0.1 | 0.5937 | 1.6417 |
| `1/sqrt(63)` | 0.6987 | 2.4616 |
| 1 | 0.7582 | 37.4142 |

The design matrix has rank 3 in every case. Even with signed amplitudes, the
constant-flux ansatz cannot repair the spatially varying external/internal
trace requirements. The canonical control retains a 69.9% relative residual.

## Decision

This rejects the simplest constant-flux repair of the warped Kerr jet. It is
not a no-go theorem for M-theory or flux compactifications: explicit harmonic
profiles, flux quantization, flux backreaction, shape modes, localized sources,
the full (R^4) completion and all tensor equations remain absent.

No physical coupling or flux was fitted to data, and no black-hole solution is
claimed.

## Reproducibility

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_flux_trace_controls.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  python3 scripts/mtheory_kerr_flux_trace_controls.py --verify
```

Both build and replay passed with NumPy 1.26.4.

SHA256:

```text
script 52cef11dafa09cb66187d7e1d03a8a32672a9c36ece0fb8f925ca7837353a83e
protocol e69e1a716b1f430d660fe0682b2946590fed8b916f848075d5d524bf146a9b6e
report e6dadb53cb4a7a2ba65821dba06fa430823153648d64ff6d67b47f7c448bf78c
```

## Next gate

Move from constant product flux to one explicit spatially varying harmonic
profile, derive its Maxwell/Bianchi equation and stress tensor, and rerun the
same trace plus full-block controls. Do not tune a profile point by point.
