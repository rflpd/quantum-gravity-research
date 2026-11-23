# Independent static review: exterior response pilot

Date: 2026-10-15. Scope: bounded, independent static derivation and code review of the new probe and protocol against the existing source, geodesic quadrature, and lower-index kernel implementation. This is not external peer review, numerical run certification, prerequisite replay, or a proof of the complete physical construction. The parent owns production execution and replay. No tests, numerical production jobs, source compression, or FFT substitutions were run or introduced. Only this review document was written. References below name repository-relative files and inspected line numbers.

No blocking source-normalization, measure, or node-double-counting defect was found for the stated finite-ball pilot. The following material evidence limitations must accompany any result, including a result whose gates all pass.

## Findings and interpretation limits

1. **The domain gate cannot isolate the omitted-domain contribution.** `scripts/holographic_bulk_exterior_response_probe.py:25-35,110-121` compares distance 3 with distance 6 at the same radial order. `scripts/holographic_bulk_exterior_geodesic.py:16-18` remaps the second Gauss interval from `[log(z/R),3]` to `[log(z/R),6]`. Thus the shared interior is sampled differently, and the difference combines the added shell with quadrature changes; cancellation can make it small. There is no radial/polar/azimuth refinement at distance 6. A failed gate indicates unresolved domain and/or integration sensitivity, not a measured tail size; a passed gate is likewise not a tail bound. The protocol's empirical-only qualification at `docs/holographic_bulk_exterior_response_probe_protocol_20261015.md:38-42` is appropriate. Isolating a shell later would require controlled common-interior and shell integration, owned by the parent.

2. **Passing the one-setting comparisons does not certify a 1e-3 total error.** The eight comparisons at `scripts/holographic_bulk_exterior_response_probe.py:23-35,110-124` each hold the other settings at baseline. Coupled errors and cancellation remain untested; there is no jointly refined reference, convergence sequence, or absolute-error acceptance threshold. Absolute differences are recorded, but only relative changes are gated. This implements the protocol's stated diagnostic threshold, not an absolute or rigorous tolerance. In particular, source8 -> source12 changes both center-grid dimensions through `source_grid(source,2*source)` (`scripts/holographic_bulk_continuum_exterior.py:35`), while Gaussian x/y, collar radial, and integration refinements remain separate. The completed collar prerequisite does not establish convergence for this source8 exterior computation.

3. **The ideal-source tail certificate cannot be attached directly to these outputs.** `scripts/holographic_bulk_exterior_spatial_tail_bound.py:23-37,71-104` restricts its direction-aware construction to D>=8 and separately treats source64 and a continuous-measure bound. Neither pilot cutoff qualifies. Moreover, `scripts/holographic_bulk_continuum_exterior.py:10-28,40-57` uses finite Gaussian/cap and radial quadratures, including a fixed standardized y cutoff of 10; the pilot does not vary that cutoff. A bound on smooth continuous capped Gaussian legs is not a bound on their atomic quadrature replacement or on the difference between the two. Source8/source12 are also not the recorded source64 array. The fixed Q36 prescription removes a normalization mismatch, but supplies no approximation-error estimate. Protocol lines 11-15 and 38-42 and probe lines 190-193 correctly retain these restrictions.

4. **Tracefree is an algebraic diagnostic, not a transverse or physical-completion test.** `scripts/holographic_bulk_exterior_response_probe.py:122-123` evaluates only the Euclidean matrix trace at two observers. The kernel's trace cancellation can hold independently of source or integration accuracy. Additionally, the finite integration domain is observer-centered (`scripts/holographic_bulk_exterior_geodesic.py:13-33`): differentiating the truncated response as a function of the observer introduces a moving-boundary term. Kernel transversality alone therefore does not certify transversality of this truncated field. The output name `hTT_over_G` should be read as the finite-domain contribution of the TT kernel. There is no divergence, Einstein-equation, full-state, or entropy certification here.

