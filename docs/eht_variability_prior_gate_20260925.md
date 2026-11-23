# Variability evidence and required drift prior

## Decision

Keep the empirical axion fit closed pending a justified source-variability
prior and calibration model. The previous unrestricted-drift result is a
sensitivity stress test, not evidence that M87 actually exhibits such drift.
Conversely, similar nightly images do not establish a sufficiently tight
within-night prior for our two spatial-EVPA modes.

This batch acquired the primary release paper, checked relevant sections,
identified a separate frequency-data warning, and calculated a quantitative
requirement for an eventual external drift prior. Previous turn was progress;
this turn also changes the evidence and next action. No discovery.

## Primary-source evidence

Pinned `https://arxiv.org/html/2509.24593v1` under
`data/raw/eht-variability-source-v1/` with original HTML, parsed sections and
SHA256 receipt. Publisher DOI lookup returned403; the public arXiv source was
used, without bypass. Sections3.2,6.2,7.2,A.4,B.3,B.4 and imaging appendices checked.

The paper finds similar April13/18 nightly EVPA patterns and mostly consistent
image parameters; it expects limited five-day evolution. It also discusses
Faraday-screen uncertainty and varying accretion-flow polarization. AppendixB
records PV instrumental-delay changes, KP polarization-phase drift, APEX
pointing problems and uncertain GLT amplitudes. Different imaging pipelines
handle calibration and averaging differently. These observations support
checking nuisance assumptions; they do not supply the hourly spatial-mode
covariance needed by our model. Its resolved polarization summaries also cannot
be equated directly to the intrinsic20%component polarization in our toy sky.

Official ALMA2021 portal, saved with checksum in the derived directory:
https://almascience.hq.eso.org/alma-data/eht-2021
lists April19 Band7 data but warns of possible PolConvert artifacts affecting
quantitative345GHz VLBI analysis. Do not treat this next-day dataset as an
automatically clean, simultaneous second-frequency validation. ALMA-connected
interferometry and horizon-scale VLBI have different spatial responses.

## Prior-strength calculation

Runner `scripts/eht_drift_prior_requirement.py` exits zero. Report and archived
ALMA page: `data/derived/eht-drift-prior-requirement-v1/`.
Input is the saved full two-night projected design; input SHA256 is recorded.

After eliminating station Jones terms and the four nightly stationary spatial
amplitudes, let G contain the two oscillatory derivatives and D the four hourly
drift derivatives. For an explicitly hypothetical independent zero-mean Gaussian
prior of standard deviation s on each slope (radians/hour), use

    F(s) = G^T G - G^T D (D^T D + s^-2 I)^-1 D^T G.

No paper value was silently substituted for s. Profiled information is evaluated
over s=0.01 through100degrees/hour, plus zero and unconstrained endpoints.
Those endpoints reproduce the previous no-drift/free-drift eigenvalues to
rtol1e-10 and1e-8, respectively. Root finding locates s where the weakest-phase
formal local distance0.3sqrt(lambda_min(F)) reaches a target value.

| Hypothetical slope prior SD, degrees/hour | Formal local distance range |
| --- | --- |
| 0.1 | 6.945-7.897 |
| 0.3 | 3.702-3.904 |
| 1 | 1.432-1.501 |
| Unconstrained | 0.622-0.753 |

The weakest-phase local distance equals3 at s=0.39832375degrees/hour and5 at
s=0.19124147degrees/hour. These targets are sensitivity diagnostics, NOT3sigma
or5sigma detections, false-positive rates, physical upper limits or promises.
They are conditional on our illustrative sky, a0.3rad signal,4.8day period,
thermal-error model, linear expansion and chosen nuisance parameterization.
The prior refers to each spatial-mode slope, not a universal bound on every
pixel or the unresolved ALMA EVPA. Its Gaussian independence assumption needs
its own justification. An arbitrary tight prior would manufacture precision.

## Next evidence requirement

Before another physical fit, a candidate source must provide a justified
joint stochastic model for the horizon-scale polarization modes, or data that
constrain their drift and covariance without reusing the same evidence twice.
Check primary GRMHD variability studies and available simulation movies for
that specific output, including Faraday propagation and image-resolution
effects. A generic orbital timescale or total-intensity variability curve is
not a substitute for a spatial-polarization covariance.

Do not download the large Band7/L1 packages merely to increase sample volume.
The345GHz conversion warning, temporal mismatch and spatial-resolution mismatch
must be resolved first. Do not use the2021 nightly similarity to set an exact
zero-drift prior. No further detector tuning or observed axion scan is authorized
by these diagnostics alone. All processes terminal; overall goal active.
