# Ordered original-source replica word: finite canonical review

2026-10-25, interval 11. Bounded independent review; only this new file
is owned. No source campaign, new state, agents, or changes to earlier
reviews. Core saved provisionally, then completed analytically.

**Result.** OW2--10 give the actual four-endpoint transfer functional
and all first/mixed vertex derivatives. OW11 enumerates all six
interlacings. OW12--19 prove a finite constructive continuation:
the inherited geometric-region coefficient equals a completed-cap /
real-trunk coefficient PLUS a completed-cap / internal-preparation
coefficient. Independent midpoint-spine tags isolate the trunk
faithfully, but do not erase the latter term. A fixed-classical-metric
crossed-channel argument does not remove it after quantum metric
sewing. The original source's continuum transport/domain match and
full physical selected residual remain unproved.

The finite identities here retain the original four scalar endpoints,
their source labels, and every oriented transfer segment. They provide
an operator definition of the continuation and its explicit finite
tag-conversion identity. They do not equate the separately tagged
real trunk with the whole geometric T2 or prove the continuum bulk
realization of that conversion.

## 1. Scope and original source

Inputs are [LC23--27](holographic_bulk_labelled_contour_reduction_review_20261025.md),
[A4--A16](holographic_bulk_original_modular_assignment_review_20261025.md),
the [internal preparation derivative](holographic_bulk_internal_preparation_derivative_20261025.md),
and the primary [2512.11754v2](../data/derived/holographic-citation-followup-v1/2512.11754v2.txt),
equations (4.39)--(4.46) and appendix E. The primary uses a local
double trace with one external angle; the finite collar used here has
two angles per source insertion.

Work first with finite matrices, or analytic vectors with trace-class
products for every displayed oriented segment. H is the SAME canonical
angular Hamiltonian, rho_beta=exp(-beta H)/Z_beta, beta=2pi alpha.
Finite-dimensional identities do not prove their continuum domains.
At the interacting level H includes the metric and its interaction;
replacing it by a scalar Hamiltonian in a prescribed classical metric
is a different intermediate operation, discussed below.

For each b pair, sort the actual angles eta_+>=eta_- together with
their spatial labels and denote their reference-slice fields B_+,B_-.
For each c pair sort theta_c,+>=theta_c,-, set
d=(theta_c,+-theta_c,-)/2, and denote C_+,C_-. Define

```text
B_b = B_+(eta_+) B_-(eta_-)/sqrt(2),
Q_c = C_+(d) C_-(-d)/sqrt(2),
C_c(zeta)=exp(zeta H) Q_c exp(-zeta H),
O(z)=exp(z H) O exp(-z H).                              (OW1)
```

