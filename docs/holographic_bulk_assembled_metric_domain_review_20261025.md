# Actual assembled metric response: domain audit

2026-10-25, interval 12. Completed bounded audit; core saved early. Only this new
review is owned; prior records remain frozen. Original ell=.16,
epsilon=.04, R_c=.4, g=tanh(.25)/2, both source rows, same-center square,
fixed C0 and reflected preparation are unchanged.

**Core result.** There is a constructive graph-domain bound for the
actual completed ONE-GRAVITON mean attachment in the previously
normalized charged free sector. It follows from the existing full
I/GI estimates, with the weight-two physical representation and its
2pi conversion specified below. This gives a conditional finite
charged marginal BKM coefficient. It does not bound the other joint
stress sectors or identify that marginal with joint T2. For an action
insertion reaching the cut, an additional explicit obstruction occurs:
in a fixed scalar canonical basis its leading two-scalar creation
kernel is order zero at high energy. It is not Hilbert--Schmidt even
for a compact spatial test and a fixed finite graviton band. Whether
the COMPLETE gravitational response removes it is a question of the
actual canonical basis/gluing transport, not scalar-source smoothing.

## 1. Which estimates are being requested

The accepted [mixed resolvent note, MR1--2](holographic_bulk_mixed_resolvent_response_20261025.md)
requires locally uniform integrability of its whitened mixed source
and reference responses, not merely finite norms of the original
source. The [ordered replica domain review, OD18](holographic_bulk_ordered_replica_domain_review_20261025.md)
keeps the source/contour assembly before taking that limit. The
parent [normalized joint response, NQ1--9](holographic_bulk_normalized_quantum_response_20261025.md)
now distinguishes these jets from a classical-background scalar family.
This review does not repeat their normalization algebra.

When an admitted physical free product is available, its standard
generator is L_tot=L_phi+L_g. On an actual joint prepared vector eta,

```text
||m(L_tot)^(1/2) eta||^2
 <=||eta||^2+||eta|| ||L_tot eta||,
m(l)=l/(1-exp(-l)).                                    (MD1)
```

For a ket plus its reflected bra, use the additional real
symmetrization (1+J_tot), giving the familiar factor at most four.
An indefinite harmonic-gauge covariance is not such a product state.
Nor does membership in D(L_tot) of one source response separately
control the reference-response products in MR2.

## 2. The actual charged mean sector DOES have a finite modular form

The [free completion, lines 98--147](holographic_bulk_boundary_mode_completion_20261024.md)
fixes the charged metric modes and the canonical norm. The
[modular review, lines 35--99](holographic_bulk_boundary_mode_modular_review_20261024.md)
derives the physical weight-two transformation from
h_uu=-f'''/2 and delta f=k f'-k'f. It does NOT treat the auxiliary
sigma as a weight-zero scalar.

On normalized positive-energy coefficients in L2(dE/2pi), the
corresponding sl2 generators can be written on C_c^infinity(0,infinity)
as

```text
P=E,
D=-i(E partial_E+1/2),
K=-E partial_E^2-partial_E+9/(4E),
[D,P]=-iP,  [D,K]=iK,  [P,K]=2iD,
(PK+KP)/2-D^2=2,
k_a=(a^2 P-K)/(2a),                 a=tan(pi/8).          (MD2)
```

The Casimir is h(h-1)=2 with the positive-energy weight h=2.
The E^(3/2) boundary amplitude follows from f''' and the already fixed
f normalization proportional to E^(-3/2); it is not a fitted primary
weight. Applying the quadratic boundary Killing vector to that Fourier
integral, with both integrations by parts, gives k_a above. The saved
coefficient-flow expression G is i k_a, or its sign-reversed dual/bank
version. G is the infinitesimal anti-Hermitian flow convention;
the self-adjoint modular generator has magnitude 2pi k_a. In particular
the domain/norm statement is ||L_g I||=2pi ||G I||. No extra kappa
rescaling is made. This uses the admitted charged Möbius representation;
it is not an identification of an unspecified constrained right algebra.

