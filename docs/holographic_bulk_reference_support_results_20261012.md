# Reference support audit: results and decision

Goal turn classification: PROGRESS. Verified the primary source, resolved
the interior interpretation of the reference fork and corrected the boundary
selection instructions. Full objective ACTIVE; no new physical coefficient.

## Decision grounded in the target paper

The pinned paper's Eq.2.1 sources the leading metric with the state stress
difference on the fixed background; Eqs4.24-4.25 use minimal coupling and
the stress/composite insertion. A full-geometry reference that removes a
complete mixed free-energy derivative is not an innocuous replacement for
that insertion in the fixed gravity theory. It changes the metric functional
unless compensated. The earlier cancellation identity remains correct.

GO for canonical bulk forcing under the fixed-background state prescription.
NO-GO for silently changing it by a nonlocal geometry-following subtraction.
Boundary, replica and finite local counterterms remain unspecified. No
Euclidean-to-primary/affine state transfer has been established.

The audit also clarifies that Dirichlet data do not require the sum of
gravitational and matter boundary stresses to vanish. That would be an
additional boundary condition. Compare the total response to the boundary
theory after selecting the physical state and regularity class.

## Verification

Seven report gates and full fresh replay pass. Four focused tests pass.
Nine provenance entries, including primary PDF/text/receipt, match. This
checks the frozen model and source identity, not the entire project suite.
Historical failed diagnostics remain unchanged.

- Disjoint source/probe control: canonical mixed response
  .001329937978656167; the source and probe matrices have zero direct overlap.
- Finest fixed-reference derivative relative error1.36054e-7; moving-reference
  residual normalized by that target5.76366e-8.
- Covariance derivative relative error5.48952e-8; canonical-force contraction
  agrees with the analytic mixed response.
- Normalized projectors agree under complex scalar multiplication within
  2.69264e-16; tangent error2.77127e-11.
- Joint-configuration fixed response5.38733059e-5; moving-reference numerical
  response2.94209e-12. This illustrates conditional versus joint normalization,
  not a gravity path-integral calculation.

[Report](../data/derived/holographic-bulk-reference-support-v1/report.json), SHA256
`058ef868d3f8dfa4fbeb2c95004a303702c8e3e1c3874874b91a198e24633c0a`.
[Protocol](holographic_bulk_reference_support_protocol_20261012.md),
[argument and variation table](holographic_bulk_reference_support_argument_20261012.md),
[implementation](../scripts/holographic_bulk_reference_support.py),
[tests](../tests/test_holographic_bulk_reference_support.py).

## Internal review and limitations

Ramanujan independently checked the primary passages and analytic support
argument, including its own two-variable example. It then reviewed code,
tests and saved arithmetic, all seven gates and nine hashes. No blocking
error found; it did not rerun production or the test suite. Reviewer completed
and closed. This is internal review, not external expert validation.

Minor robustness issue retained in frozen code: determinant sign alone is
not a general positive-definiteness check. The fixed matrices are positive
definite; parent separately checked the lower matrix K-.2V-sqrt(2)*.001A
has positive minimum eigenvalue, which bounds all frozen perturbations.
This postproduction domain check is not relabeled as a preregistered gate.

All parent batch commands have exited. Full suite not rerun. The earlier
heat-reference degenerate report remains failed, not superseded by this
support-specific evidence.

## Next work

Use [boundary response after the reference audit](holographic_bulk_boundary_response_next_20261012.md).
The interior branch is now sufficiently identified to avoid the false-zero
forcing route. Determine the actual boundary-local composite/reference
variation and regulator map, using Dirichlet as fixed geometry rather than
zero momentum. Global regularity, the physical mixed correlator, actual
modular/QES surfaces and the complete entropy ledger remain unfinished.
