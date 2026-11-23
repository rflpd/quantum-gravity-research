# Positive cut response and original labelled exchange

2026-10-25, interval 12. Only this new review is owned. No source or
state substitution, numerical campaign, agent, or frozen-file edit.
Core saved provisionally, then completed. The parent owns the generic
normalized density jets; this review constructs their actual ordered
insertions and the source-coloured positive-replica map.

**Result.** PC1--4 give the original positive interaction/source words.
PC7--9 give the labelled asymmetric logarithmic response. PC11a--d
prove that it is the finite tangent limit of the NORMALIZED CONNECTED
replica seed, including its partition and centering corrections.
PC12--14 give the exact positive-word cancellation underlying OW19;
the real-spine/preparation pieces still lack separate continuum
bounds. NQ1--4 pass the scoped sign/centering check in section 7.

## 1. Inputs and meaning of positive transfer

Use the original interval a=tan(pi/8), scalar m^2=-3/4, radial R=.4,
epsilon=.04, heat width ell=.16, capped ket and its reflected bra,
same-centre source squares, and fixed C0. The angular endpoint density
is the existing

```text
dnu_b=dvol sqrt(2pi) z^(5/2)(-w'(z)) f_b(x,y),
Q_b=(O_b^2-C0_bb)/sqrt(2).
```

The two factors of each source use the SAME b or SAME c. Integrate
dnu_b(1)dnu_b(2)dnu_c(3)dnu_c(4) before taking an unproved separated
endpoint limit, and integrate the original dJ(b)dJ(c) and reflected
banks once. No Rindler-local substitute is made.

