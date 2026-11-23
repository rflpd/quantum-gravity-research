# Off-background curvature response: mixed local Hessian checked

Status: PROGRESS, not a discovery. The broad goal remains ACTIVE.
The user requested an updated plan and approved continuation during this
batch. The current plan is [research_plan_20260919.md](research_plan_20260919.md).
Artifact timestamps are UTC2026-09-18; this note uses London2026-09-19.

## What changed

`scripts/nled_jet_response.py` evaluates the complete published
[Bastianelli/Davila/Schubert0812.4849v1](https://arxiv.org/abs/0812.4849v1)
Eq4.6 leading-curvature/two-gradient action on consistent local metric and
gauge jets. Unlike the previous magnetic restriction, the metric, both
field invariant directions and all covariant derivative groups can vary.

Inputs are g,dg,ddg and dA,ddA,dddA. F=dA and the connection construct
F,nabla F,nabla nabla F and Riemann; Cholesky transforms the tensors to an
orthonormal Euclidean frame. Full4x4 matrix functions use both skew-field
frequencies, with analytic zero-frequency series and exact degenerate values.
The fixed-Newton subtraction is explicit. The differentiated density is

```text
K = sqrt(det(g))*[det^(-1/2)(tan(tF)/(tF))*correction + t*R/12].
```

It does NOT yet include the proper-time integral or its -exp(-t)/(8*pi^2*t^3)
weight. It is not a Lorentzian action, dispersion relation, measured signal
or complete black-hole quadratic operator. Euclidean negative entries are
not interpreted as ghosts or instabilities. Arbitrary complex/Lorentzian
metrics are not accepted by this positive-metric implementation.

## Frozen pilot

At r1.5,eta0.5,mRplus1000,chi_h0.01/100 and t0.7/1.3, compute all six
upper-triangle entries of a3x3 Hessian. Directions are radial electric A_tau,
a transverse A_phi wave jet, and a g_tau theta shear wave jet. The waves use
the fixed unperturbed coordinate momenta specified in the contract. These
are local directions, not a substitute for the full ell2 harmonic sector.

Three amplitude steps0.002,0.001,0.0005 give two Richardson estimates;
worldline quadrature orders24/40 provide another check. Twenty-four entries
used24 actual workers, each1 native thread. Sixteen entries are resolved by
the stated empirical rule; eight mixed entries evaluate to zero and are not
claimed as signals. No coefficient was fitted or acceptance threshold relaxed.

For illustration only, at chi_h100,t0.7 the coordinate-kernel Hessian is

```text
[ 5.130397462277e-7       0                    0                ]
[ 0                    -3.922275334048e-10    2.032149680759e-8 ]
[ 0                     2.032149680759e-8    -7.804947649055e-7 ]
```

The metric/gauge mixed entry is real and independently checked. It is not
an absorption correction and cannot be substituted into the earlier wave
potential without the full action, background and boundary treatment.

## Verification and failures

The general evaluator passes the independent magnetic-frame geometry check,
full magnetic-kernel reduction, direct matrix-exponential Green functions,
orthogonal covariance, actual coordinate-derivative jets, pure-gradient
gauge invariance, a volume-preserving coordinate shear of ALL jets, Newton
subtraction, and the complete weak Eq5.1 with SI/DH divergence identities.
These are meaningful checks, not a proof of every diffeomorphism Ward identity.

Maximum Hessian step change7.697020e-12 and quadrature change5.028448e-18,
normalized by the frozen entry scale. These are empirical, not rigorous
derivative/error bounds. `scripts/audit_nled_jet_response.py` independently
differentiates selected entries with mpmath's adaptive precision:

- Weak radial-electric Hessian: relative difference1.233020e-15.
- Strong transverse gauge/metric mixed Hessian: relative difference1.068727e-13.
- Literal tensor sums versus projected contractions: maximum5.874527e-58
  on the generic off-background control, including the gradient integrand.

The independent derivative uses the same underlying known action; it is
not an independent physical theory or external research-group replication.

An initial development smoke test exposed a NumPy/mpmath scalar-return
mismatch, repaired before any pilot ledger. After the accepted pilot, an
expanded448-test run failed one new test because that test passed mpf values
to a Fraction-based exact-input helper. The test now supplies rational
strings, as production does. No production equation or scientific output
changed. Both failure details and the failed95.297s receipt are retained in
[development notes](nled_jet_development_notes_20260918.md).

The repaired full suite passes:448 tests in99.285s. Separate native/ringdown
tests were not rerun. No failed numerical pilot is being relabeled successful.

Primary `data/derived/nled-jet-v1/jet_20260918T230824243805Z.json`,34438bytes,
SHA256cd81fc92f4371879c4ca6d6e70d519b15d6d6a00cbcad73c6ad23598bf051415,
75.472793s. Replay `jet_20260918T231038591656Z.json`,34445bytes,
SHA256a012c9c832cb6ad4418b5794f6a8152267766ce43a7d0fd3895529468ff1d3aa,
79.281066s. All scientific fields are exactly equal, excluding timestamp,
runtime and worker telemetry. Audit: `data/index/nled_jet_audit_v1.json`.

## Consequence for the plan

The missing response directions now have a checked evaluator and a genuine
mixed local calculation. The next task is their complete physical mode
insertion, not another local grid. Need proper-time/angular integration,
Lorentzian continuation, constrained fields, corrected background, order
reduction or an equivalent on-shell variational treatment, physical endpoints
and propagated EFT uncertainty. The earlier0.004883 absorption contrast is
still conditional on the derivative-free local model.

A targeted prior-art check already rules out claiming generic coupled QED
black-hole wave equations as new. The [updated plan](research_plan_20260919.md)
records the inspected weak-field equations and the still-unproven distinction
of the proposed all-field magnetic calculation. No new source PDF, observations,
installs, paid work, outreach or deletion. Counted acquisition remains
2,181,846,815bytes. Full EFT/lifetime/observability/quantum distinction remain
unestablished. Next: [physical mode insertion](nled_mode_action_next_gate_20260919.md).
