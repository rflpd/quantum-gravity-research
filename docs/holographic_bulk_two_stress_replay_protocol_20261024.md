# Source-factorization cross-check after the two-stress pilot

The main eight-case pilot has completed at its original settings and gates.
This supplement checks an implementation risk not covered by pointwise Wick
counting or source refinements: integrating both source orientations before
or after the covariance factorization. It does not change the main protocol.

At BOTH original bulk pairs use an explicitly separate time12/angle20 grid.
Integrate the independently pointwise-qualified three-block polynomial
directly over every ket/bra node pair, without factoring its source integrals
or constructing an integrated C_abpar. Compare all 108 entries to source_case
at those SAME settings; require combined relative error <1e-12. This coarse
grid tests algebra and source factors, not continuum accuracy.

Verify all hashes recorded in the main report and recompute the reported
norm/refinement summaries from saved components; require agreement <1e-13
relative with denominator at least1e-30. Save a new replay.json exclusively.
No new physical graviton or entropy calculation is authorized by a pass.
