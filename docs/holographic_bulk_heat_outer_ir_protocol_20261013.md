# Small-momentum outer metric protocol

Prerequisite: heat-outer-v1 saved with all seven gates passing. Exploratory
evaluation at p=.1,.03,.01,.003,wall=.04,ell=.08 suggested the independently
derived nonanalytic coefficients below; these are not fitted estimates.
This follow-up is a distinct infrared test, not another ultraviolet grid.

At fixed positive wall,ell, elliptic loop coordinates predict

    [sigma(p)-sigma(0)]/p -> 3pi^2/(16sqrt(2)),
    [C0_LL(p)-C0_TT(p)]/p -> 9pi^2/(16sqrt(2)), p down to0.

Implement stable integrand subtraction of zero-momentum and zero-angular-
mean terms, retaining the heat prefactor difference exactly. Test p=.03,
.01,.003,.001,.0003 at (wall,ell)=(.04,.08),(.08,.16),(.02,.08).
Use angular96vs64 and radial quad_vec epsrel1e-10 with epsabs proportional
to ell^2*p. Preserve quadrature estimates; no certified bounds claimed.

Gates: both finest relative errors <5e-4; both errors strictly decrease
along each sequence; finest angular relative change <1e-7; stable values
agree with the independently implemented frozen outer coefficients at
p=.1,.3,wall=.04,ell=.08 to1e-9 relative. Verify analytic elliptic angular
integrals and stable subtraction pointwise in focused tests.

The resulting epsilon_L=(C0_LL-C0_TT)/(2ip) can be bounded but direction-
dependent at P=0. This does not prove a globally smooth admissible gauge
vector, uniform position-space metric limits, or physical state selection.
