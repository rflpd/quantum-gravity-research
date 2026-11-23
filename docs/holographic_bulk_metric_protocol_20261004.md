# Canonical Metric and Horizon Protocol

Frozen before implementation and numerical comparison, October 4, 2026.
Parent goal: [independent bulk reconstruction](holographic_bulk_reconstruction_goal_20261001.md).
Inputs: the unchanged compact source in the [source protocol](holographic_bulk_source_compact_protocol_20261001.md)
and the particular-solution derivation in the [independent review](holographic_bulk_diagram_source_review_20261001.md).

## Target and Scope

Fix AdS radius 1, Delta=3/2, canonical minimally coupled real scalar,
m^2=-3/4. Verify the separated particular metric leg, NOT the full
boundary-value Green function, selected modular diagram, or entropy.
No coefficients may be fitted to the replica answer.

In Euclidean Poincare coordinates (z,x,y), g=delta/z^2, let
u=z/(z^2+x^2+y^2), f=u^3, k=u^(3/2)/sqrt(2pi), n=d(log u).
For Q=:OO:, test exactly

    K_ab = 2 d_a k d_b k - g_ab ((d k)^2 + m^2 k^2)
         = 3 H_ab/(16pi),  H_ab=(nabla_a nabla_b-g_ab)f.
    trace H=0, div H=0, Box f=3f, E^(1)(H)=H/2.
    h_Q^part=3G H,  E^(1)(h_Q^part)=8pi G K.

Use canonical action variation with vertex (1/2) integral sqrt(g) T^ab h_ab.
Unit T2=Q/sqrt(2) divides the leg once. Source exp(-lambda integral J T2)
gives h1^part/G=-3/sqrt(2) (nabla nabla-g) FJ, with full ket-plus-bra FJ.
Check the Einstein identity using conformal variation plus diffeomorphism
covariance; retain the distinction from a full gauge/boundary calculation.

## Compact Source and Region

Use s=-tau_c-1/2 in (0,2), j=exp(-s-1/s-1/(2-s)), Jcyl=j/(2pi).
Use ball chart zc=exp(tau_c+i phi), w=i(zc-1)/(zc+1)=b+i eta,
Omega=2 abs(zc)/abs(1+zc)^2. Source-plane integration weight is
Omega^3 j/(2pi) d s d phi. Bra reflection doubles the real ket integral.
Main interval |phi|<pi/4 has ball radius a=tan(pi/8). Control semicircle a=1.

For horizon x-=0, x+=v>=0, and Rindler coordinate Y:

    D=cosh(Y)+v/2
    (t,x,z)=(a*v/(2D), a*sinh(Y)/D, a/D)
    A=cosh(Y)*(a^2+b^2+eta^2)-2a*sinh(Y)*b
    B=(b^2+eta^2-a^2)/2-i*a*eta
    f(v)=a^3/(A+B*v)^3
    f''(v)=12*a^3*B^2/(A+B*v)^5.

Check this kernel against the original Poincare expression
z^3/[z^2+(x-b)^2+(i*t-eta)^2]^3 at v=0,1/2,2.
Check g++=Gamma^a_++=0 on the horizon using the Rindler metric.
Then the LOWERED component from the paper's normal-shift convention is

    Vplus_part/G = (1/2) integral_0^infty h1++/G dv
                 = 3/(2sqrt(2)) d_plus FJ(0).

This is a particular-solution horizon profile, not a physical QES or HW
surface charge. A covariant component is not a raised component.

## Frozen Numerical Checks

Gauss-Legendre source grids (s,phi): (24,48), (40,80), (64,128).
Horizon integral v=t/(1-t), t in (0,1), orders 64,96,128 respectively.
Test Y=0,1/2,1 and reflected values. Compare direct integral with endpoint
at relative tolerance 1e-7, with absolute floor 1e-10. Final two source
grids must agree under the same criterion. Kernel coordinate comparison
uses relative 1e-11, absolute 1e-12. Reflection and semicircle controls
use absolute 1e-10. The main Y=0 shift must have magnitude above 1e-8;
otherwise report symmetry/failure rather than change the interval.
Omitting the horizon factor 1/2 must fail the main comparison.

Source gap gives abs(eta)>=tanh(1/4)>0 and abs(B)>=a*abs(eta).
Consequently f'(v) tends uniformly to zero on compact source support;
the endpoint identity is legitimate for this particular source kernel.
Numerical convergence is not an outward-rounded integral certificate.

## Stop and Evidence Rules

Retain failing results. Do not silently revise grids or thresholds.
Archive script, tests, report, hashes and independent boundary review.
Boundary/homogeneous completion, Euclidean source contacts, SK gluing,
surface-charge derivative data and full same-order ledger remain gates.
No pointwise falloff argument on separated insertions may replace the
smeared near-source expansion FJ~pi J/(2z). No claim of new physics.

## Prospective Independent-Coordinate Addendum

Added after the original 14 tests and all original numerical gates passed,
but before implementing or evaluating this additional control. The initial
Y=0 endpoint was -0.0007017649073058312. No original gate is changed.

Exploit angular uniformity in global coordinates, not the horizon kernel.
At global time zero, put c=cos(chi)=2z/(1+x^2+z^2) and C=cosh(s+1/2).
The transformed scalar kernel is [c/(2(C-sin(chi)cos(phi)))]^3.
Perform the angular integral analytically using

    mean_phi (C-q cos(phi))^(-3)=(2C^2+q^2)/(2(C^2-q^2)^(5/2)).
    FJ(c)=integral_0^2 j(s) c^3(2C^2+1-c^2)
                              /[8(C^2-1+c^2)^(5/2)] ds.

Differentiate this one-dimensional expression analytically. On X,
c=2a/[(1+a^2)cosh(Y)] and
d_plus c=c(a^2-1)/[2(1+a^2)cosh(Y)]. Time-reflection symmetry gives
d_time FJ=0 on this slice. The independent shift is therefore
3/(2sqrt(2)) FJ'(c) d_plus c. Use Gauss order 128 and compare at the
original three Y values with relative tolerance 1e-7, absolute 1e-10.
Also compare FJ itself with the two-dimensional plane-source integral.
This check tests the chart/source Jacobian and angular integral. It still
shares the particular-solution ansatz and cannot prove metric uniqueness.

## Prospective Local HW Jet Addendum

Added after the 16-test suite passed, before the following runnable check.
For C=3G/sqrt(2), set V^a=(C/2) nabla^a FJ. Then
h_part+Lie_V g=C FJ g. This exact conformal representative satisfies
Lie_xi(C FJ g)|X=0 because xi vanishes at the bifurcation surface and is
a background Killing field. The lowered V_plus value is precisely the
endpoint expression already tested. Use a generic second-order scalar
Taylor jet in (x+,x-) to verify both normal and mixed derivative conditions
of the paper's D.7/D.8. A cutoff identically one near X preserves this jet.
This supplies a candidate local HW vector for the PARTICULAR solution;
it neither evaluates chi_[xi,V] nor establishes the complete physical metric.
