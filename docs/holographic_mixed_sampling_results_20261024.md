# First exploratory finite-source tree-coefficient estimate

2026-10-24. The actual T=1 coherent wavepacket/vacuum mixture now has an
exploratory source-integrated boundary estimate, obtained with the fixed
all-channel tree amplitude and no fitted bulk term:

```
D(rho_p || rho_v) = p^2 [Q0_T + G Q1_T + ...] + o(p^2),
D = 3/2, alpha = pi/4, T = 1,
exploratory Q1_T = 0.11467636069892961,
empirical sampling standard error = 0.003146086089121563.
```

The standard error is estimated from these samples. It is NOT a certified
confidence interval, an exact error bar or a higher-order physics bound.
The existing rigorous worst-case concentration estimate is unusably loose;
floating sampling/evaluation errors remain uncontrolled. No new physics,
novelty, complete entropy result or independent bulk reconstruction follows.
This is a variance/resource pilot, exactly as declared before sampling.

## Representation and independent review

The [argument](holographic_mixed_sampling_argument_20261024.md) derives
an exact positive bilocal probability law. Conformal two-point covariance
removes the thermal-coordinate weights from that law:

```
J_i J_j d12^(-D) = [1-2r cos(phi_i-phi_j)+r^2]^(-D),
r = exp(-2T-ti-tj),
R_pair = (1-exp(-2T))^(-2D).
```

Two independent accepted pairs retain all four source labels; the
connected correlator is not Wick-factorized. Rejection normalizes the
measure exactly in ideal arithmetic, so no numerical norm is divided
into the estimator. The sharper envelope is about 1.54688 at T=1,
compared with the previously available loose bound about 30.1672.

With x=tanh(pi s) sampled uniformly on(0,tanh(pi L)), L=3, the fixed
primary control gives

```
Qhat = Q1_primary + mean{(xL/2) Re[F1_source(x)-F1_primary(x)]}.
```

The control coefficient is one, fixed before seeing results. Its baseline
is the previously computed .12264401624268727, with the earlier numerical
exclusions. The difference of the two omitted complete modular tails is
bounded analytically by twice the prior tail estimate, about1.202e-12.
This is not an exact-unbiasedness claim for the full untruncated coefficient.

The [independent model review](holographic_mixed_sampling_review_20261024.md)
checks the cylinder identity, both rejection laws/envelopes, pair independence,
modular factor, control-tail signs, free-theory check and finite-N
concentration inequality. It does not implement/run the sampler or verify
new F1 values. It is model scrutiny, not human peer review. The source and
coefficient conventions remain those of the fixed physical-D branch.

## Predeclared pilot and observed results

The [protocol](holographic_mixed_sampling_protocol_20261024.md) fixed eight
independent PCG64 streams with256draws each, total2048, before evaluation.
All source labels, x values and continued logs were saved before F1.
The exact array of sample IDs0..2047 remains retained; no extreme or
negative contribution was clipped, dropped or redrawn.

The interacting run used32workers, each scientific library restricted to
one thread. A live /proc check observed32one-thread child processes plus
their parent. Each child used about57MB RSS at that observation, with
shared forked pages included; summing RSS is not unique physical memory.
Read-only linear grid arrays were prepared before forking. No full square
Mellin matrix or old dense bulk production was allocated.

The run completed exit0 in25.2138seconds. All four pilot gates pass:
finite values; all predeclared samples retained; frozen input hashes;
and the fixed16-sample contour/precision comparison. The latter changes
c=.25/50digit assembly to c=.30/80digit assembly, with maximum total
absolute difference9.219e-15. This selected numerical agreement does not
bound shared Gamma/FFT/phase/input errors or cover every source point.

| Diagnostic | Value |
| --- | ---: |
| Primary-controlled mean | .11467636069892961 |
| Empirical standard error from2048observations | .003146086089121563 |
| Raw source mean, without the primary control | .11441624819730446 |
| Raw empirical standard error | .0035080825372899214 |
| Sample variance reduction from fixed control | 1.24336432045 |
| Empirical standard error from8replicate means | .0022543552428940334 |
| Smallest/largest individual controlled contribution | -.6610462 / 2.2009830 |
| Largest observed absolute source F1 | 4.6455189 |
| Smallest sampled phase margin | 5.2213541 |

The eight independent replicate means were
.11740580,.10783003,.10611893,.10898654,.12321973,.11728286,.12135488,
.11521212. Their agreement and observed range are diagnostics, not an
exclusion of rare large contributions. The control reduces variance only
modestly at T=1; the primary approximation is not assumed accurate here.

The difference from the primary benchmark is about-.007968, roughly2.5
of the observation-based empirical standard errors. This pilot does NOT
establish that difference as a statistically certified physical effect.
Do not use it to infer or fit a missing bulk entropy contribution.

