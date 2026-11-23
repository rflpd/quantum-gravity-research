# Exact finite-fold contour for the full minimal action

26 October 2026. Bounded independent action review. Only this file is
owned. Original scalar, source, both endpoint orders, half vertices and
minimal stress are retained. No agents, source campaign or frozen edits.
Core saved within the assigned interval; quota checks remain active.

**Core result.** At observation radius v outside the common source support,
the full positive-fold r integral is an exact COUNTERCLOCKWISE inner-circle
integral, with coefficient 1/(2sqrt(2)i) per Wick assignment. Every minimal
stress component is included. Enlarging that circle to b exp(-v), b>1,
gives a uniform exp(-t) bound without a t=0 singularity. The circle is not
generally zero merely because the initial causal field and jets vanish
there. Its use for the actual noncompact cap remains a metric-domain
question, not an already computed physical response.

## 1. Exact scalar argument and physical jets

Set epsilon=exp(-2v), R=exp(-v), q=exp(r-v), E=exp(i alpha),
alpha=theta_A-theta_B in (0,2pi), with theta_A=theta_>. The physical
source-contracted kernel H_v(z,u) is the original image difference with

~~~text
a_v,+/-=coth(v)cosh(v')cosh(u-u') +/- sinh(v'),
Zeta_v(z)=(z+epsilon/z)/(1-epsilon).                    (FF1)
~~~

The source factor sqrt(N') has already canceled, as in horizon-profile
HP4. The two thermal legs are H_B,v(Eq) and H_A,v(E^-1 q), with the
original branches, and the real causal leg is Disc H_v(q)/i for r>0.
The observation coordinate jets at fixed vertex time/position are

~~~text
j0=-z partial_z,
jv=partial_v|z-z partial_z,
ju=partial_u.                                         (FF2)
~~~

They act on the PHYSICAL contracted field, so no additional N^-1/2
is attached afterwards. In particular jv contains the finite-v kernel
derivative; this is the correction absent from a leading-profile-only
argument. Each operator commutes with z -> E z. For the reversed
thermal leg j0 remains -q partial_q H_A,v(E^-1 q), consistently with
J0 T_B(-r)=T_B'(-r). No guessed extra minus is permitted.

Let S_ab(A,B) denote the full minimal polarized stress formed from
these jets, with m^2=-3/4 and the actual Lorentzian background. Define

~~~text
M_H(z)=H_ab(t,v,u) S^ab(H_A,v(z), H_B,v(Ez)),
N=csch(v), dvol=N^3 cosh(v) dt dv du.                  (FF3)
~~~

H is independent of z at fixed t,v,u but can be fully time dependent.
All lapse, shift, spatial and mass components remain in M_H. In a static
orthonormal frame the time/radial jets are sinh(v) times j0,jv and the
transverse jet is tanh(v)ju. No integration by parts or improvement of
the minimal stress has been introduced.

## 2. Common kernel, phases and contour orientation

For s=t+r with t,r>=0, put k=exp(-t-v) and z0=k exp(-i theta_A).
The exact modular measure is

~~~text
W_theta(t+r)dr=k exp(-i theta)/(q-k exp(-i theta))^2 dq. (FF4)
~~~

The first term of the original ordered pair uses theta_A and Disc A.
For the second, set q=E z along its rotated positive ray. Since
k exp(-i theta_B)=E z0, its measure transforms EXACTLY to
z0 dz/(z-z0)^2. Thus both original phases and the ray Jacobian give
the same meromorphic tensor integrand

~~~text
P_H(z)=z0 M_H(z)/(z-z0)^2.                             (FF5)
~~~

This is not a pointwise equality of the two scalar commutators. It is
their original sum represented on two different cuts, with the same
full action vertex. The cuts run radially outward at arguments 0 and
-alpha, with their analytic discontinuities. Their orientations are
outward upper-bank minus inward lower-bank, on BOTH rays.

For v beyond the source maximum V_C, the original circle |z|=R lies
in an annulus without source light-cone cuts. Choose b>1 and a strict
margin delta>0, and assume v>V_C+log(b)+delta. Then the larger circle
rho=b R lies in that same annulus. No outer-cut discontinuity is lost
by replacing the lower radial cut endpoint R by rho. The pole obeys
|z0|=R exp(-t)<rho, including t=0. On the exterior of this circle the
only singularities are the two outward source cuts.

Each physical H_v(z), and each jet in FF2, is O(z^-3/2) at infinity
with the images combined. Therefore P_H=O(z^-5), and its outer-circle
integral vanishes. The positively oriented boundary of the exterior
slit domain has an outer CCW circle, inner CW circle and the two outward
discontinuities. Consequently their sum equals the INNER CCW integral.
Per Wick assignment, including the original source/interaction coefficient,
the local positive-fold density is

~~~text
F_+(t,v,u)=N^3 cosh(v)/(2sqrt(2)i)
             oint_(|z|=rho, CCW) z0 M_H(z)/(z-z0)^2 dz. (FF6)
~~~

The coefficient is the positive real-causal convention from CA3,
followed by causal=Disc/i. Equivalently the parent's C=iG convention
uses -i/(2sqrt(2)) with the same cuts. There is no extra 2pi normalization
on the contour. Restore the second Wick assignment and original same-c
angular/center integrations once. Neither this identity nor the contour
merges the preparation branches into a renamed bare E/L graph.

This identity initially uses smooth compatible source/contour regulators.
Boundary distributions and the original actual-source angular limits are
to be identified in the same order as the domain review. Sharp finite
spectral projectors are not assigned false spatial support.

## 3. The uniform circle bound and the full tensor jets

On z=rho exp(i gamma), the scalar relative time is log(b)+i gamma.
Both source-to-observation invariant image denominators stay separated
from zero by the stated spatial margin. For example their worst real
numerator is bounded below by
cosh(v-v')-cosh(log(b)), which is positive when v-v'>log(b).
All rotations E merely change gamma on this circle.

Differentiating the ORIGINAL physical image kernel at fixed relative
r gives j0 H_v=O(exp(-v)) and jv H_v=O(exp(-v)), uniformly on this
circle and in the endpoint rotation. The field and ju H_v are O(1).
Multiplication by sinh(v) in the static time/radial frame therefore
makes all first physical-frame jets bounded. This is an exact-kernel
bound on a fixed displaced circle, not a small-q replacement of the
fullstress. The finite-v derivative in FF2 is essential to obtain it.
For the common compact source support, image subtraction gives more
precisely

~~~text
|H_v|+|all first static-frame jets|
       <= C_(C,b,delta) exp(-3|u|/2) ||Q||_L1(C).       (FF7)
~~~

Bounded observation-u regions are absorbed in the constant. In the
large-|u| region cosh(u-u') is comparable to exp(|u|); the image
difference is O(A^-3/2), its u derivative has the same power, and its
time/radial derivatives have at least that power after the frame factor.
There is no inverse source lapse at v'=0. The minimal mass term is
controlled by the field bound itself. Hence M_H obeys

~~~text
|M_H(z)| <= C exp(-3|u|) ||H_static(t,v,u)||
                                  ||Q_A||_1 ||Q_B||_1. (FF8)
~~~

The exact absolute weight of the circle is

~~~text
oint_|z|=rho |z0 dz/(z-z0)^2|
 =2pi x/(1-x^2), x=|z0|/rho=exp(-t)/b
 <=[2pi b/(b^2-1)]exp(-t).                            (FF9)
~~~

This is uniform for t>=0 and every endpoint phase. Keeping b=1
would produce an artificial 1/t norm bound at t=0; the cut-free annulus
allows the legitimate enlargement which removes it. FF6--9 prove

~~~text
|F_+(t,v,u)| <= C exp(-t-2v-3|u|) ||H_static(t,v,u)||
                                      ||Q_A||_1 ||Q_B||_1,
v>V_C+log(b)+delta.                                    (FF10)
~~~

The finite source factors and Wick/source coefficients are not changed
by the constant. This bound is on the assembled r integral, not its
separate real trunk or its absolute unintegrated r density.

## 4. Why the inner circle need not vanish

Vanishing of the initial causal value outside C means the two boundary
banks agree near positive z=R; the initial time jet also vanishes there
because Q(X)=0. It does not say the circle integrand is holomorphic in
the whole enclosed disk. Inner image cuts and the modular pole remain.
Even a holomorphic annulus has nonzero positive Laurent coefficients.
If M_H(rho exp(i gamma))=sum_n m_n exp(i n gamma), FF6 is exactly

~~~text
F_+=pi/sqrt(2) N^3 cosh(v)
          sum_(n>=1) n [exp(-t-i theta_A)/b]^n m_n.    (FF11)
~~~

The series converges absolutely from the circle bound. No initial
commutator condition forces these m_n to vanish. A static or Euclidean
scalar-source identity is not an identity for this full ordered metric
response. FF11 is the explicit quantity a further cancellation claim
would have to annihilate, not a declaration that the actual value is
nonzero. It supplies a bound without needing such a cancellation.

## 5. A sufficient regular-frame metric class

The exact Poincare/static tetrad has Lorentz factor
Lambda_00=(1+A B)/(A+B), A=cosh(v)cosh(u), B=cosh(t).
Since A,B>=1, Lambda_00<=min(A,B). The Euclidean operator norm of
the Lorentz matrix is at most 2Lambda_00. Thus for a metric M in the
regular physical Poincare frame,

~~~text
||H_static|| <=4 min(cosh(t)^2,cosh(v)^2 cosh(u)^2)||M||
              <= C exp[2min(t,v+|u|)] ||M||.            (FF12)
~~~

If M is bounded, the exact elementary integral
int_0^infinity exp(-t)exp(2min(t,L))dt=2exp(L)-1
with L=v+|u| converts FF10 into an integrable far-v bound
C||M||_infinity exp(-v-2|u|). This is a proof of the sufficiency of
that metric class, not membership of the actual homogeneous b-cap.

The domain review FD14--17 also supplies the transverse region, all
v>0 and sufficiently large |u|. The same circle is cut-free there
because dist_opt(X,C)>log(b) plus a fixed margin. Its physical fields
and first frame jets gain tanh(v)^(3/2), so the full action bound becomes

~~~text
C exp(-t) sech(v)^2 cosh(u)^(-3)
           ||H_static|| ||Q_A||_2 ||Q_B||_2.            (FF13)
~~~

The exact volume identity is N^2 coth(v) tanh(v)^3=sech(v)^2.
Thus no AdS-endpoint singularity is hidden by using the large-v bound
at small v. Combining FF12--13 makes the transverse tail integrable.
On the remaining closed optical compact set, FF12 is uniform in time,
and the previously proved causal-domain/Hardy estimate handles the
bounded metric. A real spatial partition needs no metric derivatives
in this action. This admits the WHOLE positive-fold assembled volume
vertex for bounded Poincare-frame metric tests, with the established
iterated cutoff prescription and actual source integration.

The domain review's sharper weight is
W=exp(-t)tanh(v)^3 cosh(u)^(-3)||Lambda||^2 relative to dV_g.
Direct integration gives W in Lp(dV_g) for 2/3<p<2, and Holder admits
M in Lq(dV_g), q>2, for the TAILS. The radial tests are respectively
v^(3p-3) at zero and exp((p-2)v) at infinity; these thresholds are
correct. This does not replace the compact-region metric continuity
norm by arbitrary Lq. Parent's corresponding far-horizon criterion
has the same q>2 restriction and does not establish actual-cap membership.

## 6. Negative-fold action signs

The negative fold can be expressed by the same contour construction
with its required pullbacks, not by declaring its value equal to the
positive fold. Put s=-sigma, t=-tau, r=-rho, with sigma=tau+rho.
The negative orientation of dt and G(-rho)=-G(rho) cancel. The two
thermal legs exchange T_B and T_C. The tensor must be pulled back by
time reversal R=diag(-1,1,1):

~~~text
H^R_ab(tau)=R_a^c R_b^d H_cd(-tau),
W_theta(-sigma)=W_(2pi-theta)(sigma),
E_negative=E^-1,
z0_negative=exp(-tau-v) exp(+i theta_A).                (FF14)
~~~

The original Q_A,Q_B labels are not exchanged. In FF3 replace the
second argument by H_B,v(E^-1 z) and H by H^R, and use z0_negative
in FF6. The coefficient and CCW orientation are unchanged after the
two signs just described. This includes the minus sign on mixed time-
space metric components. It is not complex conjugation of an arbitrary
metric profile or a positivity assumption. The same circle bounds apply
to ||H_static(-tau)||. Hence bounded regular-frame metrics on both
halves satisfy the analogous negative-fold volume estimate as well.
Original preparation vertices, source rows and any separate contour
contacts retain their labels.

## 7. Parent and domain disposition

Accept parent FF1--6, especially its common second-cut Jacobian and
COUNTERCLOCKWISE inner-circle orientation. The parent's spatial volume
is explicitly outside I_pair; our FF6 includes it in F_+, so these are
identical normalizations. Its upper bound 2pi b exp(-t)/(b-1)^2 is valid;
our FF9 supplies the sharper exact circle integral. The parent FF5 root
bounds are correct when v>V_C: at u=u' the outer roots are exp(plus/minus
v') and their inner partners are epsilon exp(minus/plus v'). Increasing
cosh(u-u') separates each pair further. This proves the stated annulus
and its rotated counterpart. No branch was redefined in making the
second-cut substitution.

Domain FD1--13 independently establishes the source/circle estimates
used above. Its fixed-z derivatives of psi_v and coth(v) agree with FF2;
FD14--20 prove the transverse extension and tail Holder weight. The
old fixed-v profile argument alone would not have supplied either bound.
The exact circle is uniformly separated from the cuts for BOTH fields,
so all endpoint angles, including coincidence, have the same bound.
The original same-c angular product is controlled by CF2 and finite
source-center variation. This uses the declared original domain limits,
not a false finite-spectral-support argument.

The actual cap is still only known in the previously specified Cauchy
and compact-test classes. The domain review's FD22 is a specific further
uniform reflecting tensor-energy propagation estimate that would yield
one route to its spacetime Lq membership. Neither Euclidean coercivity
nor the initial Sobolev norm alone proves it. No new energy theorem or
actual-cap membership is asserted here, and the sourced mean is not
substituted for the homogeneous cap. The new contour bound avoids the
failed absolute r majorant; it does not compute the physical answer.

Both ordered geodesic rows, reference/ordering contacts, metric source
preparation and EH/GHY/RT/state matching remain separate. No zero or
nonzero Res_EL, full joint entropy, or published volume-plus-surface
identity follows from this assembled volume-vertex theorem.


## 8. Actual-source identification at coincident cuts

The contour is not restricted to artificially smooth sources. For fixed
v>V_C plus a positive margin, put lambda=coth(v). The two source maps
lambda cosh(v')cosh(u-u') plus/minus sinh(v') have no interior critical
point on C: a stationary minus map would require u'=u and v'=v, outside
C, and the plus map has no such point. Their only boundary fold is at
A=lambda. The actual C1-source coarea decomposition from horizon-domain
HP12 has a square-root cusp with coefficient -4sqrt(2/lambda)Q(0,u)
and an H1 remainder. Its H^(1/2) bound gives L2 boundary values of
H'_(lambda,Q). This statement applies to the ACTUAL rows, including
their nonzero v'=0 trace.

For q>rho=b exp(-v), psi_v'(q)=(1-epsilon/q^2)/(1-epsilon) is bounded
below by 1-b^-2. Thus the boundary L2 estimate pulls back to each
compact real q interval. All coordinate jets have that same class:

~~~text
partial_v H_v|q =-lambda_v H'_(lambda,A0 Q)(psi_v)
                         +psi_v,v H'_(lambda,Q)(psi_v),
A0=cosh(v')cosh(u-u').                                (FF15)
~~~

The weighted row A0 Q is C1 on the same compact source for fixed u.
For ju one may transfer the u derivative to the translated source Q;
only its bounded first derivative is needed. Values are less singular.
The outer-fold location is q=1 because psi_v(q)=lambda has roots
1 and epsilon. There is no additional arbitrary moving-cut contact.
At infinity all jets decay as q^-3/2, so their outer boundary L2 norms
are finite. Inner banks follow by the reciprocal variable epsilon/q;
for each fixed v their first-jet singularities are likewise logarithmic,
and their zero-end behavior is O(q^3/2).

Consequently each analytic finite-v jet has L2 upper/lower boundary
values on the real line at fixed v,u. The same Hardy ray estimate used
in HA10 gives uniform angular L2 control and strong limits to either
bank. On q>=rho, products of the two stress jets are L1 by Cauchy--Schwarz;
the rational weight is uniformly bounded there. At coincident cuts the
two partial discontinuities combine into the discontinuity of the full
bilinear product, with the original banks. This proves identification
of the exact contour with the actual-source cut limit, including
coincident angles, rather than postulating a product of distributions.
No uniform-in-v estimate for the unassembled cut norm is needed: after
this fixed-v identification, the uniform circle estimate FF9--10/FF13
supplies the spatial, angle and center domination. The actual uniform
source C1 bound is horizon-domain HP1--2; it is distinct from CF2 alone.

## 9. Receipt and closeout

Accepted [parent FF1--8](holographic_bulk_finite_fold_argument_20261026.md)
and its explicitly sufficient metric criteria. The [domain review](holographic_bulk_finite_fold_domain_review_20261026.md)
was read through FD22 and closeout; its source/circle, transverse-tail
and energy-gap results are used in the scopes stated above. The later
on-cut part HP12--15 of the frozen [horizon-profile domain review](holographic_bulk_horizon_profile_domain_review_20261026.md)
was read this interval for FF15. Frozen files were not edited.

Input SHA256 receipts:

~~~text
holographic_bulk_finite_fold_argument_20261026.md
f8b94590cc73c2386f995d709e9803611633d0bcc20fc786e9de1e4b2b724f96
holographic_bulk_finite_fold_domain_review_20261026.md
b3e7705a051e8776645d3b1540f8fe864e0c46e07538c8a6122a533b49b5ea97
holographic_bulk_horizon_profile_argument_20261026.md
b3c9f3c184f343ecdfaa24c635c46e9a00d46cda0ec6a84355d217679c69face
holographic_bulk_horizon_profile_action_review_20261026.md
9cc52591cc5f9f67182ed89431aca41ba449e037e817e55143e7b84b80d0a03f
holographic_bulk_causal_fold_action_review_20261026.md
fe54806e40d753010800fdaf757507e8c0c8cf9c5a55dc5f3dc50e03ed4389e6
~~~

All new derivations are analytic. Parent mechanical checks were not rerun.
Only this owned review was written. The latest live guard before this
receipt was 74% at10:25:45 UTC, above the35% stop threshold. Several
composition intervals exceeded the requested two-minute check cadence;
this operational lapse is recorded explicitly, not treated as a valid
substitute for live monitoring. The bounded action review is complete;
actual-cap membership and the full physical goal remain incomplete.