There is no extra extension parameter for this differential generator.
For k_a the zero-end indicial powers are E^(3/2) and E^(-3/2), only one
of which is L2. At infinity its nonreal-eigenvalue solutions have the
asymptotics exp(+/- i a E) E^(-1/2 -/+ i lambda); one is L2 for
Im lambda nonzero. Both ends are limit point. The closure on the
displayed packet core is therefore the unique self-adjoint realization.
This operator statement still does not identify a gravitational right
algebra or remove an RT face.

The actual mean coefficient on each original bank/chirality is

```text
I_c(E)=E^(3/2) F_c(E),
F_c(E)=sqrt(kappa/2)/2 sum_ab integral_bank dz dy dx
       z (K_full,c)_ab P_ab(Ez) exp[-E(z+|y|)+i beta E x],
K_full,c=sqrt(2)S(L_c,L_c)-P_cc,       beta=+1 or -1.      (MD3)
```

Both mixed tensor copies and the ORIGINAL oscillatory phase are retained.
This is precisely the source integral in
[modular review section6, lines 393--408](holographic_bulk_boundary_mode_modular_review_20261024.md).
That review already proved, uniformly over the original center set,

```text
F=O(1), F'=O(1+|log E|), F''=O(1/E)                 as E->0,
I,I',I''=O(E^(-7/2))                               as E->infinity,
G I=i/(2a) E^(3/2)[4F'+E F''+a^2 E F],
G I=O(E^(3/2)(1+|log E|)) at zero, O(E^(-5/2)) at infinity.
                                                               (MD4)
```

The damped first/second source moments and three x integrations by
parts proving MD4 are at that file's lines 484--596. Its lower and
upper cutoff commutator estimates put I in the MINIMAL graph closure,
not just the formal maximal domain. Reusing them proves

```text
I_J=integral dJ(c) I_c in D(L_g),
U_g,0=integral |dJ| ||I_c|| < infinity,
U_g,1=2pi integral |dJ| ||G I_c|| < infinity,
B_g(Y_J,Y_J)<=4[U_g,0^2+U_g,0 U_g,1].                    (MD5)
```

Here dJ is the ORIGINAL source-center measure entering K_full before
restricting the metric vertex to its ket preparation bank. If that
source contains both scalar-source banks, both remain in this integral:
the propagated stress is not confined to its source endpoint bank.
The reflected METRIC-cap coefficient is then included by modular real
symmetrization, not by resumming dJ a second time. Sum both
chiralities with their orthogonal one-particle norm. The sign of the
action tangent has no effect on this quadratic bound. The norm of a
polarized coefficient is bounded by Cauchy--Schwarz between the two
corresponding MD5 forms.

Conditional on NQ10--13's admitted product cut, Y_J is the completed
one-graviton component produced by tracing the scalar source pair on
the original sheet. Its source is J[h]=<K_full,h>/2, already used in
MD3. Thus the marginal mixed coefficient 2 B_g(Y_A,Y_B) is finite for
those complete cap attachments. An extra metric window needs the same
graph bounds for its OWN coefficient; a bare fold or arbitrary tag is
not covered by MD5. The marginal closes the scalar cut separately on
each sheet. It is not joint T2, and NQ11's positive decomposition is
not an upper bound on the uncomputed remaining joint sectors.

### 2.1 The standard free boundary completion and the missing physical map

There is a precise free completion in which MD5 is a standard BKM norm,
rather than only a formal coefficient norm. Keep the boundary limit of
the ALREADY normalized Gaussian charged modes. Its real chiral field
has one-particle smear map

```text
j(u) -> const * E^(3/2) j_hat(E),     E>0,
W_boundary(u,u')=const/[u-u'-i0]^4.                       (MD5a)
```

