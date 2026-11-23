# Startup Contribution Partition

## Method

Computed two frequencies (-1,+0.9) at 64/128 panels per segment on common
grids split at source coordinate times 30M,60M,90M and existing radial/window
boundaries. Merged numerically coincident breakpoints within 1e-12 in y to
avoid the previous redundant-boundary failure. This merges quadrature
breakpoints, not duplicate physical radius samples.

Evaluated the 30M-ramped integrand, then reweighted to 60M/90M ramps by bounded
ratios of the analytic smoothstep windows. Nodes exclude the zero-time endpoint;
the denominator is positive and each ratio is <=1. Split weighted integrals
at source time 90M. All ramps equal one beyond that point by construction.
No new radial model or fitted parameters.

## Results

Four calculations completed, producing twelve window/partition combinations.
Early plus late agrees with the direct total within 5.63e-17 absolute.
At omega=-1, the common late contribution at finer sampling is
`0.006660347805483636 - 0.02421319694313805 i`.
The corresponding early contribution nearly cancels it. Ratios
`(|early|+|late|)/|total|` are approximately:

| Startup ramp | omega=-1 | omega=+0.9 |
| --- | --- | --- |
| 30M | 3,083 | 4.91 |
| 60M | 56,745 | 5.01 |
| 90M | 487,617 | 5.01 |

This explains why the weak negative-frequency total is sensitive to modest
changes in the early contribution. Equality of the late contributions across
windows is imposed by the experiment, not independently discovered physics.
The arbitrary source-time partition creates boundary contributions that cancel
in the sum; its late part alone is not a substitute physical spectrum.

## Provenance

```sh
timeout 120s env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_startup_partition.py
```

Immutable output: `data/derived/direct-wave-startup-partition-v1`.
Saved source arrays, time coordinates, complex partitions, cancellation
ratios and script/input hashes. All four array and recorded script/input hashes
independently verified. Process exit zero; no jobs remain running.

## Decision

Do not delete the early source and call the remainder a clean late waveform.
Source time is not observer retarded time, and an early disturbance can excite
a black-hole response that persists later. A useful next calculation must
propagate differences between windows through the frequency-dependent response
and compare their time-domain decay, retaining bandwidth and sampling controls.
First use the existing independently checked rational response as a explicitly
limited response-model control, not as a replacement for full Teukolsky waves.
Then decide whether a startup-insensitive comparison interval exists before
paying for a dense physical spectrum. No new physics or observational claim.