These are integrands, not point replacements for the sources. Integrate
each b pair against dnu_b(1)dnu_b(2), each c pair against
dnu_c(3)dnu_c(4), and then the original dJ(b)dJ(c). Here
dnu_b=dvol sqrt(2pi) z^(5/2)(-w'(z)) f_b(x,y), as in A4.
Both max/min orderings occur in each full double integral, without
an extra factor two. The c midpoint remains in the original modular
weight W_bar_theta(s); it is not replaced by a source-center angle.
Retain the fixed C0 and density centering, and add the reflected source
once. Reflection reverses order as well as sending theta to 2pi-theta.

Metric derivatives of OW1 include the actual normal/geodesic endpoint
rows and density/embedding transport. Their metric slots may interlace
the other scalar endpoint. The explicit allowed three-slot orders and
their crossing prescription are G5--G11 of the
[ordered geodesic review](holographic_bulk_ordered_geodesic_row_review_20261025.md).
No smoothed mask is evaluated at a complex argument here.

## 2. Exact four-endpoint word and replica generating coefficient

Use the later-c Euclidean word first:

```text
F_cb(beta,zeta)=Tr[rho_beta C_c(zeta) B_b].
2 Z_beta F_cb
 =Tr[ U(beta,zeta+d) C_+ U(zeta+d,zeta-d) C_-
                U(zeta-d,eta_+) B_+ U(eta_+,eta_-) B_-
                U(eta_-,0) ],
U(b,a)=exp[-(b-a)H].                                    (OW2)
```

Thus the five lengths, in displayed order, are

```text
( beta-zeta-d, 2d, zeta-d-eta_+, eta_+-eta_-, eta_- ),
sum(lengths)=beta.                                      (OW3)
```

They are signed/complex lengths, not absolute distances. For real
2pi<zeta<beta and beta-2pi<d, the FIRST length is negative.
The third length can also be negative on the actual b support.
Neither is deleted. Keep each occurrence U(b,a) as its own segment
with its endpoints lifted to the universal angular cover. A vertex
label is (segment number, position along segment), not just z mod beta.

One coefficient-generating device is

```text
mathcal Z(beta,zeta;lambda_b,lambda_c)
 = Z_beta^-1 Tr[exp(-beta H)
                 exp(-lambda_c C_c(zeta)) exp(-lambda_b B_b)].
partial_b partial_c mathcal Z|0=F_cb;
partial_b partial_c log mathcal Z|0
 =F_cb-<C_c(zeta)><B_b>.                                (OW4)
```

Only its mixed coefficient is used: OW4 is ordered source bookkeeping,
not an assertion that these two exponentials describe the full
interacting prepared state. For the actual source, integrate the
linear insertions as above before extracting the coefficient. Fixed
reference identity terms and normalization are included in OW4.
The minus signs implement action +lambda JQ; their mixed product is
positive. The two quadratic insertions supply the factor 1/2 in OW2.

This is also a finite canonical replica coefficient. With
rho_*=exp(-2pi H)/Z_* and k=zeta/(2pi),

```text
F_cb=Tr[rho_*^alpha rho_*^-k Q_c rho_*^k B_b]
                                      /Tr[rho_*^alpha]. (OW5)
```

Identity normalization constants cancel. OW5 fixes the ordered
replica insertion for real or complex alpha,k in its matrix domain.
It does not convert the negative transfer lengths into ordinary
positive Euclidean propagation. The cap-first counterpart is exactly

```text
F_cb(beta,beta+is)=Tr[rho_beta B_b alpha_s(Q_c)],
alpha_s(Q)=exp(isH)Q exp(-isH).                         (OW6)
```

Proof: exp(-beta H) C_c(beta+is)=alpha_s(Q_c)exp(-beta H),
then cyclically move the WHOLE alpha_s(Q_c), not its two endpoints
separately. This retains all four endpoint labels and fixes which
external Wightman order is being continued. The opposite bank/order
must use its own cyclic word. At alpha=1, OW6 is the original
cap-first finite modular integrand of A11--A14.

## 3. First and mixed metric-vertex derivatives on every segment

Let H[e_R,e_X]=H+e_R V_R+e_X V_X+e_R e_X W_RX+... .
The symbols can be local metric-vertex bookkeeping insertions; for
nonstationary tests they are attached to each lifted segment, with
the same gluing when they represent one actual metric perturbation.
These e's label interactions/rows, not the physical preparation
strengths lambda_b,lambda_c. Resolving V into its spatial h:T half
vertex, with arbitrary local test factors, resolves the derivative
into its metric-vertex position and tensor indices. The identities
apply equally to a classical metric variation before sewing and to
an operator-valued interaction retained through the quantum trace.
For a segment a->b, parameter ordering below means order along that
oriented path, even when b-a is negative or complex:

```text
delta_A U(b,a)
 =-int_a^b du U(b,u) V_A(u) U(u,a).                    (OW7)

delta_R delta_X U(b,a)
 = int_a^b du int_a^u dv U(b,u)
      [V_R(u) U(u,v) V_X(v)+V_X(u) U(u,v) V_R(v)] U(v,a)
   -int_a^b du U(b,u) W_RX(u) U(u,a).                  (OW8)
```

For example, put u=a+t(b-a), 0<=t<=1, to define the oriented
integrals. Reversing a segment changes its single-insertion sign;
the double insertion has both Jacobians and path ordering, not an
independent sign guess. OW7 follows by differentiating the evolution
equation; differentiating it once more proves OW8. W_RX is a genuine
mixed Hamiltonian/contact derivative if present. For two independent
linear half vertices it is zero, but it must not erase source-row
or canonical contact derivatives from the complete functional.

Write the numerator of OW2 as Tr product_l F_l, with all five
transfers AND four endpoint factors in their fixed order. Then

```text
delta_A N = sum_l Tr[... (delta_A F_l) ...],
delta_RX N = sum_l Tr[... (delta_RX F_l) ...]
 +sum_(l<m) Tr[... (delta_R F_l)...(delta_X F_m)...
                    +... (delta_X F_l)...(delta_R F_m)...]. (OW9)
```

Here transfers use OW7--8; endpoint derivatives use the actual
normal/geodesic rows, including moving-order boundaries. Thus OW9
enumerates every first and mixed derivative without omitting the
negative segments, row/vertex combinations, or both-row terms.
Metric dependence of coordinates/endpoints can either be included
as derivatives of these factors or pulled into transported test
densities before differentiating, consistently once.

For F=N/Z the thermal-normalization terms are explicitly

```text
F_A=N_A/Z-N Z_A/Z^2,
F_RX=N_RX/Z-(N_R Z_X+N_X Z_R+N Z_RX)/Z^2
                                    +2N Z_R Z_X/Z^3.    (OW10)
```

Connected coefficient extraction from log OW4 removes the associated
disconnected pieces; it is not replacement of C0 by a metric-varying
covariance. These identities are valid before channel projection.
The Euclidean action half vertex and the canonical Hamiltonian half
vertex have their already fixed Wick/Legendre signs. OW7's transfer
minus sign must be applied to the Hamiltonian vertex, not silently
combined with a second Euclidean action minus sign.

## 4. Six exact ordering domains for the actual four endpoints

In the thin-strip configuration of LC25 put
a=zeta+d-beta, r=zeta-d, p=eta_+, q=eta_-, so r>a and p>q.
For this section abbreviate A=C_+(a), D=C_-(r), U=B_+(p),
V=B_-(q). Cyclicity moves the entire transfer word to D U V A.
The table gives its difference from positive-circle geometric ordering;
all entries are inside the SAME thermal trace and carry the common
factor 1/2 from the quadratic sources.

| Strict angular domain | Geometric word | Ordered minus geometric |
|---|---|---|
| p>q>r>a | U V D A | [D,U] V A + U [D,V] A |
| p>r>q>a | U D V A | [D,U] V A |
| p>r>a>q | U D A V | [D,U] V A + U D [V,A] |
| r>p>q>a | D U V A | 0 |
| r>p>a>q | D U A V | D U [V,A] |
| r>a>p>q | D A U V | D [U,A] V + D U [V,A] |
                                                               (OW11)

Each row is proved by inserting/subtracting the displayed intermediate
word. This is exhaustive: six shuffles of two internally ordered
pairs. Coincidences inherit the original distributional prescription.
For metric row insertions the same adjacent-transposition identity
applies, with each additional metric slot retained in its original
position. The source integrals weight these domains; they do not
project automatically onto the zero row. No actual source pair is
replaced by an independent point primary.

## 5. A continued geometric-region germ has an exact finite limit

There is a useful positive result stronger than an unspecified missing
identification. Put beta0=2pi and L=beta-beta0. First take a SEED domain
with eta_+<beta0<zeta-d<zeta+d<beta. All transfers in OW2 are then
positive. If source rows are included, choose a wider seed so the
whole transported c row lies in X and the whole b row lies in R.
The bounded original angular support permits such a seed. This is an
auxiliary replica of the SAME canonical operator, not a new source.

Split the third transfer at beta0. Attach independent interaction
bookkeepers H_R=H+e_R V and H_X=H+e_X V to the two original regions.
Use the same free metric/scalar Hilbert space, gluing, and canonical
vertex V on both. Endpoint/source rows inherit their region in this
seed. Define the normalized ordered functional

```text
F_G(e_R,e_X;beta,zeta)
 = Tr[ exp(-L H_X) C_c^X(zeta-beta0)
                    exp(-beta0 H_R) B_b^R ] / Z_RX,
Z_RX=Tr[exp(-L H_X) exp(-beta0 H_R)].                    (OW12)
```

Equivalently its c block is the three labelled transfers
U_X(beta,zeta+d) C_+ U_X(zeta+d,zeta-d) C_-
U_X(zeta-d,beta0), and its b block contains the three R transfers.
The superscripts mean that the internal transfer Hamiltonian and
the metric row tag are inherited from that same region. When e_R=e_X,
this is OW2 exactly, also outside the positive seed domain.

Mixed differentiation of OW12 in the seed inserts one R and one X
metric interaction, plus the declared same-labelled source rows.
The attachment projection b,b->R and c,c->X selects the analogue of
the paper's T2; the reverse attachment belongs to T3. Merely taking
the mixed derivative without this projection includes both.

Continue the ORDERED labelled function from this seed, keeping its
three X transfers, even when a length becomes negative. For the
upper continuation zeta=beta+is,

```text
F_G = Tr[ exp(-L H_X) exp(-beta0 H_R)
                         B_b^R alpha_s^X(Q_c^X)] / Z_RX,
lim_(L->0) F_G
 = Tr[rho_R B_b^R alpha_s^X(Q_c^X)],
rho_R=exp(-beta0 H_R)/Tr exp(-beta0 H_R).                (OW13)
```

Proof: exp(-L H_X) C_c^X(L+is)
=alpha_s^X(Q_c^X) exp(-L H_X), followed by one cyclic move.
For the lower continuation zeta=beta0+is, OW12 gives the same
L->0 matrix limit. Derivatives commute with this limit at finite
matrix size, because the exponentials and their derivatives are
analytic and the unperturbed denominator is nonzero.

Thus this analytically continued GEOMETRIC-SEED tag has the exact
coefficient

```text
lim delta_R delta_X F_G
 = Tr[ delta_R(rho_R B_b^R)
                  delta_X alpha_s^X(Q_c^X) ] at e=0,
delta_X alpha_s^X(Q_c^X)
 = i int_0^s dlambda [V(lambda),alpha_s(Q_c)]
                         +alpha_s(Q_c,1_internal+Q_c,1_rows).
                                                               (OW14)
```

Normalization in the first factor is retained, as in OW10.
The first term in the second factor is the real trunk. The others
are precisely the oriented internal branches and source rows of
the original c insertion. They do NOT vanish at s=0 merely because
the original geometric excess width tends to zero. Their negative
transfer ancestors remain in OW12. For d=0 the internal Hamiltonian
derivative vanishes, but a declared metric-dependent row need not.

OW12--14 are a finite proof for a specified analytic continuation of
the original region-labelled germ. They are not proof that a fresh
positive-circle ordering made separately at every small L is that
continuation; OW11 enumerates their possible difference. Nor do
they prove the continuum KMS/domain and contour deformations for
the integrated original source. In particular the original local
paper does not specify this separated-endpoint continuation itself.

## 6. Midpoint spine and separate preparation tags: the exact map

The parent's proposed composite-spine construction is also faithful at
finite regulator, and makes the placement distinction explicit.
Put m_b=(eta_++eta_-)/2, d_b=(eta_+-eta_-)/2. Use independent
bookkeepers R, X, P_b, P_c for regular spine, excess spine, and the
two original preparations. In particular

```text
Q_b^(P_b)= exp(d_b H_Pb) B_+ exp(-2d_b H_Pb) B_-
                                  exp(d_b H_Pb)/sqrt(2),
Q_c^(P_c)= exp(d H_Pc) C_+ exp(-2d H_Pc) C_-
                                  exp(d H_Pc)/sqrt(2).
                                                               (OW15)
```

Their endpoint normal/geodesic rows have the corresponding P tag.
At equal bookkeepers these are the original operators. P is an origin
label on the prescribed preparation, not a new spacetime region.
Set H_A=H+e_A V for the linear interaction part, with the same
reference H and original row variation. The midpoint-spine word is

```text
F_S = Tr[ exp(-(beta-zeta)H_X) Q_c^(P_c)
          exp(-(zeta-beta0)H_X) exp(-(beta0-m_b)H_R)
          Q_b^(P_b) exp(-m_b H_R) ] / Z_RX.             (OW16)
```

When beta0<zeta<beta the SPINE lengths are positive, irrespective
of finite d,d_b. Each composite retains its internal +d,-2d,+d
transfers. Equivalently define
B_b^(R,P_b)=exp(m_b H_R)Q_b^(P_b)exp(-m_b H_R).
The same cyclic calculation as OW13 gives

```text
lim_(L->0),zeta=beta+is F_S
 =Tr[rho_R B_b^(R,P_b) alpha_s^X(Q_c^(P_c))].           (OW17)
```

Let E_complete denote the diagonal derivative delta_R+delta_Pb,
so that the b metric vertex includes its original preparation row.
Because the entire original b row lies in the regular cap, this is
the first variation of its ordinary full-cap transfer insertion,
not a new additional b dressing. Then

```text
delta_X alpha_s^X(Q_c^(P_c))|0
   = i int_0^s dlambda [V(lambda),alpha_s(Q_c)],
delta_Pc alpha_s^X(Q_c^(P_c))|0
   = alpha_s(Q_c,1_internal+Q_c,1_rows),
Q_c,1_internal
   =([I_d(V),C_+(d)] C_-(-d)
       +C_+(d)[I_-d(V),C_-(-d)])/sqrt(2),
I_a(V)=int_0^a du V(u).                                (OW18)
```

The negative branch is explicitly oriented. Thus E_complete/X
extracts the real-trunk contribution, while E_complete/P_c extracts
the internal/row contribution. The latter may have imaginary support
is+u on either side of the continued composite. Its origin label must
not be inferred from its eventual coordinate or renamed L just to
make it part of a desired open-fold graph.

There is an EXACT finite relation to the geometric-seed coefficient:
identify e_Pb=e_R and e_Pc=e_X in OW16. Its exponentials recombine
to OW12 for all beta,zeta in the finite domain. Therefore, for the
two-linear-vertex sector and its first source rows,

```text
delta_R^G delta_X^G F_G
 = (delta_R+delta_Pb)(delta_X+delta_Pc) F_S,
Pi_s T2_(continued geometric seed)
 = Pi_s T_(E_complete,X_spine)
                         +Pi_s T_(E_complete,P_c).      (OW19)
```

Here Pi_s additionally requires b,b on the first vertex and c,c on
the second; all original endpoint integrals and modular weights are
outside the identity, unchanged. A genuine mixed local contact from
OW8/9 is retained separately if the action/source has one; OW19
does not declare such vertices absent from the full entropy ledger.

This answers the fidelity question without a redefinition by name.
The independent midpoint tags preserve the SOURCE exactly when set
equal. Their selected E_complete/X derivative alone is a faithful
canonical real-trunk coefficient, but is NOT automatically the entire
geometric-region T2. In the seed where both internal c endpoints and
their row belong to X, the whole region derivative is X+P_c. The
explicit finite difference is the second term of OW19. On other
source/replica transports, the inherited part of P_c assigned to each
region must instead be carried through that transport. The labels
cannot be reconstructed from the final wrapped endpoint coordinates.

With the canonical half interaction V_m=-1/2 int N sqrt(gamma) h:T,
an independent free metric/scalar cut algebra, and the external
Wightman/Wick convention of A14, the first term of OW19 yields its
already defined real-fold expression

```text
D0= -1/4 int_E dX int_0^s dY
                 K_E,b^full(X) D_W(X,Y) K_C,c(Y;s),
K_E,b^full=K_bulk,b-P_bb,
K_C,c=i <[T(Y),alpha_s(Q_c)]>.                          (OW20)
```

The two original c endpoints are still inside Q_c. OW18's other
term is the actual internal derivative (and both rows), not a second
copy of D0. Constraint-induced initial brackets require the complete
canonical realization as before; this finite word proof neither
sets them zero nor supplies a physical gravitational cut theorem.

## 7. Why the classical crossed-channel observation is insufficient

At a fixed common c-number metric history and a Gaussian scalar
algebra, the commutators between a b endpoint and a c endpoint in
OW11 are c-numbers. Each nonzero table entry contracts that cross
commutator with the other cross pair. Equivalently the within-pair
Wick term W_bb W_cc has unchanged internal order in every row.
This proves the limited classical-history statement exactly.

It does not prove the statement after quantizing the metric. The
operators in OW2 and OW12 evolve with the SAME interacting H, and
their first derivatives in OW7 contain quantum h. For example, the
piece with one linear response on each of two distinct scalar modes
contains

```text
[delta q_a(z1),delta q_b(z2)]
 = g^2 int_0^z1 du int_0^z2 dv S_a(z1-u) S_b(z2-v)
                   [h(u),h(v)] q_a(u) q_b(v),           (OW21)
```

for the diagnostic Hamiltonian V=g h(q_a^2+q_b^2)/2 and free
commuting a,b sectors. Here z1,z2 are Lorentzian complex time
variables, and S is the free retarded oscillator solution continued
along the oriented segment. The sign follows from
delta q_a=-g int S_a h q_a. This is ONE contribution, not the full
second-order commutator: second variations on a single leg must also
be retained. It already exhibits the lost quantum-metric response.
With the two untouched spectators, its scalar attachments are a,a
and b,b; it is not forced into a crossed scalar channel.

The independent [channel review](holographic_bulk_ordering_channel_correction_review_20261025.md),
OC2--3, supplies the stronger FULL-commutator coefficient control:
[q_a^(5),q_b]=-i g^2 q_a q_b. Its remaining same-mode spectators
give a nonzero mean-exchange coefficient even with zero free a/b
covariance and no h q_a q_b vertex. This is an algebraic control,
not a replacement state or a claim that the original integrated
AdS source correction is nonzero. No extra mode campaign is needed.

In conditional path-integral language, metric histories on different
folds of the ordered contour remain independent before sewing. One
cannot reorder scalar endpoints at a fixed SINGLE classical history
and then use that equality for the metric covariance on a DIFFERENT
ordered contour. OW7--9 keep the metric factors in their original
word positions; their contraction carries the contour commutator in
OW21. The independently derived OC4 source rows retain this same
information. A classical Wick projection alone therefore does not
save the quantum selected s-channel or cancel OW19's preparation term.

## 8. Zero-width checks and the exact remaining scope

There is a direct finite check of the apparent thin-excess paradox.
Let zeta=beta0+t L with fixed 0<t<1, before continuing to real time.
OW12 has the analytic limit Tr[rho_R B_b^R Q_c^X]. Consequently

```text
lim_(L->0) delta_R^G delta_X^G F_G
 =Tr[delta_R(rho_R B_b^R) Q_c,1],
Q_c,1=Q_c,1_internal+Q_c,1_rows.                        (OW22)
```

This is an operator coefficient, not a claim that its actual
source-saturated projection is nonzero. It may cancel after the
specified contractions/integrations. But it is not set to zero by
the shrinking geometric length: its analytic continuation retains
the negative internal transfers.

In contrast, for the separately tagged spine with P_c held fixed,

```text
lim_(L->0) delta_Ecomplete delta_X F_S at s=0 = 0.       (OW23)
```

This follows directly from OW17, since alpha_0^X is the identity
for every H_X. At nonzero real s its X derivative is the real
Duhamel trunk. The difference between OW22 and OW23 is exactly the
P_c term of OW19. Neither contradicts LC27: a newly geometrically
ordered thin-strip T2 with an integrable bound uniform in L is O(L),
but such a function need not be the analytically continued labelled
germ OW12. The six order corrections and their metric derivatives
are the finite obstruction to equating them without proof.

For a truly local metric-independent c insertion, d=0 and its row
variation is zero. Then Q_c,1=0 and OW19 reduces to the trunk-only
identity used by the primary local source. This limit is a check,
not an allowed substitution for the original finite collar.

The constructive result has three precise qualifications:

1. **Canonical replica transport.** OW5 fixes the continuation with
   the original reference operators, angles and geodesic-path labels
   held in their canonical definition. The source densities are
   integrated on their original real variables. To represent this
   same continuation by the parent's smooth alpha-dependent bulk
   geometry, all those rows and labels must be transported with the
   replica pullback. Holding a newly chosen geometric profile fixed,
   or resetting C0 to the alpha-dependent covariance, is not OW5.
   The bulk realization of this complete ordered transport is not
   established just by the background metric's isometry.

2. **Common continuum limit.** Negative Euclidean transfers need not
   be bounded operators. The finite proofs do not justify moving
   the original dnu_b dnu_b dnu_c dnu_c, dJ(b)dJ(c), and midpoint
   W_bar_theta(s) integrals through a regulator limit, or taking
   separately divergent internal/trunk pieces. What is needed is
   a common limit of the ORIGINAL combined ordered coefficient
   and its tagged first/mixed derivatives, with the prescribed
   contour boundary values and source rows. Separate existence
   of a free scalar Wick integral is insufficient for the metric
   commutator terms. No such limit or uniform bound is proved here.

3. **Physical metric realization and placement.** The transfer
   proof uses a common canonical metric/scalar realization as an
   input. A constrained/charged physical realization must retain
   its initial brackets, source-derived observation rows, and
   action boundary terms. OW19 is a source/contour coefficient
   identity, not a new edge state, fitted boundary term, or proof
   of the original Res_EL. It neither duplicates the previously
   assigned -D0 volume nor deletes any root/terminal constraint
   term. In particular a new extra "ordering correction" must not
   be added again to an implementation that already differentiates
   the full OW12/16 word with its quantum metric contour.

**Disposition.** A faithful finite four-endpoint replica word and a
constructive trunk-plus-preparation continuation have been obtained.
The precise distinction is now OW19, rather than an unspecified
ordering warning. The separately tagged canonical trunk is available
without altering the source; its equality to the entire geometric
T2 is false as a general finite identity unless the displayed
preparation coefficient is included or independently shown to
vanish in the declared projection. No such source-specific vanishing
is asserted. The quantum channel control rejects the universal
crossed-channel shortcut, while leaving the actual integrated value
open. No numerical or symbolic campaign was run.
