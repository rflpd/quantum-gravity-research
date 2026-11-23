# SPARC Failure-Axis Diagnosis

## Outcomes

Fifteen workers completed all15 diagnostic records in85.34s with zero exceptions.
The original full-baseline outcomes remain unchanged and were rehashed against
the saved input snapshots. Eight failed coarse refinements are stable under
separate higher-resolution axis changes<0.01:

D631-7, NGC2903, NGC3198, NGC6015, UGC00128, UGC06786, UGC06787, UGC11914.

Seven remain unstable, with the following dominant absolute log-integral change:

| Galaxy | Axis | Change |
| --- | --- | ---: |
| CamB | inclination | 0.419717 |
| UGC08837 | inclination | 0.323849 |
| NGC2403 | stellar mass | 0.748796 |
| NGC5055 | stellar mass | 0.474332 |
| UGC02953 | stellar mass | 0.089715 |
| UGC05253 | stellar mass | 0.139388 |
| UGC09133 | stellar mass | 0.494640 |

Amplitude-axis changes are at floating-point roundoff in this batch. This
identifies numerical sensitivity, not an astronomical anomaly or proof that
the other integrals are exact. All original joint failures retain that status.
The eight stable diagnostics are not silently added to the132 qualified count.

## Reproducibility

Script: scripts/sparc_failure_axes.py. Output:
data/derived/sparc-failure-axes-v1/, including15 individual records, provenance,
original per-galaxy result hashes and summary. Raw data and sample hashes
verified; fixed physical priors and selection unchanged. Orders compare the
existing128/64/128 baseline with256/64/128,128/128/128 and128/64/256.

Command: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_failure_axes`.
All15 workers finished; no remaining job handle. Twenty-four SPARC tests pass.

## Predictive Protocol Frozen

See sparc_predictive_protocol_20260925.md. Before examining observed residual
rankings, fixed a primary shape discrepancy projecting out only the common
velocity amplitude. Stellar nuisance uncertainty remains integrated; posterior
predictive tail probabilities must not be treated as uniform p-values or sigma.
Implementation: scripts/sparc_predictive_statistic.py. Seed9401 generates100000
known-shape test curves; projected-discrepancy moments agree with chi-square(N-1)
within fixed tolerances. This is a unit-level check, not posterior calibration.
No observed galaxy discrepancy or ranking was computed.

## Next Bounded Decisions

Avoid another indiscriminate full-grid run. For the two inclination-sensitive
cases, check the induced amplitude prior using adaptive integration directly in
inclination with its normalized prior density, comparing against the current
prior-CDF quadrature. Its endpoint behavior can hide prior-tail contributions;
that explanation remains a hypothesis until checked.

For the five stellar-sensitive cases, diagnose mass-to-light likelihood width
relative to Gauss-Hermite spacing. An adaptive stellar-coordinate integral with
unchanged priors is preferable to unlimited uniform order doublings. First
validate it on one no-bulge case and a passing control, retaining failures.

The eight high-resolution stable cases need a separately recorded refined-policy
qualification before promotion. Preserve original and revised status together.
Meanwhile implement the frozen predictive statistic's posterior-weighted
expectation and synthetic calibration on the already-qualified control, not a
real-data ranking. Stability of the evidence alone is insufficient for a new
posterior expectation. Numerical/systematic limitations still preclude a claim
of new gravity, and no independent confirmation exists.
