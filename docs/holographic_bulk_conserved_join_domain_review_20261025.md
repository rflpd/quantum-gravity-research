# Conserved harmonic join: actual-source layer domain and order

2026-10-25. Independent bounded review. Only this new file is owned;
all earlier notes are frozen. No source data, numerical campaign or
new regulator is introduced. Core saved before closeout.

**Core decision.** For the actual FIXED reflected source, the complete
H3 graph trace estimate proves `||J_X||_(H^-1)=O(delta)` and strong
`J_X/delta -> v_+ K_0 delta(y)` in H^-1. In fact the original gap
and z^3 frame decay give a global O(sqrt(delta)) error for that
normalized limit. Hence the explicit gauge exchange is O(delta^2),
with a strictly negative quadratic coefficient for the identical
real source, while its linear coefficient is zero. The full
auxiliary harmonic mixed linear coefficient has the surface form
CC11. These are Euclidean fixed-source results, not the transported
alpha limit or continued physical T2.

The parent input is
[conserved join CC1--11](holographic_bulk_conserved_join_argument_20261025.md).
The exact window and compact Ward witness were checked in
[GJ10--18 and section 8](holographic_bulk_constraint_green_join_review_20261025.md).

## 1. Projection and exact coefficient on the full weak domain

Use complete H3, Ric=-2g, geometric bundle Sobolev spaces and
`||U||_H1^2=||U||_2^2+||nabla U||_2^2`. Negative orders are their
Hilbert duals. Define

```text
L v=2 nabla_(a v_b), F h=div h-d tr(h)/2,
D v=(L v-g div v)/2=-F^dagger v,
B=-Box_vector+2, T=B^-1 div, Pi=1+2D T,
R=D_H/2, E_H R=kappa I.                                (CDJ1)
```

B is the existing positive one-form Friedrichs operator, also
`Delta_Hodge,1+4`. Its elliptic inverse and adjoint calculus were
already established in
[harmonic resolvent R1--3, lines 43--101](holographic_bulk_harmonic_resolvent_review_20261025.md).
In particular

```text
T:L2(tensors)->H1(one-forms),
T:H^-1(tensors)->L2(one-forms),
T^dagger=-symgrad B^-1:L2(one-forms)->H1(tensors).        (CDJ2)
```

The second line can be defined by duality with the third, without
requiring an L2 divergence. Equivalently div maps H^-1 to H^-2 and
the inverse gains two derivatives. The adjoint contains symgrad,
not the trace-reversed D and not an extra factor two.

Since `div D=-B/2`,

```text
div Pi J=0, T Pi J=0, Pi^2=Pi,
Pi:L2->L2 bounded.                                    (CDJ3)
```

This Pi is the ADJOINT of the old harmonic-field projection P in
R2, not an orthogonal L2 projection or a TT projection. Its
boundedness follows from `div:L2->H^-1`, `B^-1:H^-1->H1`, and
`D:H1->L2`. The statement applies directly to sharp bounded
windows times the actual L2 tensor. Their seam divergences are
H^-1 distributions; no delta is declared an L2 function.
The same chain also extends Pi boundedly H^-1->H^-1, using
T:H^-1->L2 and D:L2->H^-1. Thus projected surface-source limits
have the same declared weak meaning, without a separate projection
of an undefined pointwise delta.

The identities `F R J=2kappa T J`, `F L=-B` and `E_H L=D B` give

```text
R D v=kappa L B^-1 v,
R Pi J=R J+2kappa L B^-2 div J.                         (CDJ4)
```

These follow by elliptic uniqueness on the declared complete-space
domains, not just a differential-symbol factorization. Pairing a
D-source with a conserved harmonic response gives zero by D^dagger=-F.
Using `J=Pi J-2D T J` and `D^dagger L=B`, the remaining term is

```text
C_H(A,B)=(1/2)<J_A,R J_B>
 =(1/2)<Pi J_A,R Pi J_B>+2kappa<T J_A,T J_B>.           (CDJ5)
```

This checks CC3's plus sign and coefficient. Complete-space Sobolev
duality justifies each pairing and its integration by parts. It is
not a finite-wedge identity with silently discarded RT faces.

For the original COMPLETE conserved source `K=sqrt(2)S-P`, TK=0.
Thus `J_R=K-J_X` gives exactly

```text
C_gauge,RX=-2kappa<T J_X,b,T J_X,c>.                   (CDJ6)
```

For identical real assembled sources this is a negative squared
norm. For general complex or separately labelled sources it remains
a bilinear pairing, with no positivity inference. P is zero in
the shrinking strip but is still essential to TK=0 globally and
remains in J_R. The summand is already part of the full inverse;
it must not be added a second time.

## 2. Actual source, measure and uniform graph trace

