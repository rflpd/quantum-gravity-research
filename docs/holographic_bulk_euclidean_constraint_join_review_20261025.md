# Euclidean constraint saddle and the excess-window join

2026-10-25. Completed bounded action challenge; the earlier eight-hour
allocation and its entry gate are not reopened. Only this new file
is owned. Core saved early. Original kappa, minimal scalar, source,
regulators, full-H2 inverses and charged data are retained.

**Core result.** The proposed Euclidean scalar contraction and the
positive vector contraction have the correct signs for a source
EXPONENT +<h,K>/2. They are the zero-charged-data, full-H2 canonical
constraint saddle, not the complete metric inverse. The charged
cross couplings and original EH/GHY/interface rows remain separate.
A small-window positive-part weight is legitimate for this spatially
nonlocal, time-instantaneous kernel, but its direction must specify
which argument carries the excess source. On a negative-y excess
strip of width delta v_+(p), an EXCESS argument p and REGULAR
argument q give [v_+(p)-v_+(q)]_+. Reversing those source slots
reverses the positive part. Bank orientation alone is not a substitute
for specifying the two masks.

## 1. Direct Euclidean scalar action and source

Use ds_E^2=N^2 dy^2+gamma_ij(dx^i+beta^i dy)(dx^j+beta^j dy),
N=1/z, gamma=z^-2(dx^2+dz^2). Write the additive lapse fluctuation
n and the spatial conformal fluctuation delta gamma=2psi gamma+q,
with q spatial TT in the stated York chart. Set
A0=-Delta_gamma+2, G0=A0^-1 on complete H2. The Euclidean action
with its GHY completion has ADM bulk Lagrangian

```text
I_E=(1/(2kappa)) integral dy dSigma N
            [K_E,ij K_E^ij-K_E^2-R_gamma-2].
                                                               (EJ1)
```

The Euclidean conformal potential is therefore the NEGATIVE of
the Lorentzian one in CR4. The exact two-dimensional identity
sqrt(gamma_new)(R_new+2)=sqrt(gamma)[-2 Delta psi+4psi+4psi^2+...]
around R_gamma=-2 gives the scalar quadratic bulk form

```text
I_E,s=(1/(2kappa)) <(psi,n),[-4N,-A0;-A0,0](psi,n)>,
J_E,s=<N sigma_E,psi>+<rho_E,n>,
exp(-I_E,s+J_E,s),
K_E,s^-1=kappa[0,-G0;-G0,4G0 N G0].
                                                               (EJ2)
```

All inner products include dy dSigma where appropriate. The source
row follows directly from h_yy=2Nn, h_yi=beta_i and the Euclidean
unit normal n_E=N^-1 partial_y:
<h,K>/2=integral dy dSigma[n rho_E+beta.j_E+Npsi sigma_E
+(N/2)q:K_sp]. There is no second factor 1/2 in the lapse equation.

The scalar saddle is

```text
psi=-kappa u,   u=G0 rho_E,
n=kappa G0[N(4u-sigma_E)],
delta E_nn=-A0 psi=kappa rho_E.
                                                               (EJ3)
```

The last equality independently checks the Euclidean Hamiltonian
constraint: delta R_gamma=2 A0 psi and the Euclidean Gauss equation
gives delta E_nn=-delta R_gamma/2 at K0=0. A nonzero original cap
rho_E is retained. The saddle is an action inverse with its prescribed
integration cycle, not a positive measure for the conformal factor.

For independent attachments A,B the connected mixed logZ coefficient
is v_A K_E,s^-1 v_B, v=(N sigma_E,rho_E), hence

```text
C_s=kappa integral dy [4<u_A,N u_B>
                 -<N sigma_A,u_B>-<N sigma_B,u_A>].
                                                               (EJ4)
```

The two source half vertices are already included: if h=F c,
v=F^dagger K/2, then C_s=<K_A,F K_E,s^-1 F^dagger K_B>/4.
The 1/2 in the single-source completed square becomes one in the
mixed coefficient, not another factor two or four in EJ4.

## 2. Vector saddle and the meaning of the induced block

