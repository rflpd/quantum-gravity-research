# Higher source extension with cancellation-aware controls

Compute sources32/48 on all saved source24 distance3 nodes at both observers.
Use Fourier24 and32, q cutoff128, k cutoff48, radial36, transition64 and
original weights/Q36. Reuse source24 only after receipt verification and exact
reaggregation of its parent source report. Preserve earlier failed gates.

Before production: fix threshold1e-3 for source32->48 integrated relative
change AND sum of absolute contracted per-node changes divided by the norm
of the higher-source total. Apply the same two tests to Fourier24->32 at
each new source. The absolute-node test guards cancellation at sampled nodes;
it is not a rigorous continuum error bound. Retain24->32 and32->48 pointwise
stress, scalar-square and contracted differences, plus the largest changed
node. Pointwise relative values with zero denominator are undefined, not zero.
They are diagnostics, not additional acceptance gates in this protocol.

Verify exact source-independent geometry, complete unique index coverage,
finite fields and terms, fixedQ36 and independently computed source mass.
Record parent software environment at startup; no claim of actual loaded
library-thread inspection or cross-platform bitwise equality. Use32 processes,
one declared numerical-library thread each. Exclusive outputs, no restart
interface. Retain terminal report before failed-gate exit.

This is still the unresolved radial4/polar4/azimuth8 distance3 geometry.
Even passing source gates requires crossed source/spatial refinement, rotated
azimuth controls, cutoff/panel and selected refined-image controls, domain
extension/tail closure and the entire state/metric/modular volume+surface/
matter/shape/counterterm/entropy ledger. Do not fit replica coefficients.
