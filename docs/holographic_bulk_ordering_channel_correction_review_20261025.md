# Ordering corrections in the labelled mean exchange channel

2026-10-25, interval 11. Core saved early. Only this new
review is owned. The original scalar, source b,b;c,c, both normal
rows, fixed reference, kappa and E/fold metric-vertex labels remain
unchanged. No numerical campaign or frozen-file edit is made.

**Core conclusion.** At a fixed classical Gaussian metric, exchanging
external fields belonging to different source pairs leaves the product
of the two within-pair covariances unchanged. That argument does NOT
establish the same result for a quantum metric. There is an explicit
order-g^2 interacting scalar commutator with an internal graviton
response which has precisely the a,a|b,b mean-exchange topology, even
when the free cross covariance and all mixed scalar vertices vanish.
The original labelled formula and the mixed E/L coefficient control
are given below. Neither is a claim about the integrated source value.

## 1. The exact word difference and the classical-metric statement

The frozen [labelled contour review](holographic_bulk_labelled_contour_reduction_review_20261025.md),
LC23--26, keeps the winding and order of the two c endpoints. An
adjacent interchange of one c factor B and one b factor O gives

```text
F_ord-F_geom=<L [B,O] R>,
                                                               (OC1)
```

where L,R retain every other factor in its original order. The full
word difference is a sum of such interchanges, with the actual
intermediate words; it is not a sum with all spectators reordered.
OC1 displays the raw field word. The common factor 1/2 for two
normalized quadratic insertions is restored in OC12 and OC14 below.
At a fixed c-number metric history, scalar Wick contractions with
pairing (b1,b2)(c1,c2) depend only on the orders within those pairs.
An interchange between pairs does not change that pairing. It changes
the crossed contractions. This is the valid fixed-background argument.

Its application after quantizing the metric would require the scalar
commutator in OC1 to remain a c-number on the relevant perturbative
coefficient. It does not. Independent metric histories on the ordered
contour, their commutator and the ordered geodesic rows must be kept
before extracting the selected graph.

## 2. A pure-channel Hamiltonian coefficient control

Use two NORMAL MODES of one real scalar, not new physical flavours,
with one metric oscillator as a coefficient control:

```text
H=H0+(g/2)h(q_a^2+q_b^2),
H0=(p_a^2+omega_a^2 q_a^2+p_b^2+omega_b^2 q_b^2
                           +p_h^2+Omega^2 h^2)/2.
                                                               (OC2)
```

The symbol g is a perturbative bookkeeper for this finite algebra;
g^2 has the role of the selected order-kappa exchange. It is not a
change of the original gravitational coupling or source. Free a/b
cross contractions vanish, and there is no h q_a q_b vertex.
Consequently an exchange connecting four external a,a;b,b slots has
only the requested channel.

With q_a^(n)=d_t^n q_a(t)|0, canonical commutators give

```text
[q_a^(n),q_b]=0,                0<=n<=4,
[q_a^(5),q_b]=-i g^2 q_a q_b,
< [q_a(t),q_b] q_a q_b >_0
       =-i g^2 t^5/(480 omega_a omega_b)+O(t^6).
                                                               (OC3)
```

The only p_b term at fifth order is
(g^2/2){q_b,p_b}q_a. Its commutator is -i g^2 q_b q_a.
The coefficient in the last line includes 1/5! and the two vacuum
variances 1/(2omega_a), 1/(2omega_b). Thus it is not a crossed-Wick
effect or a scalar covariance correction on one external line. It
rejects a GENERAL quantum invariance of the mean exchange under
interlacing. It does not compute the original AdS source integral or
assign this control to a particular E/fold placement.

## 3. Source-labelled contour formula

For each actual word W, let C_W be its ordered contour, retaining
negative transfer lengths and winding. At the common finite regulator
let G_W[h] be the conditional scalar inverse, ell_i[h] the original
normal/geodesic row for endpoint i, and D_W the free metric covariance
on that contour. Metric histories on distinct contour branches are
independent until the original sewing identifies their traces.
For either original same-source pair define

```text
Gamma_(ij),W^alpha
 =(1/sqrt(2)) [
       (partial_alpha ell_i) G_W ell_j^T
      +ell_i G_W (partial_alpha ell_j)^T
      -ell_i G_W (partial_alpha K_phi,W) G_W ell_j^T ].
                                                               (OC4)
```

