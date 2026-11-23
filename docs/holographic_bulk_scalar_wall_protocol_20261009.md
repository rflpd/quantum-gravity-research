# Finite Scalar Wall: Protocol

October9,2026, before production. Radius-one H3, canonical minimally
coupled mass-squared-3/4 scalar, radial source wall z=zeta>0. This is a
leading scalar boundary prescription, not the complete gravitational
boundary problem or an interacting composite renormalization.

Derive from the action the field transformation phi=sqrt(z)psi,
counterterm +int sqrt(gamma)phi^2/4, and momentum
pi_ren=n.dphi+phi/2=-zeta^(3/2)psi'. Derive the Dirichlet wall Green
function and its momentum-to-bulk kernel independently by differentiation.
Test the Poisson kernel equation and fixed-wall normal-metric variation
symbolically. Keep the canonical minimal stress, not an improved stress.

Use the Legendre boundary functional S_ren-int sqrt(gamma)phi*pi_ren+W.
For the local source W=lambda sqrt(2)pi/zeta int sqrt(gamma)J*pi_ren^2,
verify the mixed condition and first-order Fourier Green change against
the unit-Q Wick result. Here sqrt(2)pi means pi times sqrt(2), NOT sqrt(2pi).
For finite angular split replace multiplication by the symmetric midpoint
source operator. For constant J its Fourier factor is J0(epsilon*k).

Fourier controls: J=.2,epsilon=.15,k=.5,1.2,3,depths(.7,1.1), steps
lambda=1e-4,5e-5. Finest relative derivative error <1e-6; angular
average64 vs BesselJ0 absolute error <1e-12. The finite-lambda resolvent
is used only to check its derivative at zero, not assert UV stability.

Actual source covariance tangent: integrate -sqrt(2) int J k_zeta(X,b)
k_zeta(X',b), both reflected supports, with frozen prepared.source_grid.
Pairs: ((.8,.2,0),(1.2,-.15,.1)) and
((1.1,-.3,.05),(.7,.1,-.1)), coordinates(z,x,y).
Wall zeta=.04,.02,.01,0; grids(64,128),(96,192).
Require source-rule refinement <1e-6, decreasing finite-wall deviation
as zeta shrinks, and finest relative difference from zeta0 <.05.
The two source quadrature orders change together: this is a joint rule
control, not separately qualified radial/angular accuracy.

Report finite-wall stress trace without imposing TT. No inference of
physical metric-domain matching from these scalar covariance samples.
Exclusive-create report, store symbolic identities and raw rows/hashes,
and fully recompute for replay. Preserve failures. The bilocal formula
and cancellation of momentum-variation terms require analytic review;
geometry, normal-ordering and gravitational boundary variations remain
explicitly outstanding.
