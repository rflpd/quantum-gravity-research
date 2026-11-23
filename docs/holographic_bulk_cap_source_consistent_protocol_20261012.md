# Independent-component interpolation follow-up

Original cap-source report passes six of seven gates. Its algebraic trace
identity fails at2.4334e-11 and2.25497e-12, against1e-12. All numerical
refinements pass. Separate componentwise PCHIP does not preserve the exact
linear identity A1=Cxx+Cyy, because PCHIP slope selection is nonlinear.
Preserve the report and script; do not loosen the trace threshold.

Repeat the same tables, source grids and tolerances, but interpolate only
the independent positive components [A0,Cxx,Cyy] and define A1=Cxx+Cyy.
This is the exact spectral definition, not an inferred Einstein constraint
or a fit. Use the same original transform implementation. Add direct
profile comparisons at25 quantiles of unique source128/256 distances,
at all three ell: every component relative error <1e-5. These supplement
table refinement; they are sampled checks, not a uniform interpolation
bound. Recheck original cross-method control, preserve all new failures,
save exclusive report with full fresh replay and provenance.
