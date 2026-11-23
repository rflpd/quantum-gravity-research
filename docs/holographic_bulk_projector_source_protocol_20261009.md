# Independent Probe Source Refinement

October 9, 2026. The original projector-pairing report fails Green closure
and quadrature refinement, while its original volume/Stokes, local
operator, cap and derivative controls pass. Source refinement changed the
Green discrepancy from .0846 to .00111, much more than the cap or step
changes. Preserve that report and all its coarse failures.

Hold the exact same finite cap, fold and physical fields. Fix cap spatial
order10, panel order18, prepared order96, derivative step .001. Cache each
cap-convolved A0, covariant first derivative and independently computed
Q0=L A0 at the fold quadrature points IN MEMORY for this run. Regenerate
the cache on full replay; do not replace Q0 with a balance residual.

At fold order28 independently vary ONLY the probe source order through
384,512,768,1024. At probe1024 compare fold20 with28. Evaluate volume,
all six U/current/projector faces, and individual complex face components.
The old prepared-source and cap quadrature controls remain grouped
controls; do not infer separate rigorous bounds from them. This experiment
isolates probe quadrature and a fresh fold refinement in the new source
regime. It does not change the old report or upgrade any failed gate.

Require finest Stokes and Green closure <1e-4, probe768-to1024 and
fold20-to28 changes of each aggregate <1e-4 on the common original
exchange scale. Additionally inspect all individual face changes and
their absolute sum to expose cancellations. Each face change must be
<1e-4 on the same common scale. Matching order28/probe384 to the frozen
original finest row must be <1e-8, including every face. A significant
projector term must exceed 10 times the maximum accepted closure or
refinement discrepancy, not merely a fixed nonzero threshold.

Parallelize cache blocks and probe blocks with single-threaded BLAS.
This batch and the original replay may share the 32 available workers;
keep their total worker count at32. Retain every failed refinement,
replay the entire new computation, and obtain the independent review.
Do not remove original contour cutoffs or claim the other advanced-leg
projector, a physical kernel, selected entropy or the full ledger solved.