These are restrictions on interpreting the pilot, not requests to change its frozen thresholds or source prescription. No numerical outcome is asserted in this review.

## Source and normalization derivation

`scripts/holographic_bulk_metric.py:167-180` constructs the original positive center weights, with no normalization to unit mass. `scripts/holographic_bulk_continuum_exterior.py:35-41` duplicates those weights for the reflected centers and assigns opposite cap signs. Since the mapped original centers lie in the negative half-plane, the signs match the two supports. `scripts/holographic_bulk_heat_preparation.py:27-33` makes the two cap filters vanish on opposite sides of a strict gap. The implementation preserves the existing reflected capped preparation prescription; this observation is not an independent proof of a complete normalized pure state.

For each individual center, `ContinuumExterior.legs` sums the radial images and Gaussian/cap legs before forming quadratic stress. It then sums the per-center stresses with the original center weights (`scripts/holographic_bulk_continuum_exterior.py:43-64`). Thus it computes sum_i w_i T[F_i], not T[sum_i w_i F_i]. Cross terms between images and smoothing nodes of the same leg are retained; spurious cross-center terms are not introduced. Both reflected supports already occur once, so no extra factor of two is needed. The factor 1/2 for the two radial images at lines 53-57 is likewise already present.

`CollarWeight` constructs radial quadrature nodes and its provisional Q at `scripts/holographic_bulk_collar_smear_transport.py:15-22`, but `base` divides by the current normalization dynamically at lines 37-39. `scripts/holographic_bulk_exterior_response_probe.py:55-60` replaces Q by the same Q36 before any legs or stress are evaluated. No precomputed leg depends on the provisional Q48. Consequently source_radial uses new radial nodes/weights to approximate the SAME continuous density raw(r)/Q36. It does not secretly rescale the source to unit discrete radial mass. Writing I=integral_0^R raw(r)dr, the target radial mass is I/Q36, not an assumed exact 1; the order48 discrete mass may differ from the order36 mass. Fields scale as Q36^-1 and quadratic stresses as Q36^-2. This agrees with the tail-bound normalization convention (`scripts/holographic_bulk_exterior_source_bound.py:112-119`).

The recorded `source_mass` (`scripts/holographic_bulk_exterior_response_probe.py:74-75,101-108`) is only sum_i w_i over both center supports. It is neither the cap-filtered leg mass nor radial mass nor a state norm. Retaining it without renormalizing it is correct. Across center-order refinement, a changed mass is part of the quadrature evidence, not grounds for an amplitude correction.

## Geometry and contraction derivation

For observer X=(z,x,y), write r for geodesic radius and mu for its polar cosine. The implemented map is

    s = z/(cosh(r)-mu*sinh(r)),
    rho = z*sinh(r)*sqrt(1-mu^2)/(cosh(r)-mu*sinh(r)).

It gives cosh(d(X,Y))=1+((z-s)^2+rho^2)/(2*z*s)=cosh(r). The condition s>R is mu>(cosh(r)-z/R)/sinh(r), clipped below at -1. Its full-sphere transition occurs at r=log(z/R), exactly the split at `scripts/holographic_bulk_exterior_geodesic.py:16-27`. The invariant measure is sinh(r)^2 dr dmu dphi, implemented at lines 25-33. No additional s^-3 belongs on those returned weights: it is already encoded by the coordinate transformation from ds dx' dy'/s^3. Interior Gauss nodes exclude r=0 and the collar interface; the 1/r kernel singularity is integrable with this radial measure, although low-order accuracy still requires evidence.

For the unit-radius H3 metric, g_ab(Y)=delta_ab/s^2 and g^ab(Y)=s^2 delta^ab. Hence T^cd=s^4 T_cd. `scripts/holographic_bulk_euclidean_kernel_fast.py:33-64` explicitly returns G_ab;cd T_cd without raising or volume factors. Its trace term tr(T)/s^2 is the contraction of the lower source metric with the supplied lower tensor, not a hidden raising operation. Therefore probe line 68 correctly computes

    h_ab/G = 16*pi * sum_nodes dvol * s^4 * (G_lower:T_cov).