The positive constant is fixed by the same kappa mode norm; it cancels
from the modular flow, and is not refitted. For the free Weyl algebra
generated by real smooth j supported in (-a,a), this is the usual real
one-particle subspace of these modes. It is standard: positive-frequency
boundary-value uniqueness gives density of its complex span, and
locality (the commutator is supported at coincidence, proportional to
delta''') together with density for a complementary interval gives a
trivial intersection with its imaginary multiple. The Gaussian Fock
vacuum is consequently cyclic and separating for this interval algebra.

The modular scale can be checked without assuming that sigma is a
local scalar. Set u=a tanh(s/2) and transform the field with weight two.
The two-point function becomes

```text
[u'(s)u'(s')]^2/[u(s)-u(s')-i0]^4
                    =1/[16 sinh^4((s-s'-i0)/2)].         (MD5b)
```

It has the correctly ordered KMS boundary values at imaginary period
2pi. Wick's rule gives the same KMS property for the free Weyl state.
Faithfulness then identifies the interval modular group with this
Möbius flow. Its one-particle self-adjoint generator is the 2pi-scaled
k_a in MD2, with the sign fixed by whether states or actively transported
fields are used. The existing graph-closure theorem for I therefore
places the actual vector in that generator's domain. This is an
analytic completion of the EXISTING free charged boundary sector,
not a new oscillator, new scalar model or a rerun of S1--S10.

Three maps are still distinct. First, the positive bulk representative
is obtained from these modes by the declared chi(|k|z) map. Second,
the whole-slice canonical norm identifies its one-particle vectors with
MD5a. Third, an isomorphism of the ORIGINAL constrained right cut algebra
with this interval Weyl factor, including its scalar/edge degrees of
freedom, has NOT been proved by either map. The nonzero RT compensator
current prevents using a raw restriction of bulk components as that
isomorphism. NQ10--13 supplies the finite partial-trace formula only
when that product/cut identification is admitted. MD5 is an actual
finite free-boundary form and a conditional physical marginal bound;
it is not yet an unconditional gravitational right-BKM theorem.

## 3. A concrete cut obstruction in the fixed canonical scalar basis

This is a local ultraviolet test of the ORIGINAL minimal scalar
stress, in a compact patch of the initial surface with z>0 and away
from RT. Flattening the principal symbol is valid there; curvature
and m_phi^2=-3/4 are lower order. Write h_ij=delta gamma_ij in a local
orthonormal frame. With lapse one and zero shift at the reference,

```text
H_phi=1/2 integral d2x [pi^2/sqrt(gamma)
              +sqrt(gamma) gamma^ij partial_i phi partial_j phi
              +sqrt(gamma)m_phi^2 phi^2].                (MD6)
```

Its fixed-configuration vacuum Gaussian has leading kernel
A_gamma(x,p)=sqrt(det gamma) sqrt(gamma^ij p_i p_j).
Therefore for n=p/|p|,

```text
delta log A_gamma=(tr h-h_ij n_i n_j)/2 + O(1/|p|),
delta |Omega>_pair coefficient
       =-(delta log A_gamma)/4
       =(h_ij n_i n_j-tr h)/8+O(1/|p|).                 (MD7)
```

The displayed ket coefficient multiplies a^dagger a^dagger WITHOUT
putting a compensating 1/2 in front of its two-mode integral. The
equivalent symmetric Bogoliubov kernel has twice that coefficient.
One can check MD7 directly from the action: the stress pair amplitude
is O(|p|), while integration over a half Euclidean time interval ending
at zero gives 1/(2|p|), leaving the order-zero principal term.

For compact smooth h(x) nonzero at the cut, the off-diagonal momentum
kernel near q=-p has the leading symbol in MD7 Fourier transformed
in x. Its squared Hilbert--Schmidt norm contains

```text
const * integral d2x integral^Lambda |p| d|p| dangle(n)
                         |h_ij(x)n_i n_j-tr h(x)|^2.    (MD8)
```

This diverges quadratically unless that principal symbol vanishes.
In two spatial dimensions its vanishing for every n forces h=0.
Lapse variations alone cancel from the leading complex structure;
smooth shifts do not cancel this spatial-metric principal symbol.
Thus it is not enough that the variation or its source is spatially
smooth. If the metric time test vanishes for -epsilon<y<0, the same
calculation instead supplies exp[-epsilon(E_p+E_q)], and the UV
obstruction is removed. This is the distinction between a genuine
preparation GAP and a half-cap interaction touching the cut.

The test is also genuinely quantum: restrict the ORIGINAL charged
graviton modes to a nonzero finite energy band and smear their creation
coefficient over that band. The spatial metric polarization h_ij(x)
then multiplies the same two-scalar kernel. With E_g bounded and
|p|->infinity, the denominator is E_g+E_p+E_q, so MD7--8 remain.
No high-frequency graviton mode is required. In the York representative
[Y2, lines 37--56](holographic_bulk_initial_york_source_pairing_20261025.md),
the nonzero spatial tensor is tracefree. Its h(n,n) is nonzero for an
open set of n; its lapse variation is zero, and its shift is lower
order in this opposite-scalar-momentum UV test. This makes the
uncancelled FIXED-BASIS test concrete for the charged candidate.

This is NOT a proof that the full gravitational state derivative fails.
A proper diffeomorphism transports the scalar canonical basis as well
as the action. For the actual locally pure-gauge AdS3 modes, the induced
pullback/normal deformation can cancel MD7. Constraint elimination,
the gluing delta and endpoint/basis transport must determine that
cancellation. Declaring it without deriving their principal symbols is
as unjustified as declaring a physical divergence from MD8 alone.

The original scalar source's cap gap cannot by itself regularize this
REFERENCE response: its stress vertex may reach the cut even though
the two original source endpoints do not. The completed mean K_full
is also nonzero near Sigma although P_cc vanishes there. Fixed C0
removes a scalar vacuum component of Q; it does not subtract the
two-created-scalar component in MD7. These are the specific response
sectors missing from a bound on the already finite mean coefficient I.

### 3.1 The required principal cancellation is explicit

For a spatial pure-gauge perturbation take F(x)=x+xi(x),
J_F=det DF, and the canonical pullback

```text
phi'(x)=phi(F(x)),       pi'(x)=J_F(x) pi(F(x)),
h_ij=partial_i xi_j+partial_j xi_i.
```

Expressing the SAME original vacuum in these coordinates changes its
principal Gaussian precision to

```text
A'(x,p)=J_F(x) |DF(x)^(-T)p|,
delta log A' = div xi-n_i n_j partial_i xi_j
             =(tr h-h_nn)/2.                           (MD9)
```

Transporting the cut basis WITH this canonical map subtracts this
variation from the action variation. In the ket-pair convention of
MD7 the basis term is (tr h-h_nn)/8; it cancels MD7 exactly at principal
order. Thus the fixed-basis obstruction is not invariant under a
faithful basis identification. This is the concrete cancellation that
must be checked, not an assumption that any smooth metric is harmless.

At the phase-space level let J_0 denote the original scalar complex
structure, and T_a=1+a B_A the specified identification of the varied
cut data with the reference space. The pulled-back derivative is

```text
dot J_eff=dot J_action+[J_0,B_A].                        (MD10)
```

Its positive/negative-frequency block, expressed in normalized Cauchy
coordinates, is the Bogoliubov kernel whose Hilbert--Schmidt norm must
be bounded. MD9 fixes the leading block of B_A for a spatial pullback.
For an EXACT covariant pullback of the SAME scalar geometry and cut,
the full Gaussian kernel transforms, not only its symbol; the pulled
complex structure can then agree exactly. Such a statement is an
identification of the two Gaussian realizations, not a theorem that an
arbitrary spatial canonical map has a unitary implementer on the old
fixed-coordinate Fock space.

Cancelling principal order zero alone is insufficient in two spatial
dimensions. A remaining order-minus-one pair kernel has
integral |p| d|p| |p|^-2, a logarithmic divergence. A sufficient compact
symbol condition for Hilbert--Schmidt convergence is order strictly
less than -1, with the corresponding spatial seminorms. For graph
membership one must also control the ACTUAL modular generator on that
kernel; an interior energy-weighted sufficient symbol condition is
strictly less than -2. The exact norm, rather than an asserted symbol
order, is given in MD14 below.

A normal cut deformation is a real additional issue. It is generated
by the scalar normal Hamiltonian constraint, not just phi(Fx). In a
flat principal-symbol check a smooth normal displacement N(x) has
opposite-momentum pair coefficient

```text
[-E_p E_q-p.q+m_phi^2] N_hat(p+q)/(4 sqrt(E_p E_q))
 =-|k_perp|^2 N_hat(k)/(8|p|)+O(|p|^-2),
q=-p+k, k_perp=k-(n.k)n.                               (MD11)
```

Mass/curvature do not change this leading large-|p| conclusion.
MD11 exhibits precisely the possible subprincipal logarithm for a
nonuniform cut deformation in the naive fixed basis. It is not a
second assertion of a physical anomaly: a full normal embedding
transport must be included before deciding whether it survives.

For h=Lie_zeta g in the actual AdS3 construction, zeta has both normal
and tangential components, with nontrivial asymptotic charge and
generally nonzero RT values. Quantizing its field-dependent canonical
transport also acts on graviton momenta. At a finite canonical level
a generator containing a metric coordinate times the scalar
constraint has a nonzero bracket with that metric momentum. Therefore
it changes the scalar/metric gluing and any interface generator as
well as the scalar precision. It is not a scalar right-factor unitary
which can simply be removed under a partial trace. The required
continuum identification must preserve those changes and the RT/AdS
charges. No interface is discarded to obtain MD9.

## 4. What genuinely compact or gapped tests do establish

Consider first a deterministic smooth metric test h with compact
spacetime support away from the cut, the AdS boundary and RT. The
complete source derivative includes BOTH normal rows and the action
term; the finite identity is

```text
delta C_c=delta ell_c G ell_c^T+ell_c G delta ell_c^T
                                      -ell_c G delta K_phi G ell_c^T.
```

For this Euclidean test the form operator
G^(1/2) delta K_phi[h] G^(1/2) is bounded by finitely many local metric
seminorms, using K_phi>=1/4. The row derivative is an L2 source after
integration by parts on the actual finite path; compact support away
from z=0 removes a possible path endpoint trace. The original Gaussian
plane factors and finite center measure give a Hilbert--Schmidt row
map. Thus the first source covariance derivative is trace class by
ordinary ideal inequalities. A mixed derivative additionally requires
the second row/form derivatives in the same test topology. This is a legitimate
CLASSICAL-TEST distributional bound. Averaging that scalar answer over
a metric covariance does not turn it into the joint quantum BKM form.

There is a corresponding, genuinely quantum FIRST-response bound in
the admitted charged free product. Take a smooth compact vertex test
supported in y<=-epsilon<0 and z>=z0>0, or a smooth compact real-time
test with the free Wightman ordering. The scalar stress is its existing
free Wick tensor; any specified local vacuum subtraction is retained.
The vertex h:T creates one charged quantum and two scalar quanta.
With the original Q present its finite Wick sectors have one charged
quantum and zero, two or four scalars. In the Euclidean case all
uncontracted created energies carry exp[-min(epsilon,g) sum E]. In
the real-time case smooth time smearing decays faster than any power
of their positive total created energy; any incoming scalar energies
from Q are controlled by its original cap coefficient.

For example the uncontracted Euclidean three-particle kernel and its
one-generator derivatives have a bound of the form

```text
C sqrt(kappa) E_g^(3/2)
  (nu_1/sqrt(E_1))(nu_2/sqrt(E_2))
  (1+E_g+E_1+E_2)^M exp[-epsilon'(E_g+E_1+E_2)],
epsilon'>0.                                            (MD12)
```

Here E_i=sqrt(p_i^2+nu_i^2), nu_i>0, with measure dp_i dnu_i,
and the metric measure is dE_g on each chirality. Finite derivatives
of the compact test and the original source fix M. Near zero the
squared scalar factors with their polar measures are integrable;
at high energy the displayed exponential dominates them. Acting on
the charged coefficient by k_a differentiates E_g twice and uses the
same E_g^(3/2) indicial cancellation as in MD4; acting on scalar
coefficients transports the full test/source by the Killing vector.
Compact support and the original plane moments control the resulting
polynomials. This proves a finite D(L_tot) norm for these first
responses, not only a formal factor count.

Two compact insertions with disjoint ordered time supports reduce to
products of these smeared operators on the source's finite-energy
Wick domain. Their finitely many zero-/two-graviton and even-scalar
sectors have the corresponding graph bounds. Overlapping Dyson
vertices require the SAME action's time-ordered contact extension:
already the scalar stress two-point kernel has relative short-distance
scaling degree six in three dimensions. One cannot derive that
extension, or its reference cancellation, from the first-response
estimate. No new counterterm prescription is selected here.

### 4.1 The actual first geodesic row has a preparation gap

The direct row is not an arbitrary compact surrogate. Its exact first
variation is [G1, lines 30--46](holographic_bulk_ordered_geodesic_row_review_20261025.md):

```text
delta O_c[h]=-int dmu_c(r,X) int_0^r ds {
 (r s/2) h_zz(s,X) partial_r phi(r,X)
 +s^2 h_zi(s,X) partial_i phi(r,X)
 -s(r^2-s^2)/4 partial_i h_zz(s,X) partial_i phi(r,X)}.    (MD13)
```

Every metric point along the path retains the ORIGINAL y, hence
|y|>=g on its bank. For the charged representative h_zz is proportional
to E_g^(5/2) s exp(-E_g s), while h_zi is E_g^(3/2) times a bounded
polynomial in E_g s times the same exponential. The explicit powers
s, s^2 and s(r^2-s^2) in MD13 make its lower path endpoint integrable;
they must not be replaced by a bare endpoint field. At r=0 the scalar
Dirichlet factor and its radial derivative are respectively O(r^(3/2))
and O(r^(1/2)). Combined with dmu_c proportional to dr/sqrt(r), all
these radial integrals are finite even though w(0) is nonzero.

Its one-graviton/two-scalar CREATED component satisfies MD12 with
epsilon'=g, up to a finite polynomial, uniformly over the original
center set. The one-graviton component from contracting the scalar
pair is the already counted P_cc attachment. Its cap support and
plane moments give the same charged indicial domain. One scalar
generator uses the transported cap and radial coefficients, including
tau'=-w''; two charged energy derivatives use finite original plane
moments. Thus this actual first-row piece has the stated joint graph
domain in the charged free product. Both rows occur once; it is not
an additional P correction to the complete K_full.

This result does not put a gap into the BULK action vertices between
the cap and Sigma. Nor does it define a standalone midpoint Q0. The
rows retain their three-slot positive angular ordering before the
original source integration, exactly as in the ordered-row review.

## 5. Exact missing norms for the original cut-touching response

In the admitted product, write F_A^(m,n) for the normalized Fock kernels
of a completed first response, with m charged and n scalar quanta.
For the source-interaction response m=1 and n=0,2,4; the reference
first response has the n=2 sector. For the proposed Hilbert-vector
route, a sufficient graph criterion is

```text
sum_(m,n) [ ||F_A^(m,n)||_2^2
 + ||(sum_(i=1)^m L_g,i+sum_(j=1)^n L_phi,j)F_A^(m,n)||_2^2 ]
                                                        < infinity. (MD14)
```

For a mixed response the relevant free Wick sectors have m=0 or 2
and n=0,2,4,6, after the prescribed contractions, normalization and
contact terms. They need the analogous criterion. MD5 establishes
the completed m=1,n=0 cap sector. MD12--13 establish the described
gapped first-response sectors. MD7--11 show why the remaining
cut-touching kernels cannot be estimated by treating the action or
the basis separately. The object to estimate in MD14 is their SUM,
including the geodesic, source-volume and interface terms.

The research target is a RENORMALIZED perturbative order-G coefficient,
not existence of an interacting vacuum family analytic in the coupling
in the free Fock representation. MD14 is a sufficient Hilbert-vector
route, not a necessary criterion for that target. Individual reference
jets can fail in that representation while the original action's
renormalized, assembled coefficient has a distributional limit.
Accordingly the fixed-basis UV tests above are obstructions to estimates
of separate primitive jets, not proofs of failure of the physical
coefficient. A direct continuity proof for the combined original-action
coefficient, with its prescribed contacts and basis/sewing transport,
is an equally faithful route; no replacement source is required.

Even existence of these ket vectors does not by itself bound every
mixed density response: products of first ket variations and the
moving reference occur in NQ2--3. The additional precise requirement
is the assembled MR2/OD18 integrability in the joint modular weights.
Using m(L_phi) in place of m(L_phi+L_g) would lose the one-graviton
transitions and is not a bound on the same quantity.

The concurrent [positive cut review, PC7--9, lines 180--234](holographic_bulk_positive_cut_response_review_20261025.md)
offers a smaller sufficient norm for its SPECIFIC asymmetric coefficient.
Whiten its B_b,C_c,Z_X,X_c with the same R_v and write them b,c,z,a.
Then its three terms must first be combined:

```text
I_RX(v)=Tr b(v) k_eff(v),
k_eff(v)=c(v)-z(v)a(v)-a(v)z(v),
|I_RX(v)|<=||b(v)||_HS ||k_eff(v)||_HS.                  (MD15)
```

This permits cancellations that the stronger bound
||b||_HS (||c||_HS+2||z||_op||a||_HS) discards. A sufficient condition
is locally uniform, tail-controlled L2(dv v^r) convergence for b and
k_eff, for 0<=r<=r0<1; their product then has the required L1 control.
The individual terms need not have separately bounded norms if the
assembled k_eff is directly defined. Normalization and the OW12
reference prefactor remain those of the positive-cut construction.

MD5 is NOT automatically an estimate of b in MD15. Tracing the scalar
factor first makes a marginal with a different replica sewing; the
full B_b generally also has the other sectors in MD14. A topology
projection after forming MD15 still needs its own continuity proof.
Thus MD15 sharpens the exact missing norm rather than silently closing
it with a marginal norm.

## 6. Surfaces, metric covariance and the feasible next identification

The complete Euclidean tensor K_full has the previously proved weighted
H2 bound, with w=z^(-alpha) cosh(r_o)^delta, alpha+delta<1 and delta<1/2.
The full harmonic inverse sends weighted H^s to H^(s+2), and fixed cap
steps allow 0<s<1/2 with controlled initial and RT first-jet traces.
These are [D2,D9--11, lines 28--250](holographic_bulk_actual_prepared_domain_review_20261025.md).
They justify the actual COMPLETED MEAN source pairing and its compact
approximation; they do not estimate the operator-valued stress kernels
F_A^(1,2) or F_A^(1,4). Nor is the indefinite harmonic inverse a positive
Hilbert covariance for use in MD1 or MR2.

The compact/gapped quantum bounds keep z>=z0 and distance from RT
positive for bulk tests. Removing these conditions requires additional
estimates, not a general density argument. The actual source rows do
reach z=0, but their FIRST-row endpoint powers were retained in MD13.
At higher order a same-endpoint contraction of metric-dependent
geodesic displacements is not controlled by that first-vector norm.
The exact finite action/source prescription must determine such
composite/contact terms before their limit. The cap gap controls
reflection-separated norm contractions; it does not automatically
regularize coincident contractions within one preparation sheet.

Likewise, as a Rindler bulk vertex approaches the horizon/RT surface,
its proper distance from the cut and local modular lapse can vanish.
The constants in the compact proof are not uniform there. Transporting
a proper bulk gauge representative carries a source-volume Ward term
and an RT charge even when its boundary gauge parameter is proper.
The actual charged modes also carry AdS boundary charge. These must
be kept in the canonical basis/gluing map which is to cancel MD7--11;
they are not removed by covariance of a local coordinate calculation.

The feasible bounded advance is therefore definite: the unchanged
completed mean source has a finite free charged interval-BKM form
MD5, and its physical marginal interpretation is conditional on the
explicit product/interface identification. The first gapped dressing
and compact quantum vertex responses also have a joint graph domain.
The full original joint cut response is NOT yet certified. Its next
minimal domain calculation can use the actual covariant cut/basis
transport, showing cancellation of the action's principal AND required
subprincipal pair kernels while retaining its metric-momentum/interface
action, followed by the sufficient vector/resolvent bounds. Alternatively
one can prove continuity directly for the original action's RENORMALIZED
combined coefficient, without separately defining its primitive jets in
free Fock space. MD15 already keeps the cancellation in the assembled
object. Neither route is completed here. This changes no
source and adds no numerical or scalar programme. It leaves the
original joint T2 and its physical E/L identification uncomputed.


## 7. Closeout and receipt

This bounded audit is complete. MD2/MD5a--b specify the free charged
standard completion, MD5 reuses the existing actual I/GI graph proof,
MD9 gives the required canonical principal cancellation, and MD10--11
retain the subprincipal/normal-cut obligation. MD12--14 distinguish
admissible gapped vector estimates from the unproved cut-touching
response; MD15 gives a sharper assembled sufficient norm. None makes
free-Fock analyticity a necessary condition for the renormalized
perturbative target. No old source or mode calculation was rerun.
Only this new review was written; no numerical campaign, external
search, new agent, source, or counterterm scheme was introduced.

Input SHA256 recorded at 16:02 UTC:

```text
holographic_bulk_mixed_resolvent_response_20261025.md
ab1aeafdfb66e44c17a7584f3ce26aef0df4ab16f60768430f6a4f99290edc86
holographic_bulk_ordered_replica_domain_review_20261025.md
267796f685c1fa54798da270652d71a79e22dc75fb2aae07c6689ec2e1ad4f0d
holographic_bulk_boundary_mode_modular_review_20261024.md
1e73bbec4ee949dc058be6710400747bfbb90d4f9cf4631731e628457208329f
holographic_bulk_boundary_mode_completion_20261024.md
c2e203bcab0ac1189681f52af2f2c935fa460e576e4deab07fa7624bae2c28be
holographic_bulk_actual_prepared_domain_review_20261025.md
8274ea4f937b15b6d889e7561e7b5236a87e945ea467e1280bab4a54f50ab377
holographic_bulk_ordered_geodesic_row_review_20261025.md
1ea56bf05733c1af5fe9a6ea693312f7277d660dd8bbd8cddc6ad86ab365a18a
holographic_bulk_initial_york_source_pairing_20261025.md
8715cf69e28ebd82295b33c0a47025002e09b4f82b940e82df8e17fe2f435f09
```

Concurrent parent/collaborator notes were read only in the indicated
scope: normalized quantum response NQ1--13 (NQ14 is not audited here),
and positive-cut response PC1--9 plus its stated normalization issue.
Their hashes at the same receipt were:

```text
holographic_bulk_normalized_quantum_response_20261025.md
814f84b4fcc6454aea53098e049b7e4193290478a9e0481ccc690114ce915c55
holographic_bulk_positive_cut_response_review_20261025.md
08113ff44b08a355c2f8157ea57d2273ab36dcc3bdd85cc0be3e8672db6f3c0b
```

These receipts do not endorse unread later additions. The original
joint gravitational right-cut/interface map, renormalized combined
coefficient limit and selected T2 identification remain open.

