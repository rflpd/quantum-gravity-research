# Conserved completion of a Euclidean join source

2026-10-25. Bounded independent action review. Core saved early; only
this new file is owned. Original kappa, scalar, preparation source,
regulators and complete-H3 inverse are retained. Earlier files are frozen.

**Final core.** The proposed conserved projection, metric response
and mixed quadratic identity have the stated signs and coefficients.
They are an exact decomposition of the existing harmonic action inverse,
not an added physical source or a new state. The projection is precisely
the adjoint of the projector already proved in the harmonic-resolvent
review. Its gauge term for complementary windows of a real conserved
source is negative. It is not the entire canonical charged/face completion.
The actual fixed-source layer converges strongly in H^-1 with a global
O(sqrt(delta)) normalized error. Its gauge exchange has a strictly
negative quadratic coefficient for the identical real source and zero
linear coefficient. The full linear coefficient is the original
unwindowed mean paired with a surface source, including its preparation
response. These are fixed-source Euclidean results only.

## 1. Operators and the exact conserved projection

Use complete Euclidean H3, Ric=-2g, the covariant volume pairing, and
the Friedrichs/Sobolev realization of the earlier reviews. Write
L v=Lie_v g and distinguish it from the two-dimensional York operator.

```text
Fh=div h-(1/2)d tr h,
Dv=(Lv-g div v)/2,
B=-Box_vector+2=Delta_Hodge,1+4,
F^dagger=-D,  L^dagger=-2 div,
div D=-B/2,  F L=-B,
E_H=E-D F,  E L=0,  E_H L=D B.
R=R_H=kappa E_H^-1=D_H/2.
                                                               (CA1)
```

Thus R D=kappa L B^-1 on the admitted domains. Set s=div J. Then

```text
Pi J=J+2D B^-1 s,
div Pi J=0,  Pi^2=Pi,
Pi^dagger=P=1+L B^-1 F,
R Pi J=R J+2kappa L B^-2 s=P R J,
F(R J)=2kappa B^-1 s,  F(R Pi J)=0.
                                                               (CA2)
```

Pi is an oblique order-zero projection, not the orthogonal tensor TT
projector. In particular conserved does not mean traceless. The maps
div:L2->H^-1, B^-1:H^-1->H1, D:H1->L2 justify CA2 for nonsmooth L2
sources, including sharp windows. B is positive and bounded below;
no zero-mode prescription has been added. Identities first hold on
compact smooth sections and extend by these bounds. The same formal
transposes on a cut domain would have additional boundary forms.

The response h_T=R Pi J solves E h_T=kappa Pi J. It does NOT solve
E h_T=kappa J for an unconserved tagged source. This distinction is
essential if a windowed auxiliary response is called a physical field.

## 2. Mixed pairing, including the two metric half vertices

Since F R Pi J=0, <D a,R Pi J>=0 on the complete domain. Therefore

```text
C(J_A,J_B)=(1/2)<J_A,R J_B>
 =(1/2)<Pi J_A,R Pi J_B>
                  +2kappa<s_A,B^-2 s_B>.
                                                               (CA3)
```

Indeed R J_B=R Pi J_B-2kappa L B^-2 s_B, and
<J_A,Lv>=-2<s_A,v>. This fixes both the plus sign and coefficient.
For complex attachment sources CA3 is the polarized bilinear identity;
the squared-norm sign statements below require a real source, or the
corresponding Hermitian pairing.

With the original source exponent +<J,h>/2 and
I_H=<h,E_H h>/(4kappa), the single-source stationary logZ is
W[J]=<J,R J>/4. Taking one derivative in each independent attachment
J=aJ_A+bJ_B gives CA3. Thus C=(1/4)<J_A,D_H J_B>. No extra factor
two, or an additional metric-half-vertex factor, is available.

## 3. Direct action derivation and the meaning of completion

Decompose h=h_T+Lv with Fh_T=0. Then

```text
I_H[h]=<h_T,E_H h_T>/(4kappa)+||Bv||_2^2/(4kappa),
(1/2)<J,h>=(1/2)<Pi J,h_T>-<s,v>,
v_*=-2kappa B^-2 s,
W_g[J]=kappa<s,B^-2 s>.
                                                               (CA4)
```

The cross kinetic form vanishes because E_H Lv=DBv and
D^dagger h_T=-Fh_T=0. Also
<Lv,DBv>=-<FLv,Bv>=||Bv||^2. This is a decomposition of the fixed
Gaussian action with its inherited conformal integration prescription;
it is not an assertion that its full metric covariance is positive.
The source-independent linear-change Jacobian cancels in normalized
source derivatives at this tree order. Gauge-fixing determinants are
not replaced by new source-dependent matter factors here.

If K is the complete conserved original source and J_X=chi_X K,
J_R=(1-chi_X)K, then s_R=-s_X and

