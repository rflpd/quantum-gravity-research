# DN Box Sensitivity Protocol

Keep ell=.16, the physical source_grid distribution, cap filter, and
qxx=z^2 exp(-z^2)*bump(y/.6) fixed. Change only box and resolution.
The perturbation is independent of x; enlarging the box extends its
integration region, rather than rescaling the perturbation.

Baseline (L,T,Z)=(3,4,2), modes (56,128).
Independently test (4,4,2), (3,5,2), (3,4,3), then (4,5,3).
Increase x modes to 76 for L=4 and y modes to 160 for T=5.
Use radial/source/projection orders (192,64,384).
Repeat the largest box with modes (100,208) and orders (256,80,512).
Gate each box change relative to baseline at 0.001; gate the largest
box resolution change relative to its original run at 0.001 separately.
These gates assess sensitivity, not a proven infinite-box limit.

Use process-local module constants, restored after every calculation;
do not edit frozen DN code or previous reports. Record all failures.
The fixed-source covariance derivative is not the full geometric
derivative or entropy. No fit or subtraction is permitted.