Define p_E^ij=sqrt(gamma)(K_E^ij-gamma^ij K_E)/(2kappa).
The first-order Euclidean action is p_E gamma' minus its Euclidean
Hamiltonian. Its maximal tracefree kinetic Hamiltonian is positive,
so it enters that action with a minus sign. Writing
k_E=t+Lv, A1=Delta_Hodge,1+2=-D^2+1, G1=A1^-1 and
M=L^dagger N L gives

```text
I_E,v=-(1/(2kappa))[<Lv,N Lv>+2<beta,A1 v>],
J_E,v=<beta,j_E>,
K_E,v=(1/kappa)[-M,-A1;-A1,0],
K_E,v^-1=kappa[0,-G1;-G1,G1 M G1],
v=-kappa w,  w=G1 j_E,  beta=kappa G1 M w,
C_v=kappa integral dy <Lw_A,N Lw_B>.
                                                               (EJ5)
```

The momentum integral is understood on the inherited first-order
cycle; its negative saddle Hessian is not the configuration-space
positive kinetic term of EJ1. Confusing these two gives a wrong
vector sign. Independently, substitution of rho_L=-rho_E,
j_L=i j_E, sigma_L=sigma_E in CR7 gives EJ4--5.

Together EJ4 and EJ5 are the direct constraint/constraint Schur
contraction with retained charged coordinates set to zero. They are
not the whole inverse of the coupled canonical action. Since N does
not commute with the York projections, the t:NLv and q'/Lv terms
remain; their elimination changes the charged source and charged
quadratic block. No unweighted TT orthogonality removes them.
Conversely, if a full metric inverse is already used, its constraint
subblock must not be appended to it again as an additional exchange.

## 3. Independent check of the parent's explicit spatial kernel

The [parent join argument](holographic_bulk_constraint_join_argument_20261025.md)
CJ1--4 agrees with EJ1--5. Its I_s includes the negative source
term in the action; EJ2 separates that term as J in exp(-I+J).
These are the same convention, not opposing source signs.

Its complete-H2 Green function and sandwich also check:

```text
G(q,p)=Q1(c)/(2pi),  c=cosh d(q,p),
Q1(c)=(c/2)log((c+1)/(c-1))-1,
H(q,p)=(G N G)(q,p)
 =(partial_z+partial_z')G(q,p)/4
 =-(N(q)+N(p))(c-1)Q1'(c)/(8pi),
H(q,q)=N(q)/(8pi).
                                                               (EJ6)
```

For V=grad N=-partial_z, [A0,V]=2N A0-4N and
V^dagger=-V-2N in L2(H2,dSigma). Thus
[G,V]=-2GN+4GNG; integration by parts in its kernel gives EJ6.
The Legendre equation and the near-diagonal logarithm fix the
delta normalization. H has the displayed finite diagonal, rather
than the logarithmic singularity of G. This proof uses the complete
slice endpoint domain. Applying it to a domain cut at RT would
produce extra boundary terms and a different inverse.

For the ordered pair b REGULAR at q, c EXCESS at p, define

```text
F_y(q,p)=4 rho_b(y,q) H(q,p) rho_c(y,p)
 -N(q)sigma_b(y,q)G(q,p)rho_c(y,p)
 -rho_b(y,q)G(q,p)N(p)sigma_c(y,p).
                                                               (EJ7)
```

The masks multiply rho and sigma BEFORE each inverse. For example
G(chi_X rho) is not chi_X G rho. Moving a mask through G or N/G
sandwiches would erase precisely the nonlocal join effect under
review. Each source supplies its original two scalar endpoints;
there is no crossed b,c attachment or new normal ordering.

## 4. Exact negative-join geometry and the ordered weight

The replica pullback in CJ5 has theta_1=theta_alpha/alpha and
delta=2pi(1-1/alpha). On its H3 Poincare chart put
v_+(q)=max((a^2-x^2-z^2)/(2a),0), a=tan(pi/8). For
0<delta<pi/2 the excess strip is exactly

```text
chi_X,delta(y,p)=1_{-b_delta(v_+(p))<y<0},
b_delta(v)=2v tan(delta)/[1+sqrt(1+(2v/a)tan(delta)^2)],
chi_R,delta=1-chi_X,delta,
int dy chi_R,delta(y,q) chi_X,delta(y,p) F_(alpha,y)(q,p)
 =1_{v_p>v_q} int_(-b_delta(v_p))^(-b_delta(v_q))
                                      dy F_(alpha,y)(q,p).
                                                               (EJ8)
```

