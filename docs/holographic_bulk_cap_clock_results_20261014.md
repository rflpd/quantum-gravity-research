# Actual preparation response to a gap clock

## Result and scope

The conditional covariance/reference scalar and the scalar time-join
quadratic kernel must both be retained under a metric variation. For the
exact gap-clock pullback they have opposite NONZERO variations. The actual
ket source at ell=.16 gives Tr Q=.008508178421657778 and
Tr(C_Sigma Q)=.0019962417852051792. The clock derivative of the latter
is -Tr Q; the conditional covariance trace changes by +Tr Q.

The total uniform response was already known to vanish. The new result
is the actual-source decomposition into the previously uncomputed join
and conditional pieces. This is one controlled lapse direction, not a
general variation of the induced gravitational join metric, full state
selection, or the actual modular/QES observable. Previous turn made
progress on the scalar time-join dictionary. Goal remains ACTIVE.

## Geometry and clock convention

Choose an even smooth f supported in |y|<d/4, and use the exact AdS pullback

    Y_epsilon(y)=integral_0^y exp(epsilon*f(s)) ds,
    ds^2=z^-2*(dz^2+dx^2+dY_epsilon^2).

Parameterize by c, the INCREASE in the distance of each cap from the join.
On the ket Y=y-c; on the bra Y=y+c. The total relative end-clock shift
is2c. All derivatives below are with respect to c at zero. The induced
spatial join metric and C_Sigma=1/(2*Omega) are unchanged, while the
source-to-join map changes because propagation through the gap is longer.
Precisely, c(epsilon)=integral_0^infinity [exp(epsilon*f)-1]dy. If
integral_0^infinity f=1 then c=epsilon+O(epsilon^2), not exactly epsilon
at finite parameter. Using c itself as the coordinate avoids that ambiguity.

    B_c=B*exp(-c*Omega), Q_c=exp(-c*Omega)*Q*exp(-c*Omega),
    partial_c Q_c|0=-Omega*Q-Q*Omega,
    partial_c Tr(C_Sigma*Q_c)|0=-Tr Q.

The relative end clock is physical preparation data. Its vector is not
identity at both temporal ends; this is not a license to discard arbitrary
gauge transformations. Vacuum end states and the previously declared
fixed radial/contact prescription remain assumptions.

## Conditional scalar: the compensating term

For a ket cap, the conditional image covariance obeys

    c_D=Tr(S*C_O,D)=Tr(S*C_O,full)-Tr(C_Sigma*Q).

The full same-cap covariance is unchanged by the translation of both
endpoints. Therefore partial_c c_D=+Tr Q. With the declared fixed reference
on the source support, the source-linear conditional expectation gives

    partial_c [c_D+Tr(C_Sigma*Q)-r]=0.

The two-cap version doubles each of the opposite terms, not Q itself.
This is a nonzero cancellation of preparation components. Dropping c_D
after normalizing matter at each geometry would erase one gravitational
variation and give a spurious response. The scalar normalization at fixed
geometry and a variation of the coupled gravity/matter state are different
operations. Other reference transports must be checked, not inferred from
this one-direction result.

## Correction to the earlier heat-variation qualification

For THIS exact whole-line pullback, the declared covariant heat source is
also unchanged. The heat kernel with invariant endpoint measure is

    H_g(u,b)=exp(-[(xu-xb)^2+(Y(u)-Y(b))^2]/(2*ell^2))/(2*pi*ell^2).

In each term chi_cap*H_g*J_cap*H_g*chi_cap, every heat endpoint and source
center is in that same cap. They all receive the same constant Y shift;
their local volume/half-density factors equal1. Thus S_g=S_0 EXACTLY,
not by a locality approximation to heat propagation. Fixed scalar-bilocal
reference contractions, a frozen-total reference and the declared local
UV reference also have zero variation in this special direction, since
the relevant support geometry and radial data are unchanged.

This corrects the sentence "Heat nonlocality still changes S_g" in
holographic_bulk_uniform_lapse_covariance_20261014.md, and its associated
qualification about the local reference for this probe. That older note
is retained as historical evidence; its generic heat caveat must not be
applied to this special exact pullback. Generic x-dependent/nonuniform
metric probes still change heat propagation and are not addressed here.
No reference following the full physical covariance has been adopted.
The explicit preparation variation P_f vanishes here, as well as the
previously known same-cap covariance insertion. Opposite-cap heat kernels
do change, providing a negative control outside S's block support.

