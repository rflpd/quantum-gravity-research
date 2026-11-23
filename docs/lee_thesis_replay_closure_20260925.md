# Thesis-Only Force Replay Closure

## Decision

Close the current thesis-only Newtonian/Gaussian constraint replay pending
matching run-level apparatus inputs. This is a reproducibility limitation of
our available inputs, not a rejection of the experiment or of the model.
No fit, empirical Gaussian bound or discovery has been produced.

The previous batch made progress by enumerating missing run positions. This
batch completed the planned bounded public-link check. Keep all measurements,
sources, extraction scripts and failure records. No additional deletion.

## Public Search Record

Checked on 2026-09-25:

- University item page
  `https://digital.lib.washington.edu/researchworks/items/971237d1-100a-41ae-9027-d1bbce8cf315`
  returned HTTP 403 in the browser tool. Attachment enumeration could not be
  completed; do not claim the repository contains only the thesis. No bypass.
- `https://www.npl.washington.edu/eotwash/short-range-gravity` was inaccessible;
  this was a guessed path, not evidence about a data release.
- The correct group page
  `https://www.npl.washington.edu/eotwash/inverse-square-law` was accessible.
  Its recent-publications section links the Lee thesis and arXiv paper. No
  matching run-state release was located in these links.
- Searches: `site.npl.washington.edu eotwash Lee 2020 inverse square data supplement`,
  `"John Lee" "Fourier-Bessel" data`, and
  `"101101" "Lee" "2020" data supplemental gravity`.
  No matching apparatus log or response deposit was located. This is bounded
  search coverage, not proof of global unavailability.
- Did not retry the denied publisher download, access the private Windows
  share, send messages or execute third-party code.

The cached group page's complete hyperlink inventory and SHA256 are saved in
`data/raw/lee-followup-v1/receipt.json`; acquisition metadata for the cached
page remain in `data/raw/short-range-response-v1/receipts.json`.

## Distinct Lead Found

[Altamura et al., arXiv:2402.13057v2](https://arxiv.org/html/2402.13057v2)
uses the same apparatus's rotational-noise spectrum to constrain CSL and
studies hypothetical geometry changes. Its Table 2 supplies a noise budget
and geometry; Eqs.1-6 and Appendix A supply the stochastic torque model.
These are published results to reproduce, not a novel idea discovered here.
The HTML header identifies v2 as 18 June 2024; its dynamic displayed date
must not be treated as a new revision. The model is CSL, not automatically
the original Tilloy-Diosi/DP model. No claimed strongest-current bound.

Pinned HTML: 271,782 bytes, SHA256
`e3cd872df58eb9fd1ea11c636391522ecad82ec3ad9c9f7c5caf36e0e8e06eca`.
Runner: `scripts/lee_followup_source.py`; no retries, 2MB cap, 30s timeout.

## Next Bounded Theory-to-Observable Test

Determine whether the original regularized TD generator already pinned here
predicts a rotational torque-noise quantity directly comparable with a measured
total noise budget. Derive it from the generator, not by copying a CSL bound.
Fix Fourier normalization, Gaussian width and one/two-sided PSD conventions.
Require a positive quadratic form and zero response for an exactly
axisymmetric continuous density rotating about its symmetry axis; verify
against an independent derivation before apparatus integration.

First inspect the primary PDF and master-equation conventions, since rendered
equation transcription can be wrong. Compare the published CSL kernel only
as a normalization control. Do not start geometry optimization or parameter
scans. If the model-to-noise mapping needs unmeasured calibration, report the
gap rather than subtract thermal noise to obtain a spurious discovery.

The prior `collapse_validation_results_20260921.md` already closed the
Pathfinder background-subtraction criticism as known prior art. Do not reopen
that objection, relabel published CSL results as new, or assume mechanical
noise proves quantum gravity. This next test concerns a specified generator's
observable, not a replacement definition of the overarching research goal.

All processes terminal; no scientific numerical code changed in this batch.