Here v_p,v_q mean v_+. To check the root, set y=-b in
tan(delta)=2ab/(a^2-x^2-z^2-b^2); it gives
tan(delta)b^2+2ab-2av tan(delta)=0. No point outside the disk
has an excess interval. The derivative
b_delta'(v)=tan(delta)/sqrt(1+(2v/a)tan(delta)^2) is positive and
converges uniformly after division by delta to 1 for 0<=v<=a/2.
In particular the ordered interval length divided by delta tends
uniformly to [v_p-v_q]_+ and is bounded by a constant times that
positive part. There is no half-delta or exceptional RT weight.

Under the actual source-domain dominated limit, the coefficient is
therefore exactly the parent's CJ7:

```text
lim_(delta->0+) C_s,RX(delta)/delta
 =kappa integral dSigma_q dSigma_p [v_p-v_q]_+ F_0(q,p).
                                                               (EJ9)
```

This orientation agrees with CJ6 because p is EXCESS and q is
REGULAR. If those labels are reversed, the weight is [v_q-v_p]_+.
For the identical full reflected source F_0 is symmetric, giving
the equivalent half of the |v_p-v_q| integral; this is symmetrization
of ONE ordered coefficient, not an extra T3 contribution.

A reflected positive-y strip 0<y<b_delta(v_p) with the SAME pX,qR
labels has the same positive interval length. A statement that the
"positive join reverses" must additionally say whether source roles
are interchanged or the contour dy is oppositely oriented. The former
transposes the positive part; the latter changes the oriented integral
sign. These are different operations. CJ5--9 as written compute
the negative-join chart on the pulled-back cover. One should not
append a second positive-join term without deriving that chart's
bookkeepers from the original cover.

An outside q with v_q=0 and an inside p with v_p>0 contribute.
The outside point has theta=pi at y=0, so it is a regular-cap
point, not an RT point or necessarily a second join point. This
is a precise reason the coefficient is not a local RT density.
A spatial delta kernel would give zero; the actual elliptic G and
H do not have that support. These observations concern the Euclidean
coefficient only and do not prove a nonzero value of its integral.

## 5. Actual source components and the reflected vector cancellation

In the original preparation gap P_prep=0. The completed tensor thus
has its minimal bulk stress there. With d_a L=z partial_a L and
the original positive ket-plus-reflected-bra center measure,

```text
rho_0=(1/sqrt(2)) integral dJ(c)
 [(d_y L_c)^2-(d_x L_c)^2-(d_z L_c)^2+(3/4)L_c^2],
sigma_0=-sqrt(2) integral dJ(c)[(d_y L_c)^2-(3/4)L_c^2].
                                                               (EJ10)
```

This follows directly from K_bulk=sqrt(2)S(L,L) with m^2=-3/4,
not a conformally improved stress. It verifies CJ8, including its
trace and all factors. There is no square of a sum over centers.

Reflection makes the COMPLETE integrated j_i(y) odd, so j_i(0)=0.
It makes rho and sigma even and does not set either to zero. For
smooth data on compact regulators the vector term in the strip is
O(delta^3), since each j factor is O(y); its order-delta coefficient
vanishes. The same conclusion globally needs the corresponding
uniform source bounds. It is not a statement about an individual
ket, source center, or separately retained vertex word. After the
actual source integrals, any vector Hodge contact at that order
also has zero input only if it is the same fully assembled j(0).

Direct preparation rows remain on their original P_b/P_c tags.
Their absence from this gap does not delete them from the full cap,
the charged effective source, or the continued preparation term.

## 6. Explicit action faces and conditional trace data

Partitioning the global source by chi_R/chi_X does NOT itself add
a new spacetime wall. On complete Poincare H2 there is no new RT
GHY action to append merely because v_+ has a kink there. If the
calculation instead cuts the action into conditional interiors, its
original shared traces and conormals have to be sewn back. Replacing
G0 or G1 by an RT Dirichlet inverse without doing so changes EJ9.

For clarity the direct Euclidean continuations of the scalar face
rows in CR14--14a, in BARE variables, are

```text
I_E,npsi,face=-(1/kappa) integral dy dS n partial_m psi,
I_E,qpsi,face=+(1/kappa) integral dy dS psi q(m,dN),
I_E,nq,face=-(1/kappa) integral dy dS n R_m(q).
                                                               (EJ11)
```

