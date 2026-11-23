# Geometric cutoff exhaustion of the assembled balance

Previous turn verified finite-domain total-map sourced balance. Keep the
same regulator-removed source and metric representatives. w is geometric
excision, NOT the preparation wall or heat regulator. G=1 throughout.

Numerically integrate w=.08,.04,.02,.01,.005 at order24, source32x64,
radial24. Independently integrate the w=0 volume and RT using open
Gauss nodes, never evaluating the metric at z=0. Omit the bottom ONLY
in that independent zero-cutoff calculation, conditional on the reviewed
uniform vanishing bound, not by extrapolating a preferred fitted value.
Use zero-cutoff orders24/32 and source40x80 at order32.

Gates: finite and zero balances relative<2e-5; zero volume and each
nonzero RHS term order/source relative changes<2e-5; bottom magnitude
decreases and each halving ratio<.07; finest bottom<1e-11.
For each finite-volume difference from the order32 zero result, require
next error<max(previous*.2,1e-12), finest absolute<1e-11. This explicit
roundoff/quadrature floor prevents treating cancellation noise as a
measured convergence exponent. Stress omission at zero must be>1e-4.

Independent analytic review must supply uniform bounds using the exact
source gap over x in[-R,R], including endpoints. Do not infer a theorem
from these gates. Report identity error separately from source accuracy.
No full physical inverse, Euclidean contacts or entropy claim is licensed.
