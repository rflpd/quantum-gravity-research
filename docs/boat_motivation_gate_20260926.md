# BOAT motivation and Carpet event audit

Date: 2026-09-26. Previous batch: progress (release schema and checksum verified,
observations separated from model curves). This batch traces the observational
claim. No new physics, independent experimental confirmation, or new limit.

## Sources

Bounded downloads and receipts:

- `data/raw/boat-motivation-v1/paper.html`, arXiv:2511.15542v2,
  167519 bytes, SHA256
  `fa43b04ba56c70e46eccf11532b54f2058804e8df5445965531571d9ba02267a`.
- `data/raw/carpet-event-gate-v2/paper.html`, arXiv:2502.02425v1,
  286186 bytes, SHA256
  `050e41dec3d786c554b09526bf95bfc1cd524120a36710a3580ed5e0e81b158b`.
  An initial mistaken request for nonexistent arXiv v2 returned 404; its receipt
  remains in `data/raw/carpet-event-gate-v1`. Directory v2 means our acquisition
  revision, NOT the paper version. Do not repeat the incorrect request.

## BOAT forecast, not a measured excess

[Rescic et al., v2](https://arxiv.org/abs/2511.15542v2) motivates a search above
30 TeV but explicitly lacks analyzed signal or upper limits there and sets no
LIV bound. It assumes an intrinsic spectrum extending to those energies and
estimates short-exposure sensitivities by square-root rescaling of annual
sensitivity. It excludes the inconclusive Carpet event from its analysis.

Thus the inspected release is useful for reproducing a conditional forecast,
not evidence of a detected transparency anomaly. Close the proposed empirical
fit to that release; do not manufacture high-energy non-detections from a
sensitivity curve. The earlier eight-point audit applies to its downloaded
table, not to every GRB221009A observation in the literature.

## Separate Carpet observation

[Carpet-3, v1](https://arxiv.org/abs/2502.02425v1) reports one photon-like event
with estimated energy 300(+43,-38) TeV. Its classifier tail is about 3e-4 among
simulated hadrons. Six comparably selected background events in 667 live days
give a daily coincidence probability about 9e-3. The paper's data are available
on reasonable request, not deposited in the inspected source. These are
distinct tests; their probabilities cannot simply be multiplied or complemented
to establish posterior source membership.

Local arithmetic check: `-expm1(-6/667)` reproduces about 0.008955, and the
earlier two-event selection gives `-expm1(-2/667)` about 0.002994. This checks
only the stated rate arithmetic, not calibration, sample selection, association,
or trials. The underlying events and classifier were not independently rerun.

## Statistical interpretation

This is standard probability reasoning, not a newly discovered theorem:

```
P(photon | selected) = prior_photon * efficiency_photon
  / (prior_photon * efficiency_photon
     + (1-prior_photon) * efficiency_hadron).
```

A small hadron-selection probability alone supplies neither the photon prior
nor the photon efficiency. A chance-coincidence tail similarly is not the
posterior probability of a background origin. Background includes genuine
Galactic photons as well as hadrons, so particle identification and burst
association must remain distinct. Any new-physics inference further requires
comparison to conventional origins and propagation scenarios. No accusation
of a flawed detector measurement follows from this distinction.

## Decision

Retain Carpet as a published candidate, not a confirmed GRB photon or our
discovery. Without released events/simulation and an association model, do not
run a new-physics fit pretending those inputs are known. No external request
sent. Close the BOAT forecast-only path for empirical inference. Reopening
requires measured high-energy likelihood inputs or independently validated
association information, not another attenuation-curve replay.

Next work should return to a publicly reproducible likelihood route rather
than continue this chain of forecasts and single-event interpretations. Consult
existing route history before choosing that route. Broad goal incomplete;
all jobs terminal.