Inputs: [OW1--23](holographic_bulk_ordered_replica_word_review_20261025.md),
[OD2 and OD8--20](holographic_bulk_ordered_replica_domain_review_20261025.md),
[NQ1--4](holographic_bulk_normalized_quantum_response_20261025.md), and
the original [ordered geodesic rows](holographic_bulk_ordered_geodesic_row_review_20261025.md).
The primary remains [2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
section 4.1, (4.39)--(4.46), and appendix E.

Assume an admitted faithful finite JOINT metric/scalar cut realization,
with its original action and sewing; H acts on that joint space.
It is not a scalar Hamiltonian conditioned on one classical metric.
At perturbative order write H=H_free+e V+..., with the same quantum
metric in V and in the source's normal rows. The canonical matter
vertex is V_m=-1/2 int N sqrt(gamma) h:T, together with the original
constraint/boundary terms. Euclidean action derivatives use their own
fixed Wick dictionary. No positive state is inferred from an indefinite
unreduced gauge covariance.

Positive transfer means exp(-l H) with l>=0. It does NOT mean that an
individual source insertion, ket cut matrix, or derivative is positive.
All finite identities below are conditional on that common realization;
the actual continuum physical gravitational domain is not supplied here.

## 2. Actual positive source sheet and its interaction words

Put B=2pi, U(t)=exp(-tH), rho=U(B)/Z. For an actual endpoint pair
theta_+>=theta_- on one source sheet, define the UNNORMALIZED word

```text
W_c=U(B-theta_+) Phi_+ U(theta_+-theta_-) Phi_- U(theta_-),
A_c=(int dnu_c(+)dnu_c(-) W_c/Z-C0_cc rho)/sqrt(2),
X_c=A_c-rho Tr A_c.                                    (PC1)
```

The max/min notation includes both triangles in the full original
endpoint integral; there is no additional factor two. Source reflection
reverses the endpoint order. The initial/final angular gaps are positive
by the original cap gap; the middle gap can vanish and retains its
contact prescription. Every source term in PC1 has nonnegative
propagation lengths. OD9b forbids replacing it in the continuum by
a separately acting midpoint product; no such replacement is used.

For 0<t<B let W_c[V;t] be the word obtained by inserting the actual
joint vertex V on this sheet. The three possibilities are explicitly

```text
t>theta_+:
 U(B-t) V U(t-theta_+) Phi_+ U(theta_+-theta_-) Phi_- U(theta_-),
theta_-<t<theta_+:
 U(B-theta_+) Phi_+ U(theta_+-t) V U(t-theta_-) Phi_- U(theta_-),
t<theta_-:
 U(B-theta_+) Phi_+ U(theta_+-theta_-) Phi_- U(theta_--t) V U(t).
                                                               (PC2)
```

The unnormalized interaction derivative is
-int_0^B dt W_c[V;t]. The minus is the derivative of exp(-lH),
not a second Wick/action minus. Normalization and centering are NQ2,
applied after this word and its original row derivatives are formed.

For two independent vertices V_A,V_D the mixed derivative consists
of all twelve ordered words preserving the two endpoint labels:

```text
int_0^B dt int_0^t du
 [W_c[V_A at t,V_D at u]+W_c[V_D at t,V_A at u]]
                  -int_0^B dt W_c[W_AD;t].             (PC3)
```

The notation means the positive geometric order of all four slots,
not moving Q_c as a block. The twelve domains are six words with
both vertices in one of the three PC2 gaps (two vertex orders per
gap), and six with vertices in distinct gaps (three pairs of gaps,
two assignments of A,D). W_AD is the genuine mixed Hamiltonian
derivative when present. Equality surfaces use the original regulator.

Both original row derivatives must be added. To make their content
concrete, in the original Poincare labels p=(r,X), p0=(s,X),
dmu_c=sqrt(2pi)(-w'(r))f_c(X) dr d2X/sqrt(r), the first row is

```text
delta O_c[h]=-int dmu_c(p) int_0^r ds {
 (r s/2) h_zz(p0) partial_r phi(p)
 +s^2 h_zi(p0) partial_i phi(p)
 -s(r^2-s^2)/4 partial_i h_zz(p0) partial_i phi(p) },
delta Q_c=(delta O_c O_c+O_c delta O_c)/sqrt(2).         (PC4)
```

The metric slot is at p0, not at the scalar endpoint. Its actual
angular position is sorted together with both scalar endpoints on
the SAME positive sheet, using G5--G11. For a ket row its angle is
above that of its varied endpoint; for a bra it is below. Each bank
has the three allowed orders listed there. Its entire path remains
away from the initial angular cut. This gives positive three-slot
words, not a single instantaneous Q derivative.

Mixed responses include PC3, one PC2 insertion into either PC4 row,
both first rows, and the true second normal/embedding row. Moving
ordering surfaces retain their commutator/contact term. The fixed
C0 has zero direct row derivative, while its density/normalization
terms remain until NQ1--2 combine them. Thus PC1--4 realize NQ3's
multilinear C[Q V] and C[Q V_A V_D] without a bare midpoint operator.

## 3. Positive integer replicas with explicit b,b;c,c attachments

For n>=2 let j,k>=0, j+k=n-2. A source-coloured pair term is

```text
P_nj(b,c)=Tr[ rho^k X_c rho^j X_b ].                   (PC5)
```

Choose the rightmost b sheet as angular [0,B]. There are j ordinary
positive sheets, then the c sheet [(j+1)B,(j+2)B], followed by k
ordinary sheets. This is exactly n positive sheets. Both c endpoints
and both of its rows stay on its source sheet. Centering replaces
a marked sheet by a scalar multiple of rho, not by an inverse rho.

For the four-field term before the centering subtractions, the global
angles are

```text
eta_+,eta_- on b sheet;
zeta=(j+1)B+m_c,  m_c=(theta_c,+ + theta_c,-)/2;
c endpoints zeta+d_c,zeta-d_c;
total circumference beta=nB.                          (PC6)
```

All five OW2 transfer lengths are nonnegative here. Thus this is an
actual positive seed of OW12, with R=[0,B] and X=[B,nB]. Attach
vertex labels BEFORE differentiating or contracting:
Pi_(bR;cX) keeps the two b scalar lines on the R vertex and the two
c lines on the X vertex. This is the selected mean channel.

An interaction is NOT attached to b merely because it lies on b's
source sheet. Free scalar contractions can connect across sheets.
One must insert vertices on every sheet, keep their sheet/angle,
and only then project their external attachments. Reversing the
attachments gives T3, not a second T2. The metric line is the quantum
covariance on this joint ordered replica contour, including its
sewing; it is not a classical covariance assigned after reordering.

There are three explicit positive-word classes:

* A vertex on a marked sheet uses one of PC2's three orders, or a
  genuine normal-row word PC4.
* A vertex on a blank sheet splits U(B) into U(B-t)V U(t).
* Two vertices on any sheets retain their cyclic sheet order;
  if they share a marked sheet use PC3, and if they share a blank
  sheet use its two ordered Dyson terms. Source-row/contact variants
  retain the same inherited sheet labels.

These classes generate the positive replica derivatives completely.
They do not license deleting blank-sheet responses when continuing
n: those become the logarithmic resolvent's reference-density response.
When one vertex lies on each marked sheet, PC2 gives nine strict
bulk-vertex ordering cells (three on b times three on c), before
normal-row variants are added. An X vertex on an intervening blank
sheet is an additional class, not a reason to replace c by a local
midpoint insertion.

## 4. A source-coloured resolvent map with independent region tags

There is an exact finite map that retains the original R/X allocation.
Give the single marked b sheet a parameter e_R and ALL excess sheets
a parameter e_X. Write rho_R(e_R),X_b^R(e_R) and
rho_X(e_X),X_c^X(e_X).
Each is obtained by the positive cut and normalized source of PC1
and NQ1--4. At e_R=e_X they are the original same joint family. Then

```text
P_nj(e_R,e_X)=Tr[ rho_X^k X_c^X rho_X^j X_b^R ],
sum_(j=0)^(n-2) P_nj
 =Tr[ X_b^R D(rho_X^(n-1))[X_c^X] ].                  (PC7)
```

D denotes the Frechet derivative of the displayed matrix function.
Proof: D(rho^m)[X]=sum_(j=0)^(m-1) rho^(m-1-j) X rho^j,
and use cyclicity once. This is an ordered, noncommutative identity;
it does not identify rho_R and rho_X before extracting their tags.
The cyclic multiplicity n in the full replica Hessian is external
to PC7, as in OD10. The parent retains its reference/curvature weights.

For r=n-1 in (0,1), the positive Stieltjes continuation gives

```text
sum_j P_(1+r),j
 := sin(pi r)/pi int_0^infinity dv v^r
                      Tr[X_b^R R_X(v) X_c^X R_X(v)],
R_X(v)=(rho_X+v)^-1.                                   (PC8)
```

This continues the divided difference in PC7; it is not a literal
fractional number of source sheets. The finite r->0 limit after
division by r is Tr[X_b^R L_rhoX[X_c^X]]. Thus the full c-region
response includes the source and the reference on the excess side.

For the MIXED e_R,e_X coefficient define at the common reference
B_b=partial_R X_b^R, C_c=partial_X X_c^X,
Z_X=partial_X rho_X, and R_v=(rho+v)^-1. Direct differentiation of
PC8's integrand gives the specific labelled expression

```text
I_RX(v)=Tr[ B_b R_v C_c R_v
          -B_b R_v Z_X R_v X_c R_v
          -B_b R_v X_c R_v Z_X R_v ].                  (PC9)
```

Here B_b,C_c are source derivatives, not new source operators.
PC9 is a SPECIAL asymmetric sheet-labelled coefficient, not a
replacement for the parent's full mixed identity MR1. Its first
term comes from the two marked-sheet responses. The other two are
the two possible orders of the reference-density response generated
by the excess sheets. Dropping them would not be the same positive
replica coefficient. All entries retain centering, rows, contacts,
and the original action/basis prescription through NQ1--4.

## 5. Exact map to OW19, retaining the reference factor

There are two normalizations which must not be conflated. At the
integer seed, the four-field term in PC5 satisfies

```text
P_nj^(four fields)=(Z_n/Z^n) F_cb(nB,(j+1)B+m_c)
                 =(Tr rho^n) F_cb(nB,(j+1)B+m_c).       (PC10)
```

Here F_cb is OW2 with its 1/2 from the two quadratic sources; PC10
is simply equality of the SAME positive five-gap word. The c midpoint
m_c and its two actual angles remain inside the original source
integrals. Centering adds zero-/one-source-sheet terms to PC10,
with the ORIGINAL single-sheet expectation values, not expectations
recomputed in the nB thermal state.

With independent region couplings the corresponding prefactor is

```text
N_n(R,X)=Tr[exp(-(n-1)B H_X)exp(-B H_R)]
                               /(Z_R Z_X^(n-1)),
P_nj^(four fields)=N_n(R,X) F_G(R,X).                   (PC11)
```

Its derivatives and the centering terms belong to the original
replica coefficient. They are not additional exchange diagrams to
append after differentiation of the normalized positive construction.
The parent retains their generic entropy/reference bookkeeping.
Discarding N_n or replacing single-sheet centering by n-sheet
centering would invalidate a purported map even at finite regulator.

### Normalized seed versus the asymmetric resolvent: exact comparison

This difference can be resolved explicitly, rather than left as a
choice of bookkeeper. Let A_b^R,A_c^X be the normalized but UNcentred
positive source sheets in PC1 (including the original fixed C0), and
mu_b=Tr A_b^R, mu_c=Tr A_c^X. Set

```text
N_n=Tr[rho_X^(n-1) rho_R],
U_b,n=Tr[rho_X^(n-1) X_b^R],
U_c,nj=Tr[rho_X^k X_c^X rho_X^j rho_R],
Y_nj=Tr[rho_X^k A_c^X rho_X^j A_b^R].                 (PC11a)
```

Expansion of A_b=X_b+mu_b rho_R and A_c=X_c+mu_c rho_X gives

```text
Y_nj=P_nj+mu_b U_c,nj+mu_c U_b,n+mu_b mu_c N_n,
F_G,source=Y_nj/N_n,
F_G,connected=P_nj/N_n-U_b,n U_c,nj/N_n^2.             (PC11b)
```

The last line subtracts the product of the two ONE-POINT functions
in the same normalized n-sheet seed. It is the mixed source
derivative of its log generating functional. The single-sheet
mu_b,mu_c cancel exactly there; their derivatives must still be
included if working with the unconnected middle line. This is the
precise connected-source correction missing from an identification
of P_nj alone with the normalized OW12 seed.

At fixed n the actual connected mixed region coefficient is
partial_R partial_X of the LAST line, including the derivatives of
N_n,U_b,n,U_c,nj. They are not zero at a generic integer replica.
The raw OW12 correlator instead uses the middle line with all its
mu derivatives. The two prescriptions are not silently equated.

There is, however, an exact tangent-limit result for the connected
seed, including its independent region tags. Sum c's allowed sheet
positions and put r=n-1. Define their divided-difference continuation

```text
P(r)=Tr[X_b^R D(rho_X^r)[X_c^X]],
U_c(r)=Tr[rho_R D(rho_X^r)[X_c^X]],
U_b(r)=Tr[rho_X^r X_b^R],
N(r)=Tr[rho_X^r rho_R],
G_conn(r)=P(r)/N(r)-U_b(r) U_c(r)/N(r)^2.              (PC11c)
```

At integer n this is exactly the sum of PC11b over j. At finite
faithful dimension, use rho_X^r=1+r log rho_X+O(r^2) and
D(rho_X^r)=r Dlog(rho_X)+O(r^2). Since Tr X_b^R=0 and
Tr rho_R=1 for ALL nearby independent parameters,

```text
P(r)=r Tr[X_b^R L_rhoX[X_c^X]]+O(r^2),
U_b(r)=O(r), U_c(r)=O(r), N(r)=1+O(r),
G_conn(r)-P(r)=O(r^2),
lim_(r->0) (1/r) partial_R partial_X G_conn(r)
 =partial_R partial_X Tr[X_b^R L_rhoX[X_c^X]]
 =int_0^infinity dv I_RX(v).                           (PC11d)
```

The O(r^2) statement holds with these parameter derivatives locally
at finite cutoff. The cyclic prefactor n tends to one and leaves
this tangent limit unchanged. Thus PC9 is not merely one arbitrary
off-diagonal continuation: it is the finite tangent coefficient of
the normalized CONNECTED positive replica seed with the specified
R/X labels and original source insertions. No source/reference
normalization term was discarded to reach it.

PC11d concerns the complete joint REGION coefficient. A selected
same-pair Wick projection must be made on its full labelled diagram
sum, with the corresponding normalization/contact partners retained.
The trace identity is not a theorem that this projection is bounded
in the continuum, or that a bare Gamma_b D Gamma_c formula may
replace the three terms of PC9.

This proof does NOT transfer the O(r^2) remainder uniformly through
the actual continuum cutoff. Nor does a bounded continuation of the
full connected quantity automatically bound a selected Wick topology
or its two OW19 summands. Those are the remaining limits below.

After these factors are retained, PC7--9 give a constructive finite
route from the original positive-sheet pair to its logarithmic
response. At finite regulator the same ordered source/replica
identities used in OW12--19 apply INSIDE this complete coefficient.
The geometric X tag includes BOTH the midpoint spine and the
original c preparation. No bare Q0 has to be applied to a reference
vector, nor does it define any of PC1--11.

The precise reason an individual positive vertex cannot simply be
named "spine" or "preparation" is visible on ONE c sheet. Write
theta_+=m+d_c and theta_-=m-d_c. Suppress unchanged thermal end
factors and the common 1/sqrt(2). Let W_ord(t) be PC2's positive word,
and W_sp(t) the word obtained by placing the vertex before or after
the WHOLE composite according to whether t>m or t<m. These are only
finite complete-word comparison symbols; W_sp is not separately
asserted to be a continuum operator. Their orders are

| Vertex angle | Positive word W_ord | Spine-ordered word W_sp |
|---|---|---|
| t>theta_+ | V Phi_+ Phi_- | V Phi_+ Phi_- |
| m<t<theta_+ | Phi_+ V Phi_- | V Phi_+ Phi_- |
| theta_-<t<m | Phi_+ V Phi_- | Phi_+ Phi_- V |
| t<theta_- | Phi_+ Phi_- V | Phi_+ Phi_- V |
                                                               (PC12)

Each symbol carries its ACTUAL time-labelled transfer factors. In
the second row, W_sp has the negative interval t-theta_+; in the
third it has theta_--t. These are precisely the intervals hidden
by treating the extended source as an instantaneous midpoint.

For the UNNORMALIZED source coefficient, the exact finite split is

```text
delta_full W_c =-int_0^B dt W_ord(t)+normal rows,
delta_sp   W_c =-int_0^B dt W_sp(t),
delta_Pc   W_c = int_(theta_-)^(theta_+) dt
                          [W_sp(t)-W_ord(t)]+normal rows,
delta_full W_c=delta_sp W_c+delta_Pc W_c.               (PC13)
```

Outside the middle interval W_sp=W_ord. The two internal pieces
are [V,Phi_+]Phi_- on m<t<theta_+, and
Phi_+[Phi_-,V] on theta_-<t<m, with their unchanged spectators and
thermal end factors. The second is the negative orientation of
the lower imaginary branch in OW18. Thus the signs in PC13 are
fixed by the original positive Dyson derivative, not inferred from
a guessed delta-function continuation.

Normalization/centering preserve this linear identity. Under the
independent tags of OW16 the reference density changes in the
spine direction and is held fixed in P_c. Define X_c,P as the
normalized/centred PC13 preparation variation at finite regulator.
It is a coefficient inside the cut map, not a new source operator.
Then the corresponding resolvent split is explicitly

```text
I_P(v)=Tr[B_b R_v X_c,P R_v],
I_sp(v)=Tr[B_b R_v (C_c-X_c,P) R_v]
       -Tr[B_b R_v Z_X R_v X_c R_v]
       -Tr[B_b R_v X_c R_v Z_X R_v],
I_RX(v)=I_sp(v)+I_P(v).                                (PC14)
```

This is the positive-cut origin of OW19. In the finite modular-flow
representation, I_sp yields the real Duhamel trunk, while I_P yields
the two internal imaginary branches and both c rows. The completed b
cap is already in B_b: its original P_bb is not added again. The
identity/centering term in a modular Hamiltonian derivative drops
only when paired with the correctly normalized traceless B_b; it
must not be deleted before establishing that fact.

PC13--14 supply an exact cancellation rule, not individually positive
diagrams for the two terms. The combined quantity PC9 has positive
source-sheet ancestors. A termwise rule assigning all middle-gap
positive vertices to one side of OW19 is incorrect: the difference
is the explicitly ordered commutator in PC13. Keeping only the
geometric middle-gap word loses it. Keeping the spine-ordered word
alone instead requires a weak ordered-domain estimate; OD9b rules
out justifying it by a standalone midpoint operator. It does not
prove that every damped complete word diverges. The finite sum is
well-defined without either separated continuum object.

For clarity the placement ledger supplied by these identities is:

| Original positive-sheet insertion | Contribution after the finite tag map |
|---|---|
| R vertex and completed original b rows | E_complete, already inside B_b |
| c-sheet bulk vertex outside its two endpoint angles | Source part of the spine response |
| c-sheet bulk vertex between its endpoint angles | The paired spine/preparation sum in PC12--13 |
| Direct original c normal/geodesic rows | P_c, with their ordered path slots |
| Bulk vertex on other X sheets | Reference response, including both inverse-density orders in PC9 |
| Normalization, contact, measure or sewing derivative | Its inherited sheet tag; retained before projection |

No single row of this table, by itself, is the whole real trunk.
The finite real-trunk coefficient is the assembled I_sp of PC14.

## 6. Quantum sewing, contacts, and the meaning of the entropy

In a cut kernel representation, each positive sheet has TWO joint
boundary arguments q_+,q_- (matter, admitted metric data, and any
fixed physical interface variables). A replica trace is the cyclic
contraction

```text
int product_l dmu(q_l) product_l Sigma_l(q_(l+1),q_l),
q_n=q_0,                                                (PC15)
```

with the original sewing prescription. Repeated labels denote
integration of the common boundary variable, not setting the two
arguments of each kernel equal. Metric factors in PC2--4 remain
operators on these joint arguments. Their free contraction therefore
has the original contour ordering and commutator, including between
different sheets. The selected b,b;c,c attachment can be extracted
before source integration at finite regulator, but its continuum
projection still requires a bound.

Changing the cut basis or measure produces derivatives in PC15.
They must be included in the effective NQ3 insertions or differentiated
explicitly once. The same holds for boundary/joint action terms,
constraint elimination, and the source-dependent observation rows.
A contact W_AD in PC3 or a mixed geodesic row is not erased by
declaring two bulk half vertices linear. Conversely adding a second
independent interface correction to a trace which already contains
that action-derived sewing would double count. This review assumes,
and does not newly derive, the admitted physical joint prescription.

The entropy of this JOINT quantum cut is not a scalar entropy averaged
over a classical metric history. The latter operation would first
replace the independent metric boundary/contour arguments by one
commuting history and perform the scalar entropy calculation there.
It loses the [h(u),h(v)] part of the ordered interaction response
identified in OC11--12 of the
[channel review](holographic_bulk_ordering_channel_correction_review_20261025.md).
That part can have the selected same-source attachment.

Even when a genuine free reference factorizes, the simplification
X_phi tensor rho_g applies to the zero-interaction tangent only.
Interaction and normal-row jets can carry off-diagonal quantum metric
transitions, so the logarithmic weight is the JOINT one in NQ5--8.
It is not obtained by factoring (rho_phi tensor rho_g+v)^-1 or by
averaging a scalar logarithmic weight over a metric two-point function.
No physical product factorization is asserted here.

Only an independently established classical block-diagonal metric
algebra could justify a classical conditional-entropy decomposition;
even then changes of the block probabilities contribute their own
relative-entropy term. Neither that algebra nor fixed probabilities
follows from a Gaussian metric action. This distinction says which
quantity is being calculated, not that the final selected residual
must be nonzero.

## 7. Independent check of NQ1--4

Accept NQ1--4 in their stated fixed-space, finite JOINT scope.
The checks are local to the actual positive words above:

* Action +lambda Q gives S=-partial_lambda Sigma=C[Q] and
  partial_lambda rho=-X. The minus is consistent with PC1; it is
  not an extra minus on X's definition.
* Differentiating z rho=sigma and z X=S-s rho gives exactly NQ2,
  including -n_A X_B-n_B X_A-n_AB X and all s derivatives.
  Their traces vanish. This is also why arbitrary source identity
  shifts cancel only after consistent normalization/centering.
* PC2 gives -C[T Q V_A]. PC3 has the two vertex orders and the
  minus mixed action insertion. Thus NQ3's source mixed jet has
  +C[T Q V_A V_B], -C[T Q W_AB], and the two negative first-row /
  interaction terms, with NO extra 1/2. The two half-stress factors
  remain those inside V_A,V_B themselves.
* Differentiating the two original endpoint rows gives the four
  terms of NQ4. The middle two are distinct assignments, not two
  copies of a complete preparation row. The actual radial row PC4,
  its second variation, density/embedding transport, and moving
  angular-order contacts must remain in that multilinear map.

The essential qualification in NQ3 is satisfied by PC2--4: C[Q V]
orders the endpoint and metric slots, rather than treating Q as an
instantaneous composite. NQ5--9 are conditional joint-reference
statements, not a physical factorization theorem. No claim that
NQ1--4 or their scalar restriction prove gravitational integrability
is accepted or needed for this algebraic match.

The NQ candidate was unchanged between reads at 15:47 and 15:52 UTC.
The version checked for NQ1--4 is

```text
docs/holographic_bulk_normalized_quantum_response_20261025.md
SHA256 393f3bbb83aa9612c60e1b40f290404fce3f488c780b59f5944fd6f1c924f285
```

This accepts the displayed finite algebra and its actual positive-word
interpretation; it does not certify later edits or the physical
reference/domain assumptions. The conditional-product section was
used only at its stated conditional scope, not as a factorization
claim about the original gravitational right algebra.

## 8. Remaining actual-source limits and final disposition

The assembled expression has a useful exact form. Put, at fixed v,

```text
a=R_v^(1/2) X_c R_v^(1/2),
b=R_v^(1/2) B_b R_v^(1/2),
c=R_v^(1/2) C_c R_v^(1/2),
z=R_v^(1/2) Z_X R_v^(1/2).
I_RX(v)=Tr[b c-b z a-b a z],
|I_RX(v)|<=||b||_HS (||c||_HS+2||z||_op ||a||_HS).    (PC16)
```

This follows by cyclicity and Schatten Holder, without commuting any
operators. It is the relevant specialization of the parent's MR2,
not a new actual-source estimate. Equivalently the full integral is
Tr[B_b delta_X(Dlog(rho)[X_c])], with BOTH reference responses.
The source labels and vertex projection must be retained before any
polarization; replacing the three terms by only the first changes it.

The unproved obligations are now concrete:

1. **Actual joint response domain.** Construct the admitted joint
   positive cut and the source-integrated PC2--4 responses in its
   common approximation. The scalar OS/source graph estimate does
   not bound these quantum-stress/metric-row vectors. The metric
   domain, constraints, basis and interface in the original replica
   prescription must supply the SAME jets used in NQ1--4, without
   replacing them by a scalar covariance in a classical metric.

2. **Labelled resolvent and replica limit.** After retaining the
   original endpoint and centre integrations, prove convergence
   and a locally uniform integrable majorant (or uniform
   integrability with tail control) for the required v^r coefficient,
   0<=r<=r0<1. PC16 is sufficient for the assembled asymmetric
   response if its actual norms obey that bound. For Pi_(bR;cX),
   the projected coefficient needs its own bound or a proved
   continuous projection; the full trace estimate alone does not
   provide it. The O(r^2) normalization/centering remainders in
   PC11d also need uniform control if continuum and r->0 are
   interchanged. At finite regulator these statements are exact.

3. **Separate OW19 terms.** PC9 and the normalized connected seed
   retain the cancellation in PC13. To quote the isolated real
   E/L coefficient, establish separate limits of PC14's I_sp and
   I_P in the declared source/metric test space, or an equivalent
   weak contour identity with the same tags. The established
   standalone Q0 domain failure prevents an endpointwise operator
   proof, but does not prove divergence of either damped weak form.
   No existing scalar BKM bound supplies these two limits.

There is therefore a finite actual-seed coefficient, rather than only
an arbitrary off-diagonal bookkeeper, and an explicit route that never
needs a standalone Q0 as input. The remaining issue is not a free
choice of source, metric history, or edge state: it is the stated
joint labelled convergence and the separation of two cancelling
ordered contributions. The original physical Res_EL and the
source-integrated value of its isolated real-fold term remain
uncomputed. No numerical source campaign or new state was introduced.

## 9. Final NQ14 receipt, 15:57 UTC

Read and accept the added NQ14 within its stated SAME-right-algebra,
finite unitary-basis scope. Indeed R'_v=U R_v U^dagger, so the full
ordered product is U(X R_v X R_v)U^dagger and its trace is unchanged
pointwise in v. Differentiating this complete identity includes the
source, state, inverse-density and mixed basis-connection jets.

This does not identify a charged AdS variation, RT displacement or
changed cut algebra with such a unitary. It removes no RT/interface
term or sourced Noether volume. It supplies no continuum domination
or separate selected-channel bound. The finite-versus-continuum
decision in section 8 is unchanged; PC11d still requires uniform
control of its O(r^2) remainder for an interchanged continuum limit.

Current parent version read:

```text
docs/holographic_bulk_normalized_quantum_response_20261025.md
SHA256 814f84b4fcc6454aea53098e049b7e4193290478a9e0481ccc690114ce915c55
```

This receipt adds the NQ14 check to the scoped NQ1--4 acceptance
above. It is not a new independent audit of NQ5--13. PC1's positive
angle order and PC4's actual geodesic-path placement were checked
against the original source/row prescription: both endpoints and
the whole normal path stay on their original positive sheet; the
middle angular coincidence retains its prescribed contact. Only
this owned review was modified.


