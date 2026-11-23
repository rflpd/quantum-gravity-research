# Corrected Exterior Source Control

## Result

Fresh ISEM exterior data at3360nodes, omega+/-0.5 and N32/48, pass all original
1e-6 component checks with the consistently rebuilt trajectory. Every case's
incidence amplitude and eigenvalue exactly match the corresponding corrected
startup run. No model parameters or phase offsets were fitted. The prior
startup batch and this exterior batch both made concrete progress.

## Reuse and independence

All four radial jobs are fresh. They use the pinned explicit-control direct
ISEM route, with no selector, fallback or warnings, bounded to180seconds per
job. All completed normally.

The local radial and reduced-source values are reused only after verifying
their provenance and exact equality of binary64 radii, weights and orders.
Their physical a,E,L and angular inputs remain unchanged. Trajectory, Jacobian
and startup window are reassembled from the checked consistent dense track.
Local Wronskian equality with the corrected startup path is explicitly checked.

The comparison freshly computes the unreduced source at60digits from new
independent ISEM radial data. Both paths share the previously cross-checked
trajectory/Jacobian. That sharing is disclosed and is not counted as a new
independent trajectory validation. The late window is1 over this exterior
interval, so only the startup window enters. No old arrays were overwritten.

## Measurements

Largest relative discrepancies across four cases:

| Quantity | Discrepancy |
| --- | ---: |
| Radial derivative | 6.193e-13 |
| Unreduced/reduced source | 3.675e-13 |
| Pointwise integrand | 2.527e-10 |
| Integral | 2.524e-10 |
| Independent quadrature change | 4.968e-14 |
| Local quadrature change | 1.469e-13 |

The normalization difference continues to dominate the positive-frequency
integral difference. This is coherent across startup and exterior; independent
normalization was not adjusted to the local result.

N48 independent fine integrals:

```text
omega +0.5: -0.23812740110704192 - 0.5544828891024881 i
omega -0.5:  0.034954798032179   + 0.02710064040121958 i
```

These are individual segment results, not a cancellation-aware complete signal.
The old phase-attribution and failed aggregate reports remain intact. A passing
component gate does not by itself supersede that failed aggregate.

## Reproduction and next batch

```bash
.venv/bin/python scripts/direct_wave_consistent_exterior_run.py
.venv/bin/python scripts/direct_wave_consistent_exterior_local.py
.venv/bin/python scripts/direct_wave_consistent_exterior_compare.py
```

The runner uses `scripts/direct_wave_consistent_exterior_radial.jl`. Output
directories `direct-wave-consistent-exterior-{radial,local,comparison}-v1` refuse
overwrite and record hashes. All processes are terminal.

Next recompute near-horizon and tail source integrals on the consistent track.
The previous near-horizon radial calls used rounded radii, so fresh explicit-gap
calls are preferable to treating them as identical-coordinate samples. Tail
radial reuse must verify exact gaps, same physical parameters and matching
incidence amplitudes. Reassemble both local and unreduced sources under the
corrected common origin, then aggregate separately at N32/N48. Keep component,
total and resolution checks distinct, and retain the original failed total.
No new physics or full-waveform validation is established.