## Actual-source continuum integral

In the spectral conventions of cap_sewing, set r=E, kappa=r*cos(theta),
k=r*sin(theta), and a=ell^2*r^2. The exact angular identity is

    integral_(-pi/2)^(pi/2) cos(theta)^2*exp(-a*sin(theta)^2)dtheta
       =pi/2*[i0e(a/2)+i1e(a/2)].

Here i0e and i1e are exponentially scaled modified Bessel functions.
If L_b(r) is the stable cap moment and J has ket weights only, put
W(r)=integral_ket J(b)*L_b(r)^2 d^2b. Then

    Tr Q=integral_0^infinity r^3*[i0e(a/2)+i1e(a/2)]*W(r) dr,
    Tr(C Q_c)=1/2*integral_0^infinity r^2*[i0e(a/2)+i1e(a/2)]
                                      *W(r)*exp(-2*c*r) dr.

The source gap gives W(r)<=M_ket*exp(-d*r), and the scaled Bessel sum
is at most1 by its angular representation. Consequently

    Tr Q<=6*M_ket/d^4,
    tail(U)<=M_ket*exp(-d*U)
                *(U^3/d+3*U^2/d^2+6*U/d^3+6/d^4).

The report's numerical mass substitution yields3.704e-15 at U=192;
that number is not a certified enclosure of the source quadrature.
A deliberately loose independent mass bound follows from
rho=exp(-s-.5)<=exp(-.5), Omega<=2*exp(-.5)/(1-exp(-.5))^2,
and j=exp(-s-1/s-1/(2-s))<=exp(-2). Since ds integrates over length2
and dphi/(2*pi) has unit mass,

    M_ket<=2*[2*exp(-.5)/(1-exp(-.5))^2]^3*exp(-2)<130.204.

This gives a conservative analytic tail upper bound1.518e-11, about
1.79e-9 of the measured trace. It bounds only the spectral tail, not
the remaining quadrature errors or regulator removal.

## Numerical evidence

The four radial/source/transition configurations from the protocol give
combined-norm changes at most8.11e-11. Centered finite differences of
Tr(C Q_c) at c=+/-1e-5 reproduce -Tr Q within1.34e-9 relative error.
Two focused tests independently check the angular Bessel normalization,
clock factor and analytic tail primitive. All four production gates pass.

Script: scripts/holographic_bulk_cap_clock.py.
Protocol: holographic_bulk_cap_clock_protocol_20261014.md.
Tests: tests/test_holographic_bulk_cap_clock.py.
Report: data/derived/holographic-bulk-cap-clock-v1/report.json.
SHA256: 767c50e47a825da55ed97ed51223001fa7cad4aa86031307df765faa15595723.
Full replay with six immediate input hashes passes. The separate
test_holographic_bulk_cap_clock_heat.py checks same-cap translation and
the nonzero opposite-cap control; it does not assert generic heat locality.
No entropy target was used, and no previous failed report was changed.

Faraday (01a13a34-e337-73d1-84e2-b2cfd71a57a4) confirmed the special
heat correction, half-clock factor, signs, and spectral measure. It also
performed independent source/transition/radial refinements and angular
quadrature, reproducing TrQ=.00850817842166 and TrCQ=.00199624178520.
Finite differences at progressively smaller clock steps converged to
-TrQ. This is internal computational/analytic review, not external peer
review. The anticommutator derivative is not claimed negative semidefinite,
and these two traces do not determine the full spectrum or entropy.
All four clock-pattern tests pass. Production, full replay and tests are
terminal; Faraday is closed. No full-project test-suite pass is claimed.

## Next nontrivial variation

For a general induced join-metric change, C_Sigma, the harmonic extension
K, source map F, conditional covariance D, measures and reference can all
vary. The source response must include
Tr(delta S*D+S*delta D)+Tr(delta Q*C+Q*delta C)-delta r, with Q=K*SK.
The actual gravitational boundary conditions and action surface terms
must then be matched. This clock test calibrates that decomposition; it
does not replace the remaining spatial/nonuniform variation or supply
the selected modular contour and surface displacement. Full entropy open.
