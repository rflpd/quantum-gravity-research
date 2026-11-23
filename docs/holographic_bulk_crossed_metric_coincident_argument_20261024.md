# Coincident-source limit: homogeneous subtraction and the old mean response

2026-10-24. Prospective supplement after the full crossed metric passes its
14 numerical gates. The new physical question is whether merging its two
external points recovers the old single-local-Q response. This is not a
repeat of the full metric or finite-pairing production.

Keep G=1 for coefficients, endpoints b=(-R/2,0),c=(R/2,0), and a fixed
interior observation (z,x,y). Set D0=z^2+x^2+y^2, f=z/D0, q=x/D0,
F=B_0^2=f^3/(2pi), and l=d log f. Expanding the full crossed metric
at fixed observation, using A=D_b D_c/(R^2 z^2), gives

```
h_bc = K/R + h_fin + O(R),
K = 6[df tensor df-dq tensor dq],
h_fin = -6 f^3 l tensor l = -12pi F l tensor l.
```

No subtraction coefficient is fitted. The first metric term contributes
-6 dq^2/R+O(R); the radial term contributes 6 df^2/R-6f df^2+O(R).
These formulas are local uniform expansions on compact interior sets,
not uniform limits at the boundary insertion or under a divergent pairing.

The inversion (z',x',y')=(z,x,y)/D0 is an AdS isometry. In its coordinates
K=6(dz'^2-dx'^2), which is a homogeneous linearized Einstein solution.
It contains a pure-gauge radial part and a boundary stress component:

```
K = Lie_xi g + 3(dy'^2-dx'^2),
xi^z' = (3/2) z'^3, xi^x'=xi^y'=0.
```

This gauge vector is not bounded at the original insertion after inversion;
local pure gauge must not be confused with globally admissible gauge data.
The second term carries the spin-two boundary response selected by the
point-splitting direction. Simply setting R=0 in a full-space inverse would
miss this singular homogeneous sector, even though S_bc tends pointwise
to the finite traceless S_bb.

For the elementary Poisson leg, Hess log f=-g+l tensor l. Consequently

```
H[F] = Hess F-gF = 12F l tensor l-4Fg,
S_bb = (3/16) H[F],
h_TT = 3pi H[F],
h_fin-h_TT = -4pi Hess F = Lie_chi g, chi_a=-2pi partial_a F.
```

The known traceless mean response therefore appears after subtracting K/R
and making the displayed local gauge conversion. Both h_fin and h_TT must
be checked against the full Einstein equation E[h]=8pi S_bb. This is
compatible with the earlier warning that scalar inverse(G3 tau_bb)=0:
the full metric limit includes homogeneous/tensor/gauge terms, rather than
inserting an unjustified homogeneous scalar trace into the old branch.

This identifies exactly what has to be justified by a physical composite
prescription. It does not show that normal ordering, the original capped
source, or the interacting Q operator selects this subtraction and gauge.
In particular, the direction-dependent boundary stress, source contacts,
same-cap terms, common regulator and original modular contour remain to
be matched. No singular integral is interchanged with this pointwise limit.

## Frozen verification protocol

1. At (z,x,y)=(.6,.2,.3),(1.1,-.4,.7),(.3,.5,-.2), build independent
   analytic metric jets for K,h_fin,h_TT. Use the full three-dimensional
   curvature operator from the qualified metric pilot. Require full
   Einstein residual <1e-9 for h_fin,h_TT and absolute homogeneous K
   residual <1e-9. Independently construct the same-point canonical stress.
2. Differentiate F directly with the Poincare connection and check
   h_fin-h_TT=-4pi Hess F and the displayed S_bb relation symbolically.
   Require exact zero residuals; do not fit a gauge vector.
3. Evaluate the original full separated metric directly at50digits for
   R=.1,.01,.001,.0001,.00001 at each point. Save R*h and h-K/R and their
   errors against K and h_fin. Require the last two h-K/R errors to
   decrease and the finest relative error <1e-3. Repeat R=.00001 at80
   digits and require relative agreement of the subtracted metric <1e-35.
   Record convergence as a compact-interior diagnostic, not a source or
   regulator-removal bound.
4. Preserve exclusive outputs in holographic-bulk-crossed-metric-coincident-v1,
   input hashes and all failures. No old report is overwritten. This
   supplement needs its own analytic challenge before physical use.
