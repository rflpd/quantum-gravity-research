# Long-Span Orbit-Stepper Diagnostic

## Fixed Experiment

Following the one-day paired-stepper check, compare the existing Boost
Bulirsch-Stoer dense-output stepper with controlled Boost RKF78 at 64 evenly
spaced checkpoints in each integration direction. Start both at the same
actual x0 with identical dt0 and tolint; preserve native long-double arithmetic
and rhs_GR_nbody. The backward experiment uses the existing retro_rhs_GR_nbody
which negates all derivatives. Each direction starts independently from x0.

Endpoints are tneg.front() and tpos.back(), taken from the actual model grid.
The backward span is 1.648951795 days; forward span is 2989.517016802 days.
RK steps land on checkpoints; BS uses its dense interpolation. The comparison
therefore includes differing step sequences and interpolation, not solely the
integrators' local truncation errors. The equations and tolerances were not tuned.

Initial state, scaling, masses, SEP_D, Gg, gammabar and betabar are saved as
exact native hexadecimal numbers in initial.tsv. Source and staged-input
hashes, compile/link/evaluation commands and the patch are retained. Physical
constants and force definitions remain in the pinned source tree.
The runner enforces a 600-second evaluation timeout and five-million total
step-attempt cap; a 128 MiB output check follows each command.

## Observations

| Quantity | Backward | Forward |
| --- | ---: | ---: |
| Maximum position-component disagreement, any body | 1.00e-6 m | 3.9703 m |
| Maximum velocity-component disagreement, any body | 6.93e-11 m/s | 1.9578e-4 m/s |
| Maximum pulsar position-vector disagreement | 1.881e-7 m | 0.62059 m |
| Pulsar vector disagreement divided by c | 6.274e-7 ns | 2.0701 ns |

Forward maximum pulsar-vector disagreement occurs at the final checkpoint.
All 2304 state-component comparisons are finite. The full baseline evaluation
after the diagnostic produces byte-identical residual TSV output. The
evaluation session 98520 completed successfully; no active job remains.

## Meaning and Limits

Short-term agreement does not qualify long-term orbit accuracy. Over the
full span, these algorithms disagree on a scale relevant to precision timing.
Neither algorithm is established as truth. Shared force law, initial conditions
and native arithmetic can also share errors. This is not an error certificate.

Dividing a spatial vector norm by c is only a light-time scale. It is not the
actual line-of-sight delay, Einstein/Shapiro contribution or centered timing
residual. Thus 2.07 ns cannot be directly subtracted from the roughly 19 ns
published-residual mismatch, nor does it prove that mismatch is explained.
The result does not constitute a GR deviation or new physics.

## Next Bounded Test

Propagate one alternate-stepper orbit through the existing complete timing
pipeline, keeping the actual grid, parameters, calibrations and tolerances
fixed. First inspect whether dense output is needed for efficient production
grid evaluation; do not blindly force RK78 to land on all 458938 grid nodes.
Choose and document one established dense-output algorithm or a controlled
grid-evaluation method, with wall-time and output limits. Compare all timing
rows and report differences against both original baseline and published data.
Do not select an algorithm based on getting closer to the publication; no
fitting, acceptance relaxation or repeated stepper/tolerance search.

Artifacts: `data/derived/pulsar-sep-orbit-long-v1/`.
Runner: `scripts/pulsar_sep_orbit_long.py` and `.inc`.
Audit: `scripts/pulsar_sep_orbit_long_audit.py`, using 100-digit parsing and
unit/epoch checks. Tests include rejecting altered epoch and unit-conversion
records. Full research objective remains active.

Verification: all 50 pulsar regression tests passed in 15.143 seconds
(session 52562 terminal success). Passing audits do not change the failed
whole-model reproduction status.