The derivative includes the endpoint density/embedding when those
are encoded in ell. Both original normal rows are present. A fixed
C0 contributes no metric derivative. Vertex indices alpha include
the original branch, location, tensor slots and oriented measures.
For brevity write Gamma_b for Gamma_(b1,b2) and Gamma_c for
Gamma_(c1,c2), retaining the actual endpoints. At the original
finite regulator the selected tree contraction is exactly

```text
T_s^(E,X)[W;b1,b2;c1,c2]
 =sum_(alpha in E,beta in X)
           Gamma_b,W^alpha D_W,alpha beta Gamma_c,W^beta.
                                                               (OC5)
```

The sums include spacetime integration and tensor contraction. The
scalar Wick graph has two b external lines at the first metric
vertex and two c lines at the second. There is no b,c replacement
of either attachment. At a common ordinary Euclidean placement,
Gamma_b=K_full,b/2 with K_full=K_bulk-P_prep. Thus OC5 has the
original 1/4 multiplying K_b D K_c; neither a factor two for
identical scalar lines nor an additional preparation row is needed.
Explicitly its bulk row is S_ab(L_b1,L_b2)/sqrt(2), with
S_ab(F,G)=partial_(a F partial_b)G
-g_ab[(grad F).(grad G)-(3/4)FG]/2 and the actual two endpoint
propagators. OC4 supplies its ordered branch continuation and the
two normal rows; no conserved-source simplification is applied to
an individually windowed row.

For clarity, the placement selector means a coefficient with
independent tags for the two SOURCE-COLOURED vertices:

```text
P_(bE;cX)=[epsilon_(b,E) epsilon_(c,X)].
                                                               (OC6)
```

Tags are assigned to the original contour slots before contour
deformation, field elimination or integration by parts. The reversed
coefficient P_(bX;cE) is T3, not another copy of T2. Spatial inverses
and endpoint rows do not move these tags merely because the resulting
field is evaluated elsewhere. On the continued bare real trunk,
the already fixed attachment is -w_s K_C,12/2 and the cap attachment
is +K_full,b/2, as in LC1. OC5 does not alter that minus sign.

Define three separate row types in OC4:

```text
Gamma_ij=B_ij+N_(i|j)+N_(j|i),
B_ij^alpha=-ell_i G (partial_alpha K_phi)G ell_j^T/sqrt(2),
N_(i|j)^alpha=(partial_alpha ell_i)G ell_j^T/sqrt(2),
N_(j|i)^alpha=ell_i G(partial_alpha ell_j)^T/sqrt(2).
                                                               (OC7)
```

OC5 is the sum over all nine row-type products, with their contour
slots kept separately. This is a ledger, not an assertion that all
nine belong to the bare LC1 real-trunk diagram. For that placement
the cap is completed and the fold interaction row is the original
bulk stress row; direct c normal rows and internal imaginary pieces
retain their own original source placements. A completed source-word
calculation retains them and extracts the declared placement afterward.
No row is erased, and none is reassigned to the trunk by its eventual
location. This distinction is needed when comparing a complete mixed
correlator with the selected interaction contribution.

For the original radial normal observable the row variation used in
OC7 is the already fixed one. In its original Poincare chart,

```text
delta O_b[h]=sqrt(2pi) integral d^2X dz f_b(X) w'(z)
 [xi^z(partial_z psi+psi/(2z))+xi^i partial_i psi],
xi^z(z,X)=(z/2) integral_0^z H_zz(r,X)/r dr,
xi^i(z,X)=integral_0^z [H_zi(r,X)
             -(z^2-r^2)partial_i H_zz(r,X)/(4r)]dr,
psi=phi/sqrt(z),                    H_ab=z^2 h_ab.
                                                               (OC8)
```

It is then transported to its actual ordered contour slot. In
particular a metric insertion on the normal row is at its actual
anchor-path point, not automatically at the scalar endpoint angle.
Its operator promotion is the ordered three-slot transfer of G3 and
G5--G11 in the
[ordered geodesic-row review](holographic_bulk_ordered_geodesic_row_review_20261025.md),
including the inherited functional ordering derivatives and contacts.
OC8 alone is not a license to put every metric insertion beside its
scalar endpoint after another metric row has been inserted.
The row on the first scalar and the row on the second scalar remain
distinct in OC7 even when they combine to -P_bb/2 on a commuting
Euclidean source. The original density, its transport and fixed C0
are unchanged. No new endpoint smear has been introduced.

For any interlaced word W and the geometrically reordered word Wg,
the explicit selected-channel correction is