```text
C_g(J_R,J_X)=-2kappa ||B^-1 s_X||_2^2,
Pi J_R+Pi J_X=K,
R Pi J_R+R Pi J_X=R K.
                                                               (CA5)
```

This term is negative for real K and positive kappa when s_X is
nonzero. It is not a sign theorem for C, whose conserved part has
an indefinite trace sector. Dropping C_g while retaining only the
projected attachments changes the original mixed coefficient.
Keeping both terms of CA3 is only an auxiliary rewriting, with the
same original external b,b and c,c attachments.

## 4. Actual layer, its lapse density and the global rate

Use the parent's exact negative-y strip, with the same source labels:
v=v_+=(a^2-x^2-z^2)_+/(2a), a=tan(pi/8),
chi_X=1_{-b_delta(v)<y<0}. Write N=1/z and dSigma=dx dz/z^2.
The actual fixed-source preparation gap supplies, in orthonormal
Poincare components, |K|+|partial_y K|<=C z^3 on this disk and strip.
The stronger spatial envelope in CC6 is compatible with this bound.
Differentiating an observation point in the separated image kernel
justifies the y derivative without differentiating the radial cutoff.

The [domain review](holographic_bulk_conserved_join_domain_review_20261025.md)
CDJ7--15 gives the uniform graph trace and its rate. The essential
weighted calculation independently checks as follows. Define

```text
A_delta,t=N (b_delta/delta) K(-t b_delta,q),
A_0=N v K(0,q),
<J_X/delta,U>=int_0^1 dt int dSigma A_delta,t:U(-t b_delta,q),
<S,U>=int dSigma A_0:U(0,q),
S=v K_0 delta(y)=N v K_0 delta_Sigma.
                                                               (CA6)
```

Here delta(y) is the coordinate delta, whereas delta_Sigma is
normalized against invariant volume. Omitting N changes the answer.
The maps (y,q)->(y-t b_delta(q),q) preserve z and volume and have
uniformly bounded first derivatives and inverses. The plane trace
therefore transfers to the graphs. For tensors this uses components
in the Poincare frame, whose connection coefficients are bounded;
it does not require differentiating a tensor pullback through the
second derivative of the Lipschitz RT positive part.

In particular ||A_delta,t||_L2(dSigma) is uniformly finite: it is
O(v z^2) at z=0. For the strong limit, the test shift obeys

```text
|int dSigma A_0:[U(-t b,q)-U(0,q)]|
 <=[int dSigma |A_0|^2 t b/z]^(1/2)
   [int dSigma z int_(-t b)^0 dy |partial_y U|^2]^(1/2).
                                                               (CA7)
```

The second factor is bounded by C||U||_H1, since its integrand is
dvol |z partial_y U|^2. The first is at most sqrt(C delta) M1,
where M1^2=int dSigma v^3 z^-3 |K_0|^2 is finite. Its coordinate
integrand is O(v^3 z dx dz), including the conformal-boundary end.
The amplitude difference uses |b/delta-v|<=C1 delta^2 v and
b<=C0 delta v. With M0=||N v K_0||_2 and
M2=||N v^2 sup_gap |partial_y K|||_2, all three actual source norms
are finite and

```text
||J_X/delta-S||_H^-1
 <=C_y sqrt(C0) M1 sqrt(delta)
       +C_tr(C0^2 M2 delta+C1 M0 delta^2),
||J_X||_H^-1=O(delta).
                                                               (CA8)
```

This checks the global rate CC8a, not only compact convergence.
There is no added boundary condition at RT. The continuous factor
v vanishes there; its corner does not introduce a new delta source.

## 5. The actual nonzero gauge coefficient is quadratic

The map T=B^-1 div extends H^-1(tensors)->L2(one-forms), because
T^dagger=-(L/2)B^-1 maps L2 to H1. Thus CA8 gives

```text
C_g(R_b,X_c)
 =-2kappa delta^2 <T S_b,T S_c>+O(delta^(5/2)),
C_g(R_b,X_c)/delta ->0.
                                                               (CA9)
```

Constants refer to the fixed original source and regulators. For
identical real assembled sources the coefficient is strictly negative.
The previously checked actual-source Ward witness supplies this last
step: W_n[S]=v rho_0 delta'(y), with a=v rho_0 nonzero on a compact
interior patch. For xi=F n_E, F=y eta(y) chi_sp(q) a(q), one has

```text
<div S,xi>=int dy dSigma F W_n[S]
          =-int dSigma chi_sp a^2 !=0.
                                                               (CA10)
```

The equality uses W_n=N n_E.div S; the lapse cancels in this normal
vector pairing. The source half-vertex variation is the NEGATIVE of
CA10, agreeing with CJ12. Since div S is nonzero in H^-2 and B^-1
is injective there, T S is nonzero in L2. The norm in CA9 is therefore
finite and positive before its minus sign. No product of delta
distributions was taken. Nonzero rho_0 follows from the actual positive
leg coefficient in CJ11, not from a fabricated test source.

