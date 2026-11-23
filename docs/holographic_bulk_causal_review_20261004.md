# Independent Causal Fold Review

October 4, 2026. Bounded review of the leading mixed metric/composite
commutator for the minimally coupled real scalar in AdS3. Sole write scope
is this document. No goals or parent calculations are changed.

**Update:** the final addendum independently verifies the parent's exact
timelike projector residual. It upgrades the earlier prospective
projector test to a demonstrated obstruction to the *uncontracted*
homogeneous-Einstein-mode representation. The actual conserved-source
fold, its possible boundary/constraint completion and the selected
diagram remain open, not disproved.

## Verdict

**Accept the canonical Dyson sign and half-vertex, and the stated physical
discontinuity. Do not yet promote these to a proved AdS3 finite-fold or
symplectic-cut identity for the covariant Landau TT inverse.**

The [Euclidean inverse argument](holographic_bulk_inverse_argument_20261004.md)
and its [independent review](holographic_bulk_inverse_projector_review_20261004.md)
qualify the bulk-only Euclidean convolution in their declared source
scheme. Its continued mixed kernel is a well-defined target for the causal
calculation. The outstanding issue is not a free sign or fit parameter:
it is whether the *same* covariant TT kernel, with its boundary-sensitive
projector, is represented by the canonical operators and slice data used
in the proposed finite-fold and symplectic factorization.

A completely specified canonical gauge-fixed theory, matching Euclidean
state preparation and boundary domain, would make the Dyson identity a
proof: no independently adjustable initial state is then needed. But the
single qualified Euclidean convolution plus an assumed graviton Fock
expansion does not establish that identification. Additional **derived
canonical/junction evidence**, not additional arbitrary physics input,
is required here. No obstruction to eventual completion is proved.

## Evidence Examined

