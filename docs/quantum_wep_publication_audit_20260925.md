# Quantum-WEP publication and calibration audit

## Evidence update

The previous cleanup turn verified retention, not new physics. This batch
changes the scientific source baseline and the inference decision.

The [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13524038/)
has DOI 10.1126/sciadv.aeh4502, not the identifier inferred from the Dryad ZIP
filename. Published 2026-08-28, it reports eta=(-2.7 +/- 4.7)e-7 and corrected
phase -0.10 +/- 0.17 rad. Earlier local numbers describe the preprint.
Table 1 includes a phase-skewness contribution 0.01 +/- 0.03 rad.
The out-of-plane imaging contribution remains 0.00 +/- 0.16 rad and survives
switching. The z velocity is estimated, not directly measured. The separate
image-plane rotation calibration does not measure that offset.

The [Dryad record](https://datadryad.org/dataset/doi:10.5061/dryad.4xgxd25rg)
retains filename data_for_aeh0529.zip and the preprint result. Do not rename
the archive or silently associate its figure products with revised published
numbers. The described Fig. S6c product concerns image-plane rotation.

## Access and limitations

The article's actual supplement link is
https://pmc.ncbi.nlm.nih.gov/articles/instance/13524038/bin/sciadv.aeh4502_sm.pdf
Browser fetch failed with cache miss. A bounded local curl GET (30 seconds,
4 MiB limit, no retry) returned 1817 bytes of HTML, not a PDF. SHA256 of that
response: 13a1a4edfd7ec1262dceaf3b783ff15b66bef08d30389f3bf89e7435af2fe781.
It is not accepted as scientific input. Temporary response was downloaded to
/tmp/jwst-aeh4502-sm.pdf; file-type inspection identified HTML.

The standard publisher supplement URL with aeh4502 was inaccessible through
the browser tool. The earlier guessed aeh0529 supplement URL is not evidence
of missing materials. PMC main text is accessible at the direct PMCID URL;
the PMID redirect instead displayed a browser check. No access controls were
bypassed. Main text was browser-inspected, not locally hash-pinned.

## Decision

Close OUR constant-eta discovery-fit attempt with currently verified inputs.
Reason: no independently qualified common-offset likelihood or calibration
has been acquired. This is a data-qualification closure, not a falsification
of WEP, the authors' result, or possible uses of their data. The supplement
exists but its contents have not been inspected. Do not claim absence of
calibration, fit figure averages, invent independent errors, or retry unchanged
download endpoints automatically. Prior 403 receipts and algebra stay intact.

Reopen only upon independently validated calibration products or a specified
modulated signal with timestamps, response, and noise information that passes
identifiability checks. Reconcile preprint/published data versions first.

Next research selection must require an accessible numerical likelihood or
data+covariance, a physically derived signal distinct from calibrated nuisance
effects, and an independent validation observable. Review those prerequisites
before another download or parameter sweep. Heavy-field, pulsar numerical,
GW, and cosmology closures remain unchanged. No discovery or live job.
