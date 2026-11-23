# Coupling Support And Prior Gate

Previous goal turn: progress (conditional parity-coalescence control).
This batch adds a specific likelihood-reuse requirement. No published result
is invalidated and no event coupling constraint is calculated.

## Implementation Search

The archived [2506.14695v2](https://arxiv.org/html/2506.14695v2) identifies
pyRing and imposes small-coupling and decaying-mode restrictions. Its references
link to the general repository and [pyRing 2.3.0](https://zenodo.org/records/8165508),
a 2023 software release, not a verified archive of this 2026 analysis's custom
waveform, configurations or posterior outputs. The bounded title/identifier
search did not establish the exact implementation. This is not a claim that
the authors' code is unavailable everywhere. No unverified release was installed.

## Two Different Prior Models

Let ell be a shared coupling and theta_i event-specific nuisance parameters.
Let S_i(ell,theta_i) be a physical-validity indicator and define

    V_i(ell) = integral pi_i(theta_i) S_i(ell,theta_i) dtheta_i.

A flat base coupling density with globally normalized joint truncation gives

    pi_joint(ell,{theta_i}) proportional to pi0(ell) product_i[pi_i(theta_i) S_i].

Its marginal coupling prior is pi0(ell)*product_i V_i(ell), not generally flat.
Alternatively, specifying a flat MARGINAL coupling prior and conditional
nuisance densities gives pi_i(theta_i|ell)=pi_i(theta_i) S_i/V_i(ell) wherever
V_i>0. These are different generative models. Neither is automatically wrong.
Do not divide out support volumes retrospectively without choosing the model.

For constant likelihoods, posterior equals the actual marginal prior in both
constructions. Tightening caused by V_i is not information supplied by the
observed strain. Physical consistency can legitimately constrain a model, but
must be distinguished from empirical waveform information.

Multiplying single-event posteriors is not automatically an error: with a
common flat BASE pi0 and the globally truncated joint model, their product
reproduces the same support factors. With a flat marginal prior and conditional
nuisance densities, those factors are instead normalized event by event.
The implementation must establish which model is intended before stacking.

## Executed Constant-Likelihood Check

Synthetic dimensionless ell~U[0,2], m_i~U[1,2], valid ell<m_i, L_i=1.
Then V(ell)=1 for ell<=1 and 2-ell for 1<ell<2.
For N events, integral V^N d ell = 1+1/(N+1).

| Events | Joint-truncation ell90 | Flat-marginal ell90 |
| --- | --- | --- |
| 1 | 1.45227744 | 1.8 |
| 2 | 1.26319370 | 1.8 |
| 5 | 1.05771342 | 1.8 |

Quadrature/root solutions agree with independently derived closed forms within
1e-11. Conditional nuisance normalization checks pass at five interior ell
values. This known probability effect is not a simulation of the published
ringdown likelihood or its numerical bounds. No physical units or significance
attach to these example numbers.

## Decision

Do not launch a new single-harmonic parity inference until the exact physical
model, excitation response and joint prior/support normalization are available.
Two local questions have now been resolved: leading common-response parity
splitting is nuisance-degenerate, and support cuts can shape coupling priors.
Do not run more toy variants of these controls; they cannot identify the actual
source of the paper's constraints. Needed evidence is an implementation-linked
prior-only run and a matched data run, plus a response model establishing how
the degeneracy is broken. Mock robustness plots alone do not supply that audit.

If exact source provenance cannot be obtained locally/publicly, treat this
published analysis as background, not an executable next-stage discovery
pipeline. Existing two-mode benchmarks and data remain preserved, with their
separate high-spin/mode-identification gates unchanged.

    .venv/bin/python scripts/coupling_support_prior_control.py --verify

Offline replay passes. Artifact:
`data/derived/coupling-support-prior-v1/report.json`.
All jobs terminal; broad goal active/incomplete; no new physics.
