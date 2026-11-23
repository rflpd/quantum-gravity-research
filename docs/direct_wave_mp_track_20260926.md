# Arbitrary-Precision Trajectory Reference

## Controlled Question

Which numerical trajectory agrees with high-precision integration of the same
fixed-input equations? This does not test physical parameter uncertainty.
`scripts/direct_wave_mp_track_gate.py` converts each binary float input exactly
to mpmath, including the already-derived turning-point polynomial coefficients.
It evaluates the regular derivatives in arbitrary precision and integrates
with mpmath quadrature at 40 and 60 decimal digits. No new inputs are fitted.

## Results

Four coordinates y=0.1, 1, 3, 5.5 cover early, intermediate, and late plunge.
Each has references for coordinate time, azimuth, and proper time. Maximum
absolute differences over the 12 values:

| Comparison | Maximum absolute difference |
| --- | --- |
| 40-digit versus 60-digit reference | 3.163e-38 |
| Extended-precision panel quadrature versus reference | 2.594e-14 |
| DOP853 rtol=3e-14 versus reference | 3.666e-12 |

The panel quadrature returns double-precision states, so near-rounding-level
differences are expected. This selected-point test supports that method over
the ODE dense-output trajectory for fixed inputs. It does not by itself prove
a uniform trajectory error bound or establish the full source integral error.
The previous 4001-point comparison found a larger maximum ODE discrepancy;
these four points are not a replacement for that dense comparison.

All reference decimal strings, signed errors, exact hexadecimal input floats,
and script hashes are retained in `data/derived/direct-wave-mp-track-v1/report.json`.
All four points completed; hashes independently verified; process exited zero.

## Reproduction

```sh
timeout 120s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_mp_track_gate.py
```

The script refuses to overwrite the existing output directory. No new external
data or downloads. Existing mpmath environment used; no process left running.

## Next Decision

Use the independently checked panel trajectory for subsequent bounded source
calculations. Before treating the weak coefficient as accurate at 1e-8 relative,
check sensitivity to higher-precision construction of the physical constants
and turning point, and repeat source sampling refinement with the panel track.
Do not mistake fixed-input numerical agreement for a proof of physical setup
accuracy. Then extend frequency coverage under explicit error checks.
No complete waveform, observational finding, or new physics established.
