# Nonlinear Sampler Audit: Reproducibility Concern Persists

## Result

The inspected pinned PyCBC path evaluates a stochastic early-time waveform
without explicit parent-amplitude integration or latent draw coordinates in
the supplied configuration. This is stronger than the earlier plugin-only
observation, but is still a source audit, not an executed production diagnosis.
No published Bayes factor is declared wrong and no astrophysical result follows.

Pinned PyCBC commit: `b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae`.
Source root: `data/raw/nonlinear-sampler-source-v1/`.
Author URLs and hashes are in its receipt. The accompanying plugin and
configuration pins remain as recorded in the preceding audit.

## Call Path

1. `bin/inference/pycbc_inference:94` seeds `numpy.random`. Model construction
   reads configuration; the command-line seed is not passed as a model keyword
   at that construction site.
2. `pycbc/inference/sampler/dynesty.py:78` obtains the scalar model callback;
   line 149 passes it to `dynesty.NestedSampler`. Dimensionality comes from
   the declared model sampling parameters, not additional parent-fit draws.
3. `pycbc/inference/sampler/base_cube.py`, `CubeModel.log_likelihood`, maps
   the sampling vector to parameters, updates the model, checks the prior,
   then reads its likelihood once. There is no draw-average loop here.
4. Previously retained `hierarchical.py:182` updates submodels and sums their
   likelihoods, again without a parent-draw integration loop.
5. `models/base.py:405` resets statistics on update. `models/gaussian_noise.py:431`
   clears the waveform cache; it does not memoize a deterministic result at
   the same parameter position across subsequent updates.
6. Previously retained `gated_gaussian_noise.py:780` generates a waveform
   when that cache is empty; `waveform/generator.py:145` forwards parameters.
7. Plugin `nrsurqnm.py:602` initializes `default_rng(None)` unless a waveform
   seed is provided. Its configured early-time branch draws new amplitudes.

These observations do not exhaust all external runtime overrides, plugins,
installed-version differences or modifications used to produce released HDF
files. Production HDF configurations and runtime logs have not been compared
to these source/config pins. That distinction must remain in any report.

## Executed Check

`scripts/nonlinear_sampler_seed_control.py` repeats the local RNG construction
with the command-line-style legacy seed reset before each call. The fresh
generators differ; explicitly seeded generators agree. Both runs pass and
reproduce the same boolean report. This uses local NumPy 2.5.3, not the
author-pinned 2.3.5, and is not a waveform test or sampler-bias estimate.
Artifact: `data/derived/nonlinear-ringdown-inventory-v1/seed_control.json`.
Source integrity replay also passes against the pinned Git blobs.

The earlier Gaussian integration control is not repeated or expanded. Fixing
a seed or substituting a mean waveform would not propagate the stated nuisance
uncertainty. Valid treatment needs a specified nuisance model and a sampler or
quadrature that actually integrates it. No patch is made to the author's model.

## Decision

Do not launch production inference from these configs as though the likelihood
were a verified deterministic nuisance-marginalized function. The next useful
evidence is runtime-level: repeated fixed-parameter waveform/likelihood values
and their spread, compared with the actual released run metadata. The main
local environment lacks pycbc, lal, lalsimulation, tgr and dynesty. This batch
does not install them or claim a runtime result.

Before such a run, qualify a bounded isolated runtime and required surrogate
asset size/license using pinned requirements; inspect existing pilot environments
before downloading anything. Retain the source-level issue even if runtime
qualification fails. No additional analytic toy grids or arbitrary exponent
scans are warranted. A confirmed computational issue would improve reliability,
but would still not constitute new gravity or a quantum-GR bridge.

Added 183,591 bytes; cumulative retained sources 4,037,331,060 bytes. Fetch
script: `scripts/nonlinear_sampler_source_fetch.py`. No upstream code executed,
no installations, no full fit, no running jobs. Goal remains active.
