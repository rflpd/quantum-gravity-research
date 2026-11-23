# Outer Negative Band: Late Gate Fails

## Executed Batch

Computed fixed-m=2 negative frequencies [-1.3,-0.3] with Gauss64/128 and
the unchanged matched-window worker. All 192 jobs completed using 16 workers;
384 source arrays, 192 angular inputs, dependencies and response hashes verified.
Source normalization, trajectory, windows and clocks unchanged. No downloads.

Execution is not accuracy validation: 114 frequency cases exceed the strict
1e-8 source-sampling target, with maximum 9.814e-6. Their discrete quadrature
source-resolution-change envelope has a small impact relative to the previous
total (at most 1.58e-11 across the tested intervals), but this is not a rigorous
bound on true error. Strict failures remain recorded.

## Frequency Quadrature Is The Limitation

Baseline 60M-ramp relative norms:

| Interval | Gauss128 addition / previous response | Gauss64-to128 change / previous response |
| --- | --- | --- |
| 100..200M | 5.125e-6 | 3.203e-13 |
| 240..280M | 7.941e-7 | 3.702e-6 |
| 280..320M | 2.288e-6 | 3.701e-5 |
| 320..400M | 7.040e-5 | 0.002359 |
| 0..400M | 2.432e-5 | 9.847e-6 |

The late baseline change is 0.236% of the previous response, FAILING the
declared 0.1% total-impact threshold. The 30M ramp fails more strongly at
3.567%; the 90M value is 0.0421%. The late Gauss change is larger than the
fine-order added contribution, so its apparent smallness does not establish
convergence. Near-peak impact tests pass, but that does not validate the tail.

The stored total has nominal finite-band coverage [-1.3,1.3] with the earlier
qualified central estimate. It remains provisional, not a validated full or
late-time waveform. `accuracy_audit.json` makes that distinction explicit.

## Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_negative_outer.py
```

Immutable output `data/derived/direct-wave-negative-outer-v1` retains both
quadratures, source resolutions, arrays, report, summary and failure audit.
Parent and children exited zero, with all jobs terminal. The scientific gate
failure is retained separately from process success; no old result overwritten.

## Next Decision

Split this frequency interval into smaller panels with separately mapped
Gauss nodes and compare with the existing global Gauss128 estimate. This targets
oscillatory inverse-transform resolution without changing physical assumptions
or repeatedly tightening source tolerances. Retain 320..400M and all three
ramps as the decisive impact check. Do not infer an echo or GR violation from
the unstable quadrature. Angular reconstruction, outer tails and independent
physical waveform comparison remain outstanding. No discovery established.