Read the complete inverse argument and inverse review, the
[metric boundary review](holographic_bulk_metric_boundary_review_20261004.md),
and the archived text of
[Bhattacharya and Parrikar, 2512.11754v2](https://arxiv.org/html/2512.11754v2),
especially (4.26)-(4.38) and Appendix E. The paper motivates the causal
fold through contour ordering and cuts the graviton line using a mode
expansion and gravitational symplectic form. Its Appendix E argues that
Euclidean insertions cancel for this mixed commutator. These are the
claims being checked, not independent evidence that our AdS3 inverse
already satisfies every canonical hypothesis.

The nonlocal TT projector is explicit in
[D'Hoker et al., Section 5](https://arxiv.org/html/hep-th/9902042).
For the general junction principle, checked
[Skenderis and van Rees, 0805.0150](https://arxiv.org/pdf/0805.0150),
including its matching prescription: fields match and the combined
Euclidean/Lorentzian action is stationary under variations of join data.
This supports deriving oriented momentum matching from the action; its
scalar example does not prove the present constrained graviton result.

Local source receipts checked in this review:

```text
2512.11754v2.pdf
169b4d656963817f26473702be368d96e807872d1c7a313aad1fd69f0d1d7d8a
2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
holographic_bulk_inverse_argument_20261004.md
2a818bea04476f2ad523533d1d9b3cc36d214ae7d9af36a49b450f846e125c3e
holographic_bulk_inverse_projector_review_20261004.md
69592060e08048dc224f49661da18c6875943fbc5266e4bd3db331db56fc639e
```

The following deductions are this review's independent algebra and
qualification analysis. Parent numerical suites and proposed oscillator
or distribution tests were not rerun or duplicated.

## Canonical Dyson Identity

Introduce a bookkeeping coupling e multiplying the vertex, set to one at
the end. Fix

```text
S_int,L = +(e/2) integral sqrt(-g) h_ab T^ab,
H_I(u) = -(e/2) integral_Sigma_u N sqrt(gamma) h0_ab T0^ab,
C_AB = i <[A,B]>.
```

The lapse and tensor contractions are part of the measure/vertex. The
formula below is not a flat-coordinate integral with these omitted.
Use an interaction picture anchored at the join u=0, with
`U(s,0)=T exp(-i integral_0^s H_I)`. For either sign of s, to first order,

```text
Q_H(s) = Q0(s) + i integral_0^s du [H_I(u),Q0(s)] + O(e^2)
       = Q0(s) - (i e/2) integral_0^s dV_u h0_ab(u)[T0^ab(u),Q0(s)]
         + O(e^2).
```

Assume the free metric and matter algebras commute at all free times,
and the operator at the anchor is indeed `h_H(0)=h0(0)` in these canonical
variables. Then the operator identity is

```text
i [h_H(0),Q_H(s)]
  = (e/2) integral_0^s dV_u [h0(0),h0_ab(u)][T0^ab(u),Q0(s)] + O(e^2).
```

Taking expectations in the zeroth-order state yields

```text
C_hQ(0,s) = -(e/2) integral_0^s dV_u C_hh(0,u) C_TQ(u,s) + O(e^2),
```

provided the expectation of the product of commutators factorizes.
The minus sign is fixed by `(-i)^2=-1`, since each bare commutator is
`-i C`. Replacing the half-vertex by a unit vertex doubles the result.
Replacing a bare commutator by C without its factor of i changes it.
Neither operation is a convention change unless propagated everywhere.

For s<0 the same derivation uses the oriented integral
`integral_0^s=-integral_s^0`. Do not replace it by an unsigned length or
append an additional minus sign. Descriptions in terms of advanced or
retarded legs must reproduce this orientation and the argument ordering
of each C. No positivity claim is implied for their product.

This verifies the proposed algebra conditional on its canonical input.
In a constrained theory the displayed H_I must itself be obtained from
the gauge-fixed or reduced action. For derivative matter couplings,
the leading Legendre transform uses free canonical momenta; lapse,
shift, constraint, boundary and operator-definition terms cannot simply
be assumed absent from that transform.

### State correction and correlations

Write `rho(e)=rho0+e rho1+...`. The contribution from a first-order
Euclidean change of state is proportional to

```text
Tr rho1 i[h0(0),Q0(s)] = 0.
```

This is zero as an **operator**, not merely a cancellation of two vacuum
expectations. No assumption that rho1 factorizes is needed. Thus a
perturbatively correlated Euclidean vacuum correction does not spoil
this cancellation. Its contraction with the first-order commutator
starts one further order in e.

Factorization of the remaining product is a different issue. A product
zeroth-order state suffices. More strongly, if the linear free metric
commutator is a c-number distribution, its factor can be pulled out for
any zeroth-order state, even a correlated one. For a noncentral metric
commutator and a correlated rho0, one instead retains the expectation of
the product, including its connected covariance. Finite oscillator
truncation can make an otherwise central commutator noncentral and must
not be mistaken for an AdS constraint calculation.

There is another distinct caveat: perturbative **operator** corrections
at the anchor. If the quantity denoted h is a dressed or constraint-solved
metric, or a spacetime-nonlocal TT projection, it need not equal an
independent canonical h0 at u=0. For
`h(0)=h0(0)+e h1(0)` and a separately corrected composite, terms such as
`i<[h1(0),Q0(s)]>` or `i<[h0(0),Q1(s)]>` may survive at this order.
Cancellation of rho1 against a zero zeroth-order commutator says nothing
about those terms. Their absence or inclusion must be established from
the common operator prescription, not asserted from state cancellation.

## Physical Discontinuity

Take t_rel to mean the time of the bulk insertion minus that of the
boundary insertion in the ordered correlator `<h(X) Q(b)>`. For the scalar
factor of the qualified Euclidean mixed leg,

```text
D = z^2 + (x-b_x)^2 - t_rel^2,
f^> = z^3 / (D + i0 sgn(t_rel))^3,
f^< = z^3 / (D - i0 sgn(t_rel))^3.
```

The first prescription follows from positive Euclidean relative time
`tau_rel=epsilon+i t_rel`. The distribution identity

```text
(D +/- i0)^(-3) = Pf(D^(-3)) -/+ (i pi/2) delta''(D)
```

therefore gives exactly

```text
i(f^> - f^<) = pi z^3 sgn(t_rel) delta''(D).
```

Consequently the continuation of the specified mixed bulk-only leg is

```text
C_hQ^continued = 3G H_L[pi z^3 sgn(t_rel) delta''(D)],
H_L[F]_ab = (nabla_a nabla_b - g_ab)F.
```

This is for unnormalized `Q=:OO:`. Unit `T2=Q/sqrt(2)` divides it by
sqrt(2). The separate minus sign from differentiating
`exp(-lambda integral J T2)` belongs to a source response, not to the
definition of this vacuum commutator.

The tensor continuation includes `d tau=i dt`, hence the corresponding
i factors for temporal covariant indices. H_L differentiates the entire
distribution, including z^3 and the sign. Away from the boundary, D=0
does not intersect t_rel=0, so sign-derivative terms vanish there as
distributions; this observation must not be used to remove boundary
coincidence terms before a boundary limit. Integer powers have a
nonzero distributional discontinuity despite having no ordinary branch
cut at generic nonsingular real points.

For a direct sign anchor, a positive-frequency oscillator has
`<q(t)q(0)>=exp(-i omega t)/(2 omega)`, so
`i<[q(t),q(0)]>=sin(omega t)/omega`. Reversing the operator order reverses
this. This analytic identity fixes the ordering convention without
fitting any AdS or entropy coefficient.

In the paper's (4.26),(4.28), the displayed first argument
`i(s_x+i epsilon)=-epsilon+i s_x` approaches from negative Euclidean
relative time. With the convention above it is the opposite ordering
from the first term of `i[W^>-W^<]`. The source labels, index continuation
and declared causal convention must be reconciled together. Do not change
the physical ordering to make a later entropy coefficient agree. Appendix
E also prints a schematic second commutator involving T where the
graviton contraction calls for h; the Dyson derivation above does not
depend on treating that schematic expression literally.

## Why The TT Step Is Still Open

The reviewed Euclidean covariance satisfies

```text
L_E G2_E = P2_E,   L_E=-Box_E-2,   G_E=32 pi G G2_E.
```

P2_E is a spacetime-nonlocal projector constructed with scalar/vector
inverses. It is not the canonical equal-time Dirac projector on a
specified Lorentzian slice. The scalar projector term was essential to
the nonzero source pairing. Neither pointwise TT conditions nor the
absence of local physical gravitons identifies these two projectors.

A concrete unresolved test is to continue the **complete** equation and
evaluate, with the same tensor Wick rotation,

```text
L_L C_hh = 32 pi G i Disc(P2_E),
```

including contact terms and the specified boundary domain. This is a
test identity for the continued covariant kernel, not an assertion that
the right side vanishes. The identity part of the Euclidean projector
is local, but its scalar/vector inverse pieces require their own causal
prescriptions. One cannot set their discontinuities to zero merely
because the external points are distinct. Nor can a nonzero discontinuity
of one isolated branch prove a nonzero answer for the complete projector.

In particular, a mode sum over *only homogeneous Einstein solutions*,
with the ordinary Einstein symplectic form, must solve the corresponding
homogeneous equation away from prescribed contacts. If the complete
continued projector leaves a nonzero term on the actual source/test
class, that mode sum alone cannot represent this off-shell covariant
inverse. Gauge/constraint auxiliaries, canonical contact terms, or a
different reduced representative and its boundary contribution must then
be retained explicitly. This is a falsifier of that proposed
representation, not evidence for a new graviton degree of freedom.

The source class matters. An integration by parts against interior
compact conserved tests can kill terms that survive for the extended
boundary-source kernel used here. The Euclidean proof itself gives a
counterexample to dismissing all such terms: its finite radial boundary
pairing survives. Applying a TT projector to a time-windowed source also
requires care: multiplying a conserved tensor by the finite-fold step
functions produces endpoint terms in its divergence. Projection and
restriction to the time slab cannot silently be interchanged.

## Additional Checks That Would Qualify The Fold

1. **Fix the canonical realization.** Derive the quadratic Lorentzian
   action, symplectic form and equal-time brackets in the gauge whose
   covariance is the continued corrected Landau kernel. State whether
   this is a covariant gauge-fixed system or a reduced phase space.
   Include the required constraint/auxiliary sector in the former, or
   Dirac brackets and induced interaction/operator terms in the latter.
   A scalar or oscillator comparison cannot supply these tensor data.

2. **Check the full kernel and jump.** Continue all five reconstructed
   bitensor structures, with scalar/vector projector prescriptions and
   tensor-index factors. Test their Ward identities distributionally and
   compute the jump of the action-derived canonical momentum across
   equal time against admissible spatial tensor tests. Compare with the
   canonical bracket, not an unrestricted component delta function or a
   guessed spatial TT projector. For independent canonical coordinates,
   `i<[h,pi]>=-P_canonical`; argument reversal changes the sign. Temporal
   constrained components require their own brackets. Retain any
   differentiated step-function contacts in the retarded equation.

3. **Derive the joins from the action.** For each Euclidean/Lorentzian
   corner match the induced fields and impose stationarity of the
   oriented action, schematically `delta(-S_E+i S_+-i S_-)=0` with the
   appropriate segments present at that corner. This derives the Wick
   factors and outward-normal signs of the canonical momenta. Match the
   forward/backward fields and momenta at the return fold, constraints,
   boundary sources and admissible residual gauges. Include the
   counterterm contributions to the momenta at the cutoff. The source
   gap makes the preparation collar smooth; it is helpful but is not a
   proof that all these variational boundary terms vanish.

4. **Test an actual tensor fold.** In that common realization, compare
   the finite-s causal convolution, with the derived half-vertex, to
   `3G H_L[i Disc f]` after nontrivial smooth tensor/source smearing for
   both signs of s. Include both a test intersecting null support and a
   disjoint-support zero control. At finite regulator first account for
   junction, conformal-boundary and any horizon flux; then justify its
   removal. Show analytically why the test class identifies the required
   distribution rather than using a few pointwise equalities as proof.
   No fitted amplitude or untracked homogeneous addition is allowed.

5. **Qualify the subsequent slice cut separately.** To pass from the
   fold to the selected modular diagram, prove the completeness/Green
   identity with the renormalized gravitational symplectic form on the
   actual slice. Boundary gravitons and subregion boundary charges cannot
   be omitted because AdS3 has no local Einstein graviton polarizations.
   Show whether a boundary/constraint term augments the naive bulk
   symplectic pairing. Then evaluate the HW charge with the required
   vector one-jet and control transverse/horizon/modular endpoints.

Checks 1-4 can be discharged by a rigorous common-action contour
derivation with proved domain and junction properties; a separate brute
force integral is not logically mandatory in that case. Conversely an
oscillator success plus an unevaluated assumption that the TT covariance
has the same canonical interpretation does not discharge them. Check 5
is needed for the selected diagram even after the mixed fold is qualified.

## Smallest Defensible Next Action

The highest-information next step is **the full-kernel projector/jump
test in check 2, tied to a declared canonical action**, not another test
of the local tensor equation. It decides whether the simple physical-mode
fold is available or whether a constraint/boundary correction must be
derived first. Preserve the continued mixed distribution as the fixed
unfitted target in either case.

If the simple representation fails, the smallest defensible alternative
is to keep the full gauge-fixed contour with its constraint and boundary
terms, or derive an explicitly equivalent reduced representation. Do not
drop the scalar projector term, replace the boundary-source domain by
interior compact tests, or define the fold to equal its target. Such
changes would remove the mechanism already established in the Euclidean
calculation rather than reconstruct it causally.

## Scope Of Acceptance

| Item | Verdict |
| --- | --- |
| Dyson sign, factor and oriented interval | Accepted under the explicit canonical hypotheses |
| First-order Euclidean state correction | Cancels by a zero zeroth-order operator commutator |
| Factorization for correlated states | Requires product state or a central free metric commutator; operator corrections are separate |
| Mixed rational-kernel discontinuity | Accepted with the declared physical ordering and full tensor continuation |
| Euclidean inverse | Prior bounded qualification retained, not independently rerun |
| Actual AdS3 canonical TT fold | Not yet established by the evidence inspected |
| Physical-mode symplectic cut | Uncontracted homogeneous-mode representation fails the exact residual test in the addendum; source-contracted completion remains open |
| Actual surface term, selected diagram and full entropy sum | Not computed or accepted in this review |

No numerical claim, parent test-count claim, complete-order-G claim,
novelty claim or unification claim is made. This review changes only the
assigned document and does not update the active goal.

## Exact Timelike Projector Residual

This addendum independently audits the parent-supplied next falsifier.
It supersedes the earlier statement that the full-projector residual
test remains merely prospective. It does not supersede the conditional
Dyson algebra or the qualifications on conserved-source and surface
contributions.

### Derivation from the full projector equation

Re-read the archived primary equations (5.24),(5.34),(5.39),(5.40) and
cross-checked the [primary text](https://arxiv.org/html/hep-th/9902042).
Let `x=cosh^2(r/2)`, `d=x(x-1)`. Their n=3 specialization is

```text
S0 = -3(2x-1)/(32 pi d^(5/2)),
S1 = (8d+3)/(32 pi d^(5/2)),
n^a n^b n^c' n^d' P2_ab,c'd' = S0+S1.
```

For real Euclidean r>0, `2x-1=cosh r`, `d=sinh^2(r)/4` and the positive
root gives `32 d^(5/2)=sinh^5 r`. Therefore the *complete* radial
projector contraction is

```text
S(r) = [2 cosh^2(r) - 3 cosh(r) + 1]/[pi sinh^5(r)].
```

This is the sum of the vector/mass-zero and scalar-projector pieces in
the defining equation. It is not a residual inferred from retaining only
one auxiliary branch. The local identity/contact part of the projector
does not contribute at the separated points considered below.

For completeness, the radial equation follows independently by the chain
rule applied to (5.24). Since `d/dr=(sinh r/2)d/dx`,

```text
-(2/3)[x(1-x) g_xx + (7/2)(1-2x) g_x - 8g]
   = (2/3)[g_rr + 6 coth(r) g_r + 8g]
   = S(r).
```

This is the contraction of the **tensor** equation `L G2=P2`. It is not
the ordinary scalar Laplacian acting on the radial scalar contraction
of G2. The connection and changing bitensor basis have already been
included in the paper's radial reduction. Replacing it by a scalar wave
operator on `-2g/3` would miss those terms.

### Continuation and sign

Use two global-center events separated by positive global time
`theta in (0,pi)`, before the first antipodal/caustic endpoint. The
positive-frequency branch has `r=epsilon+i theta`, epsilon>0; the reverse
ordering is its complex conjugate. Writing
`N(theta)=2 cos^2(theta)-3 cos(theta)+1`, the limits are

```text
S^> = -i N(theta)/(pi sin^5(theta)),
S^< = +i N(theta)/(pi sin^5(theta)),
C_P = i(S^>-S^<) = 2 N(theta)/(pi sin^5(theta)).
```

The minus i in the first line is essential: `i^5=i`, hence `1/i^5=-i`.
The four radial unit-vector factors have no remaining sign ambiguity
under exchange of their geodesic orientation. At the center the radial
directions are temporal, and the four covariant-index Wick factors give
`i^4=1`. Equivalently the four continued raised radial directions give
the same net factor. Thus this contraction witnesses the temporal
component of the continued tensor equation, not an artificial square
root discontinuity of the chosen frame.

The residual is generically nonzero, not nonzero at every separation.
The numerator factors as `(2cos(theta)-1)(cos(theta)-1)`, so it vanishes
at theta=pi/3 inside this interval. The clean exact witness is instead

```text
C_P(pi/2) = 2/pi,
n^4 E C_GE = 16 pi G C_P,
n^4 E C_GE at theta=pi/2 = 32 G,
```

where `C_GE=i Disc(32 pi G G2)` and `E=L/2`. These are exact identities,
not fitted numerical observations. The witness is separated from both
coincidence and the endpoint at theta=pi. It extends continuously to an
open timelike neighborhood, so it is not an equal-time contact artifact.
Changing to the opposite ordering changes all discontinuity signs
together and does not remove the obstruction.

Independent in-memory SymPy checks in this addendum verified the radial
chain rule for an arbitrary differentiable g, the full S0+S1 numerator,
the two analytic boundary values and their discontinuity, the exact
pi/2 witness and the pi/3 zero. All assertions passed. No differentiation
of the parent's complete continued hypergeometric g or parent numerical
grid was duplicated; that full-kernel implementation test remains the
parent's separate task. The inference here uses the independently checked
defining radial equation of that kernel.

### What is actually ruled out

Suppose this *same uncontracted covariant TT covariance* had a
Pauli-Jordan representation using only mode functions satisfying the
homogeneous linearized Einstein equation, with a distributionally valid
sum and the usual Einstein symplectic normalization. Applying E to the
sum would give zero in either argument. The explicit separated residual
above contradicts that consequence. Therefore this particular
representation is rejected, not merely unverified.

Adding more homogeneous Einstein solutions, changing their vacuum
occupation, or appending an equal-time bulk contact term cannot cancel a
smooth nonzero residual on that timelike neighborhood. A representation
of the same kernel must account for its covariant-gauge projector and
constraint content, or explain an equivalence after source contraction
and boundary terms. This does not require or demonstrate a new physical
polarization. The conclusion is about the off-shell covariant inverse;
it does not invalidate the previously established Euclidean convolution.

In particular, the result is a concrete obstruction to inserting this
kernel unchanged into the bare homogeneous-mode completeness step
underlying the proposed Einstein-only slice cut. It is **not** a proof
that the correctly completed causal fold or selected modular diagram
cannot be calculated.

### Conserved contractions can change the conclusion

The temporal component witness is not a conserved tensor smearing.
The corresponding localized component test has nonzero divergence.
Consequently nonzero `C_P_ab,cd` does not imply a nonzero result after
every physically admissible vertex contraction.

There is a direct conditional cancellation mechanism. Away from local
identity terms, the projector contains symmetrized gradients of vector
inverses and scalar terms with
`D_ab=nabla_a nabla_b-g_ab Box/3`. Against a smooth compact interior
tensor t with vanishing divergence and trace, integration by parts gives

```text
integral sqrt(|g|) t^ab nabla_(a V_b) = 0,
integral sqrt(|g|) t^ab D_ab F = 0,
```

provided the distributions and their pairings are defined on this test
class. These equalities also hold for their continued distributions.
The complete nonlocal projector discontinuity can therefore annihilate
such a test despite the nonzero uncontracted component. For separated
supports no local projector identity term rescues that component test.
This is why a failure of the uncontracted kernel representation is not
automatically failure of a physical exchange amplitude.

Conservation **alone** is weaker. For a conserved but traceful t, the
scalar contraction leaves

```text
integral sqrt(|g|) t^ab D_ab F
  = -(1/3) integral sqrt(|g|) (trace t) Box F + boundary terms.
```

Any cancellation for that case must include the appropriate trace and
constraint sector; it does not follow from a blanket statement that
conserved sources remove gauge terms. The general minimally coupled
scalar stress operator is not traceless. In this particular mixed leg,
the leading `K_Q=3H[u^3]/(16pi)` is TT at separated interior points and
has its distributional continuation, making the stronger cancellation
question relevant. Boundary contact data still require their specified
source prescription.

Most importantly, the actual source/contour is **not** the compact
interior test problem in the displayed zero identities:

1. The Euclidean boundary-sourced leg lies outside the tensor L2 space.
   Its established finite radial boundary pairing is exactly a case
   where a formal conserved-source integration by parts cannot discard
   the boundary term.
2. Restricting a conserved causal leg to `0<u<s` introduces join terms.
   For s>0, schematically,
   `nabla_a[1_(0,s)(u) K^ab] = [delta(u)-delta(u-s)] (partial_a u) K^ab`,
   in addition to any original distributional boundary terms. Negative s
   has the corresponding oriented version. These endpoint products
   require the contour regulator, not an unprescribed value of a step
   function on a singularity.
3. A subregion slice has its own boundary. Moving a projector contribution
   out of a bulk symplectic integral may move it into a constraint,
   horizon or HW surface contribution rather than making it vanish.

It remains possible that the residual cancels in the relevant conserved
contraction, or that a corrected boundary/constraint identity yields the
desired selected contribution. Neither outcome has been shown here.
Conversely the component witness plus the known nonvanishing Euclidean
boundary pairing makes an unqualified claim of automatic cancellation
untenable.

### Revised next discriminator

Keep the exact residual as a required negative control for an
Einstein-only uncontracted cut. The next question is now the **regulated
source-contracted Ward/Green identity on the actual finite contour**:
perform the projector integration by parts without dropping join,
conformal-boundary or subregion-surface terms, and determine which of
them survives with the specified compact boundary preparation and the
causal mixed leg. Derive any corrected cut from the common action and
symplectic domain. Do not tune a homogeneous addition to erase the
residual or discard the scalar projector branch that generated the
qualified Euclidean answer.

The parent also reports a modular delta-double-prime pullback giving an
interior `I=Lie_xi K` with nonzero Euclidean-time weights. That calculation
and its implementation were not reviewed or rerun in this addendum.
Even if independently verified, an interior identity would not supply
the missing surface term or cancel this projector residual by itself.
Those remain distinct gates. The selected diagram remains feasible to
investigate, not declared impossible; the full active goal is unchanged.

## Final Assessment and Augmented Green Identity

Read the now-frozen
[causal protocol](holographic_bulk_causal_protocol_20261004.md), the
projector-continuation implementation in
[the parent script](../scripts/holographic_bulk_causal.py), and its
[test definitions](../tests/test_holographic_bulk_causal.py).
The implementation continues the complete g, differentiates it with the
tensor-derived radial operator, and compares its discontinuity with the
independently specified full projector source. It does not define the
left-hand residual to equal the source or fit a coefficient. The branch
choice at the frozen angles lies within the continuation audited above.

The parent reports analytic limits at theta=.4,.9,1.3 of
`-4.725684949342616`, `-0.19865694389970504`,
`+0.26106813217539576`, final regulator relative errors
`3.92e-9`, `1.42e-9`, `2.29e-10` decreasing with epsilon, and agreement
of the complete-g radial equation with the source discontinuity at about
`1e-60`. These are consistent with the independent exact derivation.
They are **parent-reported runs**, not numerical reproductions by this
review. The reported interior Rindler scalar/tensor controls, regulated
null-cut error below `6.01e-4`, finite-fold errors below `3e-9`, and
nonzero Wightman preparation term about `0.103614` are recorded with the
same provenance. They do not establish the missing AdS3 source Duhamel
identity. No final report replay or full-suite result is asserted here.

**Final bounded decision:** the actual covariant TT homogeneous-mode-only
cut fails its uncontracted equation-of-motion test. Pursue an augmented
Green identity with projector volume and canonical junction terms before
attempting an Einstein-only mode factorization. Do not reject the selected
diagram on this evidence.

### A precise starting identity

Use the Lorentzian TT differential expression `L=-Box-2`. For two smooth
symmetric tensors U,V, or regulated kernels with external indices held
fixed, define the raw Green current

```text
J^a(U,V) = U^bc nabla^a V_bc - V^bc nabla^a U_bc.
```

The product is bilinear, not a Hermitian inner product; insert a complex
conjugate in a chosen argument explicitly if the application requires it.
Metric compatibility gives the exact local identity

```text
nabla_a J^a(U,V) = V^bc (L U)_bc - U^bc (L V)_bc,
integral_boundary D dSigma_a J^a
    = integral_D dV [V.(L U)-U.(L V)].
```

All boundary normals are outward and oriented. This convention fixes the
sign without guessing which slice should carry a minus sign. For a
Lorentzian slab the boundary includes both time slices, the radial cutoff,
and any wedge/horizon boundary or excision tubes. On an SK contour apply
this identity on each segment with the weights inherited from the
oriented action, then impose the joins; do not assume their cancellation.

Take U to be a continued mixed Euclidean/Lorentzian covariance with an
external Euclidean point off the slab, and V a causal covariance with a
fixed second point. The equations of the covariant TT kernel give

```text
L U = 32 pi G P_W,
L V = 32 pi G C_P,
integral_boundary D J(U,V)
    = 32 pi G integral_D [V.P_W-U.C_P].
```

Here `P_W` is the matching analytic continuation of the full Euclidean
projector, and `C_P=i Disc P2`; both include their distributional
prescriptions. Index contractions are on the integrated argument. The
right side is the **projector volume defect** of a source-free
slice-composition argument. It cannot be set to zero componentwise in
view of the verified residual. Its source contraction may still reduce
to boundary terms or cancel, but that must now be evaluated.

For a retarded factor R=Theta C rather than the unwindowed commutator,
the exact product rule adds

```text
L(Theta C) = 32 pi G Theta C_P + J_jump,
J_jump = -2(nabla_a Theta) nabla^a C - (Box Theta) C.
```

Define these products with the contour regulator before taking sharp
limits. The jump includes derivatives of delta functions before their
action on C is reduced. Do not guess its value from an unrestricted
tensor delta. Substitution into the Green identity adds
`- integral_D U.J_jump` to its right side. This term is precisely where
the action-derived canonical bracket and initial/slice evaluation must
be recovered. A second time cutoff creates the corresponding return-fold
jump. Negative s changes the oriented domain rather than the algebra.

These raw tensor Green formulas are proved identities for L, **not yet
the renormalized Einstein symplectic cut**. Derive the latter from the
declared gauge-fixed or reduced action. Its normalization, auxiliary
sector and any exact-divergence improvement relative to J must be kept;
an exact divergence changes subregion charges. Add the source-scheme
counterterm current and the canonical corner variations at the same
cutoff before comparing with the HW surface charge. This avoids importing
the paper's suppressed factors as if they had already been matched.

### Concrete execution order

1. Freeze a finite radial cutoff and finite time slab, retain the
   regulator at null surfaces, and define the auxiliary inverse branches
   and canonical action on every SK segment. Establish the regulated
   Green identity above before any boundary-limit interchange.
2. Evaluate `J_jump` and the Euclidean/Lorentzian and return-fold momenta
   in that action. This supplies the missing canonical cut data, including
   any constraint or operator-definition term. An oscillator bracket is
   a sign control, not a substitute for this calculation.
3. Contract the full projector-volume defect with the actual scalar
   stress/composite legs. Integrate by parts only while recording the
   join, radial and wedge-surface terms. Use the established Euclidean
   finite boundary pairing as a required consistency check. Determine
   whether the defect cancels, becomes a surface contribution, or leaves
   an additional term; do not decide that outcome in advance.
4. Only after this accounting, take the prescribed regulated limits and
   compare the resulting mixed response with the fixed unfitted
   `3G H_L[i Disc f]`. If equality holds, carry the corrected cut into the
   modular integral and evaluate its HW term. Retain the distinct
   matter-volume and other single-scalar diagrams for the full ledger.

This is a specific augmented volume/projector/junction route, not a
claim that source Duhamel composition or the surface calculation has
already been proved. The sole edited artifact remains this review.