Write q=(x,z), `r^2=x^2+z^2`,
`v(q)=(a^2-r^2)_+/(2a)`, a=tan(pi/8), and b=b_delta(v) as in
CJ5. Then

```text
J_X(y,q)=1_{-b(q)<y<0} K(y,q),
b<=C0 delta v, |grad_E b|<=C delta,
|b/delta-v|<=C1 delta^2 v,
dvol_H3=N dy dSigma, N=1/z, dSigma=dx dz/z^2.            (CDJ7)
```

Here and below v denotes v_+, and b=0 outside the disk. The positive
part makes b globally Lipschitz, not smooth at RT. This is sufficient.
For small delta, `bmax=a tan(delta/2)<g/2`, where the original
preparation gap is g=tanh(.25)/2. The fixed-source image estimates give

```text
|K(y,q)|_frame+|partial_y K(y,q)|_frame
 <=C z^3/(1+r^2)^3,                         |y|<=g/2. (CDJ8)
```

For the derivative the components are in the orthonormal Poincare
frame, identified along coordinate-y translation. Observation
derivatives act on the separated image kernel; they do not require
more smoothness of the original radial weight. This is the gap
extension of [B1--B7, lines 11--130](holographic_bulk_integrated_charge_bounds_20261025.md),
already used for GJ12. The finite center measure preserves the
estimate. The full K has the previously established global L2
domain, including its preparation; see
[actual-source D2--D6, lines 28--118](holographic_bulk_actual_prepared_domain_review_20261025.md).

For 0<=t<=1 let `Gamma_(delta,t)={y=-t b(q)}`. The map
`Phi_(delta,t)(y,q)=(y-t b(q),q)` preserves z, has unit volume
Jacobian and Euclidean derivative I+O(delta). It is therefore
uniformly bilipschitz for the hyperbolic metric. The induced graph
measure is `sqrt(1+t^2|grad_E b|^2)dSigma`.

The global H1-to-L2 trace estimate on the complete totally geodesic
plane y=0 can be obtained directly. In signed normal distance r_n,
the metric is `dr_n^2+cosh(r_n)^2 gamma_H2`. Parallel transport the
tensor along these normal geodesics and apply the one-dimensional
inequality `|u(0)|^2<=(1/2)int_R(|u|^2+|u'|^2)dr_n` componentwise.
Since cosh(r_n)^2>=1, integration over the whole plane gives
`||U|Sigma||_2^2<=(1/2)||U||_H1(H3)^2`. The argument extends by
H1 density. Thus it controls the complete noncompact plane, not
only a finite coordinate patch.

This estimate transfers uniformly to the graphs. For TENSOR tests use
components in the global orthonormal Poincare frame and identify
them along y translations. Their frame connection matrices are
bounded constants. Composition with Phi is bounded on the geometric
H1 norm using only its first derivative. This avoids claiming an
H1 bound for a full tensor pullback requiring uncontrolled second
derivatives of the Lipschitz map. Component identification is all
that the contraction at the graph in CC7 requires. Consequently

```text
||U(-t b(q),q)||_L2(dSigma)<=C_tr ||U||_H1(H3),         (CDJ9)
```

uniformly in small delta and t. These are complete graphs, including
the plane outside the disk; no new RT boundary condition is used.

## 3. Layer bound and strong H^-1 limit

Use the exact layer formula

```text
<J_X/delta,U>=int_0^1 dt int dSigma A_(delta,t)(q):U(-t b,q),
A_(delta,t)=N (b/delta) K(-t b,q),
A_0=N v K(0,q),
<S,U>=int dSigma A_0:U(0,q),
S=v K_0 delta(y).                                     (CDJ10)
```

The last delta is the COORDINATE-y delta; relative to the invariant
surface delta it is `S=N v K_0 delta_Sigma`. This factor of N is
essential. All coefficients use the same original source.

CDJ8 implies `|A_(delta,t)|<=C v z^2` on the disk. Its L2(dSigma)
norm is uniformly finite even as z->0. By CDJ9,

```text
||J_X||_H^-1<=C_layer delta,      S in H^-1(H3).         (CDJ11)
```

The graph trace norm alone proves boundedness, not strong convergence.
Here the source supplies the additional estimate. Define the finite
actual-source quantities

```text
M0=||N v K_0||_L2(dSigma),
M1^2=int_disk dSigma v^3 z^-3 |K_0|_frame^2,
M2=||N v^2 sup_(|y|<=g/2)|partial_y K(y)|_frame||_L2(dSigma).
                                                               (CDJ12)
```

All three are finite by CDJ8. In particular M1's integrand including
dSigma behaves as O(v^3 z dx dz) near the conformal boundary.
The slope/width estimates give

```text
sup_t ||A_(delta,t)-A_0||_2
 <=C1 delta^2 M0+C0^2 delta M2.                        (CDJ13)
```