```text
Delta_s^(E,X)(W,Wg)
 =P_(bE;cX) sum_(a,d in {B,N1,N2})
   [ Gamma_(b,a),W D_W Gamma_(c,d),W
    -Gamma_(b,a),Wg D_Wg Gamma_(c,d),Wg ].
                                                               (OC9)
```

This is evaluated for the actual b1,b2;c1,c2 before applying the
original same-b and same-c density products, center measures,
midpoint modular kernel and regular/excess continuation. Those
operations are exactly the original source functional, applied
linearly to OC9. There is no termwise conjugation or reality
projection. Both reflected banks and chirality conventions remain
as in the source construction. In particular a small excess interval
does not license replacing the ordered G_W or D_W by a geometrical
circle covariance with individually wrapped external endpoints.

## 4. Why the classical-history argument does not determine OC9

There is a precise failure in exchanging conditioning and the word
comparison. One may embed W and Wg in a common sufficiently unfolded
contour. A single classical metric history is the diagonal restriction
where the histories on every retraced branch agree. The within-pair
scalar covariances can agree on that diagonal without their derivatives
with respect to INDEPENDENT branch metrics agreeing. OC4 differentiates
in those independent directions before the metric Gaussian is sewn.
Their covariance contains the retarded/advanced metric entries as well
as the symmetric entry. Restricting to the diagonal first loses these
derivatives. This is not a failure of scalar Wick's theorem on its
correct contour; it is use of a different conditional functional.

The effect can also be seen without any path-integral convention.
Expand an actual scalar/normal insertion to first metric order:

```text
Phi_i=Phi_i^(0)+Phi_i^(1)+Phi_i^(2)+...,
Phi_i^(1)=sum_A integral h_A(U) F_i^A(U).
                                                               (OC10)
```

Here F is linear in the free scalar. It includes the Duhamel response
and the explicit normal row in its assigned slot. For an oriented
complex-time evolution segment, its interaction part is specified by
i integral dz h_A(z)[V^A(z),Phi_i^(0)], where h_A V^A is the ORIGINAL
Hamiltonian interaction on that segment. The normal part is
(partial_A ell_i)phi, namely OC8 with the endpoint density restored.
This definition retains the action's own half-vertex and Wick factors;
it does not declare V to have a newly chosen stress sign.
For a direct normal row, F_i^A denotes a resolved term with its actual
three-slot position retained. OC11 is applied in that resolved word;
moving h past a different metric insertion would itself produce a
commutator, not a harmless regrouping. OC4/OC7 keep those slots and
their ordering contacts in the full source derivative.

At the uncoupled order the metric and scalar algebras commute. Thus
the exact operator identity is

```text
[h_A F_i^A,h_B F_j^B]
 =[h_A,h_B] F_i^A F_j^B+h_B h_A[F_i^A,F_j^B].
                                                               (OC11)
```

The second scalar commutator is a c-number. The FIRST term is the
one erased by treating the metric as classical. When i and j belong
to different original pairs, its scalar Wick projection can attach
F_i to the unexchanged partner of i and F_j to the unexchanged
partner of j. The internal metric line then joins precisely the
two required same-source vertices.

Write gamma_(b,i)^A for 1/sqrt(2) times the contraction of F_bi^A
with its b partner, in the order left by L,R; define gamma_(c,j)^B
similarly. Each gamma is a PARTIAL row. With
C_H,AB(U,V)=i<[h_A(U),h_B(V)]> the quantum term for an adjacent
commutator ordered as [Phi_bi,Phi_cj] is

```text
Delta_s,Q^(11)[bi,cj]
 =-i sum_AB integral dU dV
             gamma_(b,i)^A(U) C_H,AB(U,V) gamma_(c,j)^B(V).
                                                               (OC12)
```

Apply P_(bE;cX) to the original response slots in this equation.
After continuation it keeps the corresponding E/fold tags. The
opposite commutator order reverses the sign and slots. This accounts
for the two different signs/orders in LC26; they are not both replaced
by the same commutator. The two factors 1/sqrt(2) are the two original
Q normalizations. No further identical-pair factor is present.

The c-number part of OC11 contracts the swapped b and c scalar
slots with one another; with the remaining spectator contraction
it is not the selected connected bb|cc exchange tree. This is a
topological statement about this Wick projection, not a claim that
the crossed or line/contact ledger terms vanish. The quantum term
OC12 survives this channel projection.

Only if the actual set of swaps and transfer derivatives includes
ALL partial rows belonging to a complete same-source attachment can
one abbreviate its sum by

```text
-i Gamma_b C_H Gamma_c=-(i/4) K_b C_H K_c,
                         K_b=2Gamma_b, K_c=2Gamma_c.
                                                               (OC13)
```

