# Joint metric resolvent and the original mean exchange channel

2026-10-25, interval 12. Completed bounded review; core saved early.
Only this new file is owned. The original scalar, action,
right restriction, source, normal rows, regulators and charged modes
are unchanged. No numerical campaign or frozen-file edit is made.

**Core finding.** MR1 is a correct noncommutative derivative identity.
Its application to a scalar density in a prescribed metric does not
identify the answer with the BKM form of a joint quantum state.
The distinction already appears in the selected b,b|c,c exchange:
its metric line is sewn through the SAME replica/resolvent cuts as
the scalar lines. Taking a scalar conditional Hessian and contracting
with a fixed one-sheet metric covariance generally omits this sewing.
This is an explicit missing coefficient, not a claim that the final
original-source remainder is nonzero.

## 1. Finite reference and source conventions

Use an admitted faithful finite realization of the original replica
right algebra. This is conditional on that realization; a positive
state on all components of the harmonic gauge-fixed metric is not
introduced. If its free reference factorizes, write

```text
rho0 = rho_phi tensor rho_g,   rho_phi(i)=p_i, rho_g(mu)=r_mu,
P_(i,mu)=p_i r_mu,            R_v(I)=1/(P_I+v).
                                                               (JR1)
```

The g factor here is the admitted charged gravitational/interface
sector, after constraints and the prescribed sewing. Shared central
data require its actual blockwise version. Neither the scalar proof
nor this conditional notation constructs that physical factorization.
The original source tangent has sign delta_lambda rho=-X, where X
is centered and each Q has its original 1/sqrt(2). At zero interaction
X_b^0=X_phi,b tensor rho_g; its BKM tensor invariance is valid.

The [parent normalized-response candidate](holographic_bulk_normalized_quantum_response_20261025.md)
NQ1--4 gives the normalized JOINT jets. Keep its state derivatives,
source rows, cut-basis identifications and normalization. It is not
permitted to replace those entries by scalar jets without a reduction
theorem. The original source attachments remain b,b at the E vertex
and c,c at the X vertex, with the reverse placement separately tagged.

## 2. A concrete joint denominator on the selected graph

Let X_(b,A) be a first source/interaction response, including the bulk
half vertex and either original normal row in their respective slots.
It contains matrix elements with a metric transition mu -> nu. The
first-response/first-response part of the polarized joint BKM is

```text
integral_0^infinity dv sum_(i mu,j nu)
  (X_b,A)_(i mu,j nu) (X_c,B)_(j nu,i mu)
                  /[(p_i r_mu+v)(p_j r_nu+v)].
                                                               (JR2)
```

Here A carries the original b,E vertex tag and B the c,X tag, before
any scalar Wick projection. Select the contractions which join both
b endpoints to A and both c endpoints to B. Contracting the metric
matrix elements in JR2 closes ONE line between precisely these two
vertices. Thus this is the mean s channel, not a crossed b,c stress.
It has weight L(p_i r_mu,p_j r_nu); reducing it to a scalar weight
L(p_i,p_j) times an ordinary metric covariance needs a separate
identity. Tensor invariance proves it only for the special response
X_phi tensor rho_g, not for a general h:T or normal-row response.

JR2 is one term, not the whole answer. The reference-state response
in each inverse density, the mixed source response and normalization
are equally required and may cancel parts of it. No inference about
the nonzero integrated original-source value is made from JR2 alone.

## 3. A constructive finite route with the actual sewing

At positive integer n, first sew the JOINT cut kernels cyclically.
Only then perform conditional scalar Wick contraction and the metric
Gaussian integration. The resulting metric covariance D_n belongs
to that cyclic n-sheet sewing. It is not n independent copies of
D_1, nor a fixed classical history shared before differentiating.

For each original same-pair row on this sewn contour write

```text
Gamma_(ij),n^A = [ (delta_A ell_i) G_n ell_j^T
                   +ell_i G_n (delta_A ell_j)^T
                   -ell_i G_n (delta_A K_phi,n) G_n ell_j^T ]/sqrt(2).
T_(bb|cc),n^(E,X) = Pi_(bE;cX) sum_(A,B)
                         Gamma_b,n^A D_n,AB Gamma_c,n^B.
                                                               (JR3)
```

