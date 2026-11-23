# User-requested pause: preparation-fidelity checkpoint

User explicitly requested pause during the preparation-regulator audit.
All parent calculations and full fresh replays have exited. Reviewer
Ramanujan was closed while running its follow-up review; do not claim the
final code/continuum review completed. Goal is paused, not completed.

## Completed calculations

Whole-plane heat H on the Euclidean boundary smears operator legs across
the preparation slice. A=H J H has cross-cap blocks even when J is gapped.
Those blocks are absent in the original pure ket/bra preparation. In the
positive-action-source convention, their orthogonal one-particle density
tangent is -sqrt(2) integral J f_- f_+ when the transition amplitude is one.
Same-side tangents and c-number normalization cannot cancel this block.

The [preparation protocol](holographic_bulk_heat_preparation_protocol_20261012.md)
and [script](../scripts/holographic_bulk_heat_preparation.py) test actual
source weights with positive-energy mode legs. Six gates and full replay
pass; four focused unit tests pass. Largest cross-log refinement4.79404e-11,
source refinement3.18635e-14. Transition64/96 differences round to zero;
that is not a certified integration bound. At heat length .04, the proposed
cap-filter coefficients differ from the unsmoothed one-mode coefficients
by .03997%, .16003%, .64163% for energies .5,1,2, respectively.

[Main report](../data/derived/holographic-bulk-heat-preparation-v1/report.json)
SHA256 `c6b24308910aa5defa70d99ba6983cec9bb15cb4d5d6f1340e9eb16f69876300`.
All seven immediate provenance entries verified before pause.

A separate [wavepacket protocol](holographic_bulk_heat_wavepacket_protocol_20261012.md)
and [script](../scripts/holographic_bulk_heat_wavepacket.py) remove the
unnormalizable spatial-zero-mode limitation at leading free-field order.
For the unit boundary correlator, spectral density in dE dk is
sqrt(E^2-k^2)/pi for E>|k|. Choose normalized wavefunction sqrt(5) on
E in[1,2], k in[-.1,.1]. Its smeared half-line legs are positive on the
actual compact source: cos(k*b_x)>=cos(.1*coth(.25))=.917797603.
This yields a normalizable continuum witness, subject to pending final
independent review of the derivation/code and its contact qualifications.

Its projected density tangents for ell=.16,.08,.04 are respectively
-1.07891576428e-7, -1.17924331440e-11, -3.23848659093e-22.
Five gates/full fresh replay pass. Maximum source refinement4.69183e-11;
mode refinement3.33067e-15. Spectral normalization is independently checked
at two Euclidean times. Numerical smallness is not exact state fidelity.

[Wavepacket report](../data/derived/holographic-bulk-heat-wavepacket-v1/report.json)
SHA256 `83800504d7593be80e116d0d9a404a589323be3d8f546640806ece67006f3324`.
All seven immediate provenance entries verified before pause.

## Essential interpretation

This rejects direct identification of unrestricted heat smoothing with the
physical pure prepared state at finite heat cutoff. It is NOT a defect in
the original gapped source, a new-physics result, or a theorem that all heat
regulators are unusable. A nonpositive auxiliary regulator could still have
a valid physical limit if the state/limit map is proved. The rapidly small
leakage is not yet bounded uniformly for stress, entropy or QES contours.

The tested alternative is A_cap=sum_sigma chi_sigma H J_sigma H chi_sigma,
with smooth reflected filters zero within gap/2 of the slice and one on
the original source support. Its cross blocks vanish by exact support.
It restores ket/bra factorization if the cap path integrals exist, but is
a NEW regulator: prior translation-invariant heat stress/moment formulas
and metric variations cannot be transferred unchanged. Filter, slice and
source transport must be specified in metric variations. One-mode cutoff
tests do not establish full continuum or interacting-state convergence.

## Review status and resume action

Completed internal analytic review confirmed the one-mode ordering, factor
sqrt(2), negative orthogonal block, Gaussian half-line formulas, and the
cap-filter factorization qualification. It explicitly warned that a spatial
zero mode is not a normalizable continuum witness. The later wavepacket
construction addresses that warning, but final independent review of it
and both implementations was still running when the user paused.
The reviewer was closed, not left as a presumed background job.

Resume by independently reviewing the continuum wavepacket and support-
preserving regulator. Do not rerun finished grids by default. Complete the
derivation/results/review record, then choose either a justified auxiliary
heat limit or the cap-preserving prescription and recompute its boundary
response. Retain the canonical reference-support conclusions and Dirichlet
qualification from the prior audit. Full physical mixed response, global
regularity, actual modular/QES contribution, interacting state map and
complete unfitted entropy ledger remain unfinished.
