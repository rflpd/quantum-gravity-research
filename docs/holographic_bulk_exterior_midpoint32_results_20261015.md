# Midpoint32 and aligned64 results

## Verified result

The256-job production completed. Report:
`data/derived/holographic-bulk-exterior-midpoint32-v1/report.json`
SHA256 `9aa7683102ba3257559d8f89af895975d50ce9d80b4fcaa1cc551a623bcc942a`.
The separate acceptance auditor completed exit0 (session57420):105 input
hashes,257 artifacts,256 payloads, prerequisite component gates, envelope
identities and exact aggregate reconstruction verified. Its report is
`data/derived/holographic-bulk-midpoint32-acceptance-v1/report.json`.

All11 gates pass the strict relative threshold0.001. These are sampled controls
at radial4/polar4/distance3, two observers, original source48/64 and Fourier24/32.
The aligned64 response reuses equal halves of aligned32 and midpoint32;
no fields, source weights, squares or normalization are rescaled individually.

Maximum sampled relative changes:

| Check | Maximum |
| --- | ---: |
| aligned32 vs midpoint32 | 1.4154633753e-4 |
| midpoint32 vs reused aligned64 | 7.0772006862e-5 |
| angular/source mixed difference | 1.3539210824e-4 |
| source48/64 integrated, aligned64 | 2.1154086836e-6 |
| source48/64 absolute-node ratio, aligned64 | 5.1767540711e-4 |
| Fourier24/32 integrated, both grids | 2.3641554731e-10 |
| Fourier24/32 absolute-node ratio, both grids | 5.1472119995e-10 |

The absolute-node diagnostic is important: cancellation makes integrated source
changes much smaller than changes before summing nodes. Angular phase and
refinement checks are algebraically correlated, not independent estimates or
proof against higher angular aliasing. Historical failed angular runs remain.

## Next spatial control

`holographic_bulk_exterior_spatial_preflight.py` freezes2688 new chunks for
radial6/polar4, radial4/polar6 and radial6/polar6, at aligned64 azimuth,
distance3, both original source resolutions and both observers. Each chunk
contains16 points and needs both Fourier orders. This is5376 future field
evaluations, not completed physical work.

The baseline geometry matches the reused aligned64 arrays with maximum
coordinate distance5.6872e-15 and exact volume weights. Complete per-case
coverage is checked. Six focused tests passed. The manifest/report are under
`data/derived/holographic-bulk-exterior-spatial-preflight-v1/`.

Independent one-dimensional reference integrals check the volume measure and
the integrable radial profile exp(-2r)/r over the truncated exterior geodesic
ball. Largest relative volume error improves6.2120e-7 to3.6596e-11 under
radial4->6; the radial-profile error improves2.98295e-5 to6.76795e-8.
These probes are rotationally symmetric: they do not establish polar accuracy,
tensor accuracy, or a rigorous interval bound. SciPy quad's reported error is
an adaptive numerical estimate. Physical crossed controls remain necessary.

## Acceptance requirements for the next run

1. Revalidate frozen manifests and reconstruct accepted aligned64 fields.
2. Preserve source48/64, Fourier24/32, both observers and all three new cases.
3. Require complete checkpoint coverage, unchanged state arrays/normalization,
   positive original measure and exact job identity.
4. Compare radial, polar and joint integrated tensors with the baseline;
   record mixed source/spatial differences and cancellation-aware diagnostics.
5. Retain failed grids. Do not infer joint convergence from separate passes.
6. Test angular resolution again if new depths expose angular sensitivity.
7. Extend domain using disjoint fixed shells only after spatial controls,
   maintaining evaluator/source and tail-error distinctions.

The optional local BLAS adapter has a separate qualification and review. It
must not be silently substituted into frozen runs. Future production using it
must capture actual loaded binary hashes before/after computation, use explicit
single-thread settings and retain an independent reference comparison.

## Full-goal boundary

No full metric, entropy correction, state mapping or matter contribution is
established here. Collar/source/evaluator/tail closure, gauge and field-equation
checks, actual-state modular volume AND surface reconstruction, independent
matter feasibility, shape/counterterm bookkeeping and an unfitted comparison
with the frozen replica result all remain. No novelty, empirical discovery or
unification claim follows from numerical-control passes.