The endpoint labels are the actual separately integrated endpoints;
the metric positions of the geodesic rows retain their ordered
three-slot transfer placement. The original same-center densities,
center measures, fixed C0 and reflected banks are applied once.
JR3 is the two-linear-vertex tree sector of the normalized joint
replica functional, with the normalization/centering subtractions
inherited from the cut kernels. All other Wick sectors retain their
separate ledger. It is not a new choice of right algebra.

The precise continuation must come from the same joint cut functional
or its resolvent. Replacing D_n by D_1 before this step is an additional
operation: its omitted term is the variation of the metric sewing,
contracted with the SAME two paired rows. Establishing that term's
cancellation, or retaining it through the joint continuation, is the
specific missing step in the naive scalar reduction.

The scalar-sewing dependence in JR3 is a concrete issue, but it is
not by itself an extra term in the paper's T2. Sections 7--8 distinguish
replica DIFFERENTIATION from its continued alpha->1 LIMIT.

## 4. The conditional Gaussian operation that is actually valid

At an integer joint replica, or on its admitted finite ordered
contour C, integrate the scalar at fixed INDEPENDENT metric histories
on all branches. Denote its normalized conditional source mean by
q_b,C[h] and its connected two-source coefficient by c_bc,C[h]. The
remaining metric integral includes the scalar determinant and the
original joint sewing. Differentiating the logarithm of this single
integral gives the exact conditional-cumulant identity

```text
partial_lambda_b partial_lambda_c log Z_C|0
 = <c_bc,C[h]>_g,C
   +<q_b,C[h] q_c,C[h]>_g,C
   -<q_b,C[h]>_g,C <q_c,C[h]>_g,C,
q_b,C[h]=q_b,C[0]+sum_A Gamma_b,C^A h_A+O(h^2).
                                                               (JR4)
```

Both source signs in exp(-lambda_b Q_b-lambda_c Q_c) are negative,
so their product in JR4 is positive. The brackets over h are a sewn
functional integral; they are not an assertion of a positive
probability measure for the unreduced Euclidean conformal factor.
At leading exchange order, its second line contributes precisely
Gamma_b,C D_C Gamma_c,C. The scalar normalization determinant and
the joint density normalization accompany this equation. Scalar
tadpoles and genuine mixed local vertices keep their separate ledger;
JR4 does not set them to zero.

This also identifies a particularly direct failure of an averaged
NORMALIZED scalar entropy prescription. At fixed classical Gaussian
h, centering each quadratic source by its conditional scalar mean
removes the product of the two within-pair covariances. That product
is the second line of JR4 after metric integration. Its first metric
variation is the completed same-pair row, not a crossed contraction.
Discarding the metric marginal/influence functional after normalizing
the scalar conditionally discards this piece. Keeping the unnormalized
scalar determinant and its source dependence inside the joint contour
integral is a valid alternative. It is not averaging a scalar BKM form.

At the original cap, explicitly,

```text
Gamma_E,b[h]=delta_h <Q_b>_phi
 =(delta ell_b1 G ell_b2^T+ell_b1 G delta ell_b2^T
                         -ell_b1 G delta K_phi G ell_b2^T)/sqrt(2)
 = (1/2)<K_full,b,h>,     K_full,b=K_bulk,b-P_bb.
                                                               (JR5)
```

Both original normal rows occur once. Fixed C0 has no independent
metric derivative. The original two endpoint integrations and the
reflected bank make the actual tangent Hermitian only after assembly;
no individual bank is replaced by its real part. This is the same
cap attachment as LC1 and OC4, with no extra identical-field factor.

JR4 is a constructive finite reduction for this actual topology:
integrate the scalar on the correct quantum contour, retain its
linear source-dependent metric influence, and sew that influence with
the original metric/constraint/interface functional. It does not
factor a joint logarithmic resolvent into scalar resolvents.

## 5. Exact first marginal response and its quantum weight

Independently checking NQ10--13, the derivative of the product
logarithm gives Dlog_(rho_phi tensor rho_g)(rho_phi tensor Y)
=I_phi tensor Dlog_rho_g(Y). Hence the asserted BKM orthogonal
projection is correct. At the reference-centered original source,
Tr_phi X_b^0=0 and s_b=0. The gravity marginal of the first response
in the selected scalar closure is therefore