A single swapped endpoint does not satisfy that hypothesis. K_c
in this notation is that ordered complete row; it is not silently
identified with the physical stress commutator K_C,12 before the
original fold discontinuity has been taken. State/transfer derivatives
and direct normal rows must also be present if that complete row
requires them. OC12, rather than an unqualified OC13, is the actual
slot-resolved formula.

## 5. The other order-kappa commutator terms and the placement test

OC12 is an explicit mechanism, not by itself the entire difference
for every original word. Expanding OC1 to the selected connected
four-external-scalar tree order gives

```text
Delta_s=(1/2)Pi_s < L0 {
       [Phi_i^(1),Phi_j^(1)]_quantum_metric
      +[Phi_i^(2),Phi_j^(0)]+[Phi_i^(0),Phi_j^(2)] } R0 >_0,
                 followed by P_(bE;cX) and the original source map.
                                                               (OC14)
```

The terms are schematic in the displayed external slots but their
orders are exact. Terms with a zeroth-order scalar commutator, or a
first-order c-number scalar commutator multiplied by a first-order
spectator/state correction, contract the two swapped cross-source
endpoints in that scalar subgraph. They do not have the bb|cc tree
topology. Scalar/metric self-contractions instead belong to the
separately retained line, tadpole or contact ledger. The second-order
terms in OC14 CAN have the selected topology: the interacting metric
response contains the scalar stress, so Phi^(2) can be cubic in free
scalars. Their contours and endpoint rows must be retained.

In particular it would be another incorrect shortcut to retain OC12
but discard all of Phi^(2). On a general winding contour a single
second-order response can contain vertices on different labelled
segments. It is its original vertex tags, not the name 'same external
leg', that decide whether it contributes to T2. OC9 is the complete
tree formula incorporating these possibilities; OC14 locates them
in the interacting-operator expansion.

This also answers the suggested variation of [B,O]. Differentiating
only its free c-number part drops both the explicit metric commutator
in OC11 and the backreaction terms in OC14. The free commutator alone
is enough for the fixed-classical-background Wick comparison, but
not for this quantum coefficient.

## 6. Independent mixed E/L control and coefficient check

The parent's
[quantum ordering control](holographic_bulk_quantum_ordering_exchange_control_20261025.md),
Q1--Q8, was independently checked. Reviewed SHA256:
`3e389625d123715d694b0692f5e557b12f06f94ffcc41d6f5b5547d2a2527838`.
The control uses finite-order canonical/Dyson coefficients, not a
claim that the cubic oscillator Hamiltonian has a stable interacting
vacuum. No finite oscillator-matrix truncation is used here.

For OC2 the first responses on oriented complex legs are

```text
q_a^(1)(z1)=-g integral_0^z1 du S_a(z1-u)h0(u)q_a0(u),
q_b^(1)(z2)=-g integral_0^z2 dv S_b(z2-v)h0(v)q_b0(v),
S_a(s)=sin(omega_a s)/omega_a.
                                                               (OC15)
```

Since a and b are independent free normal modes, the second term of
OC11 is zero and the commutator is exactly

```text
[q_a^(1)(z1),q_b^(1)(z2)]
 =-i g^2 integral_0^z1 du integral_0^z2 dv
 S_a(z1-u) S_b(z2-v) sin[Omega(u-v)]/Omega
                                      q_a0(u)q_b0(v).
                                                               (OC16)
```

Assign one tag to the vertex on the a segment and another to the
vertex on the b segment. For z1=-i tau,z2=t these are respectively
an imaginary and a real segment. OC16 is their mixed tag coefficient.
It has exactly one interaction on each segment. This placement claim
is stronger than the one-time fifth-derivative control OC3; it does
not, however, identify these diagnostic legs with every branch of
the original AdS transfer word.

The leading double integral is independently elementary:

```text
integral_0^z1 du integral_0^z2 dv
 (z1-u)(z2-v)(u-v)=(z1^3 z2^2-z1^2 z2^3)/12.
                                                               (OC17)
```

Its vacuum spectator expectation therefore gives

```text
< [q_a^(1)(-i tau),q_b^(1)(t)] q_a(0)q_b(0) >_0
 =g^2(tau^3 t^2-i tau^2 t^3)/(48 omega_a omega_b)
                                      +total degree >=6.
                                                               (OC18)
```

This checks Q7 including its sign and normalization. The diagnostic
word is a raw four-field word. If one uses the normalized quadratic
source-pair convention, its coefficient is multiplied by the original
1/2 from the two 1/sqrt(2) factors; OC12 already includes that factor.

