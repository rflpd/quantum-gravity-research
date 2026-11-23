# Short-Range Gaussian Constraint Gate

## Primary Experiment Inspected

Lee et al., https://arxiv.org/pdf/2002.11761v1 and
https://doi.org/10.1103/PhysRevLett.124.101101. Measures torque harmonics from
patterned attractor/detector bodies over52micrometres to3mm. Its reported
gravitational-strength Yukawa range limit is38.6micrometres at95% confidence.
The analysis uses95three-harmonic measurements,17apparatus parameters and
profiled Yukawa fits. Some nuisance errors propagate into measurement errors;
others are constrained during fitting. Display points are combined only for
plotting. Supplementary material is identified as containing numeric torques
and signed-alpha results, but preprintv1 leaves its URL as a placeholder.

The official group page https://www.npl.washington.edu/eotwash/inverse-square-law
links this experiment. A current bounded search also found2026review2605.18212;
it served only to locate work, not as an independent dataset or source for a
new constraint. We have not established an exhaustive strongest-current bound.
The publisher page exposed subscription-required supplemental access in the
browsing session. No supplementary torque table, response code or nuisance
covariance was acquired; no access bypass, purchase or external contact.

## Exact Force-Law Mismatch

Our Gaussian convention implies, for point masses and x=r/sigma,

    V_G/V_N = erf(x/2),
    F_G/F_N = erf(x/2)-x/sqrt(pi)*exp(-x^2/4).

The latter follows by differentiating the potential, not simply replacing
potential suppression with force suppression. It tends to0 as
x^3/(6sqrt(pi)) at small x and to1 at large x.

A Yukawa addition instead gives

    F_Y/F_N = 1+alpha*(1+r/lambda)*exp(-r/lambda).

Matching its zero-distance limit to the Gaussian requires alpha=-1. Its
leading small-distance ratio is then r^2/(2lambda^2), not a cubic term.
Thus no constant alpha,lambda exactly maps the Gaussian force at all distances.
These are elementary derived identities, not a new gravitational theory.

At finite separation a model-specific approximate response mapping might be
possible, but matching at one point does not transfer a confidence interval.
The measured observable here is a signed geometry-weighted torque harmonic,
not an isolated point-pair force. Torque cancellations also invalidate a naive
argument that pointwise force suppression must monotonically suppress each
measured harmonic by the same fraction.

## Decision

Gaussian exclusion mapping NOT QUALIFIED with the sources acquired. In
particular, do not assert sigma<38.6micrometres, identify sigma with Yukawa
lambda, or state that the diagnostic1mm value is allowed. Existing force tests
are plainly relevant, but a new confidence bound requires their response and
statistical treatment. This gate is not evidence that Gaussian smoothing evades
existing constraints or that the original experiment is inadequate.

Required reproduction inputs before a numerical bound:

- Per-displacement signed torques, errors, harmonic definitions and corrections.
- Attractor/detector density and pattern geometry, thickness/coating information.
- Calibration, zero-separation, roughness and other floated nuisance treatment.
- A validated response for the Gaussian kernel with the same convention.
- A defined likelihood/profiling method checked against the published Newtonian
  and at least one signed Yukawa result before interpreting Gaussian output.

No digitized exclusion-curve surrogate, independent-point likelihood or
invented uncertainty has been constructed.

## Provenance And Next Action

data/raw/short-range-response-v1/ holds the preprint856030bytes and official
group page258077bytes, with URLs, HTTP200, UTC and hashes:

    PDF: ffcddf6d2c1a758f07112a3125ae8583254a3089b1022ac2cf459a052652504c
    HTML: d0ec1662baa27fbefc4c7de3435ef371cafe6f91a7fe26474f18c5cbff92ebb1

scripts/short_range_sources.py is the bounded acquisition runner. No numerical
model/tests changed in this source-gate batch; no fit or active process.
The current source gate is incomplete, not globally blocked research.

Next bounded action: inspect the openly linked accepted manuscript via
https://link.aps.org/accepted/10.1103/PhysRevLett.124.101101 for its concrete
supplement/response references and determine whether a public author deposit
is available. Record absence/access restrictions if found, rather than retrying
the same paywalled path. If no response-ready data are reachable, close this
particular empirical mapping and do not continue sigma scans. Existing kernel
and positivity findings remain preserved; no quantum-gravity discovery.
