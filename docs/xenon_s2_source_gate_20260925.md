# XENON1T ionization-only response: usable nominal release

Previous turn: progress through source acquisition and convention diagnosis.
Current turn: progress through new measured-event/response acquisition and
integrity checks. Full goal active; no new physics or new calibrated limit.
Do not reopen the closed XENONnT433-event fit on the strength of this
different detector/analysis release.

## Provenance

Official repository https://github.com/XENON1T/s2only_data_release,
associated with PRL123,251801(2019). Acquired seven selected files with
`scripts/xenon_s2_source_gate.py`, pinned tree
`5a364bc8709f2561e5a013ddea6993a5a7c8e313`.
All seven sizes and Git blob hashes verified; SHA256 receipts, source tree
and runner hash in `data/raw/xenon-s2-release-v1/`.
Notebook read as JSON/text, not executed. No external code installed.

Readme contract: ER response covers0.05-10keV and includes all selection
losses. Input spectrum in events/(kg day keV) must be integrated over
energy and multiplied by356770kgdays. Separate training exposure is3/7
of search exposure. Background model is intentionally incomplete.

Notebook offers fixed ROI165.3-271.7PE, with16 search events and model-
dependent signal allowances24.6-24.8 for its examples. Its approximate
recast is demonstrated for a WIMP model, not all spectra. Correlated
response uncertainties and cathode-background inputs are not fully released.
Do not assume24.7 universally valid for arbitrary collapse spectra.

## Local validation

`scripts/xenon_s2_integrity.py`, `-W error`, exit0.
Report: `data/derived/xenon-s2-integrity-v1/report.json`.

-Response matrix41energy nodes by199S2 bins, finite and nonnegative.
-Maximum row sum0.06304827: selection probability, not unit normalization.
-Declared column ordering and contiguous S2 edges checked.
-Unit synthetic rate folds identically via vector and explicit row sum.
 The77109.53-event result is a synthetic units test, not a prediction.
-170 search events and73 training events, retained separately.
-Fixed published ROI contains16search events, agreeing with the notebook.
 No ROI selected by scanning these events. Training has1event in that ROI;
 this is not interpreted as a discovery or an independent significance test.
-Poisson no-background-subtraction90% upper bound on the selected mean is
 22.45158events. This is not the authors' nuisance-adjusted allowance and
 not a new physical parameter bound. No efficiency uncertainty propagated.

## Decision

This release passes the nominal response availability gate. It is stronger
for reproducible forward prediction than a bare efficiency curve, but is
not a full public likelihood or universally calibrated confidence procedure.
Keep this route provisionally open for a physical signal feasibility check,
not an unconstrained search for excesses.

Before a collapse prediction: establish valid low-energy photon emission
and deposition spectrum, including neutral-atom charge cancellation. The
MeV proton-only1/E approximation cannot simply be extended to sub-keV.
Check spectral variation against41-node response resolution and the actual
accepted energy support. Establish whether the proposed signal would be
distinguishable from already-published collapse tests; ordinary reproduction
alone does not move the ultimate discovery goal to completion.

Next bounded work: select a published, explicitly normalized low-energy
atomic emission model and test physical domain/response overlap before any
parameter scan. Keep nominal sensitivity separate from a calibrated limit;
do not repeatedly refine synthetic folding checks. No messages sent,
no data deleted, all acquisition/analysis processes terminal.