```text
Y_b,A=Tr_phi X_b,A
     =C_g[Gamma_b,A h]-rho_g Tr_g C_g[Gamma_b,A h],
(C_g[h_A(tau)])_(mu,nu)
     =r_mu exp[tau(e_mu-e_nu)] (h_A)_(mu,nu),
rho_g=exp(-beta0 H_g)/Z_g,   beta0=2pi.
                                                               (JR6)
```

The last line is conditional finite canonical notation for the
admitted g sector. The frequencies e_mu-e_nu are UNIT-RAPIDITY
modular Hamiltonian differences. They are not the original Poincare
Fourier E in I(E), and no new oscillator family is introduced.
The operator h in JR6 is its admitted physical linear representative.
The metric slots tau are the original bulk or normal-path slots.
At first order h commutes with the free scalar algebra, so taking
this partial trace preserves those slots without an additional
metric-metric commutation. At two metric orders that shortcut fails.

With one-point subtractions understood, the polarized marginal form
is consequently

```text
B_g(Y_b,A,Y_c,B)
 =sum_(mu,nu) integral dtau dtau' Gamma_b,A(tau) Gamma_c,B(tau')
   r_mu r_nu L(r_mu,r_nu)
   exp[(tau-tau')(e_mu-e_nu)]
   (h_A)_(mu,nu) (h_B)_(nu,mu).
                                                               (JR7)
```

This has the original two paired scalar closures and one quantum
metric line. The weight is r_mu m(beta0(e_mu-e_nu)), since
r_nu L(r_mu,r_nu)=m(beta0(e_mu-e_nu)). It is not the ordinary
thermal Wightman weight r_mu. Thus even the constructive marginal
route has a gravitational modular weight, not a classical Gaussian
variance. The two 1/sqrt(2) source normalizations are already in the
two Gamma's. For two real interaction directions the mixed derivative
of the FULL marginal source Hessian is 2 B_g(Y_A,Y_B); a single
ordered/polarized attachment in JR7 is not doubled again.

NQ12's absence of rho_g,A and X_g,AB at this particular order is
correct because X_g(0)=0. It does not remove those terms from the
joint Hessian, whose X_phi tensor rho_g at zero is nonzero. Nor does
the fixed-reference orthogonal projection identify the coefficient
of a topology in the interacting reference with the corresponding
coefficient in a marginal relative entropy.

## 6. Joint spectral paths not retained by a scalar replacement

NQ5--9 are correct with their stated conditional free-product scope.
For example p_i r_mu/(p_j r_nu)=exp[-(ell_phi+ell_g)], so
L(p_i r_mu,p_j r_nu)=m(ell_phi+ell_g)/(p_j r_nu).
The chosen right normalization of the response vector in NQ6 is
therefore correct, including the sign of ell. Its graph bound is
a sufficient bound, not a domain theorem for the new responses.

There is a useful explicit description of the inverse-density terms
which an action-correct construction must keep. For m>=2 define

```text
J_m(P_1,...,P_m)=integral_0^infinity dv product_a(P_a+v)^-1
               =(-1)^m log[P_1,...,P_m],
J_m(P,...,P)=1/[(m-1)P^(m-1)].
                                                               (JR8)
```

The bracket on log is its divided difference, with repeated arguments
understood by continuity. A representative interleaved state response
in the joint expansion is

```text
integral dv Tr[X_b^0 R rho_A R X_c^0 R rho_B R]
 =sum_(I,J,K,L) (X_b^0)_IJ (rho_A)_JK
                     (X_c^0)_KL (rho_B)_LI J_4(P_I,P_J,P_K,P_L).
                                                               (JR9)
```

Here I=(i,mu) etc. Each rho_A contains the original quantum half
vertex on its cut segment. The two h transitions close around this
cycle. Adjacent rho insertions have different cycles; rho_AB and
X_b,AB have their original two-insertion/contact words. The action
insertions and Wick projection, rather than the position of a matrix
factor in JR9, determine which scalar source legs attach to which
vertex. Thus no whole class in MR1 is erased by declaring it a
different channel before performing these contractions.

