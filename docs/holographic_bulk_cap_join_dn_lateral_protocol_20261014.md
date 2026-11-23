# Lateral Boundary Sensitivity with Decaying Radial Kernel

Fix the physical source, ell=.16, cap filter and metric probe. Use
P=exp(-Ez), integrate to R=10; retain the previously proven uniform
radial tail bound. Vary (L,T) from (3,4) to (6,4), (3,8), (6,8).
Base modes are (56,128); double each mode count when its box doubles.
Use radial/source/projection orders192/64/768 throughout.

In the joint enlarged box independently raise x modes112->144,
y modes256->320, source order64->80, projection768->1024,
radial quadrature192->256. No fitting or compensating subtraction.
Require relative box changes against baseline<0.001; independently
require refinement changes against the joint box<0.001.
Preserve failed gates. Separate box invariance from numerical resolution.
Intermediate boxes lack their own full refinement audit, so do not
assign certified error bars. Passing these tests alone would not prove
the infinite-volume limit or an entropy coefficient.
