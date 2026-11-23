# Conserved-source decomposition of the original harmonic join

25 October 2026. Candidate undergoing independent challenge in a
bounded calculation. The fixed minimally coupled real scalar, original
finite preparation, cap labels and kappa=8piG remain unchanged. This
note works on complete Euclidean H3. It does not equate an excess-angle
derivative with the primary's continuation-first T2 limit.

CC1--5 applies the already established harmonic projection and vector
square in the [harmonic resolvent review](holographic_bulk_harmonic_resolvent_review_20261025.md),
R3--7. Those operator identities are not new results of this interval.
The new calculation is their actual thin-window limit, its global
source-dependent bound, and the full auxiliary surface coefficient.

## 1. Exact operator decomposition, including its gauge term

Use the action normalization and complete-space domains established in
the [harmonic reduction review](holographic_bulk_cut_reduction_review_20261025.md),
H1--5. On one-forms define B=-Box+2 with its coercive Friedrichs
realization. On symmetric covariant tensors write

```text
(L v)_ab=nabla_a v_b+nabla_b v_a,
F h=div(h-g tr(h)/2),
D v=(L v-g div v)/2,
div D=-B/2,                 F L=-B,
D^dagger=-F,               L^dagger=-2 div,
E_H=E-D F,                 R=R_H=D_H/2,
E_H R J=kappa J,           F R J=2kappa B^-1 div J.    (CC1)
```

Adjoints use the complete H3 volume and its tensor contractions. The
extension to L2 sources uses Sobolev duality; derivatives of a sharp
window are not assumed to be L2. Define

```text
T=B^-1 div,
Pi=1+2D T,
div(Pi J)=0,               Pi^2=Pi,
R Pi J=R J+2kappa L B^-2 div J.                        (CC2)
```

To check the last identity, E_H L v=D B v follows from E L=0
and F L=-B. Thus both sides solve the same harmonic equation, and
the admitted domain gives uniqueness. Equivalently the gauge shift
makes F vanish. Pi is not the ordinary L2 orthogonal TT projector:
it retains the trace and is a constrained auxiliary decomposition.
Its boundedness on L2 follows from the vector elliptic estimates.
It is the adjoint of the earlier field projection P=1+L B^-1 F.
The projected response solves E(R Pi J)=kappa Pi J, not E h=kappa J
for an unconserved tagged source. No replacement of the physical
prepared source is made.

The mixed mean-exchange coefficient, with both half vertices, is

```text
C_H(A,B)=(1/2)<J_A,R J_B>=(1/4)<J_A,D_H J_B>.
C_H(A,B)=(1/2)<Pi J_A,R Pi J_B>
                         +2kappa<T J_A,T J_B>.        (CC3)
```

Indeed <D T J_A,R Pi J_B>=-<T J_A,F R Pi J_B>=0.
The remaining pure-gauge metric shift contracts using L^dagger=-2div.
The coefficient is plus2kappa, not an extra quarter of this expression.
This is a bilinear identity; a positive norm interpretation requires
real identical sources, not arbitrary complex cap labels.

## 2. The original regular/excess pair and preparation placement

Let K_b,K_c be the complete conserved original attachments, with
K_full=K_bulk-P_prep and original b,c labels retained. Use precisely
the pulled-back excess window of
[CJ5](holographic_bulk_constraint_join_argument_20261025.md):

```text
J_X,b=chi_X K_b,      J_R,b=K_b-J_X,b,
chi_X=1_{-b_delta(v_+)<y<0},
v_+=(a^2-x^2-z^2)_+/(2a),
b_delta(v)=2v tan(delta)/[1+sqrt(1+2v tan(delta)^2/a)].   (CC4)
```

For sufficiently small delta the entire strip lies in the original
source-free preparation gap. P_prep is zero there, while J_R retains
the full separate preparation row. Global conservation is essential:
the same replacement cannot be made for K_bulk alone everywhere.

Since T K_b=0, the explicit gauge summand in the ordered mixed pair is

```text
C_gauge,RX=-2kappa<T J_X,b,T J_X,c>.                   (CC5)
```

For the identical real assembled source it is nonpositive. Pi pieces
and this gauge summand must be retained together. CC5 already belongs
to the full harmonic inverse; adding it to C_H again would double
count. It is not by itself the entire charged Schur term EJ17 of the
maximal York reduction, and it does not construct the change of chart
or its cut boundary polarization.