## Sampler and saved-observation checks

A separate cheap free-theory preflight, with one fixed PCG64 seed and
65536four-leg observations, produced

```
Q0_controlled = .3605332178321482,
empirical SE = .003618151830526343,
independent existing Q0_T = .3587542816760448.
```

The difference is about.49empirical standard errors. All8preflight gates
pass, including the cylinder/thermal pair identity to3.471e-15 relative,
an independent mode-norm diagnostic, retained/primary source geometry,
rejection envelopes and finite values. The statistical gates are explicitly
six-empirical-standard-error diagnostics, not exact coverage statements.
This preflight tests the new sampling route; it is not a repeat of the
old free deterministic quadrature merely to obtain more digits.

The successful [saved-observation replay](../scripts/holographic_mixed_sampling_replay_v2.py)
passes5gates: every recorded hash, sample IDs, decimal/binary64 agreement,
scalar statistics and sixteen independent scalar geometry evaluations.
Mean replay is identical; maximum statistic difference4.337e-19,
maximum geometry difference1.511e-15. It does not independently recompute
the interacting correlator or prove sampling coverage.

## Statistical and numerical limits

The reviewed all-source bound supports M=3e9; the frozen pilot retained
its more conservative M=4e9. At2048draws and nominal delta=.05, its ideal
Hoeffding half-width is about240,080,695. A sufficient sample count for
half-width.001 under that bound is about1.18044e26. These numbers reveal
how weak this particular worst-case majorant is. They are not lower bounds
on the samples a better justified method would need, and not the observed
sampling error. Even that ideal concentration statement assumes exact
draws and evaluations, which the floating implementation does not certify.

The earlier source-uniform Mellin budget covers only exact-arithmetic
pole/mesh/window/modular-tail terms. The sampled control difference
contains TWO approximate F1 evaluations; its covered errors must include
both, plus the reused primary baseline. Neither the old1e-8partial target
nor the observed1e-14subset difference is a total error bar on Qhat.
Source-coordinate/log/branch arithmetic, rejection decisions, Gamma,
spectral sums, FFTs and rounded channel-log transformations remain separate.

The observed variability makes exploratory sampling computationally
practical. It does not justify a precision claim or selecting more samples
until a preferred answer emerges. Follow the
[decision and next work](holographic_mixed_sampling_decision_20261024.md).

## Preserved execution failures and reproducibility

The original frozen sampler preflight v1 exited1 on NumPy-bool JSON file
serialization, leaving a truncated report and complete free arrays. The
serialization runner v2 wrote a complete passing preflight report but
exited1 when console JSON hit the same scalar type. A separate v3 copy
fixes both serialization sites and a hardcoded provenance path, without
changing samples, parameters, formulas or thresholds. The
[correction receipt](../data/derived/holographic-mixed-sampling-v3/correction-replay.json)
checks exact equality of both free arrays across v1/v2/v3 and of the
complete v2/v3 scientific statistics. These identical reruns are ONE
unique free sample, not three independent statistical replications.

The first saved-observation replay also exited1 at JSON output. Its
script and truncated replay.json remain. The separate replay_v2 uses
the new reusable holographic_json_records.py, which encodes NumPy scalars
before opening an output. Its successful receipt is replay-v2.json.
All these corrections are documented separately; no failed command is
reported as exit0. Only ONE interacting source pilot was run.

Use `scripts/holographic_mixed_sampling_v3.py` for a fresh, explicitly
separate future experiment; its current outputs refuse overwrite. The
accepted pilot's inputs, RNG state, labels, logs, full decimal complex
totals, binary64 observations, checks and hashes are local. Do not delete
or overwrite the retained outputs to rerun it. Future record writers should
reuse holographic_json_records.py rather than repeat this scalar-type defect.

v1:2files/999551bytes; v2:2files/1000247bytes;
v3:11files/2467373bytes. Total15files/4467171bytes, including failures.

```
v3 report.json
  566be3279f9e7bdfb624fbfedad9bf6740f1f627ec0056e5c5493f0a74ed6fcf
v3 replay-v2.json
  b2145cba6d9958a56e632ac84f9173a39b2e8019487da05ead3cf74468a2b30d
model review
  9486798b0434edfae056fc930c2402b965899f87a6e8daf79715b83751827f68
```

All numerical sessions are terminal and the reviewer is closed. Dense
progress-0672 and manifest hashes were rechecked unchanged; no per-field
dense re-audit or new dense production occurred. No external contact.
The previous goal turn made progress on convolution/assembly; this turn
adds an exact sampling representation and an exploratory finite-source
estimate. The full original goal remains active and incomplete.
