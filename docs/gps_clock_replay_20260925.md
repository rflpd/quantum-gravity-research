# GPS Clock Format And One-Day Replay

The preceding product gate was progress. This batch parses the selected clock
product independently and reproduces the author's described daily differencing,
centering, weighting and Fourier-amplitude operations. No author code executed.
It is not bitwise replication of the authors' legacy input or published limits.

## Official Semantics

[RINEX clock3.00 specification](https://files.igs.org/pub/data/format/rinex_clock300.txt)
defines AS/AR as analyzed clock solutions relative to a clock or ensemble, not
unprocessed oscillator readings. Bias is in seconds. Reference changes and
timescale realignment matter; duplicate AR epochs can encode discontinuities.
Our subset parser fails on unsupported layouts or duplicate selected epochs
rather than silently averaging them. It accepts the observed two-value AS/AR
layout only, not arbitrary RINEX continuation records. GPS time is required;
calendar differences are within that scale, not UTC conversion.

[IGS SP3 comment conventions](https://acc.igs.org/sp3-comments.html) explain
processing metadata such as orbit/clock center conventions. These metadata
do not specify a unit transfer function for a new physical oscillation. Orbit
positions are not used in this single-series replay; no general SP3 parser or
geometry analysis has been qualified here. Sources inspected2026-09-25.

## Verified Replay

`scripts/gps_clock_replay.py` validates input hash, header/version/time/reference,
two-value record layout, finite selected values, nonnegative formal errors,
calendar rollover and the exact30s epoch grid. Formal errors are retained in
parsing but not used as independent physical-noise variances. G05's nine missing
epochs exclude it from this complete-series replay, not from disk or provenance.
All31complete satellite series produce2880 differences of bias divided by30s.

Each frequency series is demeaned and inverse-empirical-variance weighted,
matching the inspected author's single-series procedure. The31x31 sample
covariance and weights are saved with the descriptive nonnegative-frequency
Fourier-amplitude array. The author's2|FFT|/N convention is retained, including
endpoint normalization; this array is not a PSD or a discovery significance.
No frequencies were ranked and no new peak/candidate was declared.

Output: `data/derived/gps-clock-replay-v1/checks.json` and `descriptive.npz`.
Weighted average standard deviation=1.97457e-13 (fractional frequency).
Using only diagonal covariance predicts variance5.81311e-27; using the full
sample covariance gives3.89893e-26, about6.71times larger (std about2.59times).
This is a descriptive in-sample covariance calculation with data-estimated
weights, not an independent noise calibration or a causal reference diagnosis.

The header names USN7 but this file has no AR:USN7 records and no COMMENT lines.
Zero reference-record count must NOT be interpreted as measured zero reference
noise. No reference realignment can be reconstructed from this file alone.

## Controls

Three tests in `tests/test_gps_clock_replay.py` pass:

- GPS-calendar midnight rollover, D-exponent values, duplicate and off-grid rejection.
- Differencing a time-integrated sinusoid gives the expected sinc(f*30s)
  amplitude and midpoint phase, not a unity instantaneous-frequency response.
- Identical shared-reference noise survives averaging31satellites without
  averaging down. A large sensor count alone does not provide independence.

The empirical full-covariance weighted variance also equals the directly
computed variance of the average to relative1e-12. This is an algebraic identity
check, not independent validation of the physical noise model.

## Next Bound

Before expanding days or investigating peaks, test identifiability of the
published GPS signal against shared-reference contamination. Source the actual
paper response: which components are common to every satellite, and which vary
with position or propagation delay? A reference-free satellite contrast cancels
both common reference noise and genuinely common physics. Quantify that using
the measured covariance and a sourced response, not merely an extra subtraction.
If the available response is indistinguishable from an unconstrained reference
oscillation, retain only conditional limits/methods scope until a reference or
independent observable is obtained. No GR violation or quantum-gravity discovery.
