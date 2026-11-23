# IceCube Decoherence Candidate Gate

## Why This Candidate

Previous batch made progress by closing the uncompetitive Lee/TD100um test.
Search of local docs and data/index found no IceCube/neutrino-decoherence
entries. This is a distinct candidate, not reopening the laboratory route.

Plain-language question: could loss of quantum coherence change the energy
and direction distribution of neutrinos travelling through Earth? This is an
existing experimental approach to specified phenomenological models. It does
not identify a unique quantum-gravity theory or establish microscopic black
holes. The nonrelativistic TD model is not being applied to relativistic
neutrinos by substitution.

## Primary Sources And Status

[IceCube official release](https://icecube.wisc.edu/data-releases/2024/03/searching-for-decoherence-from-quantum-gravity-at-the-icecube-south-pole-neutrino-observatory/)
links dataset doi:10.7910/DVN/9WGYQN at Harvard Dataverse. The
[published paper](https://www.nature.com/articles/s41567-024-02436-w)
advertises event energies/directions, simulation, systematic information and
handling scripts. This advertises availability; it does not prove local access.

The [2023 preprint v1](https://arxiv.org/pdf/2308.00105v1), linked to the
2024 publication, analyzes305735 events and finds no decoherence signal.
TableI gives limits at1TeV; do not confuse them with plots at1GeV. Its method
includes matter propagation, absorption, tau regeneration, detector response,
profiled nuisance parameters and finite Monte Carlo uncertainty. nuSQuIDS is
the named propagation engine. No local reproduction or strongest-current
constraint claim is made.

The [2025 proceeding](https://arxiv.org/pdf/2507.12316v1) reports sensitivity
for an updated10.7-year analysis, not new measured exclusion results. It uses
368071 events, a wider energy range and separated track categories. Do not
substitute this sample or its expected sensitivity for the2024 observation.

## Bounded Acquisition

`scripts/icecube_source_gate.py` acquired two PDFs totalling5910022bytes,
with URLs, UTC, byte caps, PDF checks, SHA256 and extracted-text hashes in
`data/raw/icecube-source-gate-v1/receipts.json`. No upstream code executed.

The Dataverse webpage required a JavaScript robot check. One request to the
normal public metadata API returned HTTP403. No retries or access workaround.
No event data, simulation or nuisance-response payload has been acquired.
These failures are preserved, not represented as a successful data download.

## Sensitivity Sanity Check

`scripts/icecube_scale_check.py` uses an illustrative12742km baseline and
the published state-selection parameter limits to evaluate
Gamma(E)*L/(hbar*c). At n0 the exponent is.07555 (damping factor.92723);
at n2 and10TeV it is.06122 (factor.94062). These are only dimensional checks
on existing parameter values. They are not predicted muon-neutrino survival
probabilities, detector event deficits, or reproduced likelihood sensitivity.
Matter effects and flux mixing prohibit that shortcut.

Output `data/derived/icecube-scale-check-v1/report.json` preserves all eight
fixed checks and source/runner hashes. Assertions pass. No parameter search,
statistical fit, discovery, physical-model selection or confidence calculation.

## Decision And Next Batch

QUALIFICATION_ONLY: plausible experimental sensitivity is already demonstrated
for these phenomenological models, but local data access and any novel
identifiable extension are unqualified. Do not launch a fit.

Next inspect official author/release documentation for an openly linked
alternate payload host or repository, without retrying denied Dataverse paths.
Inspect the named propagation implementation's decoherence contract before
installation. If no executable public input set is established, stop the local
empirical replay rather than build a synthetic substitute. A potential new
model must first demonstrate physical consistency, distinct observable shape,
and a nearest-prior-art comparison; published null results are not discoveries.

All jobs terminal. No external messages sent. The broad goal remains active
and unresolved; prior heavy-field and Lee closures remain in force.
