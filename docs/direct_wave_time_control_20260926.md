# Independent filter control and resolution inputs

Date: 2026-09-26. Previous goal turn: no progress (requested status explanation
only). This batch revalidated the completed numerical control, ran its tests,
and acquired the prespecified resolution comparison inputs. No discovery.

## Independent numerical implementation

`scripts/direct_wave_time_control.py` implements the anti-causal convolution
for each pole omega=a-i*gamma:

    I(t) = integral[t,T] exp[-(gamma-i*a)*(s-t)] x(s) ds
    y(t) = x(t) - 2*gamma*I(t)

The recurrence integrates piecewise-linear samples exactly, working backwards
from zero terminal integral. Ten stages use the same frozen poles as the FFT
comparison. Inputs and their SHA256 checks, spline, time origin, end140,
taper40, padding819.2, and early interval[-20,-10) are held fixed.

Existing results: `data/derived/direct-wave-time-control-v1/report.json`.
Four sampling steps per simulation: 0.1, 0.05, 0.025, 0.0125.
Relative early-window waveform differences decrease by about fourfold with
each halving. At the finest step:

| Simulation | Relative waveform difference | Time-domain frequency / 2Omega_H | FFT frequency / 2Omega_H |
| --- | --- | --- | --- |
| 0305 | 4.62152e-5 | 1.01843340 | 1.01844556 |
| 0178 | 5.81622e-5 | 0.72852846 | 0.72853627 |

Both differences are below 0.006%. These are waveform norm differences, not
parameter uncertainties. Frequency values are time medians, not confidence
intervals. Agreement disfavors an FFT implementation/convention explanation
of the high-spin frequency ratio; it does not establish horizon inference.
Inputs, QNM spectrum, spline, decoder and physical assumptions are shared.

Revalidated tests:

    .tools/direct-wave/bin/python -m unittest tests.test_direct_wave_time_control

Two tests passed: recurrence versus direct quadrature of the piecewise-linear
input at four indices (absolute agreement to 11 decimal places), and zero
input. The immutable completed production output was not overwritten.

## Resolution acquisition

`scripts/direct_wave_resolution_acquire.py` selects only the next-lower levels
in the previously pinned records: 0305 Lev5 from Zenodo13182440, and 0178 Lev4
from Zenodo13147668. This maintains N2 extrapolation and archive versions.
Each selection includes metadata, compression sidecar and strain HDF5.

    .venv/bin/python -m scripts.direct_wave_resolution_acquire

All six publisher sizes and MD5 checks passed. About 3.9 MB acquired in
`data/raw/direct-wave-resolution-v1/`. `receipts.json` preserves exact source
URLs, retrieval UTC, byte counts and SHA256; `validation.json` preserves
record-file hashes, selected keys and expected publisher checksums.
Acquisition was sequential, with 45-second timeout and 8 MB per-file cap.
No other resolutions, extrapolations or observed-event data acquired.

## Next decision

Strictly decode these local files with the same isolated SXS runtime. Compare
the frozen early-window diagnostic against 0305 Lev6 and 0178 Lev5. Use each
level's metadata and independently measured full-norm peak, recording shifts.
Do not optimize the window or spin selection. A two-level comparison tests
sensitivity but does not establish formal numerical convergence order.
If stable, prioritize the full evolving source/transfer model over additional
arbitrary filter sweeps. Still no GR violation or quantum-gravity discovery.
All jobs terminal; broad goal remains incomplete.
