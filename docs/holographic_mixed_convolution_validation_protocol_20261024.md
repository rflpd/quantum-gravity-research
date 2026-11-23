# Supplemental component and index validation

2026-10-24. The independent convolution review identified that the original
large-grid gates compare weighted channels, whereas prospective step6
required every seed. A small crossing weight can hide a seed discrepancy.
Preserve the original report; its gates do not establish that stronger
requirement. This supplement closes the stated finite-case coverage gap.

On exactly the two previously selected tiled cases (tuple0,s=.3 and
synthetic-lu-phase), directly contract all three balanced finite double
sums again in32-row blocks, retaining the compensated raw sum BEFORE
any external or residue factors. Compare against the saved raw FFT sums
from the precise-assembly run. At80digit outer arithmetic compare each
raw sum, unweighted fixed inverse, explicit pole, unweighted seed,
weighted channel and final total separately. Require normalized
discrepancy |delta|/(1+|reference|)<5e-11 at every level; save absolute
differences too. Shared Gamma/spectral/phase errors remain excluded.

Also test linear convolution on length3complex impulse arrays with
positions(0,0),(0,2),(2,2), requiring their products at output positions
0,2,4 and absolute discrepancy<1e-13. The wrong length3circular result
for the last case must wrap toposition1 and differ from its correct
location. This is a direct index test, complementing the original
scalar wrong-padding control. Do not tighten/relax original thresholds.

Save validation.json in the precise-assembly directory, with hashes and
elapsed times. At most2workers, each with scientific thread variables1.
No new physical configuration, full square allocation or source integral.