The individual Ward defect is linear in delta; its smoothed exchange
is quadratic. Consequently this gauge summand cannot supply or cancel
a missing LINEAR coefficient in the canonical constraint join by itself.
CA9 remains part of the full harmonic pairing and is never appended
to that pairing a second time.

## 6. Full harmonic coefficient and its error

For the norm ||h||_H1^2=||h||_2^2+||nabla h||_2^2, the accepted
tracefree form q_tf=||nabla h_tf||^2-2||h_tf||^2>=||h_tf||^2
implies q_tf>=||h_tf||_H1^2/4. The normalized scalar trace form
q_4 is at least its H1 norm squared. R has coefficients 2kappa
and -4kappa in these two orthogonal blocks. Hence

```text
||R||_(H^-1->H1)<=8|kappa|,
C(J_X,b,J_X,c)=delta^2 <S_b,R S_c>/2+O(delta^(5/2)),
C(J_R,b,J_X,c)=<R K_b,J_X,c>/2-<J_X,b,R J_X,c>/2,
L_RX:=lim_delta C(J_R,b,J_X,c)/delta
     =(1/2)int dSigma N v K_c(0):h_b(0),  h_b=R K_b.
                                                               (CA11)
```

The trace sign is retained; this is a bounded indefinite inverse.
For e_c=||J_X,c/delta-S_c||_H^-1 and
||J_X,i/delta||_H^-1<=C_i, the exact estimate is

```text
|C(J_R,b,J_X,c)/delta-L_RX|
 <=(1/2)||h_b||_H1 e_c+4|kappa| C_b C_c delta.
                                                               (CA12)
```

This checks CC12's factor: 8|kappa| is the inverse norm bound and
4|kappa| multiplies the self-pairing error after its half vertex.
The complete K_b is in the admitted L2 domain, so h_b is H2 and
has the required L2 plane trace. The surface coefficient is absolutely
bounded by ||N v K_c(0)||_2 ||h_b|Sigma||_2/2. No value or sign of
that FULL coefficient is established by these estimates.

## 7. Preparation and the exact SE2a placement

Keep the source components distinct:
K_b=K_bulk,b-P_b and K_c=K_bulk,c-P_c. The original fixed preparation
gap contains the ENTIRE sufficiently small excess strip, so
chi_X P_b=chi_X P_c=0. Therefore, as tensor source identities,

```text
B_b^R=(1-chi_X)K_bulk,b,   B_c^X=chi_X K_bulk,c,
J_R,b=B_b^R-P_b,           J_X,c=B_c^X,
C_RX=(1/4)<B_b^R-P_b,D_H B_c^X>,
L_RX=(1/2)int dSigma N v K_bulk,c(0):(R K_bulk,b)(0)
    -(1/2)int dSigma N v K_bulk,c(0):(R P_b)(0).
                                                               (CA13)
```

This accepts the final CC13 sign and normalization. The last term is
the propagated cap preparation row, even though P_b itself vanishes
on the displayed surface. Nonlocal propagation does not make its
response vanish there. The original bulk and preparation tensors
separately have the admitted L2 bounds, so both displayed responses
and surface pairings exist. If only a combined-source domain were
available, the difference would instead have to be kept combined;
here the old preparation-tail estimates supply the separate bounds.

CA13 is exactly the Euclidean version of the labelled SE2a component
in the [selected-tree entry argument](holographic_bulk_selected_tree_entry_argument_20261025.md),
with its covariance specialized to D_H. The precise conditions are:
the masks are the same independent metric-vertex masks, the original
preparation row is wholly regular, the inverse is the same complete
Euclidean inverse on both slots, and all original endpoint/center
integrations and half vertices are retained. Then the equality is
algebraic BEFORE any projection. It is not an identification of D_H
with the separately sewn replica-contour covariance D_C.

The other origin-labelled component remains

```text
C_(R;P_c)=-(1/4)<B_b^R-P_b,D_H P_c>
         =-(1/2)<B_b^R-P_b,R P_c>.
                                                               (CA14)
```

It is not contained in L_RX, and is not assigned to X because its
metric line reaches that region. Its finite fixed-Euclidean expression
is well-defined on the stated L2 sources; its physical contour limit
is a separate question. Neither global conservation nor the projection
allows replacing K_b by K_bulk,b: div K_bulk,b=div P_b generally
does not vanish. Thus T J_R,b=-T J_X,b in CA5 would be false with the
preparation omitted. Individual source labels also must not be replaced
by the identical-real-source norm assertion in CA9.

## 8. Action faces, earlier derivation and the usable route

