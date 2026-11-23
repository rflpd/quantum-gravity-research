# Independent original-bank replica atlas review

2026-10-30. FINAL scoped acceptance; sole owned file, stop08:04 UTC. No agents.
Scope: geometric atlas/frame premise for SC, not source/state identification.

## A1. Original boundary banks and orientation

For R>0 and zeta=x+i tau, set w=u+i theta=log((R+zeta)/(R-zeta))
with0<theta<2pi. The ratio has imaginary part
2R tau/((R-x)^2+tau^2). Thus upper half-plane has0<theta<pi,
lower half-plane pi<theta<2pi. At -R<x<R, upper/lower banks are
theta=0+ and2pi-, with x=R tanh(u/2). On the complement, both banks
approach theta=pi (from below/above), with x=R coth(u/2).
u>0 and u<0 parametrize the right and left complement components.
u=0,theta=pi is Poincare boundary infinity; use an inverse boundary
coordinate there, not a fictitious additional branch or finite source point.

For integer n>=1, sheet k carries Theta=theta+2pi k, k mod n.
Lower interval bank of k (Theta=2pi(k+1)-) meets upper interval bank
of k+1 (Theta=2pi(k+1)+). Equivalently upper k meets lower k-1.
This fixes the sign relative to increasing Euclidean angle; changing the
names of the two banks reverses the written permutation. Complement banks
meet within the SAME k at Theta=(2k+1)pi. Labels are not reset after gluing.

## A2. Smooth bulk chart and boundary uniformization

Put rhohat=n rho>=1, U=u/n, phi=Theta/n, q=sqrt(rhohat^2-1),
D=rhohat cosh U+q cos phi. The map proposed in the request is
z=R/D, tau=R q sin phi/D, x=R rhohat sinh U/D.
D>=rhohat-q>0 for finite rhohat. In normal polar coordinates
r=arcosh(rhohat), its metric is
dr^2+sinh(r)^2 dphi^2+cosh(r)^2 dU^2,
which is RS5's g_n after the stated rescalings.
At r=0 the RT geodesic is (z,x,tau)=(R sech U,R tanh U,0).
The angular collapse there is a polar-coordinate collapse, not a wall.
At the conformal boundary the target coordinate is
zeta_target=R tanh((u+i Theta)/(2n)). This is uniformization of the
labelled original cover, not the identity on original zeta for n!=1.
Each cell has physical angular opening2pi/n; no n unchanged g1 cells
with an excess angle have been substituted.

## Initial read provenance and quota

Read original source-cut assignment in full, hash
adbeea3ca3fa915d903595b35a54fb7b8f8039320019f993b3b65fe9b7c7d478;
RS1--2 and RS5--7 passages, hash
9967399f00d4d08d082bfe219b469a14a7cdf9ef7fdb4d5e658fe6a0f0b7d933;
SC1--4 candidate in full, hash
03d99414b0c227dce9f224441e2979776933880fb9582d18440ffa16c06cb035.
AGENT_HANDOFF and RESEARCH_STATE checkpoint heads read.
Direct07:54:49.675139 UTC:63%;07:55:44.444486 UTC:62%, gap54.769347 s.
Watcher96505 live07:54:57.426315(63%); inspected07:55:43.375996(62%).
Parent AT1--5 subsequently read in full at hash
eebc33b22f254c0809fcb39f9a5876b710f9ada735ca3cf6e4acfd3166775d4d.
Third direct07:57:01.571829 UTC:62%, gap77.127343 s.
Watcher07:56:29.341098 and07:57:15.389011 inspected, both62%.

## A3. Explicit regular frame transitions

Use V=(X,Y)=(sinh r cos phi,sinh r sin phi), h=sqrt(1+|V|^2).
The normal metric matrix is G=I-V V^t/(1+|V|^2), with radial eigenvalue
1/(1+|V|^2) and angular eigenvalue1. Thus AT3 is positive and smooth.
A concrete smooth orthonormal frame is supplied by the columns of
G^(-1/2)=I+V V^t/(h+1), acting on (partial_X,partial_Y), together with
e_U=h^-1 partial_U. All coefficients are smooth at V=0.
This square-root frame is rotation-equivariant, avoiding an unsupported
claim about arbitrary polar or Gram--Schmidt frame components.

In cell coordinates V_k=R(-alpha_k)V, alpha_k=2pi k/n, the resulting
physical frame is e_global R(alpha_k). Hence vector component arrays obey
v_(k+1)=R(-2pi/n)v_k at the shared face; covariant tensor components
transform with the same orthogonal matrix in each normal slot. U is fixed.
After n transitions the product is R(-2pi)=I. Bosonic tensors and vector
ghosts are single-valued; Grassmann parity does not impose a spin structure.
In a common regular frame no rotation matrix need be inserted at all.
This is a frame transition, not Levi-Civita parallel transport around a
finite loop; no claim of zero curvature holonomy is made.

