# First integrated original mean response: finite-window results

2026-10-24. The four-case rect-v2 diagnostic is complete. This advances the
original-source Euclidean response from local checks to an integrated
finite-window value. It is not the full continuum response or a modular
entropy coefficient. The original application goal remains active and
incomplete; the approved broader programme comparison remains unfinished.

## Exact target and completed computation

The target is the raw opposite-cap mean B(T_minus,T_plus) at G=1, with
unchanged heat/cap/radial preparation. It includes all Euclidean vertex
placements for this pair of caps. The two ordered opposite-cap terms in the
Gaussian mean ledger together have coefficient one. Same-cap means, crossed
terms, C2/contact/tadpole terms and actual modular selection are separate.

The [original protocol](holographic_bulk_mean_window_protocol_20261024.md),
[rectangular refinement](holographic_bulk_mean_rectangular_protocol_20261024.md)
and [quadrature review](holographic_bulk_mean_quadrature_review_20261024.md)
fix the interpretation. Retain all128 source8 modes, spatial meshes1/16 and
1/32, scalar periods32/48, radial order8/12 on eight panels through z=4,
and the smooth spatial window equal to1 for r<=4 and0 for r>=6. Boundary
Fourier periods32/48/64 are varied separately from the scalar field period.

The [integration report](../data/derived/holographic-bulk-mean-rectangular-window-rect-v2/report.json)
passes all six checks: finite values, radial reciprocity, field and boundary
reality, dense radial replay and unchanged inputs. It ran in795.844seconds
with32 single-FFT-thread workers; observed aggregate worker CPU was about
2900–3000%. The process exited0. Four complete stress arrays and all case
records are retained. No previous dense production was restarted.

## Diagonal-kernel error corrected without recomputing fields

The min/max kernel has a diagonal derivative jump. The original product
Gauss rule samples that jump. The separate
[product-integration protocol](holographic_bulk_radial_product_protocol_20261024.md)
instead integrates it against panelwise polynomial interpolants of the
same saved stresses. It uses two triangles on every same-panel square and
factorized moments on distinct panels. Its Q moment is unchanged, so the
existing boundary contribution is retained as the same mathematical
functional of those interpolants.

[Controls](../data/derived/holographic-bulk-radial-product-controls-v1/report.json)
pass seven checks. Polynomial moments agree with exact formulas within
3.97e-15 relative; an independently integrated smooth example agrees within
1.94e-15. Matrix-construction orders32/48 differ by at most2.34e-14;
moment identities hold within2.35e-14. These validate the quadrature rule,
not the accuracy of the input fields.

The [four-case postprocessor](../data/derived/holographic-bulk-radial-product-window-v1/report.json)
passes its three checks and exits0 after15.45seconds, using16 BLAS threads.
The following sums use boundary Fourier period64. Digits distinguish
numerical diagnostics; they are not claimed physical precision.

| Scalar period | Radial order | Original sampled sum | Polynomial product sum |
| --- | --- | --- | --- |
| 32 | 8 | -1.365343369493e-6 | -1.371345990635e-6 |
| 32 | 12 | -1.368570673769e-6 | -1.371345989762e-6 |
| 48 | 8 | -1.371258211451e-6 | -1.377232680939e-6 |
| 48 | 12 | -1.374470390760e-6 | -1.377232680064e-6 |

The radial-order differences fall from3.21–3.23e-9 to8.73–8.75e-16.
The remaining relative order difference is about6.36e-10. This is strong
evidence that diagonal quadrature dominated that particular discrepancy;
it is not a rigorous radial interpolation error bar. The scalar-period
difference remains5.88669e-9, or0.42743% of the larger sum magnitude.

For L48/order12 the radial piece is+6.005481020718e-6 and the boundary
piece is-7.382713700782e-6. Their sum is-1.377232680064e-6. The ratio of
the sum of absolute pieces to the absolute total is9.72. Omitting the
boundary reverses the sign. This is a diagnostic raw Euclidean response,
not a negative physical entropy or a violation of an entropy inequality.