CA3 is already contained in the old harmonic-resolvent R2--7:
Pi=P^dagger and D_H=P D_L P^dagger+2kappa L B^-2 L^dagger.
Its present use is an application to the actual excess layer and
source placement, not a new inverse or a novelty claim. No external
literature claim is needed for this attribution.

Complete H3 has no internal RT boundary for the above identities.
If the SAME global fields are paired only on a finite subdomain Omega,
the integrations by parts that produced CA3 instead give explicit
faces. The following formula is first an identity for COMMON SMOOTH
REGULATED sources and smooth faces, or faces away from window jumps
where the displayed traces exist. With u_A=B^-1 s_A,
w_B=B^-2 s_B and h_T,B=R Pi J_B,

```text
C_Omega=(1/2)<Pi J_A,h_T,B>_Omega+2kappa<s_A,w_B>_Omega
 -int_boundaryOmega m_a bar(h_T,B)^(ab) u_A,b
 -2kappa int_boundaryOmega m_a J_A^(ab) w_B,b.
                                                               (CA15)
```

Converting the last bulk term to <u_A,T J_B>_Omega additionally
produces the vector Green face
2kappa int_boundaryOmega[u_A.nabla_m w_B-(nabla_m u_A).w_B].
These are actual adjoint boundary terms, not new source vertices.
They cancel between matched pieces of a complete-space regulated
integral; they cannot be discarded when reconstructing a subregion
action or an EH/GHY/area-boost joint polarization. General L2 J_A
has no boundary trace. CA15 asserts neither a product of sharp
source traces on a window jump nor automatic passage to the RT
limit. Such a limit needs the original common regulator and a
separate trace/flux argument. CA15 by itself does not derive that
full canonical interface map.

In particular CA3 is NOT the York retained-sector Schur term. The
York split retains charged coordinates, has lapse-dependent mixed
couplings and its own source/face completions. The harmonic split
isolates a gauge coordinate. Equating these two retained sectors or
fitting one to the difference between CA11 and CJ7 has no justification.

It is nevertheless legitimate to use the FULL D_H directly to define
the fixed-Euclidean selected graph. An explicit calculation of the
York subblock is unnecessary for that definition. One must then add
neither CJ7 nor CA5/CC5 again: both are parts or reexpressions of an
already complete inverse, not independent new graphs.

The next faithful physical calculation can therefore start from the
unsimplified origin-tagged full-kernel expression CA13--14 and the
original ordered source/alpha contour. It must carry the original
EH/GHY/RT conversion when relating that graph to a canonical cut.
The continuation-first placement in primary equations 4.39--44 is
not the fixed-gap thin-layer limit proved here. In particular moving
the external insertion, its ordered normal rows and internal contour
can invalidate the uniform fixed-source gap used in CA8. The missing
physical quantity is that continued source-family coefficient; it is
not CA11's Euclidean first derivative. Repeating the fixed-gap
expansion or requiring a full interacting Fock analytic family does
not supply that quantity. This is a route recommendation, not a new
allocation or an assertion of physical identification.

No Lorentzian T2, physical Res_EL value, integrated first-coefficient
nonvanishing, published volume/surface identity or new state dictionary
is claimed. The strictly negative coefficient proved here belongs
only to the specified auxiliary gauge summand at quadratic Euclidean
window order.

## 9. Closeout receipt

Completed before the requested 17:48 UTC closeout. Final parent
CC1--13, including CC8a, CC12 and the last CC13 notation update,
is accepted within its stated fixed-source Euclidean scope. No parent
formula correction was required. The separate domain review's
CDJ1--20 and graph/frame qualification were read and checked.

Read-input SHA256 receipts:

```text
holographic_bulk_conserved_join_argument_20261025.md
0bcc39019e39d49746ab4f3c10f53244eac0dc403bf66f63111e4956e4d5a403
holographic_bulk_conserved_join_domain_review_20261025.md
dbdf6737260c624d6d70b873f7360fe7bac70881d18699af962093cbd00d18b9
holographic_bulk_euclidean_constraint_join_review_20261025.md
ab46d740b266d6e048e6375501f645229a0a31a250d566c87bc7702f019ed97d
holographic_bulk_harmonic_resolvent_review_20261025.md
0ce21c1e83f326681b99f003c34f451af1df5f51997331208dde25f30558ec39
holographic_bulk_cut_reduction_review_20261025.md
fd48e1e5f78708be5701dfdd2ddfb96a9f1b9ddb496d5cdef25b2ba032f71249
holographic_bulk_selected_tree_entry_argument_20261025.md
720b4f09d5cd2650f3ac33e071f3384e4eacbd8f4a0d84b9825afe4e980d4cab
```

No numerical/source campaign, old test, external agent, or edit to
any other file was used. Mathematical checks were analytic; the final
file was checked for equation-label uniqueness and local link/fence
integrity. The own-file digest is reported in the completion message.
