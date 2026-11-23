# Local finite-wall metric: results and restart

October 12, 2026. Goal resumed after the user-requested reboot pause.
Previous goal turn: verified progress, not an unresolved wait. This turn
constructs and tests the actual-source local linearized metric rather than
rerunning the old boundary grid. Full research objective remains ACTIVE.

## Result

We now have an explicit radial-integral metric solving all linearized
Einstein equations on finite radial slabs over compact subsets of the
source-free strip. The source is the actual minimal scalar stress tangent
with both reflected supports. Fixed induced metric and a specified Hessian
initial tensor are used. Exact constraint propagation, supported by direct
symbolic curvature calculation, establishes the local construction.

This is not the globally or physically selected metric: tracefree initial
data, source-supported quantum terms, regulator/reference choices and
global conditions remain open. No new physics or entropy result is claimed.

## Evidence

- Main report: six gates pass; full fresh replay passes.
- Fourteen exact symbolic identities: six Einstein components, three
  divergence formulas, three Bianchi identities, Poisson and radial kernel.
- Four new focused tests plus four wall-constraint and five scalar-wall
  dependency tests pass (13 total). Full project suite not rerun; all old
  failures remain recorded.
- At (.08,.2,.03),(.2,-.15,.06), independent spatial-stencil fine residual
  norms relative to the source are 3.72046961e-11 and 3.80783606e-10.
- Omitting the initial tensor gives errors .202845605 and .134053878.
- Maximum separate source refinement: 4.54097220e-13; radial refinement:
  8.92962421e-14. These are combined jet-norm controls, not componentwise.
- Wall q vanishes; maximum relative wall trace error 3.99680289e-15.

The main production imposes q'' through its evolution equation, so its
tangential Einstein entries are not independent numerical checks. Following
internal review, a separate postproduction supplement differentiates only
q values at five radial positions. Its fine evolution errors are
1.33050209e-10 and 3.53081739e-10; its declared gate passes. This closes the
specific numerical independence gap, not the global physical selection gap.

Main [report](../data/derived/holographic-bulk-radial-metric-v1/report.json):
SHA256 `505785bf31805c0414060ca84568484d1ce31dfd2c04e35b452c759ad8952c7f`.
All seven immediate provenance entries match.

Supplement [report](../data/derived/holographic-bulk-radial-metric-supplement-v1/report.json):
SHA256 `bb09d9383e29050e035e1b5ad74a8adbcfd3cff0fbc3cf6f18d34f20226556fc`.
All eight immediate provenance entries match. Full fresh supplement replay
passes. All parent batch jobs are terminal; the internal reviewer is closed.

## Artifacts and limits

[Derivation](holographic_bulk_radial_metric_argument_20261012.md),
[protocol](holographic_bulk_radial_metric_protocol_20261012.md),
[internal review](holographic_bulk_radial_metric_review_20261012.md),
[implementation](../scripts/holographic_bulk_radial_metric.py),
[tests](../tests/test_holographic_bulk_radial_metric.py),
[supplement protocol](holographic_bulk_radial_metric_supplement_protocol_20261012.md).
Reviewer completed and closed; no external expert validation.

Boundary-condition feasibility was cross-checked against Witten's
[Euclidean gravity analysis](https://arxiv.org/html/1805.11559v3).
It does not invalidate this explicit local construction or establish a
global physical propagator for the present system. See derivation for scope.

## Next action

Follow [global wall and quantum boundary selection](holographic_bulk_global_wall_next_20261012.md).
Use B_ij=(delta_ij tr p-p_ij)/(16*pi*G*zeta) to match the combined regulated
quantum boundary metric variation. Specify a complete tangential regulator,
retain radial contacts/reference terms, and determine permitted tracefree
momentum data and global continuation. Do not promote the chosen Hessian
initial tensor to the physical solution just because the PDE residual is
small. Only then continue to physical mixed/QES terms and the complete
same-order state/entropy ledger. Do not repeat settled local grids.