The closed expression Q6 also checks independently. Define

```text
F_omega(z;k)=[exp(-ikz)-cos(omega z)
                +(ik/omega)sin(omega z)]/(omega^2-k^2).
                                                               (OC19)
```

It solves F''+omega^2 F=exp(-ikz), F(0)=F'(0)=0; the resonant
values are removable limits of its defining integral. Splitting
-i sin[Omega(u-v)]/Omega into its two exponentials and multiplying
the spectator contractions exp(-i omega_a u)/(2omega_a) and
exp(-i omega_b v)/(2omega_b) yields

```text
M(z1,z2)=-g^2/(8Omega omega_a omega_b) [
 F_a(z1;omega_a-Omega) F_b(z2;omega_b+Omega)
 -F_a(z1;omega_a+Omega) F_b(z2;omega_b-Omega)].
                                                               (OC20)
```

Thus Q5--Q6, not just the low-order coefficient, have the displayed
sign. No frequency was fitted or numerically sampled. The commutators
[q_a''(0),q_b'''(0)]=+i g^2 q_a q_b and
[q_a'''(0),q_b''(0)]=-i g^2 q_a q_b follow directly from
[h,p_h]=i and independently reproduce the two mixed powers.

There is a useful check on distinguishing mixed from same-leg terms.
At the same leading total degree, the two second-order backreaction
responses in OC14 give respectively

```text
[q_a^(2)(z1),q_b^(0)(z2)]
 =-i g^2(z1^5/120-z1^4 z2/24)q_a q_b+degree>=6,
[q_a^(0)(z1),q_b^(2)(z2)]
 =+i g^2(z2^5/120-z2^4 z1/24)q_a q_b+degree>=6.
                                                               (OC21)
```

They have two vertices on the a segment or two on the b segment in
THIS control, and have no (3,2) or (2,3) powers. They cannot cancel
OC18 in its mixed tag coefficient. If all placements are combined,
the leading polynomial becomes -i g^2(z1-z2)^5 q_a q_b/120,
which is consistent with OC3 and vanishes at equal times. This is
an exact coefficient consistency check, not permission to combine
E/E, E/L and L/L in the original selected graph. In the original
multi-segment word one instead applies the tag test of section 5.

## 7. Consequence for the actual selected mean exchange

The fixed-metric Wick observation is correct within its own scope.
Its claimed extension to the quantum metric is rejected: OC12 has
the ORIGINAL bb|cc topology, and OC16--21 prove that such a term
can have a genuinely mixed imaginary/real vertex placement. The
obstruction is not confined to the crossed or line/contact ledger.
Calling every LC26 correction 'crossed Wick contractions' loses a
specific order-kappa graviton-commutator contribution.

For the original source the concrete object still to evaluate is
OC9 with the original ordered two-endpoint measures and continuation.
Equivalently one sums the LC26 adjacent swaps using OC12 and OC14,
with each intermediate word, all partial normal rows and the
P_(bE;cX) tags. The existing cap/fold half vertices and action-source
signs are then inherited, not supplied by the oscillator control.
The negative transfer segments and inherited coincidence/contact
prescription remain part of that coefficient.

This review does not prove that the fully integrated original-source
correction is nonzero. Source integration, reflection and the rest
of OC14 may produce cancellations which must be demonstrated in
that SAME labelled coefficient. Nor does a nonzero control authorize
adding OC12 once more to a calculation already using the correct
ordered quantum contour; OC5 on that contour includes it. The
identified obligation is equality of the two explicit expressions
in OC9, not a choice of new algebra, state, source or graviton kernel.

The comparison with a freshly reordered circle word is distinct from
the continued geometric-SEED prescription in
[OW12--OW19](holographic_bulk_ordered_replica_word_review_20261025.md).
That prescription has the finite identity: its selected coefficient
equals the complete-cap/real-spine coefficient PLUS the inherited
c-preparation coefficient. OC9 does not refute that identity or
identify every interlacing correction with its preparation term.
It rejects deleting such contributions by the classical Wick argument.

Verification: direct canonical algebra establishes OC3 and
the two mixed derivative commutators. New exact in-memory integration
checked OC17, its Wick continuation and the sum in OC21; OC19--20
follow from their elementary ODE and exponential decomposition.
No old tests, finite matrix truncation or numerical source campaign
was used.

Status: complete bounded review. The parent control is preserved;
the original-source integrated correction remains unevaluated.
