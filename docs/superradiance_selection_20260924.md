# Superradiance: candidate qualification, not a discovery

Date: 2026-09-24. Previous turn: progress, closing the shield-calibration gate.
This batch inspected the direction-selection and heavy-curvature reports and
searched the current ledger for prior superradiance work. The earlier
`published_results_first_plan_20260915.md` mentions this mechanism, but no
completed empirical superradiance analysis was found in the inspected records.
Heavy-field and nonlinear-ringdown closures remain in force.

## Scope and sources

Candidate physical hypothesis: a specified ultralight scalar with sufficiently
weak self-interaction changes the observable black-hole mass-spin distribution
through superradiant extraction of rotation. This is beyond-standard-particle
phenomenology on a gravitational background, NOT a theory of quantum gravity.
Even detection would not by itself establish string theory or GR/quantum
unification. Its relevance is a falsifiable matter-gravity interface.

[Ning, Safdi, Welch, 2607.01317v1](https://arxiv.org/html/2607.01317v1)
reports no axion evidence in its binary-black-hole population analysis.
Inspected: abstract, rate equations 4-6, supplement A-B, and parts of G.
It includes alternative natal-spin and mass-dependent models; those are
already prior art. Its saturation prescription contains a delta component.
The paper describes joint posterior-sample pairing and waveform mixtures.
These are source-reported methods, not independently reproduced results.
No numerical exclusion from it is adopted here.

[Hoof's bhsr repository](https://github.com/sebhoof/bhsr) provides code and
redistributed mass/spin samples linked to
[2406.10337](https://arxiv.org/abs/2406.10337).
The README lists M33 X-7 joint samples and separate IRAS 09149-6206 inputs
with original references. Its data directory is accessible through the web.
No commit, data bytes, original priors or source-model consistency have yet
been verified. README availability is not successful scientific reproduction.
The older X-ray products are not the newer paper's GW population inputs.

## Test contract before data acquisition

The generic rate-marginalized, fixed-detection-count population likelihood is

    L(Lambda) proportional to alpha(Lambda)^(-N)
      * product_i integral L_i(d_i|theta) p_pop(theta|Lambda) dtheta,
    alpha(Lambda) = integral p_det(theta) p_pop(theta|Lambda) dtheta.

For continuous populations one can estimate each event integral from posterior
samples using p_pop/pi_PE weights, up to event evidence independent of Lambda.
This is a standard likelihood requirement, not a finding that a cited paper
omitted it. Detector selection, parameter-estimation priors, source-frame mass,
paired component samples and population normalization need explicit treatment.
In particular a population delta component cannot simply be evaluated at
ordinary continuous posterior draws. Conditional-density integration or a
controlled finite-width physical forward model is required. This is a
numerical-measure issue, not evidence that the source implementation is wrong.

One promising but unqualified question is whether constraints remain stable
under a physically derived finite-time spin evolution, instead of an exact
saturation pile-up. This must first be checked against existing trajectory
analyses, including [Witte and Mummery, 2412.03655](https://arxiv.org/abs/2412.03655)
and [their public code](https://github.com/SamWitte/Axion_SR).
Those were identified at search-record level only this batch. Do not claim
finite-time evolution or self-interaction modeling as a new invention.

## Next bounded batch

1. Inspect the two trajectory/inference primary papers for this exact question,
   including released-code links and mathematical treatment of saturation.
2. Identify one physical regime where their approximation error is not already
   bounded, or conclude the proposed question is covered. Do not manufacture
   novelty from different notation or a different sampler.
3. Only if a genuine unresolved discriminator survives, pin one repository
   commit and inventory exact source/data products, priors and sizes. Read
   source before running it; no blanket installation or catalog download.
4. Specify an independent baseline and an error-controlled comparison before
   numerical work. Require an observable effect large enough relative to
   measurement and astrophysical uncertainties, not just a changed curve.

Cap: two additional primary full texts plus their linked repository metadata;
at most 25 MiB retained sources, serial acquisition, 100 GiB free-space floor.
No production posterior fit or 32-worker sweep at this qualification stage.
Stop this question if covered, unidentifiable, or lacking justified inputs.
This is one qualification batch, not permission for an endless preparatory chain.

## Accounting

This batch: source inspection and a concrete likelihood/novelty contract only.
No data download, numerical fit, package installation or background job.
Local scientific-source ledger unchanged at 4,290,866,493 bytes. Web sources
not archived locally. No empirical discovery or independent review established.
The full research objective remains active and unresolved.