All cell faces have opposite outward conormals on their two sides.
Matching a single tensor trace in the above frames is distinct from
equating two arrays separately defined using outward normals. The same
distinction applies to canonical momentum/conormal components.

## A4. Global inverse, n=1, and the infinity chart

This is more than a boundary uniformization argument. Given any Poincare
point (z,x,tau) with z>0, the Cartesian inverse is
X=(R^2-z^2-x^2-tau^2)/(2Rz), Y=tau/z,
U=artanh[2Rx/(R^2+z^2+x^2+tau^2)].
The artanh argument has modulus strictly below1, since the denominator
minus2R|x| is (|x|-R)^2+z^2+tau^2>0. Conversely put h=sqrt(1+X^2+Y^2)
and D=h cosh U+X>0; then z=R/D, tau=RY/D, x=Rh sinh U/D.
These mutually inverse smooth maps prove that (X,Y,U) covers all H3.
Angular cell labels are recovered from arg(X+iY) away from RT; the
Cartesian chart, not an angular value, handles X=Y=0.

At n=1 the phi=0 face has X>0 and therefore z^2+x^2<R^2 at tau=0;
phi=pi has X<0 and is its complement. Thus the asserted interval disk
and complementary seam agree with the original n=1 cut. A whole2pi
slit cell is not treated as a single Lipschitz wedge at its edge:
subdivide at phi=pi, or work in the uncut smooth chart, as AT2 specifies.
For n>=2 the2pi/n wedges are Lipschitz; midpoint subdivision is harmless.

The original infinity of each sheet is the point u=0,Theta=(2k+1)pi.
It maps to zeta_hat=iR tan((2k+1)pi/(2n)), with the appropriate target
infinity chart if this expression has a pole. There is no additional
finite boundary seam there. In the original inverse coordinate b=1/zeta,
w=i(2k+1)pi+2Rb+O(b^3), so the atlas is regular using the appropriate
target projective chart. This asserts geometry only, not weighted source
regularity or endpoint estimates for an actual prepared field.

## A5. Weyl representative and defining function

Direct differentiation of zeta=R tanh(w/2) gives
|d zeta/dw|=R/(cosh u+cos Theta)=Omega_R away from its chart pole.
The target factor is instead R/[n(cosh(u/n)+cos(Theta/n))].
Substituting the target factor for the original one changes the source.

For the target cylinder, t1=2 exp(-s) is an exact geodesic defining
function: g1=t1^-2[dt1^2+(1-t1^2/4)^2 dphi^2
                                  +(1+t1^2/4)^2 dU^2].
Hence t_n=n F_n^*t1 has boundary representative du^2+dTheta^2 and still
obeys the geodesic defining-function equation. This proves AT5's factor n,
not its inverse. It is a collar prescription; it does not turn an arbitrary
position-dependent boundary Weyl transformation into a mere finite radial
rescaling of the original preparation. AT5 correctly leaves that task open.

## A6. Verdict and accepted scope

ACCEPT AT1--5 at parent hash
eebc33b22f254c0809fcb39f9a5876b710f9ada735ca3cf6e4acfd3166775d4d.
No equation correction required. A3 supplies an explicit equivariant smooth
frame realizing the stated rotations; A4 supplies a global inverse rather
than inferring bulk regularity from boundary analyticity. The cyclic sign
is lower k -> upper k+1, equivalently upper k -> lower k-1, in these labels.
The period2pi n becomes one physical2pi turn; no excess cone remains.

For the STIPULATED single-interval vacuum filling, this supplies SC's
previously conditional cell/bank/frame premise. Together with the already
reviewed SC finite-energy argument, it identifies the matched full-tensor,
vector and admitted scalar form domains with their proper smooth-cover
domains. It does not select that filling dynamically or prove an original
interacting BRST/gravitational path integral equals the auxiliary one.

Original source-dual equality, finite geodesic preparation, fixed C0, both
scalar ends, metric preparation derivative, physical state/observable
identification, noninteger continuation and determinant/entropy remain
outside this acceptance. No phase contact or original joint is discarded.
No calculation from an external source, paper lookup, symbolic test script,
numerical campaign, extra agent or frozen edit was used.

Fourth direct07:58:27.196605 UTC:62%, gap85.624776 s.
Fifth direct08:00:08.583732 UTC:62%, gap101.387127 s.
Watcher samples through07:59:33.438124 inspected, all62% since07:55:43.
Mathematical review complete; only final monitor/quota receipt remains.

Final receipt: direct08:01:09.033272 UTC:62%, gap60.449540 s.
Maximum direct gap101.387127 s; all direct checks within120 s.
Watcher96505 stopped, confirmed exit130 before08:01:09; final samples
08:00:19.320518 and08:01:05.214346 inspected, both62%/continue.
No pause/unknown occurred. Review and watcher closed before08:04;
no agents or owned running monitors remain. Final hash announced separately.