## 3. Actual thin-layer estimate, without a new source regulator

All tensor norms below use the orthonormal H3 metric. The existing
[image-kernel bounds](holographic_bulk_integrated_charge_bounds_20261025.md)
and the preparation gap give, uniformly for small |y|,

```text
|K_b(y,x,z)| <= C z^3/(1+x^2+z^2)^3
                         in the shrinking excess support.      (CC6)
```

The finite original center measure preserves this bound. Only the disk
x^2+z^2<a^2 occurs in the excess layer. Its lower face has Euclidean
gradient |grad b_delta(v_+)|<=C delta. The maps
(y,x,z)->(y-t b_delta(v_+),x,z), 0<=t<=1, preserve z and are uniformly
bilipschitz in the hyperbolic metric. The corresponding Lipschitz graph
trace maps from H1(H3) to L2(graph) have uniform bounds. For tensor
tests use components in the orthonormal Poincare frame, identified
along y translations. The frame connection matrices are bounded.
Composition uses only the map's bounded first derivative. A full
tensor pullback requiring second derivatives of this Lipschitz map
is not being asserted.

Writing dvol=N dy dSigma, N=1/z, the layer pairing is

```text
<J_X,b/delta,U>
 =int_0^1 dt int dSigma [N b_delta(v_+)/delta K_b(-t b_delta,q)]
                                             :U(-t b_delta,q).
                                                               (CC7)
```

The graph area differs from dSigma by the uniformly comparable factor
sqrt(1+t^2|grad b_delta|^2). The bracket in CC7 is uniformly L2(dSigma):
it is O(v_+ z^2) near z=0. Thus

```text
||J_X,b||_H^-1 <= C delta,
J_X,b/delta -> S_b=v_+(q)K_b(0,q)delta(y)
                                  strongly in H^-1(H3).        (CC8)
```

Here S_b pairs with the surface density N v_+ K_b(0), not v_+K_b(0)
without the lapse. For strong convergence, first cut to z>=epsilon.
The compact graph trace shift is O(sqrt(delta)) in the H1-dual norm
by integration of the normal derivative. The smooth source and
b_delta/delta->v_+ then converge there. The omitted z<epsilon tail
is uniformly small by the L2 norm of the bracket in CC7 and the
uniform graph trace bound. No RT delta is inserted at v_+=0.

The [domain challenge](holographic_bulk_conserved_join_domain_review_20261025.md)
CDJ12--15 supplies a stronger global rate. With the geometric H1 norm
and its dual, define the finite original-source constants

```text
M0=||N v_+ K_0||_L2(dSigma),
M1^2=int_disk dSigma v_+^3 z^-3 |K_0|_frame^2,
M2=||N v_+^2 sup_(|y|<=g/2)|partial_y K|_frame||_L2(dSigma).
```

The gap gives |K|+|partial_y K|<=C z^3/(1+x^2+z^2)^3.
Let b<=C0 delta v_+, |b/delta-v_+|<=C1 delta^2 v_+,
C_tr be the uniform graph trace bound and C_y the frame derivative
bound |z partial_y U|<=|nabla_(z partial_y)U|+C|U|. Then

```text
e_b(delta):=||J_X,b/delta-S_b||_H^-1
 <=C_y sqrt(C0) M1 sqrt(delta)
       +C_tr[C0^2 M2 delta+C1 M0 delta^2].             (CC8a)
```

The shift term uses the exact Cauchy--Schwarz weights
`int dSigma |N v_+ K_0|^2 b/z` and
`int dSigma z int_strip dy |partial_y U|^2`. The latter is controlled
by the geometric H1 norm. Thus the region near z=0 is covered by the
actual source decay; no unbounded inverse-z norm of a test is assumed.

The operator T:H^-1(tensors)->L2(one-forms) is bounded by vector
ellipticity, or by its adjoint T^dagger=-symgrad B^-1:L2->H1.
Consequently

```text
T J_X,b/delta -> T S_b in L2,
C_gauge,RX/delta ->0,
C_gauge,RX/delta^2 ->-2kappa<T S_b,T S_c>.              (CC9)
```

