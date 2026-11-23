# Additional cap-transition resolution check

2026-10-24. Before building the rectangular packs, test a source point
inside the steep cap transition, which the two original preflight points
do not cover. This is an added adverse case, not a change to their saved
gates or reference values.

Use (z,x,y)=(.015,0,-.1875), source8 ket only, original heat/cap/radial
prescription. Compute a reference spatial stress using the existing
nonperiodic RefinedPreparation with x order12/cut48, y order24/cut512,
radial-kernel order36, cap transition64. Compare period32/48 direct
source sums at hy=1/32,1/64,1/128 with hx=1/16, using the same unrotated
method in the resolution diagnosis. Retain all six cases and require
a prospective mesh to pass the existing stricter1e-3 point criterion at
both periods. This is still sampled evidence, not a uniform error bound.

Record the reference, all values, hashes and the available qualifying
meshes in data/derived/holographic-bulk-mean-transition-v1. Any change to
the chosen rectangular mesh must be documented before its first build.
