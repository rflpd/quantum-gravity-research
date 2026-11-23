# Nonlinear Ringdown Source Audit

## Findings

Source-level qualification concern, not an empirical refutation or discovery:
the configured early-time removal waveform is stochastic unless a waveform
seed reaches the plugin. The reviewed configuration does not supply one.
Whether the sampler or waveform machinery injects it remains unverified.
No upstream tests or waveform generation were executed.

Pinned plugin: `93f98891ab2eb3431dcff3727116eca8eb5dc1a2` at
https://github.com/yi-fan-wang/TestingGR_with_Gravwaves/tree/93f98891ab2eb3431dcff3727116eca8eb5dc1a2
Pinned PyCBC: `b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae` at
https://github.com/yi-fan-wang/pycbc/tree/b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae
Both were identified from the retained requirements file, not latest main.

## Exact Source Locations

Under `data/raw/nonlinear-ringdown-source-v1/`:

- `plugin/setup.py:37`: custom approximant maps to `gen_nrsur_remove_qqnm`.
- `plugin/tgr/nrsurqnm.py:399`: early-time threshold 0.002 seconds.
- Lines 600-602: per-call `default_rng`, optional keyword seed, otherwise None.
- Lines 620-642: at configured toffset=0.001, Gaussian branch uses grid-fit
  scatter, drawing real/imaginary parent amplitudes separately.
- Lines 645-652: quadratic amplitudes multiply parent amplitudes and an
  interpolated coupling. This is not simply additive Gaussian waveform noise.
- Lines 662-691: without frequency/damping deviation keys, the model subtracts
  q times the target. Thus h(q)=h_NR-q*Q; q=0 preserves baseline, q=1 removes
  the target. Actual remaining target amplitude is 1-q under the decomposition.
  Frequency-test keys instead trigger an added shifted component; do not
  transfer the amplitude-only endpoint interpretation to those runs.
- `plugin/tests/test_nrsurqnm_parent_fit_draw.py:55`: upstream test explicitly
  expects unseeded variability. Lines 61 onward test seeded reproducibility.
  We inspected these tests as text only.
- `pycbc/pycbc/inference/models/hierarchical.py:182`: adds submodel log
  likelihoods. No cross-segment term or draw integration appears in this method.
- `pycbc/pycbc/inference/models/gated_gaussian_noise.py:696`: forms the
  gated/inpainted residual quadratic form for the generated waveform.

This resolves the amplitude convention and stochastic branch, but not the
end-to-end integration contract. A command-line sampler seed is not by itself
evidence that an optional waveform keyword is supplied. Conversely, lack of
integration in these two methods does not prove it is absent everywhere.
Do not describe this as a confirmed sampler bug or claim a Bayes-factor bias.

The baseline NRSur7dq4 is not registered to this removal function. Its six
quadratic labels do not establish a physical six-mode truncation. Upstream
stock waveform dispatch still needs inspection before a stronger statement.
Fixed time, sky and offset parameters avoid an obvious varying-gate issue;
colored-noise cross-segment factorization remains a separate qualification.

## Independent Mathematical Control

For synthetic scalar data d=q*a+n, a~N(mu,tau^2), n~N(0,sigma^2), exact
marginalization yields d~N(q*mu,sigma^2+q^2*tau^2). Numerical quadrature agrees
within 1e-10 for q=0,0.5,1. Jensen's inequality gives
log E[L] >= E[log L], with equality at q=0 in this control and positive gaps
otherwise. This is a known identity, not new physics or a GW250114 bias estimate.

An unbiased random likelihood estimate can be used in specialized augmented
algorithms; random evaluation alone does not establish that such an algorithm
is in use. A fixed seed provides determinism but is not nuisance integration.
A mean-waveform calculation likewise omits scatter and is not a substitute.

Script `scripts/nonlinear_ringdown_marginal_control.py` and artifact
`data/derived/nonlinear-ringdown-inventory-v1/marginal_control.json` retain
parameters and results. Exact replay passes. No actual surrogate fit was run.

## Decision and Next Check

Keep production deferred. Next inspect pinned sampler dispatch and waveform
parameter plumbing for seed propagation, repeated likelihood caching, and any
explicit nuisance sampling/integration. Bound this to one source audit, <=4MiB
additional retained text. If unresolved, do not reproduce the reported evidence
with an uncontrolled random likelihood. No new toy grid is needed.

A defensible waveform-level experiment must either integrate the nuisance
model or sample its latent variables explicitly and retain an independent
noise/gating control. That requirement precedes interpreting nonlinear
omission as a beyond-GR frequency shift. Existing theory/convergence gates
are unchanged and no full unification claim follows.

Acquired 449,147 bytes of source/metadata; Git blob and SHA256 checks pass,
offline source replay passes. Cumulative retained sources: 4,037,147,469 bytes.
No installation, external code execution, bulk posterior acquisition or running
job. Standing goal remains active, with no new-physics finding.
