# Independent exterior source-sequence review, 2026-10-15

Scope: current frozen source sequence, tests/protocol, Fourier response/replay,
ring evaluator and imported source, collar, stress and kernel dependencies.
Read-only receipt checks and inexpensive reaggregation only; no field evaluation,
production launch or frozen-file edits. Parent reports terminal exit1.

## Findings

1. **Blocker: source refinement fails on the fixed geometry.** At observers
   `(.8,.3,.4)` and `(1,0,0)`, respectively:

   | Source comparison | Relative change, observer 0 | Relative change, observer 1 |
   | --- | ---: | ---: |
   | 8 -> 12 | .5682643445 | .9283500807 |
   | 12 -> 16 | .2559141199 | .3156290958 |
   | 16 -> 24 | .1734878924 | .05643293577 |

   Final absolute changes are .001979820474 and .0005072924811, versus a
   relative acceptance threshold of .001. All three Fourier gates pass:
   maximum ring tensor change 2.151817494e-8, square change 2.317084030e-8,
   integrated change 2.580099286e-10. These results reject source convergence;
   momentum agreement cannot rescue it. Decreasing successive differences do
   not establish an asymptotic rate or justify extrapolation.

2. **Blocker for full exterior: order24/32 isolates only momentum quadrature
   resolution, conditional on the other fixed approximations.** Both runs use
   k cutoff48, q cutoff128, the same momentum panel boundaries, radial36,
   transition64 and identical distance3 spatial nodes. They test neither omitted
   momentum tails nor spatial/domain error (`continuum_collar.py:25-39`,
   `fourier_response_control.py:68-85`; script names here share the
   `holographic_bulk_` prefix). The inherited cutoff128/256 comparison samples
   source2 at two planar points at z=.401; it is not a source24, all-node cutoff
   certificate (`exterior_fourier_ring_control.py:65-79`). Spatial geometry is
   only radial4/angular4/azimuth8, 256 nodes per observer. Full exterior remains
   unresolved even if a future source pair passes.

3. **Aliasing/undersampling remains a plausible failure mechanism, not a
   demonstrated diagnosis.** Source order jointly changes the nonnested
   Gauss-Legendre s/phi grids `(n,2n)`. Their finite discrete measures can resolve
   narrow spatial features differently; agreement of total source mass does not
   control weighted stress or its convolution. The eight equally spaced spatial
   azimuths can alias angular harmonics into the integral, while a fixed coarse
   radial/polar grid can miss localized contributions. Momentum oscillations at
   large lateral separations also require panel-resolution controls. This is
   continuous Fourier quadrature, not an FFT periodic-box alias. Ring norms can
   hide errors at individual weak nodes, and integrated norms allow cancellation;
   source changes are currently gated only after integration
   (`exterior_source_sequence.py:64-81`). The sampled absolute-term sum is useful
   but is not an error bound (observed sum/norm ratios approximately 2.44-2.64).

## Validity and reproducibility

The intended state is preserved: source_grid weights are used unchanged for
both reflected legs; stress and square are summed per leg, without coherent
cross-leg terms or mass renormalization (`continuum_collar.py:33-41`,
`exterior_fourier_ring.py:62-68`). Q36 is explicitly fixed at
.9991528223929708, including when the evaluator's radial order changes.
Source16/24 masses are .06355750353517144 and .06356569290713887, respectively
(relative mass change about 1.29e-4). That small mass change coexists with the
large response changes and is not a convergence criterion. The contraction
uses the expected `16*pi*dvol*z^4` factor for the lower-index kernel.

Source8/12 saved nodes, volumes, indices, observers, total counts and depths
match exactly. Source16/24 jobs clone baseline geometry. Aggregation checks job
identity, unique complete index coverage, finite `(n,3,3)` terms, independently
reconstructed masses and exact Q36, then sums in original node order. Completion
order therefore does not change totals. The synthetic tests cover corrupt
coverage, mass/Q36, nonfinite terms and source failure despite momentum agreement;
they do not establish scientific convergence. Tests were read, not rerun.

Independently verified 80 input hashes, 129 artifact hashes, 128 payload/manifest
identities and exact reaggregation of the completed report. No local import in
the source-sequence dependency closure is unhashed. The failed legacy gate is
retained in the manifest. Report SHA256:
`183c87cf8a4248f59e8d61a38429266b4cda806dcc01900fac29edbc9da0dd6d`.

Two reproducibility limits remain: the runner's `read_verified` call verifies
receipts but trusts the reference report's totals/gates without reaggregating
them or checking their Q36 there; the separate replay performs those checks.
This review's receipt evidence does not indicate corruption. Also, manifests
freeze local code and thread requirements but do not record Python/NumPy/SciPy,
BLAS or platform versions, so cross-environment bitwise reproduction is not
established. A future audit should keep explicit reference replay and environment
provenance; neither issue warrants modifying the running/frozen artifacts.

## Next physical control

The next source order to test is 32, with 48 as an additional independent
refinement if needed; neither is predicted sufficient. Keep weights/Q36 fixed
and compare source24/32 on the same nodes, including pointwise stress, square
and contracted contributions to localize the discrepancy. Separately vary s
and phi resolution to distinguish their errors. This is a diagnostic toward
full exterior integration, not a replacement acceptance target.

Then cross source refinement with independently refined radial, polar and
azimuthal spatial integration on fixed disjoint geodesic shells. Include rotated
azimuth grids to expose angular aliasing. Qualify the evaluator on the new
near-collar and large-separation nodes by separate cutoff increases, momentum
panel subdivision and selected refined direct-image comparisons. Finally extend
the domain shell by shell and bound the remainder for the actual finite-source
approximation, or first establish its continuous-source error; the ideal-source
tail bound alone cannot certify it. This ordering separates source, spatial,
evaluator and domain errors while pursuing the full exterior. No full metric,
entropy, new-physics or novelty claim follows from this sequence.