They accompany the bulk representation -n A0 psi/kappa; in the
derivative form the same boundary information is already inside
the action form. Count either representation once. The vector
shift face is unchanged in the first-order variables,
I_E,shift=-(1/kappa) integral beta_j m_i(t+Lv)^ij.
At v=-kappa w its source part is +integral beta m Lw in I_E,
and consequently has a MINUS sign in log Z.

The Euclidean q/v kinetic and t/v terms likewise give in -I_E
the source/charged row

```text
(1/2)<q',Lw>-<N t,Lw>.
On q'=2N t+Lie_beta gamma this is
  +<beta,j>+integral_boundary beta_j m_i(Lw)^ij.
                                                               (EJ12)
```

The last term is cancelled by -I_E,shift,source, recovering the
original Euclidean half vertex's PLUS shift coupling. This is the
Euclidean counterpart of CR17; adding that recovered vertex again
as a new contact would double count it. The remaining scalar faces,
charged kernel, endpoint one-form and original corner/embedding
terms are not cancelled by this identity. In log Z the scalar
q/psi face at psi=-kappa u is +integral u q(m,dN).

If shared traces b=(b_psi,b_n,b_v,b_beta) are explicitly retained,
let H0,H1 be their Poisson extensions and G0,D,G1,D the zero-trace
interior inverses. The homogeneous scalar extension still obeys
n_b=H0 b_n-4G0,D N H0 b_psi; the homogeneous vector extension is
beta_b=H1 b_beta-G1,D M H1 b_v. The induced Euclidean source row is

```text
J_b,E= <N(sigma-4u_D),H0 b_psi>+<rho,H0 b_n>
                  +<j,H1 b_beta>-<w_D,M H1 b_v>,
u_D=G0,D rho,              w_D=G1,D j.
                                                               (EJ13)
```

The scalar outward conormals are -partial_m n/kappa and
-partial_m psi/kappa. The vector ones are
-[2N m Lv+m L beta]/kappa and -m Lv/kappa. The charged scalar
faces add +q(m,dN)/kappa and -R_m(q)/kappa to the two scalar rows;
the charged shift adds -m t/kappa to the beta row. These specify
the conditional trace block to be integrated with the original
matching. Its trace integration, not a freely chosen boundary
condition, recovers the full-H2 inverse.

At an actual factorization corner the area/angle term is the one
obtained by continuing the fixed EH/GHY joint and its orientations.
Its mixed variations include delta A delta angle and A delta^2 angle,
with opposite shared-face orientations. A bare window partition does
not create that corner; an action factorization cannot discard it.
No half-weight or new RT counterterm is supplied by EJ9.

## 7. The precise gauge/constraint compatibility issue

There is a local way to see what the bulk saddle does NOT establish.
Its maximal trace condition requires 2psi'-div beta=0. Using EJ3
and EJ5, and the same Hess N identity as CR18, yields

```text
2psi'-div beta=-2kappa G0[
                 partial_y rho+N div j+2 D N.j].
                                                               (EJ14)
```

The bracket is the Euclidean normal Ward equation on the static
background. A conserved unwindowed source obeys it; a windowed
source generally does not. In a gap where the full K is conserved,
the window defect is explicitly

```text
W_n[chi K]=(partial_y chi)rho+N D chi.j,
partial_y chi_X=delta(y+b_delta(v_+))-delta(y),
D chi_X=b_delta'(v_+) Dv_+ delta(y+b_delta(v_+))
                         on its negative-y support.
                                                               (EJ15)
```

These are distributional endpoint/tilted-face rows. At v_+=0 the
two time deltas cancel; there is no additional chosen RT half delta.
Even when the complete j(0) vanishes, the rho endpoint defect does
not vanish as an identity. A gauge variation of the source row
obeys <chi K,Lie_xi g>/2=-<div(chi K),xi> plus the actual outer
flux. Thus changing from the original covariant representative to
this fixed Poincare York chart requires these seam contributions
with the original labels. They are a concrete possible missing
completion, not a request for a full interacting Fock construction.

