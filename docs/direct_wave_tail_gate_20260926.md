# One-frequency late-endpoint check

Date: 2026-09-26. Previous overlap batch was progress. This batch extends
that same spin .7,omega .5 calculation, not a new model or discovery.

## Execution

`scripts/direct_wave_tail_gate.py` runs the unchanged overlap-integral worker
in30-second-capped subprocesses. Cutoffs:-50,-60,-70,-75;4097 and8193 samples.
The late source window is exactly zero by-75. All other conventions, source
parameters and normalization are unchanged. Scripts are hashed in the report.

Immutable results: `data/derived/direct-wave-tail-gate-v1/`.
Seven cases completed normally; the-75,8193 case exited1 at the strict radial
grid check. There were no timeouts. All seven saved array hashes were verified.

## Findings

The-70,8193 integral is
`0.19304698969576356 - 0.7488374334301607i`.
All seven completed integrals differ from that value by<2.32e-10 relative.
Last sampling changes at-50,-60,-70 are2.03e-10,1.84e-10,1.95e-10.
These are empirical finite-grid checks, not rigorous global error bounds.

Sampled trapezoidal integrals of absolute integrand on the-70 fine grid,
relative to the total coefficient magnitude, are approximately:

| Included late segment | Sampled absolute contribution |
| --- | --- |
| rstar<-40 down to-70 | 5.41e-9 |
| rstar<-50 down to-70 | 3.81e-11 |
| rstar<-60 down to-70 | 1.10e-13 |

These sampled norms reduce concern about accidental oscillatory cancellation,
but are NOT rigorous bounds on unsampled regions or on the continuum problem.
The-75 coarse run additionally checks the full selected source-window support.
This does not test an unwindowed physical source or a different frequency.

The failed fine grid has exactly one pair of equal neighboring floating-point
radii; none is at/below the horizon. Its final explicitly stored horizon gap
is2.491e-14, while reconstructing that gap by subtracting radii introduces
about0.166% relative error. The rejection is intentional. Do not silently
deduplicate the grid, call it converged, or extrapolate near-horizon relative
accuracy from the stable total integral. The successful coarse-75 result has
the same near-horizon representation limitation.

## Decision and scope

For this one windowed coefficient, the tested late extension is numerically
negligible at a1e-8 relative target, supported by endpoint changes, sampling
changes, and small sampled absolute late contributions. This is an empirical
working tolerance, not a precision-independent proof or uncertainty interval.
There is no evidence here for an anomalous physical tail.

Next resolve absolute Fourier/angular normalization using an independently
specified reference, preferably a circular-orbit limit from the solver's
separate point-particle API with explicitly matched conventions. A bound orbit
may serve as a normalization control, not a replacement plunge model. Then
test a small set of additional real frequencies with the same controls before
any broad spectrum or inverse transform. Do not spend more batches pursuing
unobservable late digits at this single frequency.

Executed `.tools/pybhpt/bin/python scripts/direct_wave_tail_gate.py` with one
BLAS/OMP thread. No new unit tests; eight numerical cases and seven artifact
checks executed. All parent/child processes terminal. No waveform, event test,
quantum-gravity constraint or discovery; broad objective incomplete.