These are explicit joint denominators beyond JR2. A scalar-only
application of MR1 has instead scalar eigenvalues at every point
of each cycle. Simply contracting its derivative labels with D_1
does not restore the missing intermediate gravitational eigenvalues.
The joint insertion/normalization identities NQ2--4 followed by
JR8--9 do retain them. The same cycles can instead be summed by
the joint replica/influence construction JR3--4, when its continuation
is justified. These are two representations of one prescribed
calculation, not terms to add to each other.

## 7. The exact scalar-sewing difference, and a limit qualification

For the same lifted endpoints and vertex slots on an integer joint
cover, the conditional scalar kernel is G_n. If the scalar is traced
out before replication, it is G_1 on each separately closed scalar
sheet. After a common identification of the retained g cut space,
the two-linear-vertex paired contribution differs by

```text
Delta_sew,n^(E,X)
 =Pi_(bE;cX) [Gamma_b,n D_n Gamma_c,n
                         -Gamma_b,1 D_n Gamma_c,1].
                                                               (JR10)
```

This formula compares matched slots and the same free g sewing.
If eliminating constraints changes that sewing or the effective
source, the corresponding differences must be added; they are not
part of a fictitious common D_n. If the pre-traced marginal has no
counterpart of an original slot, that failure of the matching is
already an obstruction; JR10 does not invent the missing slot.
On the original finite cover each Gamma has the explicit JR3 row.
In particular the kernel part of its replica derivative is

```text
dot Gamma_b = (1/sqrt(2))[
 (delta ell_b1) dot G ell_b2^T + ell_b1 dot G (delta ell_b2)^T
 -ell_b1 dot G (delta K_phi) G ell_b2^T
 -ell_b1 G (delta K_phi) dot G ell_b2^T ]
 + the original transport derivatives of ell, delta ell, delta K_phi.
                                                               (JR11)
```

The extra terms specify the SAME transported source/geometry, not an
optional change of profile. For fixed canonical operators an equivalent
scalar-circle formula is the connected insertion of -beta0 H_phi
when differentiating its normalized thermal trace. It stays on the
scalar loop joined to b,b or c,c. It is not a new crossed Wick graph.

For an entropy calculation that actually differentiates this replica
coefficient at n=1, with matched sources and no moving-slot issue,

```text
dot Delta_sew,1^(E,X)
 =Pi_(bE;cX)[dot Gamma_b,1 D_1 Gamma_c,1
                           +Gamma_b,1 D_1 dot Gamma_c,1].
                                                               (JR12)
```

The dot D terms cancel in THIS comparison because D_n was kept on
both sides. Freezing D_n as well would omit its separate derivative.
Scalar reference/centering responses and normalization use NQ1--4;
JR12 is the row contribution, not a replacement for those responses.