The completed [separate analytic/code review](holographic_bulk_radial_product_review_20261024.md)
accepts the formula and frozen real-tensor implementation, with no code
correction requested. It proves scalar-matrix strict positivity, the
Schur bound ||K||<=Z exp(-1/2), and exact moment reuse; it supplies explicit
construction/interpolation error bounds. Independent high-precision matrix
checks, a closed smooth-integral formula and tensor sign controls support
the implementation. The parent inspected the derivations and closed the
reviewer. These are model checks, not external peer review. Scalar positivity
does not make the tensor/gravitational pairing a positive entropy. Quantitative
field and interpolation bounds remain uncomputed.

## The omitted domain is the substantial numerical limitation

The [predeclared sensitivity diagnostic](holographic_bulk_mean_window_sensitivity_protocol_20261024.md)
reuses only L48/order12 fields and recomputes both pieces at each smaller
domain. [All four checks pass](../data/derived/holographic-bulk-mean-window-sensitivity-v1/report.json);
runtime17.79seconds, exit0. Original-window replay agrees within1.79e-13
relative, including a fresh boundary transform.

| z maximum | Spatial window inner/outer | Sum, boundary period64 |
| --- | --- | --- |
| 4 | 4/6 | -1.377232680064e-6 |
| 3.2 | 4/6 | -2.027857628351e-6 |
| 1.6 | 4/6 | -0.732815309975e-6 |
| 4 | 3/5 | -1.334690456390e-6 |
| 4 | 2/4 | -0.509769727650e-6 |

Changing z maximum from4 to3.2 changes the sum by6.50625e-7, with a
1.80143e-7 radial change and an opposing-8.30768e-7 boundary change.
That is32.08% normalized to the larger total magnitude, or47.24% relative
to the z=4 baseline. The nonmonotone z=1.6/3.2/4 sequence rules out
inferring a simple monotone convergence pattern from these samples.
The 3/5 spatial window differs from4/6 by3.09%; the smaller2/4 window by
62.99%. Inward differences do not bound what lies beyond z=4 or r=6.

Existing source8/12 point data remain relevant: spatial stress changes
by0.42262% at(.06,.1,-.4) and1.01522% at(.6,.2,-.35). Total-tensor changes
are0.25611% and0.79390%. These are reused source-quadrature diagnostics,
not new field runs or integrated error bounds. Boundary padding32/64 for
the largest window changes its sum by only about1.34e-13, but neither
padding nor radial-order agreement repairs the other error categories.

## Physical contour progress in parallel

The [separated E/L branch calculation](holographic_bulk_EL_branch_result_20261024.md)
executes the previously proposed crossed-topology test. A definite global
contour, canonical half-vertices and observation-first i Disc give a
nonzero crossed local tensor where the selected mean tensor vanishes as
an ordinary separated value. The mean's light-cone distributions remain
explicit. Spectator-bank differences are retained before the limit.

All11 numerical checks pass; the parent's replay reproduces the final
report exactly. Two initial ill-conditioned relative-zero checks remain
failed in their preserved report. The exact original script has been
recovered into a separate preservation archive. The parent inspected
the contour ordering, action factors, explicit component and light-cone
distribution formulas. This is an internal derivation and check, not
external peer review. It proves a local numerator mismatch, not that fully
integrated regulated amplitudes cannot obey a larger identity.

No graviton contraction, prepared-source continuation, horizon integral
or complete crossed-sector assignment follows from that local control.
The canonical action sign is translated explicitly rather than borrowed
from the paper's schematic vertex. The original modular mean still needs
its physical covariance/causal identification and full volume AND surface.

## Integrity and decision

The [fresh numerical audit](../data/derived/holographic-bulk-mean-window-audit-20261024/report.json)
matches98 recorded input/output hash entries across five reports, with
67 unique files hashed. Its23 unique listed artifacts total541038207bytes,
including reused source-mode evidence. The failed square preflight remains
frozen. Original reports and arrays were not overwritten by postprocessing.

Follow the [next decision](holographic_bulk_mean_window_decision_20261024.md).
This batch supplies a finite-window response and a useful error diagnosis.
It does not supply full continuum accuracy, C2/contact renormalization,
the selected modular surface, a full matter result, an unfitted complete
replica comparison, a string embedding, empirical evidence or new physics.
