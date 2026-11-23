# Compact Ward Quadrature Refinement

The first Ward report is retained as failed: the64-point current uses
second derivatives of the compact test bump and misses1e-7 by giving
2.1120e-5 relative error. The96-point result agrees to2.3893e-8 but cannot
qualify its64to96 refinement. Its original64-point unit-test assertion
is likewise retained and expected to fail; do not report the entire bulk
regression suite as passing while that frozen test remains discoverable.

Use unchanged source, domain, current, sign and thresholds, with grid
pairs(96,512),(128,512),(192,512),(256,512),(256,768). Require final
192to256 and source512to768 refinements below1e-7. No adaptive change
of the test vector, angular averaging, current sign or comparison target.
Record this as a separate v2 report; preserve the original script/tests
and their hashes so that the failed calculation remains replayable.

This additional quadrature is small and tests a concrete sourced Ward
identity; it does not reopen the stopped large spectral precision branch.
