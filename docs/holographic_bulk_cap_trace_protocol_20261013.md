# Finite-cap trace obstruction protocol

Test whether the transverse-traceless inverse used for the unsmoothed
particular metric can be used unchanged for the finite-cap scalar source.
Derive the canonical stress trace from independently smeared K and its
three derivatives; compare to an unequal-source kernel identity reduced
to Gaussian moments. Same-cap products, not absolute squares.

Use actual source quadrature 32x64, Hermite order32 and independent
refinements 24x48 and order24. Points (0,.2,.1), (.15,.2,.1);
heat lengths .04,.02,.01. Require the two trace implementations agree
to absolute 1e-11 and refinements to 1e-4 relative to the largest trace
in each row. Require a resolved nonzero trace at positive heat and a
decrease towards zero, not a fitted power law. Include the exact
unsmoothed zero trace. Preserve the exclusive report and input hashes.

Nonzero trace rules out a purely TT response at finite heat on AdS3.
It does not rule out a general gravitational inverse or a controlled
regulator-first limit, nor determine a physical QES or entropy value.
