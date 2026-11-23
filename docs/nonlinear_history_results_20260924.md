# History Explains the Release Mismatch, Not the Generating Runtime

## Evidence

Three bounded GitHub history requests were pinned to the repository commits
already used. Responses are retained in `data/raw/nonlinear-history-v1/`, with
URLs, hashes and commit messages in `receipt.json`. No pagination was needed
for the returned path histories. Exact offline replay passed.

| Path | Returned change history |
| --- | --- |
| posterior/H1L1-INFERENCE_TGR4.hdf | One entry:01d979e6d78d50e39c2d33e80304c814698fe3bb,2026-01-11 |
| config/inference-test-amplitude4.ini | One entry:145c529e81a2cf934e35dc8320ffa7e48b859d22,2026-09-14 |
| tgr/nrsurqnm.py | Five entries spanning2026-07-07 through2026-08-21 |

The configuration commit message describes a v2 data-release update. The HDF
path history has no later modification through the pinned September repository
state. This supports an older retained posterior alongside newer configuration,
consistent with the independently inspected six-mode versus ten-mode metadata.
Commit timestamps date repository changes, not necessarily scientific runs.
Path histories do not prove the absence of earlier differently named files.

The plugin history includes a July package rename and August parent-fit/mode
changes. These are descriptions in public commit messages, not independently
validated scientific measurements. In particular, numerical claims in those
messages about extrapolated parent amplitudes are NOT adopted as our results.
The rename also limits what this single-path history says about January code.

## Decision

Close the bounded public-history audit. Exact January generating code, defaults,
priors and command-line overrides remain unestablished. Do not extend this into
unbounded historical reconstruction or download more posterior files seeking
a favorable match. The selected posterior is not certified as a reproduction
target for the September configuration or revised-paper numerical claims.

Our installed August-pinned plugin tests remain reproducible for those exact
sources and our declared synthetic binary. They do not establish that the
January released run used the same random-amplitude procedure or amplitude
parameter semantics. No Bayes factor, posterior significance or evidence value
was inspected or recomputed in this audit.

This is not a global research blocker: the current implementation can still be
tested as a conditional model. But attributing bias to a published result is
DEFERRED unless exact production provenance becomes available. No contact with
authors or external allegation is made, and no new physics is claimed.

## Next Bounded Experiment

Return to the physically relevant question: whether nonlinear-model uncertainty
can mimic a frequency deviation. Before another experiment, inspect existing
local strain/PSD inventories and select one fixed, documented noise-weighted
comparison with explicit nuisance treatment. Freeze its observable and failure
criterion before evaluating it. Use current pinned code only under its own
name, not as a reproduction of the unqualified released posterior.

The minimum useful result is an identifiable, noise-weighted distinction after
projection over specified nuisance parameters, not another unwhitened waveform
difference. No independent significance or quantum interpretation follows from
a synthetic test. Do not repeat the RNG, mirror-mode or dependency screens.
If no accessible noise/likelihood contract supports this, close this candidate
as a discovery route rather than prolonging prerequisite work.

Added32,112bytes; cumulative retained scientific sources4,290,866,493bytes.
Script:`scripts/nonlinear_history_audit.py`. No jobs remain. Standing objective
is unresolved and remains active.