This also reduces to the existing Cartesian collar factor s ds dx' dy' in `scripts/holographic_bulk_cached_collar_integral.py:149-155`. The stress convention at `scripts/holographic_bulk_heat_realspace.py:54-57` retains the existing minimally coupled m^2=-3/4 scalar expression and its insertion factor -sqrt(2); no additional sign or source normalization was inserted by the probe.

At a fixed observer, orthonormal components equal z^2 times covariant components. Thus relative Frobenius differences and the normalized trace diagnostic are unchanged by that conversion. Absolute covariant response differences must be compared to covariant tail bounds; `scripts/holographic_bulk_exterior_spatial_tail_bound.py:67-68` distinguishes the two norms explicitly. The sampled absolute integral is a discrete sum of norms, useful for sampled cancellation, not a rigorous upper bound on the continuous integral or quadrature error.

## Job accounting and verification boundary

Both observers have log(z/R)<3, so each grid has two radial intervals. Baseline count per observer is 2*4*4*8=256. Radial, polar, and azimuth cases each have 384 nodes; the other six cases each have 256. Thus there are 2*(3*384+6*256)=5376 node evaluations, or 336 jobs of 16 nodes, across nine cases and two observers. This count is derived statically, not measured from a run.

`scripts/holographic_bulk_exterior_response_probe.py:39-52` slices the full node and volume arrays into disjoint half-open ranges. Each worker evaluates the entire original source at its own spatial nodes; the chunk index does not partition, repeat, or renormalize source weights. `aggregate` at lines 78-109 rejects duplicate/missing/unexpected keys, checks exact job identity, verifies contiguous coverage from zero to total_nodes, and sums each chunk tensor once in start order. It retains one source mass per case/observer rather than summing repeated masses across chunks. Repeated spatial points across different refinement cases are separate comparisons, not double counting within an integral.

The worker limit 1..32 and thread-environment requirements are explicit at probe lines 163-167 and `scripts/holographic_bulk_cached_collar_integral.py:109-111`. Static inspection does not certify actual runtime thread counts, resource use, or completion. The six-entry calculator cache covers the six distinct source configurations in this schedule; no later mutation is visible after Q36 is assigned.

The script validates prerequisite hashes, records import-closure/protocol/test hashes, writes exclusive checkpoints, and performs final hash and manifest-token checks (`scripts/holographic_bulk_exterior_response_probe.py:127-197`). Threshold failures write the report before exiting. Worker exceptions or hash failures can terminate before a final report exists; retained checkpoints are partial evidence, not completed coverage. This review did not validate the prerequisite artifacts or replay saved payloads.

The inspected tests cover synthetic aggregation, identity rejection, a mocked raising factor, and the fixed normalization (`tests/test_holographic_bulk_exterior_response_probe.py:13-68`). The aggregation fixture uses chunk=4096, so it does not exercise real multi-chunk accumulation; its gap mutation is rejected by job identity before independently testing contiguous coverage. These are coverage limits, not observed implementation failures. Existing geodesic tests encode analytic volume checks, but none were executed here. Actual convolution accuracy, failed-gate preservation, complete output provenance, and run/replay outcomes remain with the parent.

## Parent follow-up

The reviewer is closed. A direct configuration count gives five distinct
source configurations, not six; the cache capacity is six and remains
sufficient. This corrects the count above without changing the conclusion.
The separate, non-frozen supplement
`tests/test_holographic_bulk_exterior_response_probe_chunks.py` now has four
passing tests: multi-chunk accumulation with short final chunks, gap and
missing-tail rejection after job identity matches, and chunked contraction
against the existing serial wrapper using the real kernel. The frozen
driver, original tests, protocol and running numerical inputs were not
changed. These tests do not certify physical convolution convergence.
