# Frozen alpha0 baseline reproduction

Use all43 alpha0 grids, original event list unchanged. Primary paper
https://arxiv.org/html/2511.00497v2 SecII.4 Eq25 and SecIII.6/Table1 specify
physical A0 with flat analysis prior. Eq5 gives the general prior correction;
constant prior factors cancel on common support. This is a reproduction using
released KDEs, not independent likelihood/calibration reconstruction.

Table1 updated reference in units A0/(1e-21 peV^2): q05=-1.63,q95=.41,
P(A0<0)=.841. Freeze allowed differences .02 in each endpoint and .005 in
CDF, deliberately wider than printed rounding but narrow enough to flag a
different result. Do not adjust these tolerances after viewing the output.

Interpolate each density linearly in density (not log-density), sum logs,
normalize on intersection of released supports. Use union of all source
knots plus zero, then midpoint-refine each interval. Require quantile changes
<1e-4 scaledA0 and CDF change<1e-5; normalized edge density/peak<1e-6.
Zero density remains zero; do not add artificial floors. No extrapolation.
Reported KDE support is not automatically original prior support.

Test combination algorithm on Gaussian factors with known analytic product;
test invariance to individual normalization constants and permutation.
Do not interpret a baseline mismatch as physics. No split inference until
baseline passes. Mass conversion is not part of this run: flatA0 does not
mean flatmass; transforming a density versus changing a prior differ.
No new acquisition,10CPU-min/50MiB output cap,one native thread.