For the remaining shift of U, use the fundamental theorem of
calculus in y on its frame components and Cauchy--Schwarz on the
variable strip. For each t,

```text
|int dSigma A_0:[U(-t b,q)-U(0,q)]|
 <=[int dSigma |A_0|^2 t b/z]^(1/2)
    [int dSigma z int_(-t b)^0 dy |partial_y U|^2]^(1/2)
 <=sqrt(C0 delta) M1 C_y ||U||_H1(H3).                 (CDJ14)
```

The weights are exact: `dvol=N dy dSigma`, so the second squared
integral is `int_layer dvol |z partial_y U|^2`. In the same global
frame `|z partial_y U|<=|nabla_(z partial_y)U|+C|U|`, giving C_y.
No inverse z is left unbounded on the test. The first integral
uses `|A_0|^2 b/z <=C0 delta v^3 z^-3 |K_0|^2`.

Combining CDJ9, CDJ13 and CDJ14 proves the GLOBAL dual norm estimate

```text
||J_X/delta-S||_H^-1
 <=C_y sqrt(C0) M1 sqrt(delta)
             +C_tr(C0^2 M2 delta+C1 M0 delta^2)
 =O(sqrt(delta)).                                    (CDJ15)
```

It first holds for smooth tests and extends by H1 density. It
proves strong convergence, not only weak convergence or a uniform
norm bound. Alternatively the parent's compact z>=epsilon trace
shift plus the uniform O(epsilon^(3/2)) source-coefficient tail
proves the same strong limit without a rate. Thus CC8 is justified
on the actual noncompact source domain. No derivative of the RT
step is inserted; v is continuous and zero there.

## 4. Gauge coefficient and nonzero quadratic limit

Applying the bounded T map in CDJ2 to CDJ15 gives

```text
T J_X/delta -> T S strongly in L2,
||T J_X||_2^2=O(delta^2)=o(delta),
C_gauge,RX/delta ->0,
C_gauge,RX/delta^2 ->-2kappa<T S_b,T S_c>.              (CDJ16)
```

For the identical actual real reflected source, this last coefficient
is STRICTLY negative for kappa>0. Indeed the already verified
CJ9--12 normal Ward row of div S is proportional to
`v rho_0 delta'(y)`, with nonzero rho_0 on a compact interior patch
at small positive z. Its compact gauge test proves div S is not
the zero distribution. B is invertible from L2 to H^-2 on the
declared complete domain, so `T S=B^-1 div S` cannot vanish.
CDJ15 simultaneously proves its finite L2 norm. No squared delta
or unsupported coincidence product occurs: the norm is taken only
AFTER the elliptic inverse.

The Ward row is linear in the thin-window size; its smoothed
quadratic exchange is quadratic. These statements are compatible.
This gauge summand is already inside the full harmonic form, and
neither its sign nor nonvanishing establishes a physical residual.

## 5. Full harmonic first coefficient and quantitative error

The existing complete-H3 tracefree form satisfies
`q_tf=||nabla t||_2^2-2||t||_2^2>=||t||_2^2`, hence
`q_tf>=||t||_H1^2/4`. The scalar trace block has
`q_4=||nabla u||_2^2+4||u||_2^2>=||u||_H1^2`.
The trace decomposition is orthogonal and parallel in these norms.
Since R's tracefree coefficient is 2kappa and its normalized pure
trace coefficient is -4kappa, the actual inverse obeys

```text
R:H^-1->H1,          ||R||_(H^-1->H1)<=8|kappa|.        (CDJ17)
```

This uses the original negative trace block rather than discarding
it. The bound follows from the accepted form theorem, not from a
positive metric probability interpretation.

Let E_(delta,b)=J_X,b/delta, with bounded H^-1 norm C_b. Then

```text
C_H(J_X,b,J_X,c)=O(delta^2),
delta^-2 C_H(J_X,b,J_X,c)->(1/2)<S_b,R S_c>.            (CDJ18)
```

For `h_b=R K_b` the exact ordered mixed identity and its limit are

```text
C_H(K_b-J_X,b,J_X,c)
 =(1/2)<h_b,J_X,c>-(1/2)<J_X,b,R J_X,c>,
lim delta^-1 C_H(J_R,b,J_X,c)
 =(1/2)<S_c,h_b>
 =(1/2)int dSigma N v K_c(0,q):h_b(0,q).               (CDJ19)
```

The original K_b is L2, so h_b is H2; its complete-plane trace is
at least L2. Even H1 suffices for the displayed pairing with the
L2 coefficient A_0. The pairing is absolutely bounded. h_b is the
full sourced Euclidean mean, including the original preparation
once, not a homogeneous cap-Cauchy extension or a boundary pole.

Writing e_c(delta)=||E_(delta,c)-S_c||_H^-1, the error is explicitly

