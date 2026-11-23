# Frequency Transfer Smoke Results

## Result

Both predeclared frequencies omega0.2 and0.7 pass the unchanged radial,
normalization, angular-eigenvalue and cross-N smoke thresholds. All four jobs
completed without warnings or fallback. The earlier full-domain+/-0.5 benchmark
remains frozen. This is a transfer test of known-GR numerics, not new physics.
The preceding benchmark batch and this transfer batch made concrete progress.

The protocol `direct_wave_frequency_transfer_protocol_20260926.md` was written
before execution and is hashed in the runner report. These frequencies have
prior local work; they were not used in the recent independent-solver tuning.
They are not blind discovery data or previously unexamined observations.

## Measurements

Controls fixed: tol1e-14,N64/80,xm=-1,rhom=1,all expansion/transformation flags
false. Same five smoke radii and independent MST/Wronskian reference procedure.

| Metric | omega0.2 | omega0.7 |
| --- | ---: | ---: |
| Maximum radial/derivative difference | 5.552e-16 | 7.756e-16 |
| N64 incidence difference | 2.841e-11 | 9.563e-10 |
| N80 incidence difference | 2.841e-11 | 8.884e-9 |
| Cross-N incidence change | 3.053e-16 | 7.990e-9 |
| Maximum angular eigenvalue difference | 4.441e-16 | 0 |
| Maximum split mismatch | 1.390e-14 | 6.934e-15 |

All relative smoke gates remain1e-6. Transmission normalization error is zero
at saved precision. No selector or GSN fallback was used in the ISEM path.
The comparison reference still has its own numerical uncertainty.

The nonmonotonic normalization behavior at0.7 is important despite the pass:
N80 is further from the reference than N64. Tiny local radial and matching
errors do not ensure equivalently accurate normalization. Preserve both cases;
do not pick the closer one or loosen a later aggregate check. Nothing here
establishes the source signal's cancellation or full-domain agreement.

## Next batch

Proceed with corrected-trajectory source grids at both declared frequencies,
retaining both resolutions and the same fixed solver controls. Generate local
radial/source and Wronskian references specifically for each frequency; do not
reuse+/-0.5 source arrays or angular amplitudes. Verify the existing angular
inputs and numerical source support. The conserved trajectory itself may be
shared since orbital parameters are unchanged.

Measure the full source magnitude and cancellation before interpreting the
normalization differences as negligible. Apply the same component and
conservative aggregate1e-6 checks, preserve any failures, and distinguish
correlated normalization diagnostics from true error bounds. Do not reopen
closed local frequency-resolution work merely because this is a new independent
implementation check. No full-waveform or quantum-gravity claim is warranted.

## Reproduction

```bash
.venv/bin/python scripts/direct_wave_frequency_transfer_run.py
.tools/pybhpt/bin/python scripts/direct_wave_frequency_transfer_compare.py
```

The runner calls `direct_wave_frequency_transfer.jl`; four single-thread workers
use180second per-job limits and timeout cleanup. Output folders
`direct-wave-frequency-transfer-v1` and
`direct-wave-frequency-transfer-comparison-v1` refuse overwrite and hash their
dependencies. All jobs are terminal. Broad goal remains active and incomplete.
