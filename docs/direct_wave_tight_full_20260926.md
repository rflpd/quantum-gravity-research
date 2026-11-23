# Tighter-Tolerance Full-Domain Benchmark Passes

## Milestone and limits

Fresh full-domain radial samples at tol1e-14,N64/80,omega+/-0.5 pass every
original component and aggregate1e-6 gate, including the conservative sum of
absolute segment discrepancies. This closes this two-frequency numerical
control milestone. It does NOT establish full-frequency waveform validation,
an observational anomaly, new physics or the broad research goal. The previous
tolerance control and this full-domain batch made concrete progress.

## Execution

Four jobs each sampled5424 nodes across startup96, exterior3360, near-horizon1008
and tail960. A single solve per frequency/resolution supplies all segments,
eliminating mixed normalizations. Radius coordinates are retained for startup/
exterior; explicit gaps are used for the inner regions. The segment manifest
records exact slices and modes; the comparator verifies every coordinate.

All jobs completed within180second limits, with no warnings, selector loading
or GSN fallback. Physical parameters, angular inputs and the checked consistent
trajectory are unchanged. This is a fresh radial calculation, not rescaling of
old source integrals. The unreduced source was separately assembled at60digits;
local arrays were reused only with their hashes and exact grid coordinates
verified. Both paths share the previously independently checked trajectory and
Jacobian. That sharing remains an explicit limit on implementation independence.

## Results

| Case | Total relative difference | Conservative segment envelope / total |
| --- | ---: | ---: |
| +0.5,N64 | 5.546e-11 | 7.749e-11 |
| +0.5,N80 | 5.546e-11 | 7.749e-11 |
| -0.5,N64 | 4.138e-9 | 1.649e-7 |
| -0.5,N80 | 4.099e-9 | 1.650e-7 |

All16 segment cases and all4 complete-domain cases pass. Cross-N total changes
are8.973e-16 positive and4.030e-11 negative. Maximum negative summed independent
quadrature changes are2.612e-9 of the total; local9.543e-9. These are observed
agreements/refinements, not rigorous numerical or modeling error bounds.

The old inconsistent-input failure, corrected N48 conservative-envelope failure,
normalization correlation audit and resolution plateau all remain preserved.
No historical result was overwritten, no original threshold relaxed, and the
correlation-aware diagnostic was not substituted for the conservative gate.

## Reproduction

```bash
.venv/bin/python scripts/direct_wave_tight_full_run.py
.venv/bin/python scripts/direct_wave_tight_full_compare.py
```

The runner uses `direct_wave_tight_full_radial.jl` and produces
`direct-wave-tight-full-radial-v1`; the comparison is
`direct-wave-tight-full-comparison-v1`. Versioned outputs refuse overwrite and
record hashes. All required processes have completed.

## Next research batch

Freeze this benchmark and avoid more tuning at omega+/-0.5 without contrary
evidence. Predeclare additional frequencies, including a weak-signal case,
before evaluating the independent source path. Keep the same trajectory,
normalization, quadrature and failure-accounting policy. Validate angular inputs
and bound the initial pilot before committing a full grid. Passing these two
frequencies does not authorize extrapolation to the full inverse transform.

The next scientific use of this infrastructure requires an explicitly stated
alternative-model prediction and an identifiability test against ordinary-GR
and source/window variations. A numerically stable GR calculation alone does
not constrain quantum gravity. Keep closed heavy-field falsifications and the
completed frequency-grid work closed unless new evidence specifically changes
their premises. Broad research objective remains active and incomplete.