The scalar/vector saddle remains a well-defined auxiliary quadratic
block for arbitrary tagged sources on its stated domain. EJ14 does
not invalidate that algebra. It does prevent interpreting its saddle
alone as the full solution of all metric equations in a conserved
physical gauge. In the full action its charged, gauge, source-row
and interface responses supply the remaining equations and contacts.
The actual regular/excess partition may be analysed in this chart,
but its isolated value is not automatically a gauge-independent
subblock of the earlier harmonic inverse.

### 7.1 An actual-source delta-prime join row

The reflected source sharpens EJ15 beyond a generic compatibility
warning. Hold the alpha=1 source fixed for this compact-test limit,
with rho even and j odd in y. The exact window gives
chi_X,delta/delta -> v_+ delta(y). Consequently

```text
W_n[chi_X,delta K]/delta -> a(q) delta'(y),
a(q)=v_+(q) rho_0(q),
(2psi'-div beta)/delta -> -2kappa G0[a] delta'(y).
                                                               (EJ15a)
```

The limits are distributions on compact tests. Multiplying delta'
by rho(y) contributes rho_0 delta'-rho'_0 delta, with rho'_0=0.
The spatial-window term has j(0)=0 and vanishes in this limit.
These facts fix both the delta-prime sign and the absence of a
remaining spatial contact at this order. If one refers to the
extrinsic-curvature TRACE itself, K_E=(2psi'-div beta)/N, its last
line has the additional N^-1. EJ15a states the maximal-gauge
compatibility numerator used in EJ14.

There is no extra lapse in the associated source gauge variation.
For a proper normal vector xi=F n_E=(F/N)partial_y,
n_E,b div K^ab=W_n/N, while dvol=N dy dSigma. Therefore the
original half vertex obeys

```text
delta_xi J_X=(1/2)<chi_X K,Lie_xi g>
           =-integral dy dSigma F W_n[chi_X K],
lim delta_xi J_X/delta
           =integral dSigma a(q) partial_y F(0,q).
                                                               (EJ15b)
```

The factor 1/2 cancels the two symmetric derivatives in Lie_xi g.
Compact support removes physical outer terms. Choose a nonnegative
smooth spatial test chi_sp supported strictly inside r and away
from z=0 and RT, a smooth compact time test eta with eta(0)=1,
and F(y,q)=y eta(y) chi_sp(q) a(q). Then

```text
lim delta_xi J_X/delta
       =integral dSigma chi_sp(q) [v_+(q)rho_0(q)]^2 >0
                  for a nonzero test in the region described below.
                                                               (EJ15c)
```

Strict positivity is source-specific. The original positive legs
have L_c=z^(3/2) l_c(x)+... with l_c(x)>0 in the cap gap. Substitution
in EJ10 gives rho_0=-(3sqrt(2)/4)z^3 integral dJ(c)l_c(x)^2+O(z^5).
For |x|<a and sufficiently small positive z inside the disk, v_+>0
and rho_0 is nonzero. One may choose chi_sp in a compact subset
of that open region, so xi is proper and has no RT or AdS boundary
support. G0[a] is also nonzero by injectivity of the admitted inverse.
The test uses the actual source; it changes neither its normalization
nor its preparation. It requires no numerical density test.

This proves that the isolated windowed constraint source has a
nonzero join Ward row and cannot by itself be the complete conserved
physical-gauge response. It does NOT prove EJ9's spatial integral
nonzero, invalidate the full coupled action, or compute Res_EL.
The regular complement has W_n[chi_R K]=-W_n[chi_X K] in the gap,
so its opposite row cancels in the unwindowed sum. For separately
tagged vertices, a change of gauge/representative must transport
this delta-prime row rather than silently use that full-sum cancellation.

## 8. Domain and limit test for the displayed coefficient

The complete-slice branch is part of the result: G0 is its decaying
inverse, and G1 retains its full Hodge decomposition, including the
harmonic-one-form contribution. They impose no RT wall. Sources
multiplied by bounded angular masks stay in the corresponding
spatial source spaces; moving those masks through differential
Hodge projectors would require the contacts in CR22.

For the scalar join coefficient a concrete sufficient absolute
bound is available. Let R>=|rho|, S>=|sigma| be uniform positive
envelopes in the shrinking strip and transported source family.
It suffices that

```text
R in L2(dSigma) intersect L2(N dSigma),
N S in L2(dSigma),
||N^(1/2) G0 R||_2 <= (1/2)||N^(1/2) R||_2.
                                                               (EJ16)
```

The last inequality follows by conjugating A0 by N^(1/2)=z^-1/2:
the real quadratic form is that of A0-1/4, bounded below by 2
using the H2 scalar gap 1/4. Compact approximation and this estimate
select the same full-space inverse. Since G and H are positive,
the absolute rho-rho term is bounded by
4||N^(1/2)G0 R||_2^2. Each cross term is bounded by
||NS||_2 ||G0 R||_2, with ||G0||<=4/9. Multiplication by
[v_p-v_q]_+ costs at most a/2. These bounds also justify extending
the compact-test kernel identity EJ6 to this source class.

The already derived initial source envelope of order
z^3(1+sqrt(x^2+z^2))^-6 satisfies these displayed spatial norms.
For the actual alpha-dependent pullback one must verify a UNIFORM
version of that envelope and convergence of the transported rows;
an alpha=1 bound alone does not prove that assertion. With such a
bound, EJ8's uniform interval-length estimate supplies dominated
convergence directly. It is unnecessary to postulate analyticity
of a separately acting out-of-strip source operator for this purely
Euclidean coefficient. The original source parameters stay fixed.

The logarithm of G is locally integrable; H has the finite diagonal
in EJ6. The Lipschitz positive-part window further suppresses the
equal-speed diagonal. None of this establishes the distinct
Lorentzian continuation or its noncompact time boundary values.

The final parent qualification and the independently read GJ16--17
of the [Green/join review](holographic_bulk_constraint_green_join_review_20261025.md)
give a useful weaker alternative to a uniform pointwise envelope:
uniform convergence on the shrinking strip in
||rho||_2+||N rho||_2+||N sigma||_2 suffices. The kernel estimate
0<=H<= (N(q)+N(p))G/2 follows from
Q1(c)=integral_0^1 t^2/(c^2-t^2)dt and
c(c-1)<=c^2-t^2. Together with ||G||<=4/9 it bounds the absolute
bilinear in precisely that norm. This independently checks the
final parent's fixed-source absolute-convergence claim. Uniform
boundedness without convergence or tight tails is not enough for
the genuinely transported noncompact family. The fixed-source
integral is well defined; its identification with that family's
derivative retains GJ17 or an equivalent bilinear limit condition.

## 9. What must be counted once in the complete canonical reduction

Let c denote the scalar/vector auxiliary variables just eliminated,
and r the retained charged variables and any actually retained cut
traces. In the same action polarization, completing the quadratic
form gives

```text
H_ret,eff=H_rr-H_rc H_cc^-1 H_cr,
J_ret,eff=J_r-H_rc H_cc^-1 J_c,
C_total=J_c,A H_cc^-1 J_c,B
                     +J_ret,eff,A H_ret,eff^-1 J_ret,eff,B.
                                                               (EJ17)
```

Here the first term is precisely EJ4+EJ5 in the displayed full-H2
chart. The second includes the charged cross source and its changed
quadratic action. In a conditional cut implementation it also includes
the shared-trace rows EJ13 and the original face/joint polarization.
If the full inverse has already been formed from these blocks, none
of them is appended again. This bookkeeping identity does not
evaluate the second term or prove a physical Lorentzian inverse.

The explicit content that cannot be dropped is now identifiable:
the q'/Lv and t/NLv couplings in EJ12, the scalar and shift faces in
EJ11--13 if an action is cut, its endpoint one-form and joint, and
the source/gauge seam defect EJ15 when changing representatives.
The windowed kernel in CJ7 is only the first scalar summand, with
its original bR;cX bulk-vertex tags. Direct P_b/P_c rows and genuine
second metric/source contacts retain their original ledger; they
are not manufactured by, or silently absorbed into, CJ7. The
Euclidean order-delta result is not the primary's continued T2
limit. No instantaneity argument licenses declaring that limit
zero or nonzero.

## 10. Scope and normalization of the saved-jet diagnostic

The [parent diagnostic script](../scripts/holographic_bulk_constraint_join_diagnostic.py)
was read, not run. It uses saved KET legs and doubles even stress
components for the reflected bra. Thus EJ10 reduces exactly to

```text
rho_0=sqrt(2) sum_ket w
 [z^2(gy^2-gx^2-gz^2)+(3/4)L^2],
sigma_0=-2sqrt(2) sum_ket w [z^2 gy^2-(3/4)L^2],
gy=-i gt_saved.
                                                               (EJ18)
```

The Wick relation follows from t=-iy. These are ordinary Euclidean
squares, not absolute squares of Lorentzian derivatives. The real
Euclidean source has real L,gx,gz,gy analytically; the script's
real-part extraction implements that property. An eventual rigorous
numerical error bound should also account for any discarded imaginary
roundoff/error, not rely on taking a real part to prove its size.
There is no square of the integrated leg, and no missing quarter:
the tensor normalization in EJ10 already carries the metric
half-vertex convention used by EJ4.

Its density_per_kappa is [v_p-v_q]_+ F_0(q,p), a density with respect
to dSigma_q dSigma_p. It is not yet the coordinate integration weight;
a dx dz dx' dz' quadrature would also carry z^-2 z'^-2. The parent
reported the two negative point values -4.93455568039e-11 and
-1.74052085609e-11 for its declared source8 sample pairs. This
review does not independently recompute those numbers or certify
their errors. The inspected formula and stated interpretation are
consistent with CJ7--8.

The reported low/high and saved-reference agreement concerns those
point evaluations using the SAME 128 ket / 256 reflected full
centers. It is not source-center quadrature convergence, a spatial
integral, a nonzero continuum join coefficient, or a physical T2
result. Hash and algebra gates do not alter those limits. In
particular a negative density at two pairs does not preclude signed
cancellation elsewhere. The bounded diagnostic's explicit scope
statement should be retained, not promoted to integral evidence.

## 11. Disposition and receipt

Accept the final CJ1--12: CJ1--8 give the stated zero-charged-data Euclidean
constraint block and its ordered small-excess scalar coefficient,
subject to the uniform transported-source limit in section 8. The
source factor and vector sign are correct. The source-integrated
reflection statement is correctly restricted. The actual full-H2
kernel has nonlocal cap/excess support; it cannot be replaced by a
contour-local delta or by an RT Dirichlet inverse.

CJ9--12 agree with EJ15a--c, including the lapse cancellation and
the strict positive compact-test pairing. Their l_c formula has
the original N_source=sqrt(2pi), distinct from the lapse; the positive
image-kernel coefficient gives precisely the displayed negative
leading rho_0. This is a nonzero ACTUAL SOURCE Ward row, rejecting
the isolated windowed saddle as the complete physical-gauge response.
It is neither a nonzero proof for the spatial integral EJ9 nor a
claim about the full Res_EL. The regular complement cancels its
opposite row in the unwindowed sum.

The remaining action identification is explicit, not a generic
Hilbert-space demand: retain EJ11--15 and the effective charged block
in EJ17, with no duplicated source/contact/face terms. At the global
window-partition stage no artificial RT wall is introduced. If a cut
factorization is used, its shared traces and original joints must
be restored. The separate P_c preparation and original gauge/source
transport cannot be inferred from the resulting coordinate location.

Inputs read and left unchanged:

| Input | SHA256 |
|---|---|
| [Final parent join argument, CJ1--12](holographic_bulk_constraint_join_argument_20261025.md) | `f926ce10081a632c5f2351e7388f2f3c4ff1f4026a746aa919ceedc8dfd4499a` |
| [Canonical reduction, CR1--7 and CR14--23](holographic_bulk_canonical_constraint_reduction_review_20261025.md) | `93e4418d0b25c4a5a9511a4c79d74fd2661e01ee17a903a4f79168f63dfaceb4` |
| [Diagnostic source/formula inspection only](../scripts/holographic_bulk_constraint_join_diagnostic.py) | `ad403a34fb0262eb8f479ef04658bf6cb7e261b505794fe86e8a8cdf4b19a588` |

The [fixed join polarization](holographic_bulk_harmonic_join_review_20261025.md),
[actual prepared domain](holographic_bulk_actual_prepared_domain_review_20261025.md)
and [selected-tree decision](holographic_bulk_selected_tree_entry_decision_20261025.md)
were consulted in the stated scope. The Euclidean ADM signs,
constraint equation, Green commutator, window orientation and source
normalization were checked analytically here. No old diagnostic was
rerun, no numerical campaign or source generation was performed, and
no other file was edited. No integrated coefficient or physical
cut/source identity is claimed.

Status: complete within the bounded action challenge.
