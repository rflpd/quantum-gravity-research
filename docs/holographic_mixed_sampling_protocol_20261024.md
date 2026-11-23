# Prospective normalized-source sampling pilot

2026-10-24. Freeze before generating samples or evaluating source F1.
Use the companion argument and independent model review. Fixed T=1,
D=3/2,alpha=pi/4,L=3. This is an exploratory variance/resource pilot,
not a certified finite-T entropy coefficient or a physics discovery.

Stage1, sampler/geometry preflight:

- Use NumPy PCG64 seed2026102411. On32768independent dw pairs, verify
  cylinder k_T against J_i J_j d12^(-D), relative tolerance2e-12.
  Compare mean k_T with the existing mode norm at T1,time order96,
  endpoint64 within six empirical standard errors plus1e-6. This is a
  statistical diagnostic, not an exact confidence assertion.
- Replay the six saved source-geometry cases against their continued
  logs, tolerance2e-12. Check primary zero-source logs against the
  analytic z(x) formula at x=0,.3,.8,.99, tolerance2e-12.
- Generate65536independent four-leg samples with two accepted bilocal
  pairs and independent x. Validate the free estimator against
  Q0_T=.3587542816760448; use fixed primary control
  Q0_primary=3pi/8-34/35. Require discrepancy below six empirical
  standard errors plus1e-6. Record plain and controlled estimators,
  acceptance counts, maximum rejection probabilities and RNG states.
  Save the cheap free values; sample labels can be regenerated from
  frozen code/seed. Reject any nonfinite value or envelope violation
  above1e-12. No interacting F1 is evaluated in this stage.

Stage2, after preflight and mathematical review:

- Eight independent PCG64 streams from SeedSequence2026102412,256draws
  per stream, total2048. Save all source labels, x, logs and sample IDs
  BEFORE F1. Do not change count or select draws after seeing values.
- Evaluate source and primary control with the qualified phase-balanced
  convolution plus50digit outer assembly, N4096,h.03,cutoff160,c=.25.
  Use up to32processes, each scientific library thread count1; cache the
  common linear-size grid before forking. No full square matrix.
- Save both decimal complex totals and binary64 real/imaginary values.
  Report Q1_primary+meanY, raw source estimator, empirical standard
  errors, independent replicate means/dispersion, variance reduction,
  sample maxima and the explicit Hoeffding bound with M=4e9,delta=.05.
  Do not label the empirical standard error a guaranteed confidence
  interval. The primary numerical benchmark is .12264401624268727 with
  its existing error exclusions, never a fit of the new mean.
- Re-evaluate the first and last sample in each stream (16fixed samples)
  with contour.30 and80digit outer assembly. Require source AND primary
  total absolute changes<1e-8; preserve failures. This is a sample-level
  numerical consistency check, not a uniform error bound.
- Stage2must retain every finite result regardless of sign or closeness
  to expected physics. If free validation or numerical gates fail, retain
  all data and diagnose; do not add samples until a preferred answer
  emerges. Reuse the documented modular tails and partial Mellin budget,
  while retaining all floating/input/normalization sampling exclusions.

Outputs go exclusively to data/derived/holographic-mixed-sampling-v1.
Record SHA256 for all scripts, protocol/argument/review, primary and
source references, RNG engine/state and raw arrays. No prior scientific
file is changed. The full independent bulk objective remains unfinished
even if this exploratory mean is stable.
