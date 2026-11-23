# Stable differential phase replay

## What was tested

The existing five-case exact capture was replayed at 60 and 90 decimal
digits with mpmath1.3.0. No orbit integration, step change, model fit or
data selection occurred. All capture output hashes were verified first.

Two differential branches preserve the captured spin coefficients, phase0
formula and actual weights. Captured branch uses native post-noise toe
differences. Ideal branch uses the exact sinusoidal delta for the actual
captured phase shift, evaluated about the captured baseline post-noise toe.
It is not a complete arbitrary-precision reintegration of the timing model.
Phase differences use the algebraically exact quadratic difference formula.
The phase0 expression retains the source's f1/D*D rather than changing it
to f1/D^2. The current D equals1; a synthetic nonunit-D test covers this.

## Results

Maximum60/90-digit vector difference:3.973e-64microseconds. This is precision
agreement for the replay, not an accuracy certificate for the physical model.

| Quadrupole7 diagnostic | Original timing | Captured-toe replay | Ideal-delta replay |
| --- | ---: | ---: | ---: |
| Derivative disagreement | 1.069068% | 0.694274% | 0.000579112% |
| Even/odd h1 | 0.929782% | 0.654987% | 0.355295% |
| Even/odd h0.5 | 1.721151% | 1.147198% | 0.177647% |
| Frozen screening | Fail | Fail | Pass |

Captured replay differs from native response by up to0.024586ns (~24.6ps).
Ideal versus captured replay differs by up to0.019121ns (~19.1ps).
Ideal replay versus native response differs by up to0.037887ns (~37.9ps).
These are separate maxima and need not add; full vectors are retained.

This separates a contribution in native phase/residual arithmetic from one
already present in post-noise emission times. Together the local arithmetic
effects explain why this weak-direction screening is unreliable in the
original pipeline. No changed pre-noise orbit solution is involved in these
five cases. It does not explain the separate ~18.5ns historical reproduction
mismatch, qualify other nuisance directions, or demonstrate new physics.

Captured weights sum to0.9999988381426874184398911893367767333984375,
not exactly1. Both replay branches preserve this; they do not renormalize
weights or assume phase0 cancels exactly. This also explains why the prior
normalized delay-only diagnostic is not an exact residual calculation.

## Provenance and next action

`data/derived/pulsar-sep-noise-replay-v1/checks.json` records all case metrics,
source hashes and precision comparison. `responses_us.npz` retains eight
vectors (four shifts, two branches), stored as float64 only after replay.
All75 pulsar SEP tests passed in38.809seconds, including independent absolute
polynomial subtraction with nonunit Doppler/non-normalized weights, exact
hex parsing and a60-digit replay matching every saved response vector.
`scripts/pulsar_sep_noise_replay.py` refuses overwrite. Original nuisance
qualification remains failed; no full projection or gravity constraint.

Next derive and independently validate analytic residual derivatives for
all six RN_PL parameters, retaining the actual centering and spin conversion.
Do not simply replace one failed column in the original frozen experiment.
A new full derivative qualification protocol must also resolve the oman
finite-rotation curvature and evaluate all columns consistently. Preserve
the original batch and its rejection. No more compiler/Boost/tolerance sweeps
are motivated by this result. No evaluator or replay process remains running.