```text
|delta^-1 C_H(J_R,b,J_X,c)-(1/2)<S_c,h_b>|
 <=(1/2)||h_b||_H1 e_c(delta)+4|kappa| C_b C_c delta.   (CDJ20)
```

CDJ15 supplies the O(sqrt(delta)) bound on e_c with finite original
source constants. This accepts the parent's proposed coefficient
and error factor. It does not evaluate its value or prove it nonzero.
The geometric constants are uniform for a fixed sufficiently small
delta interval; M0,M1,M2 and the analogous layer bounds retain the
actual source. No numerical value or error certificate for the
surface pairing is claimed without estimating those constants.

## 6. Scope and remaining conditions

CC1--11 are accepted on the complete FIXED-source Euclidean domain
with the detailed graph/frame and strong-limit proof above. The
norm estimates retain the full H3 inverse and do not identify its
projection with a physical charged mode or a right-region Hilbert
factor. An RT action/interface completion is not removed by the
absence of an extra delta in this layer estimate.

The genuinely transported alpha source remains a separate limit.
A sufficient extension would require the transported layer to
converge strongly in H^-1 to the same S, and the transported full
source/mean to converge in the corresponding inverse/pairing
domain. The fixed-source gap bounds alone do not prove this.
Nor do these real Euclidean estimates justify the original
two-angle continuation-first T2, a Lorentzian Green prescription,
or the full renormalized order-G coefficient. None requires an
analytic interacting vacuum family in free Fock space.

Only the present fixed-source projection, strong layer limit and
the resulting auxiliary coefficients are established here.

## 7. Closeout and read-input receipt

The independent checks here are analytic: the oblique projection
and adjoint signs; the 2kappa coefficient with both half-vertices;
the global graph trace in the tensor frame; the source weights in
CDJ14; the strong rather than merely weak layer limit; and the
8|kappa| inverse/error bounds. No prior numerical check was rerun.

Parent CC1--11 as read at 17:41 UTC:

```text
holographic_bulk_conserved_join_argument_20261025.md
060c28886479424ea32cfaae7ce7f467f1408672aac4354cc9141abb11b73154
```

The additional global-rate and 8|kappa| estimates requested in the
parent's message are explicitly proved in CDJ12--20. Later parent
file additions are not covered by this hash receipt unless reread.
Frozen input hashes at the same receipt:

```text
holographic_bulk_harmonic_resolvent_review_20261025.md
0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39
holographic_bulk_integrated_charge_bounds_20261025.md
ce873970d095f3d722a8ed7f30bbcfc5b3cbeec6f2f5e59509ded05adc5e55da
holographic_bulk_actual_prepared_domain_review_20261025.md
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377
holographic_bulk_constraint_green_join_review_20261025.md
93a04a5d5e36a9253958c3b12ab024239075bf470fde8186667ce4665444592f
holographic_bulk_harmonic_euclidean_extension_20261025.md
b6b04216d7d5b7079c496400bdfe5f3fcb969ce259b27b8369a38251258aeeb7
```

This bounded review is complete. Only its owned new file was written.

## 8. Final parent read: CC1--13 and continuation qualification

The final parent version was read through CC13, including CC8a and
CC12 and the notation cleanup to K_bulk,b. Its SHA256 at 17:44 UTC is
`0bcc39019e39d49746ab4f3c10f53244eac0dc403bf66f63111e4956e4d5a403`.
This supersedes the earlier parent read receipt for that scope. No
sign, normalization or domain correction to these formulas is needed.

CC13 retains preparation correctly: because P is zero only in the
small observation strip, the excess attachment is chi_X K_bulk,c,
whereas the regular mean is R K_bulk,b-R P_b. R P_b evaluated on
the initial plane need NOT vanish. Both separate terms use the FULL
harmonic inverse on L2 sources; the conserved-source representative
bridge is available for their completed sum, not for each generally
unconserved piece. The P_c origin tag remains separate. No second
preparation contribution or extra factor 1/4 is supplied by this
split. The original source-domain proof makes both separate full
inverse responses H2 and gives their declared complete-plane traces.

The archived [primary section 4.3, equations 4.39--4.44, text lines
1650--1770](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt)
was also checked for this limited placement issue. Its second
external angle starts in the excess region; it splits the internal
integral around that angle, continues to the two contour banks,
then shrinks the excess interval and retains a branch discontinuity.
Holding the actual source fixed in the original Euclidean gap is a
different limit. Consequently the proven zero LINEAR gauge summand
here cannot establish a zero physical T2 gauge contribution. The
parent's distinction is accepted without claiming to have completed
that two-angle source continuation.

Final scope: actual fixed-source complete-H3 estimates and auxiliary
coefficients are proved; transported-alpha continuity, physical
continuation and the full order-G residual remain open. No further
work is undertaken in this bounded review.
