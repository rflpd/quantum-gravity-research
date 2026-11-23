# XENON ER response and normalization check

Previous goal turn: progress through verified event acquisition. This batch:
progress through a source-grounded normalization check. Goal remains active;
no quantum-gravity finding, new limit, or independent experimental validation.

## Evidence

Primary source https://arxiv.org/pdf/2207.11330v2 acquired with bounded read;
SHA256 `e52777eae2640d45334340279008a60cc99182cd7c9868250f2293e9133500b2`.
PDF and extracted text retained under
`data/derived/xenon-er-response-gate-v1/`. PDF page7 Figure5 visually checked.
Its displayed background is in reconstructed-energy event-rate units, not
an incident-photon spectrum. Exposure is1.16tonne-year. Methods use a
skew-Gaussian response and variable low-energy efficiency in the likelihood.
The 10keV discontinuity reflects WIMP-region blinding, not new physics.
Do not confuse the efficiency-corrected quoted average background with the
already-selected background curve supplied for Figure5.

## Executed numerical check

`scripts/xenon_er_response_gate.py`, run with `-W error`, exit0.
Report pins source and runner hashes; input archive-member hashes rechecked.

Diagnostic window [1,29.8]keV chosen as a round interval inside both released
grids, not by optimizing residuals. Event energies were already inspected in
the earlier integrity batch, so this is not a blinded or preregistered test.
No inference or exclusion reported for this window.

-Observed423events.
-Exposure times integral of released background:423.018985455events.
-Dense-grid Simpson cross-check:423.018985393events (difference below0.001).
-Incorrect extra multiplication by efficiency:341.422854928events.

Interpolation uses a union of table knots without endpoint extrapolation;
piecewise-linear background integration is exact for that representation.
The diagnostic product of two piecewise-linear curves uses exact per-segment
Simpson integration. Interpolation across a tabulated discontinuity remains
a plotting-level approximation, not a validated detector implementation.

The near count agreement supports units/normalization, but the curve was fit
to these events. It is neither an independent prediction nor evidence of
goodness-of-fit at every energy. The artificial deficit from double-applying
efficiency must not be called a measured signal.

## Forward-model requirement

For a new incident differential rate r(E_true), the expected selected rate is

  mu(E_rec) = exposure * efficiency(E_rec)
              * integral K(E_rec | E_true) r(E_true) dE_true.

Here K includes energy smearing and reconstruction bias; it is not a delta
function by default. The public efficiency table alone does not specify K.
The published total fitted background is already on the left-hand side of
this mapping and must not be corrected again.

Missing locally: energy-dependent skew-response parameters and uncertainties,
numerical efficiency uncertainty model, component nuisance templates/covariance.
Background-free count exclusion would avoid background subtraction but would
still need a calibrated lower bound on signal acceptance to bound a physical
collapse parameter. Do not silently fix these missing quantities to zero.

The APS2026 supplemental landing URL was inaccessible through web tool today;
no payload acquired and no repeated bypass attempt. ArXiv2026 supplement
already in the local PDF supplies a phenomenological signal formula but is
not a replacement for detector calibration or the restricted newer RDF data.

Next concrete source is the collaboration's signal-reconstruction/calibration
paper PRD111,062006(2025), cited in the already-acquired2026 paper. Inspect
its numerical response specification before any fitting. If no usable
response is supplied, close new empirical fitting on this release rather
than continuing precision checks of the same nominal curve.
All jobs terminal; no deletions or external messages.