**Adverse check on the proposed obstruction.** The locally archived
[primary paper](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
(4.42)--(4.44), continues the ordered contour first and then takes
alpha->1. It is not a derivative of T2 with respect to alpha. At a
faithful finite canonical cutoff, a smooth O(alpha-1) change of Gamma
vanishes on a continued contour with bounded length and bounded
matrix integrands. Therefore JR11 or JR12 alone does NOT establish
an additional term in that particular T2 limit. A shrinking positive
excess interval also cannot be substituted for the continued real
trunk. Conversely a continuum failure of uniformity cannot be
asserted merely because the finite matrix operation is bounded.

This distinction is essential: the positive-cut resolvent derivative
and the primary modular-correlator continuation must be shown to
represent the same labelled functional before an n derivative is
assigned to a particular T2 integrand. Gamma_n dependence is a real
sewing difference; its contribution to THIS limit is not proved by
its existence. The concrete finite placement distinction below
survives this adverse check.

## 8. Actual E/fold placement: the surviving finite distinction

Use the original finite ordered word, with independent regular-spine,
excess-spine and b/c preparation tags R,X,P_b,P_c, as in OW15--19.
At the common free product reference the continued word has the
mixed derivative

```text
delta_Ecomplete delta_X F
 =Tr[delta_Ecomplete(rho_R B_b) delta_X alpha_s^X(Q_c)],
delta_X alpha_s^X(Q_c)|0
 =i integral_0^s dlambda [V(lambda),alpha_s^0(Q_c)],
V(lambda)=sum_A h_A(lambda) v_phi^A(lambda),
Tr_phi[rho_phi delta_X alpha_s^X(Q_c)]
 =i sum_A integral_0^s dlambda h_A(lambda)
                         <[v_phi^A(lambda),alpha_s^0(Q_c)]>_phi.
                                                               (JR13)
```

Here v_phi is the original canonical half-stress Hamiltonian vertex,
with its fixed Wick/Legendre sign; h commutes with the free scalar
algebra. The last line specifies the paired c,c scalar closure in
this first response. No new scalar flavour or cross-pair source has
been used. Combined with the b,b cap closure and the free contour
metric contraction, this gives precisely the bare real-trunk row

```text
T_(Ecomplete,Xspine),s
 =-(1/4) integral_E dU integral_0^s dV
                  K_full,b(U) D_W(U,V) K_C,c(V;s),
K_C,c(V;s)=i<[T_phi(V),alpha_s^0(Q_c)]>_phi.
                                                               (JR14)
```

This is the original LC1/OW20 normalization, including both normal
rows on the completed b cap and the existing fold sign. It is a
finite action/contour reduction in an ADMITTED independent free cut
algebra. Reconstructing D_W and the source from the physical charged
and constrained canonical variables remains necessary in gravity.

The trace used in JR13 is not the same operation as first building
the static marginal source Y_c in JR6 and then flowing it with the
free H_g. The former differentiates the interacting REAL evolution
while holding the c preparation tag fixed; it produces the scalar
commutator integral with endpoints 0 and s. The latter has already
closed a complete scalar preparation circle and produces the
Euclidean completed row integrated in Y_c. Its free g modular flow
does not by itself insert the original h:T vertex on that real trunk.
One must derive the required contour conversion of that row; an
orthogonal-projection identity cannot do it.

There is an exact slot-level test: JR13 vanishes at s=0 for all
sources with P_c held fixed. The derivative of the full c preparation
does not have this kinematic property. More explicitly, for the
original half relative angle d and both normal rows,

```text
delta_Pc Q_c =
 ([I_d(V),C_+(d)] C_-(-d)
                  +C_+(d)[I_-d(V),C_-(-d)])/sqrt(2)
       + Q_c,1_normal_rows,
I_a(V)=integral_0^a du V(u),
T2_(continued geometric seed),s
   =T_(Ecomplete,Xspine),s+T_(Ecomplete,Pc),s.
                                                               (JR15)
```

The negative interval is oriented. Q_c,1_normal_rows contains the
first-row and second-row derivatives with their actual metric slots.
The second equality is OW19's finite word identity, not a conjectured
extra term. Its scalar closure on c,c and its contraction with the
b,b cap row are still the selected mean topology. Normalization and
the two Q factors are inherited, not reapplied. It is not asserted
that its original integrated value is nonzero. The finite collar
has d>0 on nonzero endpoint measure and has nontrivial normal rows;
the local metric-independent d=0 simplification is unavailable.

Thus the correct finite reduction EXISTS as JR4, JR13--15 with all
origin tags. The marginal Y_b/Y_c construction supplies a quantum
one-metric source contribution, but it has not supplied the isomorphism
between that static marginal coefficient and the independently tagged
X-spine coefficient. Discarding P_c or moving it to X would change
the target. The reverse bX;cE attachment remains separately labelled.

The distinction can be made spectral without any auxiliary oscillator
control. Take energy matrix elements of the ACTUAL free scalar
Hamiltonian H_phi and the admitted H_g. Set Delta_phi=E_i-E_j,
Delta_g=e_mu-e_nu and let Q_c be the original ordered two-endpoint
integrand, including its 1/sqrt(2), before its prescribed integration.
Then the scalar factor in JR13 is exactly

```text
<[v_phi^A(t),alpha_s^0(Q_c)]>_phi
 =sum_(i,j)(p_i-p_j) (v_phi^A)_ij (Q_c)_ji
                                      exp[i(t-s)Delta_phi].
                                                               (JR15a)
```

For a fixed metric matrix element, performing the REAL trunk integral
therefore gives

```text
(Tr_phi rho_phi delta_X alpha_s^X(Q_c))_(mu,nu)
 =sum_(A,i,j)(p_i-p_j) (v_phi^A)_ij (Q_c)_ji (h_A)_(mu,nu)
       [exp(is Delta_g)-exp(-is Delta_phi)]/(Delta_g+Delta_phi).
                                                               (JR15b)
```

At Delta_g+Delta_phi=0 the quotient is i s exp(-is Delta_phi).
No resonance is discarded. This is a source-labelled c,c closure
with ONE original real-trunk vertex; its contraction with the b,b
cap response is JR14. It exhibits the sum of scalar and gravitational
energies in the actual channel. A fixed marginal operator evolved
only by H_g has exp(is Delta_g) multiplying its fixed matrix element;
it does not itself have the second exponential in JR15b. Preparation,
reference and modular integrations can reorganize or cancel these
terms, so this is not a claim of a nonzero integrated discrepancy.
It is an explicit equation that any claimed replacement must satisfy,
with the original tags, instead of invoking scalar tensor invariance.
The angular midpoint shift and both endpoint densities are applied
to Q_c as prescribed; neither is collapsed to a point insertion.

## 9. Physical charged variables and the constraint part of h

The physical g in a positive right density cannot consist of six
unconstrained harmonic tensor components. In AdS3 the charged outer
modes are retained; proper gauge and the initial Einstein constraints
are reduced with the original EH/GHY polarization and area/boost
joint. The right projection of the matter current remains j_R=1_r j,
including its surface Hodge contacts. RT is a transmitting cut, not
a new reflecting boundary. No boundary algebra or edge state is
selected by hand here; the original boundary replica fixes the
question, as RS5--10 describe.

In particular the reconstructed metric operator is not necessarily
just a free charged operator. Schematically on the actual initial
York slice it contains the already derived particular pieces

```text
q=q_TT+2 kappa G0 rho_M gamma,
k=k_TT-kappa L G1 j_R,
h_reconstructed = h_charged + h_constraint[matter]
                             + sourced evolution / interface terms.
                                                               (JR16)
```

The last line is a decomposition of the SAME constrained system,
not additional dynamical oscillators. A source-induced expectation
of the matter-dependent operator can be order kappa independently
of a free charged one-particle displacement. The cap rho_M is not
the vanishing homogeneous modular rho_0. The RT cross pairing,
shift traction, lapse/conformal faces and action joint stay in its
canonical reconstruction; the earlier canonical review derives them.

Consequently even a valid coherent charged marginal does not by
itself equal the full sourced mean metric in primary (4.55), nor
erase the stress-volume term in (4.68). The original I/GI packet
and initial-domain results concern the admitted charged contribution.
They do not prove the constraint/particular/interface contribution
to the same labelled source pairing vanishes. Replacing D_C in JR4
by a physical charged covariance requires the original eliminated
source correction and the residual constraint contraction, with
their E/X tags, as in the canonical and replica reviews.

## 10. Cut-basis transport: a concrete contact ledger

The [assembled metric-domain review](holographic_bulk_assembled_metric_domain_review_20261025.md)
MD6--8 identifies a local fixed-canonical-basis obstruction. Its n
is a UNIT SPATIAL MOMENTUM direction, not the Cauchy normal. In a
local orthonormal chart the scalar vacuum precision is
A_gamma(x,p)=sqrt(det gamma) sqrt(gamma^ij p_i p_j); its pair-ket
response is (h_ij n_i n_j-tr h)/8, with MD7's convention of no extra
1/2 in front of the two-creation integral. This order-zero symbol
is not controlled by the smooth finite-band charged coefficient.

There is an explicit candidate cancellation for a spatial pullback,
but it carries additional canonical data. For F(x)=x+zeta(x),
gamma=F^*delta and J=det DF,

```text
A_F(x,p)=J |DF^(-T)p|,
delta log A_F=div zeta-n_i (partial_i zeta_j)n_j
             =(tr h-h_ij n_i n_j)/2,
h_ij=partial_i zeta_j+partial_j zeta_i.
                                                               (JR17)
```

The action precision and the field pullback have the SAME principal
symbol. Expressing the pulled-back state in the correspondingly
transported canonical field basis removes this symbol. A full
spacetime gauge vector also transports the embedding/normal data;
JR17 alone does not prove its subprincipal or boundary cancellation.
Nor does it prove existence of a differentiable unitary on one
continuum scalar Fock representation. It is a finite/local symbol
check to be assembled before the UV limit, not a cure by assumption.

To make the omitted quantum contact explicit, work at the common
finite canonical cutoff and choose the convention

```text
U(a)=exp(i a K),    K=q_g C_zeta,
U p_g U^dagger=p_g-a C_zeta,     [q_g,p_g]=i,
tilde rho=U^dagger rho U,  tilde X=U^dagger X U,
tilde rho_A=rho_A-i[K,rho0],
tilde X_A=X_A-i[K,X0].
                                                               (JR18)
```

Here q_g is a canonical amplitude of an ORIGINAL charged mode and
C_zeta is the scalar generator of its specified coordinate pullback;
the normalization and kappa reside in that mode/vector. For example
the spatial part is the symmetrized integral of pi_phi zeta^i D_i phi.
There is no new gravitational oscillator. The inverse conjugation
U^dagger p_g U instead gives p_g+a C_zeta. These signs fix which
basis identification is used; they must not be mixed.

For two directions the transported mixed jets include
-i[K_A,rho_B]-i[K_B,rho_A] and
-([K_A,[K_B,rho0]]+[K_B,[K_A,rho0]])/2, plus the mixed generator
term if the actual identification has one. The same formula holds
with rho replaced by X. These are cut-basis contacts in NQ2--4/MR1,
not optional vacuum subtractions. If the chosen fixed-space insertion
map already includes this connection, it is counted there once, not
added again as a second geodesic/source variation. Transforming the canonical action
also shifts the charged momentum as in JR18: its Hamiltonian and
canonical one-form produce the corresponding momentum-matter cross
term and quadratic contact. Dropping them while transporting only
the scalar precision is not a canonical transformation of the
joint system.

Even the marginal projection changes under this identification. For
X0=X_phi tensor rho_g, finite trace cyclicity gives the exact shift

```text
Tr_phi(tilde X_A-X_A)
 =-i Tr_phi(C_zeta X_phi) [q_g,rho_g].
                                                               (JR19)
```

Its scalar coefficient closes the two ORIGINAL source legs onto
the quadratic canonical generator. It can therefore have the same
paired source topology. This is not a change of physical joint BKM:
conjugating both rho and X leaves that form invariant. It shows why
the numerical value of a chosen marginal contribution cannot be
identified independently of the original cut-basis map. In the full
joint expression the changes of all response and resolvent terms
cancel as required by that invariance.

On r the generator is not the unconstrained scalar bulk integral
alone. Normal displacement uses the original matter Hamiltonian
constraint; spatial displacement uses its momentum constraint. Their
integration by parts carries the RT flux, and the moving embedding
and frame/joint complete the differentiable generator on the same
extended sewing space. The charged representative's gauge change
can be proper at AdS and nonzero at RT. The initial cross term
-integral_RT m_i(q_1^ij w_2j-q_2^ij w_1j), the canonical shift face,
and the area/boost joint found in the canonical review are retained
pieces of that transformation, not evidence that it acts trivially
on the right cut. A proposed U must implement this SAME sewing and
the original boundary-anchored algebra; it cannot be chosen freely
to improve a norm.

Thus the feasibility ledger is specific: (i) match JR17 including
the actual normal deformation; (ii) include JR18's state/source jets
and charged momentum contacts; (iii) match their RT/embedding/frame
generator to the original EH/GHY/joint sewing; (iv) prove the remaining
subprincipal and endpoint responses have the required joint form
domain. A classical metric average has no charged conjugate momentum
and misses precisely the second step. A local pure-gauge observation
alone supplies none of the other three. This review does not declare
the fixed-basis UV test to be an uncancellable physical divergence.

## 11. Disposition and exact remaining obligation

Accept the parent NQ1--14 identities under their explicit finite,
physical-product and fixed-space hypotheses. The source minus sign,
normalization jets, spectral sum ell_phi+ell_g, right normalization
of the response vector, marginal orthogonality and factor two in
NQ12 all check. NQ14 follows by conjugating each resolvent before
cyclically taking the trace; it agrees with the contact ledger above.
In particular NQ10 is not a statement that the interacting physical
right algebra already factorizes.

The actual selected mean graph has an action-correct finite influence
representation, JR3--5, and a faithful real-trunk/preparation split,
JR13--15. This is a constructive alternative to averaging scalar
BKM forms. Its positive gravitational marginal has the exact quantum
weight JR7, conditional on an admitted product cut. Neither this
weight nor a scalar-sewing derivative alone proves a nonzero extra
T2 contribution. The primary T2 limit must be distinguished from a
replica entropy derivative.

The unproved identification is concrete: transport the full normalized
joint response, with the scalar cut still cyclically sewn, through
the positive resolvent/replica continuation; extract bE;cX with its
separate P_c piece; and match the reconstructed physical charged,
constraint and RT operators in that SAME cut algebra. JR8--12 list
the spectral/loop terms a proposed reduction must account for;
JR13--16 specify the origin labels and sourced metric pieces. They
may cancel in the complete original coefficient, but are not removed
by free tensor invariance, marginal orthogonality or absence of local
propagating Einstein gravitons.

No standalone out-of-strip midpoint operator or unproved continuum
topology projection has been used. The existing scalar BKM bound
does not bound the new joint jets, nor justify exchanging their
metric contraction and regulator/replica limits. The review claims
no integrated original-source residual, physical cut identity,
full joint entropy evaluation or novelty.

## 12. Input receipt and verification

The following input versions were read, independently checked within
the scope stated above, and left unchanged. The parent candidate and
the parallel domain review were still active; these hashes identify
the versions reviewed, not a freeze imposed on their owners.

| Input | SHA256 |
|---|---|
| [Normalized quantum response, NQ1--14](holographic_bulk_normalized_quantum_response_20261025.md) | `814f84b4fcc6454aea53098e049b7e4193290478a9e0481ccc690114ce915c55` |
| [Mixed resolvent response, MR1--2](holographic_bulk_mixed_resolvent_response_20261025.md) | `ab1aeafdfb66e44c17a7584f3ce26aef0df4ab16f60768430f6a4f99290edc86` |
| [Ordered replica word](holographic_bulk_ordered_replica_word_review_20261025.md) | `e7678ca07d8e5b57b7b117a2da9697b828556af469f6f12842a8390f8ed1091d` |
| [Ordering channel correction](holographic_bulk_ordering_channel_correction_review_20261025.md) | `e53bac63ab09aedcc6ebd8a26180ccdc7bbb8cb19d9e68cc77f75292d5c01d14` |
| [Assembled metric-domain review, provisional through MD8](holographic_bulk_assembled_metric_domain_review_20261025.md) | `3a226053955066bcb3c67662088d7652041a548457eb773c16d4abbfcf9475cc` |
| [Canonical constraint reduction](holographic_bulk_canonical_constraint_reduction_review_20261025.md) | `93e4418d0b25c4a5a9511a4c79d74fd2661e01ee17a903a4f79168f63dfaceb4` |

The actual source/vertex convention and replica sewing were read in
the [original modular assignment](holographic_bulk_original_modular_assignment_review_20261025.md),
[labelled contour review](holographic_bulk_labelled_contour_reduction_review_20261025.md)
and [right sewing review](holographic_bulk_replica_right_sewing_review_20261025.md).
The local primary was checked directly at (4.40)--(4.46), (4.55)
and (4.68). No external lookup or old script/test replay was needed.

A tiny in-memory exact symbolic check verified JR15b's first-order
Duhamel equation, zero-time value and removable resonance; JR17's
linear pullback precision symbol; and JR8's repeated J2/J3/J4 limits.
It wrote no script or data artifact and evaluated no original-source
number. The finite trace, conditional-cumulant and canonical
commutator identities were checked algebraically in this review.
These checks do not establish the missing physical joint domain.

Status: complete within the interval's bounded assignment. The only
written artifact is this review; earlier frozen files remain unchanged.
