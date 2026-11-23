# GPS Processing Response Gate

Previous ground inventory was progress: exact timestamp coverage and historical
configuration were established. This batch addresses how a physical perturbation
could enter estimated clock products. No measured amplitudes were fitted.

## Primary Sources

The [GipsyX paper](https://arxiv.org/html/2004.13124v1), sections 4.3-4.5,
describes modeled range/phase with transmitter and receiver clocks, propagation,
atmospheric terms and phase ambiguities. Estimation uses filtering and smoothing
with time-dependent parameters. Its section 6.1 describes operational network
products. This supplies the measurement structure, not the exact settings or
transfer function of our 2024 file.

[JPL APPS](https://apps.jpl.nasa.gov/underhood) instead describes a downstream PPP
use case holding satellite orbit/clock products fixed while estimating receiver
parameters. Its receiver-noise specification cannot simply be assigned to the
joint network that generated our CLK. The
[metadata format](https://sideshow.jpl.nasa.gov/pub/JPL_GNSS_Products/README/metaFileFormat.html)
has a ReferenceClock field; its example is not our product's metadata.

The browser could not open the
[2024 IGS report](https://files.igs.org/pub/resource/technical_reports/2024_techreport.pdf),
but bounded local download succeeded. Read JPL chapter, printed pages 109-112.
It identifies the exact 30S_CLK.CLK product family as satellite AND station
clocks, daily solutions spanning 30 hours, and an IGS20 reprocessing release.
It records changes in weights and troposphere modeling and a ground-network
expansion from 80 to 120 stations. These details strengthen the existing warning
that our IGS20 product generated September 2024 is not verified identical to
the authors' earlier legacy product. They do not uniquely establish its software
version or processing configuration. No exact per-link weights, normal equations,
cross-clock covariance or new-field injection transfer is supplied in this chapter.

Four sources retained under `data/raw/gps-processing-sources-v1/`, with URL,
time, size and SHA256 receipts. PDF text generated with `pdftotext -layout`;
the PDF is the authoritative retained source. Total downloaded bytes 31,586,275.

## Linearized Response Requirement

Let z be the vector of link observations in time units, x the fitted clocks,
eta the other nuisance parameters, and a a specified physical field amplitude:

    z = A*x + B*eta + p*a + noise
    X = [A B]
    response_in_estimated_parameters = (X^T W X)^(-1) X^T W p

This expression assumes full column rank after reference fixing, fixed weights,
linearization, and no stochastic prior. With priors/filters it must be replaced
by the actual estimator's linear response. CLK alone does not supply X, W or p.
The covariance and signal response must be transformed with the same estimator.
Formal per-epoch errors are not the required full covariance.

## Counterexample To An Assumed Ground Null

`scripts/gps_processing_response.py` checks a clock-only synthetic network:
three satellites, two ground receivers, one ground clock fixed as reference.
Six links have satellite-minus-receiver sign convention. Equal injected link
responses give zero fitted response for the other ground clock. Unequal links
give a nonzero ground response, equal under unit weights to the mean difference
between the two receivers' link responses. Reweighting the identical links
changes that ground coefficient from 0.0033333 to 0.001 seconds per arbitrary
unit injection amplitude. These are chosen synthetic coefficients, NOT observed
clock shifts, a physical field normalization, or actual GPS delays.

Six checks cover equal-link cancellation, analytic unequal-link response,
projection, residual orthogonality, clock-degenerate injection recovery, and
weight dependence. Two separate unit tests check analytic weighted elimination
and reference-relabel invariance. No synthetic significance claim is made.

## Decision And Next Batch

Do not subtract HOB2 and call it a calibrated physical null. The same-clock-species
argument does not determine its response after network estimation. Exact unknown
processing is now a named prerequisite, not a reason to accumulate more spectra.

Next make one bounded attempt to locate the week-2300 solution summary and
corresponding native product metadata in official listings. Check whether they
identify a reproducible configuration and an accessible injection path. If they
do not, close the current processed-product physical-attribution pilot, preserving
the access/parser work, and redirect to published data with an explicit measured
response and likelihood. Do not install licensed software, fetch raw global
tracking data, or begin another peak search merely to keep this route running.
No new physics or independently checked discovery; the ultimate goal remains open.
