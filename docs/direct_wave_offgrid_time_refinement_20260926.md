# Higher-Order Off-Grid Time Response

## Execution

Added 128 new Gauss-Legendre frequency nodes across the unchanged [0.1,0.9]
positive band, each with the same physical source and 64/128 source-panel checks.
Used 16 concurrent workers with one numerical thread per child. All 128 jobs
completed successfully; 256 source-array hashes verified. Maximum source
sampling relative change: 5.895e-12. Angular input and dependency hashes also
verified. No earlier source records overwritten.

## Late Discrepancy Is Numerical

Compared raw finite-band inverse responses on time 0..400M at step 0.25.
For the baseline 60M startup ramp:

| Interval | Gauss64 versus Gauss128 | Fine uniform versus Gauss128 |
| --- | --- | --- |
| 0..100M | 0.009452 | 5.278e-6 |
| 100..200M | 2.047e-6 | 5.766e-7 |
| 200..300M | 4.314e-6 | 1.496e-7 |
| 300..400M | 6.599 | 2.539e-5 |
| 0..400M | 0.125565 | 1.976e-6 |

Errors are time-integrated L2 differences divided by the Gauss128 norm, not
pointwise or rigorously bounded errors. Across all three startup ramps, the
largest uniform/Gauss128 disagreement is 1.208e-4, in the late 30M case.

The late failure of Gauss64 disappears when compared with a higher-order
calculation that agrees with the separately sampled fine uniform grid. This
supports identifying the prior discrepancy as insufficient frequency resolution,
not an anomalous black-hole response. It is cross-method agreement, not a claim
that Gauss64->128 itself converged over the full interval or that a 256-node
Gauss reference has been computed.

## Startup Dependence Within This Band

Gauss128 30M/90M source-window differences relative to the 60M baseline:

- 100..200M: 4.394e-4 / 0.002325.
- 200..300M: 2.138e-5 / 3.790e-6.
- 300..400M: 6.087e-4 / 1.068e-4.

These are conditional finite-positive-band diagnostics. Small ratios do not
identify a full physical ringdown, quantify detector uncertainty, or bound
the effects of unmodeled prehistory and omitted frequencies. Band-edge taper
effects were already larger than these startup ratios in the late interval.

## Provenance And Reproduction

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_offgrid_time_refinement.py
```

Immutable output `data/derived/direct-wave-offgrid-time-refinement-v1` retains
all angular inputs, per-node arrays/results, aggregate report, time responses
and summary. Time-response array hash independently verified. Existing output
refuses overwrite. Parent and children exited zero; no jobs remain running.
Raw inverse convention unchanged: no extra 1/(2pi), angular observer factor,
or strain conversion. No additional response factor applied.

## Next Decision

The fixed positive-band calculation now has meaningful cross-grid agreement
in the late interval. Next test bandwidth and band-edge dependence using the
higher-order response, and establish which time interval corresponds to the
plunge/ringdown before fitting modes. Do not turn a precise but filtered response
into a claim about a complete waveform. Negative and zero frequencies,
observer conventions and independent physical comparison remain outstanding.
No new physics or quantum-gravity constraint has been established.
