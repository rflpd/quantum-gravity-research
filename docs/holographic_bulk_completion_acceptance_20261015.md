# Completion acceptance for the finite-regulator bulk reconstruction

This is a prospective protocol, not a report of completed calculations.
It preserves the full objective in holographic_bulk_reconstruction_goal_20261001.md.
No frozen numerical inputs or existing failed reports are changed.

## Current evidence and its limit

The source64, fine spatial-panel and momentum tests pass at two collar
depths. They do not bound the integrated response uniformly in depth.
The active cached integral samples the collar 0<s<0.4 and the square
[-2,2]^2, at two observation points, with separate radial and spatial
refinements. Even passing both integrated gates proves neither whole-space
accuracy nor completion of the metric, entropy or state dictionary.

## Acceptance sequence

1. Verify all manifest input hashes and all snapshot/checkpoint hashes.
   Require exactly the scheduled 512 distinct jobs, matching their depth,
   partition, quadrature and snapshot identities. Recompute aggregation
   from stored payloads, rather than accepting a printed success message.
   Preserve a terminal failed report if either refinement fails.
2. Inspect radial contributions before choosing another refinement.
   The two existing local source/momentum checks do not cover near-boundary
   depths. Check these discretizations at depths that dominate the response
   and where cancellation or rapid variation is largest, without changing
   the target state or fitting against replica coefficients.
3. Extend the collar spatial domain using nested domains and a documented
   outer-tail estimate. Compare absolute tensor and trace differences as
   well as relative changes. Consecutive-box agreement is an empirical
   stability test, not a proof that an unsampled tail is negligible.
4. Compute the scalar-stress exterior contribution for s>0.4 with the
   continuous source. Preparation stress and its extra trace source are
   zero there by the declared prescription. Use the tested observer-centered
   geometry to resolve the integrable Green-function singularity; refine
   near-coincidence integration and the distant boundary separately.
   Partition collar/exterior domains without overlap or a missing region.
5. Assemble the physical metric with its trace exactly once:

       h = 2*(-pi*G*S + psi_extra)*g + 16*pi*G*(G2*Ttotal).

   Keep the separate contributions in the output. Test conservation and
   the linearized equation on the actual discretization used for the sum,
   not only on an earlier low-source-order sample. Checks away from source
   support do not validate source/contact terms inside that support.
6. Extend metric evaluation to the integration surfaces required by the
   modular-Witten observable. Two point evaluations cannot determine that
   integral. Reproduce its selected volume AND surface contributions in
   the published state and normalization, with an explicit gauge and
   boundary prescription. A successful collar response alone is not that
   reproduction.
7. Resolve the state mapping before adaptation: pure primary, affine
   mixture and Euclidean double-trace preparation are not interchangeable.
   Keep the finite regulator fixed through numerical checks; any removal
   or extrapolation requires a separate limit and counterterm analysis.
8. Challenge feasibility of the missing single-real-scalar matter term
   independently. Audit shape, matter-state, counterterm and gravitational
   entropy entries at the same perturbative order, including normalization
   and any overlapping contributions. A remainder required by the replica
   target is not a computed matter term.
9. Only compare the complete, independently obtained bulk coefficient with
   the frozen replica coefficient after propagating numerical and regulator
   uncertainties. Do not tune a tail, state, subtraction or normalization
   to make the comparison agree. In a disagreement, isolate contributions
   and test implementations before interpreting it physically.
10. Establish novelty through a targeted literature comparison and obtain
    specialist scrutiny of the state and renormalization prescriptions.
    Agent review and unit tests are useful checks, not external peer review.

## Cancellation-aware numerical reporting

For each separately computed contribution i, report its tensor H_i and
trace response p_i, refinement difference and integration domain. Report
absolute differences alongside relative ones; a denominator near zero
makes a relative gate unreliable. Success of every individual relative
gate does not imply the same relative accuracy in a cancelling sum.

If defensible absolute error bounds e_i are available, the triangle
inequality gives ||error(sum H_i)|| <= sum e_i. Refinement differences
alone are not rigorous bounds and must be labelled estimates. The stored
sum of partition absolute integrals is only an upper bound on the absolute
integral after source summation, not a measurement of total-source
cancellation. Do not convert it into a certified error bar.

## Optional acceleration constraint

The separate source-compression feasibility review permits exact full
real orthogonal rotations of weighted legs. Truncation changes the source
covariance. A candidate approximation must keep ket and bra blocks separate,
use paired reflected retained modes, and certify error for the actual
observables. Finite-feature agreement is not equality of states, and rank
reduction is not automatically a runtime improvement. The current run
uses the original, uncompressed source.

## Publication boundary

A complete, reproducible and genuinely new calculation or validated method
may support a focused paper. The evidence above does not yet establish such
novelty or completeness. No empirical detection, modification of general
relativity, full order-G entropy control or unification follows from the
partial calculations.