For the actual identical reflected real source the last coefficient
is strictly negative. CJ9--12 proves div S is nonzero through its
normal v_+rho_0 delta'(y) component. Injectivity of the admitted vector
inverse implies T S is nonzero; CC8 establishes its finite L2 norm.
This is an integrated gauge contribution at quadratic Euclidean
window order. It is not a nonzero full entropy correction. In
particular the nonzero linear Ward row does not force a linear gauge
exchange coefficient.

## 4. The full auxiliary first coefficient reduces to a surface pairing

The admitted harmonic response R extends continuously H^-1->H1:
its tracefree elliptic form is coercive by H4, and its scalar trace
block uses -Box+4. Its indefinite trace sign does not prevent this
bounded inverse. Thus CC8 also gives

```text
C_H(J_X,b,J_X,c)=O(delta^2),
C_H(J_X,b,J_X,c)/delta^2 ->(1/2)<S_b,R S_c>.           (CC10)
```

For h_b=R K_b, symmetry of the full harmonic response gives the exact
ordered identity

```text
C_H(J_R,b,J_X,c)
 =(1/2)<h_b,J_X,c>-(1/2)<J_X,b,R J_X,c>,
lim C_H(J_R,b,J_X,c)/delta
 =(1/2)int dSigma N v_+ K_c(0,q):h_b(0,q).             (CC11)
```

K_b belongs to the original complete L2 source domain; therefore h_b
has an H1 trace and the surface pairing is absolutely bounded by
the L2 norm in CC7 and the trace theorem. This supplies a full
Euclidean first coefficient rather than only the CJ scalar constraint
subblock. It is an explicit reduction to the original unwindowed mean
metric; its numerical value has not been computed here.

For a conserved K_b the already admitted harmonic/trace representative
bridge H6--7 may be used to calculate h_b. Any gauge change inside the
surface pairing must retain its own window/contact term; it is not
licensed by the vanishing of a complete-source gauge contraction.

The actual form bound is quantitative. H4 gives
`q_tf>=||t||_H1^2/4`; the scalar trace block has
`q_4>=||f||_H1^2`. Including R's coefficients 2kappa and -4kappa
therefore gives `||R||_(H^-1->H1)<=8|kappa|`. If
`||J_X,b/delta||_H^-1<=C_b`, the first-coefficient error is

```text
|C_H(J_R,b,J_X,c)/delta-(1/2)<S_c,h_b>|
 <=(1/2)||h_b||_H1 e_c(delta)+4|kappa| C_b C_c delta.  (CC12)
```

CC8a makes the right side O(sqrt(delta)). The constants are finite
source and trace norms; their numerical values have not been measured.
This is an analytic convergence bound, not a numerical certificate.

Preparation remains explicit in the surface coefficient. With
P_b=P_prep,b, the identities are

```text
J_R,b=(1-chi_X)K_bulk,b-P_b,   J_X,c=chi_X K_bulk,c,
L_RX=(1/2)int dSigma N v_+ K_bulk,c(0)
                                   :[R K_bulk,b-R P_b](0). (CC13)
```

This is the original labelled `(B_b^R-P_b)D_H B_c^X/4` component.
The P_c preparation component remains separate. Neither Pi nor the
location of a kernel contraction changes an origin tag. In particular
global conservation cannot be used on K_bulk,b alone to drop R P_b.

## 5. Physical limits still required

CC2--13 are fixed-source Euclidean identities with the original source
preparation retained. They do not prove the genuinely transported alpha
family continuity (GJ17 or the appropriate full-tensor replacement),
the two-angle continuation-first T2 limit, the Lorentzian cut inverse,
or the paper's local boundary-source state dictionary. The York
charged/face completion is not defined by fitting the difference
between CC11 and CJ7. That comparison is an independent target for an
actual action calculation, not a substitute for it.

The archived primary, section4.3 equations4.39--44, places its second
external operator inside the shrinking excess region. It continues
that external angle and deforms the internal contour before sending
alpha to one. The resulting branch discontinuity is not described by
holding K_c fixed in the original preparation gap. CC9's Euclidean
power counting therefore cannot be used to declare the physical T2
gauge or constraint contribution zero. Any such conclusion needs the
actual ordered source family and contour, with the complete cap Ward
identity and its action-face conversion justified there.

No physical Res_EL, full order-G entropy, novelty, empirical discovery
or unification is asserted. No scalar source data are generated in this
analytic calculation. The review files will record which identities
and domains survive independent challenge.
