# Finite Original Cap/Fold Projector Pairing Review

October 9, 2026. Independent bounded internal analytic/code review, not
external review or novelty assessment. Only this file is owned and written.
The parent owns the implementation, tests, production computation and reports.
STATUS: BOUNDED REVIEW COMPLETE after direct inspection of the terminal
spatial report. Its six gates pass at the unchanged thresholds. The two
earlier failed reports remain frozen failures. This is sign-off on the
bounded analytic/code review and the final report's finite numerical
accounting, not on rigorous source-continuum control, original two-leg
closure, or completion of the repository's full reconstruction objective.

## Decision and Remaining Obligations

The finite identity in prepared-pairing review (6) is correct for the actual
cap-convolved tensor and the exact compact probe, with the signs and action
factors below. Inspection and independent local checks find no raising,
contraction, tensor-Laplacian or third-jet transformation error in the supplied
parent implementation. These local checks alone do not establish numerical
integrated closure. The terminal spatial report now separately passes that
test: Green residual 1.75743486e-6, Stokes residual 3.30984517e-10, maximum
fold28/40 face change 2.37383227e-5, and maximum probe1024/1536 face change
1.22682131e-10. All are below the unchanged 1e-4 thresholds. The independently
computed Q flux is nonzero and substantial on this specified finite cap/fold,
with its omission changing the balance by .990716775 on the exchange scale.
The history below preserves both earlier reports' failures and diagnosis.
The parent initially reported fold orders 12, 20 and 28 with Green
residuals approximately .1393, .09020 and .0846367 respectively. These are
failures of the prospective 1e-4 gate; improving ordinary Stokes residuals
does not qualify the separate Green balance. A subsequent source refinement
at fixed fold 28 and cap 10/18 reduced the Green residual from .08463636
(probe/preparation 256/64) to .001114886 (384/96), with Stokes error
9.28e-8. This establishes substantial sensitivity to the grouped source
refinement, not continuum-source convergence or integrated Green closure.
The frozen final derivative-step row has Green residual .00111487082639
and still fails the 1e-4 gate. Attribution specifically to probe third jets
awaits the independent preparation control below.

Two reporting qualifications apply to the supplied implementation/protocol:

1. `projector_required` checks only whether omission and projector fractions
   exceed 1e-4. A resolved nonzero correction additionally needs comparison
   with the OBSERVED error/refinement scale, as the protocol itself requires.
   A barely threshold-sized correction and threshold-sized numerical error
   cannot establish that claim. This is a gate/interpretation gap, not an
   identified error in the projector formula.
2. This computation tests the direct original-region identity (6). It does
   not yet close the two ORIGINAL inverse-defined legs in (3), or measure
   the advanced defect in (5b). The protocol's phrase "finite original
   two-leg identity" should be understood with this limitation. Its scope
   flag `second_advanced_defect=False` correctly retains that limitation.

Inputs inspected: [next steps](holographic_bulk_projector_pairing_next_20261009.md),
[prepared review](holographic_bulk_prepared_pairing_review_20261004.md),
[finite fold](../scripts/holographic_bulk_fold.py),
[cap exhaustion](../scripts/holographic_bulk_cap_exhaustion.py),
[compact pair](../scripts/holographic_bulk_compact_pair.py),
[parent implementation](../scripts/holographic_bulk_projector_pairing.py), and
[prospective protocol](holographic_bulk_projector_pairing_protocol_20261009.md).

## Actual Domains and Conventions

Use coordinates (t,r,Y), N=r^2-1, radius one, and

```text
g = diag(-N, 1/N, r^2),  sqrt(|g|)=r,
L = -Box_tensor-2,  E[h]=delta(G-g)=Lh/2 for TT h,
H[c]_ab = nabla_a nabla_b c-g_ab c,  (Box_scalar-3)c=0.
Ecap = [.35,2pi-.35] x [1.4,2.2] x [-.5,.5], t_cap=-i tau,
D = [0,.12] x [1.8,2.1] x [.4,.6].
```

Thus Ecap is `fold.CAP`, while D is `compact_pair.BOX`, NOT `fold.FOLD`.
The old fold's regulated point-source scalar is not this exact compact q_A.
The parent correctly uses the compact source and explicitly records D.
These are finite original-coordinate subregions, not the exhausted contour.

All products are complex bilinear. Keep the full corrected TT U_W and the
actual reflected bra-plus-ket preparation F. No homogeneous replacement of
U_W, no replacement A0=H[F] away from initial Cauchy data, and no added
reflection factor are licensed. In the code's analytically continued
Lorentz-index convention, source gradients are evaluated at -i tau and
indices are raised with the continued Lorentz metric. Cap-time flux has
the additional factor i because partial_t=i partial_tau. Cap volume is
r d tau dr dY without another overall i. Adding Euclidean index rotation
again to this already continued convention would double count it.

Every upper coordinate face has sign + and every lower face sign -.
The directed density for a real fold face is sign*r times its coordinate
current, with no further unit-normal or lapse factor. There are six cap
faces and six fold faces; none is removed for these particular cutoffs.
The initial and final fold faces are both required. Numerical complex
conjugate cap symmetry is a control, not permission to conjugate a leg in
the physical bilinear contraction or discard imaginary residuals.

## Finite Green Derivation

Set C=H[q_A] and define the actual fields

```text
A0(Z) = integral_Ecap U_W(X,Z):H_E[F](X),
Q0(Z) = L_Z A0(Z) = integral_Ecap (L_Z U_W)(X,Z):H_E[F](X).
```

On these separated compact domains differentiation through the cap integral
is legitimate on the fixed analytic branch. Source TT gives a six-face
Stokes representation for A0. The corresponding representation for Q0 has
U replaced by L_Z U, with exactly the same cap faces and complex gradients.
Finite cap integration preserves observation TT. Q0 is also TT: trace
commutes with the rough Laplacian, and the linearized Bianchi identity on
this Einstein background gives div(L A0)=0 for TT A0.

For arbitrary smooth TT tensors A,B, in the current convention of the
prepared review, define

```text
j^a = A^{bc} nabla^a B_bc-B^{bc} nabla^a A_bc,
S^{da} = A^{df} B^a_f-B^{df} A^a_f = -S^{ad},
W^a = 2 nabla_d S^{da}-j^a = 32piG omega_P^a(A,B),
div W = A:(LB)-B:(LA).
```

The last sign follows directly: div j=A:Box B-B:Box A and
div div S=0. It does not use a homogeneous equation. Since LC=C,

```text
div W(A0,C) = A0:C-Q0:C,
div(A0 grad q_A) = A0:C,
div(Q0 grad q_A) = Q0:C.
```

Consequently ordinary Stokes on the SAME D proves

```text
I = integral_D A0:C
  = integral_boundary(D) A0^{ab} partial_b q_A dSigma_a
  = integral_boundary(D) [W^a(A0,C)+Q0^{ab} partial_b q_A] dSigma_a.
```

This is an equality of CLOSED boundary integrals, not a pointwise equality
of their vector integrands, nor an equality separately on each face.
The difference of the two vector fluxes is divergence-free. Likewise the
improvement 2 nabla S integrates to zero over the whole closed boundary,
but its individual face fluxes need not vanish: edge contributions cancel
only after all faces are assembled. Retain the full P current for the
slice/face accounting requested here.

If TT is imperfect numerically, div(A grad q) additionally contains
(div A).grad q+(tr A)q. Trace/divergence residuals therefore matter even
when scalar jets look accurate. They are not independent proof of a
well-resolved second derivative Q0.

## Action and Current Factors

For Q=:OO:/sqrt(2), use

```text
alpha=3/(16pi sqrt(2)),  k=16piG alpha=3G/sqrt(2),
lambda0=k^2/(32piG)=9G/(64pi),
M=k A0,  B=k C,  J=alpha C,  tau_M=alpha Q0,
D_EL=-8piG alpha^2 I=-lambda0 I=-1/2 integral_D M:J.
```

With boundary(D)=Sigma1-Sigma0+Bdy, the preceding identity becomes

```text
D_EL = Omega0(M,B)-Omega1(M,B)-Phi_Bdy(M,B)
       -lambda0 integral_boundary(D) Q0 grad q_A
     = Omega0(M,B)-Omega1(M,B)-Phi_Bdy(M,B)
       -1/2 integral_D B:tau_M.
```

`ward.ordered_currents(...)[0]` is 16piG omega_P, so W is TWICE
its full five-term output. The parent's `green_current` has this factor
and the correct ordered subtraction. `diagram_over_G=-9 I/(64pi)` is
correct for this insertion placement. For preparation action
+lambda integral jQ the state variation is h_prep=-M; its corresponding
source-variation functional reverses sign consistently. Neither a fitted
normalization nor a further factor of two from F is appropriate.

## Covariant Tensor Laplacian

Here is an independently derived formula suitable for checking the parent.
For a lower-index symmetric tensor T define matrices
(C_mu)_a{}^c=Gamma^c_(mu a), and D_mu T=partial_mu T-C_mu T-T C_mu^T.
In coordinate order (t,r,Y),

```text
C_t = [[0,r N,0], [r/N,0,0], [0,0,0]],
C_r = diag(r/N,-r/N,1/r),
C_Y = [[0,0,0], [0,0,1/r], [0,-r N,0]].

Box T = sum_mu g^{mu mu} [D_mu(D_mu T)-Gamma^rho_(mu mu) D_rho T].
```

In this display D_mu(D_mu T) acts on the two tensor slots; the explicit
last term is essential for the derivative slot. Put b=3r-1/r. An expanded
formula, with only ordinary diagonal second derivatives, is

```text
Box_s T = -T_tt/N + N T_rr + T_YY/r^2 + b T_r,
Box T = Box_s T
 -2 sum_mu g^{mu mu} (C_mu partial_mu T+partial_mu T C_mu^T)
 +sum_mu g^{mu mu} (C_mu^2 T+2 C_mu T C_mu^T+T (C_mu^T)^2)
 -N (C_r' T+T (C_r')^T) -b (C_r T+T C_r^T),
L T = -Box T-2T.
```

The prime is an ordinary r derivative. No mixed ordinary second derivative
is required because the metric is diagonal. The scalar operator applied
componentwise is NOT the tensor operator. It misses both slot connections,
their derivatives and their quadratic terms.

Parent `operator_jet` uses g=Gamma[:,axis,:]=C_axis^T, so its transposes
are correct. Its `twice` expression differentiates the covariant first
jet and subtracts all three lower-slot connections. `dgamma` contains the
correct r derivatives. Its 13 evaluations (center plus four per axis)
give fourth-order centered first and diagonal second derivatives. They
differentiate the actual cap convolution, not a desired residual.

## Independent Checks Performed

Only inline, read-only local calculations were run, with Python bytecode
writes disabled. No parent production integrations or test suite were
duplicated. Standalone SymPy derived Gamma from the metric, then checked
the nested and expanded Laplacians on a generic symmetric polynomial
tensor. Their simplified difference is the zero matrix. An initial direct
structural equality returned False because the expressions had different
forms; explicit simplification resolved it to zero in all nine entries.
Box(g)=0 was exact. For f=exp(3Y)/r^3, the NONZERO descendant H[f] had
exactly zero trace, divergence and Codazzi residual, and L H[f]=H[f].
This manufactured eigenfield was an operator control only, never a
replacement for the actual inverse-defined A0.

After receiving the parent code, independent spot checks gave:

| Check | Observation / step | Relative residual |
| --- | --- | --- |
| Parent L versus symbolic generic complex polynomial L | (.03,1.85,.44), .001 | 4.84e-11 |
| Same | (.10,2.05,.56), .001 | 5.83e-11 |
| Collapsed cap tensor versus explicit six raw U columns | (.07,1.95,.5), cap orders 3/4, source 64 | 1.66e-15 |
| Transformed covariant probe third jet versus differentiated Rindler H | (.07,1.95,.5), probe 384, .001 | 8.35e-6 |
| Same | step .0005 | 5.20e-7 |
| Same | step .00025 | 3.25e-8 |

The generic tensor used was (1+i/3) times the symmetric matrix with upper
triangle (1+tr+Y^2, tY+r^2, t^2+rY, 2+rY+t^2, rt+Y, 3+r^2+tY).
The last check differentiates `compact_pair.rindler_jet` and adds Rindler
connections, independently of the analytic third-jet transformation.
Its approximately factor-16 improvements support that transformation.

In `cap_response`, the two mixed structures are respectively
2*c2*M T M^T and 2*c4*[a (M T b)^T+(M T b) a^T], with the code's
zero-based coefficient numbering. These agree with the explicit raw
bitensor contraction. In `block`, A:C raises BOTH tensor slots; a face
flux raises both indices in A_axis,b or Q_axis,b. Full 3-by-3 sums already
count symmetric off-diagonal entries correctly. No extra factor two is
needed there. `probe_jet` transforms all THREE slots of nabla H by the
Jacobian; since `descendant` already returns a covariant derivative, no
additional derivative of that Jacobian belongs in this transformation.

## Derivative and Quadrature Controls

The existing prospective separation of fold, cap, source and derivative
refinements is necessary. Local operator checks cannot replace convergence
of I_W and I_Q separately. The six configurations change both prepared
and probe source orders together in the source refinement, and both cap
spatial and time orders together in the cap refinement. These are useful
grouped controls; if a failure needs attribution, vary the paired orders
one at a time. Do not infer separate source error bounds from a possible
cancellation between those simultaneous changes.

Keep the same cap nodes, panels and branch at every observation stencil
point. Check that the whole stencil remains separated from the cap and
inside r>1. The fixed cutoffs do so for the stated steps. Ordinary real
centered differences are appropriate for complex-valued A0. An
imaginary-part-only complex-step rule would be wrong for a generally
complex field and does not apply to the nonanalytic bump implementation.

Second derivatives amplify evaluation roundoff approximately as h^-2.
Use a step ladder and look for truncation reduction followed by a floor;
halving h indefinitely is not evidence of improvement. The parent reports
actual Q0 step changes below 9.44e-7 at its three control points with
visible roundoff, and cap-volume/six-face discrepancies below 1.33e-7.
These are parent-reported local controls, not an independently replayed
production report or a high-precision error certificate.

Also parent-reported: at (.06,1.95,.5), cap 8/14/64, A-step .002,
probe order 256, the expected div W=A0:C-Q0:C was
.00517482248046035-3.77e-9 i. Numerical divergence steps
.001, .0005, .00025, .000125, .0000625 gave relative errors
3.00852, .188084, .0117546, .000736011, 7.24270e-5. The last numerical
value was .005174449034568873+2.80e-8 i. Retain all five rows, including
failures. This supports the local identity with severe derivative
conditioning; it does NOT establish an integrated identity. The parent
reports original Stokes errors 3.26e-4, 4.89e-6, 1.267e-7 at fold orders
12,20,28, while the Green failures stated above persist. Neither a
formula error nor a particular face-quadrature explanation follows from
these data alone. The subsequent source-refinement evidence and the now
frozen final derivative-step row are recorded below.

### Source-Refinement Update

The parent subsequently reports, at fold order 28 and cap orders 10/18,
Green residual .08463636 for probe/preparation orders 256/64, versus
.001114886 for 384/96. The latter has Stokes residual 9.28e-8. Thus a
spatial-only diagnosis is unsupported: the grouped source change has a
large effect. The proposed independent prepared-source control and probe
orders 512/768/1024 are appropriate bounded follow-ups. Retain the original
six configurations and thresholds; later evidence supplements their
failures instead of replacing them. These new values are parent-reported,
not independently replayed by this reviewer.

Caching cap fields across probe orders is valid: A0, nabla A0 and Q0 do
not depend on the probe. A cache must distinguish observation coordinates,
cap spatial/time orders, PREPARED source order and derivative step (for
the derivative entries), and hold the same cap domain, panels, branch and
kernel version fixed. Changing the preparation order or derivative step
requires the corresponding new entries. Cached tensors must not be
mutated by subsequent contractions. Keep all directed fold faces and
their weights in the integration; caching does not license face removal.
No implementation of this proposed cache was supplied or inspected yet.

Once probe-source convergence is supported at fixed fold/cap settings,
repeat a fold-order comparison at the refined probe-source order. The
earlier fold 20/28 comparison at probe order 256 cannot qualify spatial
convergence of the changed integrand. Probe-source and face-quadrature
errors can interact strongly in the sharply varying third jets. In fact,
at positive interior depth each finite spatial source sum still has smooth
scalar summands satisfying the bulk scalar equation; the exact Green
identity is not reserved for the continuum source integral. An improved
aggregate Green residual after changing source order therefore does not
by itself isolate continuum-source error from how the fold rule resolves
that source approximation. Inspect I_W and I_Q and their faces separately,
alongside the source changes in the probe jets.

### Frozen v1: Direct Inspection and Failure Analysis

The reviewer directly read the [frozen v1 report](../data/derived/holographic-bulk-projector-pairing-v1/report.json)
and independently recomputed its aggregate refinements and face sums.
Its SHA-256 at inspection was
`205998d872d872c6849dbccd4beea3856578707afd70bd659e24422e84134b90`.
All ELEVEN recorded provenance hashes match the current referenced files,
including the parent implementation, tests and prospective protocol.
This verifies the inspected files against the report, not a numerical
production replay. Eight of ten gates pass; `original_green` and
`quadrature_refinements` fail, and `all_gates_pass` is false.

The finest configuration is (28,10,18,384,96,.001). Let
S=max(abs(I_volume),abs(I_Uface))=4.82003803023739e-4.
The actual complex aggregates are

```text
I_volume = -4.82003758274377e-4 - 1.77967e-19 i,
I_Uface  = -4.82003803023739e-4 - 8.74896e-20 i,
I_Wface  = -3.93804401148043e-6 + 2.45988e-14 i,
I_Qface  = -4.77528387034061e-4 - 1.51082e-12 i,
I_Uface-I_Wface-I_Qface = -5.37371978197917e-7 + 1.48622e-12 i.
```

The normalized Stokes discrepancy is 9.28402678e-8; the normalized Green
discrepancy is .00111487082639, or 11.15 times its allowed threshold.
Halving the A0 derivative step changes the Green discrepancy by only
about 1.55e-8 on this scale. It does not cure the failure.

The following independently recomputed changes use the same finest S.
They show which aggregate actually drives each refinement failure:

| Refinement | abs(delta volume)/S | abs(delta U)/S | abs(delta W)/S | abs(delta Q)/S |
| --- | --- | --- | --- | --- |
| Fold 12 to 20, source 256/64 | 3.278e-4 | 3.122e-6 | .22954113 | 9.992e-7 |
| Fold 20 to 28, source 256/64 | 4.982e-6 | 3.077e-8 | .0055637873 | 3.864e-8 |
| Cap 8/14 to 10/18 | 1.022e-7 | 1.022e-7 | 4.204e-6 | 3.771e-6 |
| Sources 256/64 to 384/96 | 2.388e-8 | 1.003e-8 | .0835214707 | 8.503e-9 |
| A0 derivative step .002 to .001 | 0 | 0 | 5.948e-10 | 1.569e-8 |

Thus BOTH the recorded fold and source refinement gates fail. The small
source changes in volume, U and Q do not qualify the W-current source
quadrature. The cap and derivative aggregate controls pass on their
declared scales. Local actual-Q derivative changes reach 9.434e-7 and
can increase when the step shrinks; those controls remain consistent
with the already noted roundoff floor, not an extrapolated precision claim.

All six finest directed faces, showing real parts without suppressing the
complex totals above, are:

| Face | U flux | W flux | Q flux |
| --- | --- | --- | --- |
| Lower t | 2.81352847e-5 | -.0503108192200 | 3.84659417e-5 |
| Upper t | -1.98657252e-4 | -.0863497459510 | -2.59747506e-4 |
| Lower r | -3.91182988e-4 | .106917597054 | -3.52980688e-4 |
| Upper r | 8.67314769e-5 | .0334218920102 | 9.22748362e-5 |
| Lower Y | 2.12709425e-5 | .00295715808186 | 1.08690067e-5 |
| Upper Y | -2.83012669e-5 | -.00664002001869 | -6.40997720e-6 |

Recomputed sum(abs(face))/abs(sum(face)) is 1.56488 for U, 72776.54
for W, and 1.59309 for Q. In units of S their absolute face sums are
1.56488, 594.59538 and 1.57830 respectively. The W sum therefore results
from severe cancellation among much larger faces, whereas the Q total
does not. This is a measured conditioning issue, not proof of an
unidentified formula error. A closure tolerance of 1e-4*S corresponds
to roughly 1.68e-7 of the W absolute face sum; small relative errors in
the large individual W faces can readily exceed the requested balance.

The grouped source change moves the lower-r W face by -3.51773123e-5,
the upper-t W face by -6.96919462e-6 and the lower-Y W face by
+1.82354007e-6. Those movements dominate the net W change
-4.02576665e-5. None of these faces can be omitted. Conversely the cap
refinement changes the lower-Y Q face by -1.84139710e-8, larger than
the net Q cap change 1.81779447e-9; aggregate convergence does hide some
face cancellation even in the much better-conditioned Q sector.

For significance, abs(I_Qface)/S=.99071497785 while omission of Q gives
abs(I_Uface-I_Wface)/S=.99182984867. Their difference is the unresolved
Green discrepancy. The observed Q flux is about 889 times the finest
Green residual, 11.86 times the largest recorded prospective refinement
(the source change), and 178 times the fold 20/28 change. Including the
retained fold 12/20 failure gives the more conservative ratio 4.32 to
the largest observed aggregate change; Q is also 7.11 times the coarsest
Green discrepancy. Across ALL six configurations the largest pairwise
change of Q itself is only 4.7404e-6*S. These comparisons support a
substantial, numerically stable Q flux WITHIN THE SAMPLED configurations,
well beyond every observed aggregate discrepancy. They are empirical
comparisons, not rigorous upper bounds on untested source or spatial error.

Both I_Qface and I_Uface are negative in this convention. Multiplication
by -lambda0 makes the projector contribution to D_EL positive, consistent
with the insertion sign already derived; it is not a compensating sign
mistake. The qualified original Stokes balance and the stable Q flux do
not upgrade the FAILED W+Q balance into verified original-contour closure.
The `projector_required` gate alone still cannot supply that upgrade.

The parent reports five new tests passing and a full run of 437 tests
in 462.624 seconds, with 436 passes and the known coarse Ward failure.
Those test outcomes were supplied by the parent, not independently
replayed or checked against a test log in this bounded review. The five
supplementary numerical-divergence rows are likewise parent-reported in
the preceding section; they are not additional rows in this frozen JSON.

Later parent verification update: the fresh full original-v1 replay matched
the frozen report, retaining eight of ten passing gates and the intentional
exit status 1 for its two scientific failures. This is reproducibility of
a failed report, not an all-pass scientific result. The expanded full suite
ran 439 tests in 402.242 seconds: 438 passed, with the same coarse Ward
failure; all seven new original/cache tests passed. These terminal outcomes
remain parent-reported rather than an independent reviewer execution.

The reviewer supports considering ONE bounded follow-up with cached cap
jets, fixed physics and the original retained failure report: separate
probe-source changes from a prepared-source control, inspect each W face,
and test fold convergence at the refined probe order before any closure
claim. The current stencil control is already far smaller than the
unresolved balance; there is no numerical justification here for treating
its further reduction as the primary remedy. The follow-up is now
implemented as inspected below; its results and any resulting numerical
source-convergence qualification remain pending.

### Follow-Up Module Inspection Before Results

The reviewer inspected [projector_source.py](../scripts/holographic_bulk_projector_source.py),
its [protocol](holographic_bulk_projector_source_protocol_20261009.md), and
its two focused tests after the parent supplied them. No new physics or
identity-sign change appears. The batch fixes cap orders 10/18, preparation
order 96 and derivative step .001. It varies only probe order at fixed
fold 28 through 384,512,768,1024 and compares fold 20/28 at probe 1024.
This isolates probe dependence that the original grouped source change
could not isolate. It does NOT supply the earlier contemplated separate
preparation-order test. The scope flag
`prepared_source_error_separately_bounded=False` correctly records that
restriction; any new success must retain it.

`cache_block` regenerates A0 and, at each FACE point, calls the unchanged
`base.operator_jet` to obtain nabla A0 and Q0. There is no use of I_U-I_W
or any other desired balance residual to construct Q0. Volume-point da/Q
arrays are zero placeholders only: the volume branch consumes A0 alone
and never uses them as physical jets. The 45 entries unpack as 9 tensor,
27 covariant first-derivative, and 9 projector components consistently.
`pool.map` preserves the order of point blocks; group reconstruction pairs
them with the same nodes and weights. Each directed weight and radial
volume density is applied once. `evaluate_block` reads the fields without
mutating them, while recomputing all probe jets at the requested order.
Both real and imaginary parts of all faces remain in the report.

This is a run-local cache regenerated separately for each fold rule,
with cap constants fixed throughout. It is not a persistent cache keyed
too weakly for changing preparation/step parameters. The new base-match
gate compares every face and every aggregate at fold28/probe384 with the
frozen old finest row, at 1e-8 on the original exchange scale. That is an
appropriate control of the cache refactor, subject to examining the
result. The old v1 inputs are imported, not edited or overwritten.

The new per-face gate prevents a pair of opposite face errors from hiding
in an unchanged aggregate. `absolute_face_sum` is the sum of moduli of
the six already integrated complex face values, not the quadrature of
the absolute pointwise face density. It diagnoses cancellation BETWEEN
faces; it is not a bound on cancellation WITHIN a face.

`observed_relative_uncertainty` is a maximum of the finest closure
discrepancies and the final probe768/1024 and fold20/28 aggregate and
individual-face changes. The factor-ten significance gate is therefore
an explicit empirical comparison with those selected follow-up controls.
It is not a rigorous total uncertainty, does not sum six possible face
errors, and does not include a separate preparation control, inherited
cap/stencil errors, or the coarse historical changes. Those distinctions
must remain visible when interpreting the result. In particular the old
fold12/20 change gives Q/error about 4.32, not greater than ten; a future
passing factor-ten gate must not be described as exceeding ten times
EVERY historical discrepancy. The historical comparisons above remain.

All intermediate probe rows are retained, although only the last probe
pair enters the convergence gate. Inspect the whole 384/512/768/1024
sequence for accidental agreement or nonmonotonicity before qualifying
the sampled source refinement. A passing refined result may supersede
the diagnostic limitation of the coarse source approximation but cannot
retroactively turn the original v1 failed gates into passes. The frozen
source report has now been inspected as recorded next.

### Frozen Source Follow-Up and Final Spatial Proposal

The reviewer directly inspected the [source-follow-up report](../data/derived/holographic-bulk-projector-source-v1/report.json),
SHA-256 `f8525e65eaa60a738dc50b18fe75d97c01002981b46e4ff0b38eea35b9575eba`.
All six recorded provenance hashes match. Rechecking all eleven inherited
original-v1 provenance entries also found no mismatch. The source report
has six of seven gates passing; `fold_refinement` is false and the overall
report remains failed. Its fold28/probe384 row matches the old finest
row exactly, including all complex faces, verifying the cache refactor
on that shared configuration.

At fixed fold28, cap10/18, prepared96 and derivative step .001, the source
sequence is now isolated:

| Probe order | Green residual | Aggregate change to next probe order | Maximum face change to next |
| --- | --- | --- | --- |
| 384 | 1.11487083e-3 | 1.12693077e-3 | 6.24695134e-4 |
| 512 | 1.20599537e-5 | 1.37647875e-5 | 1.24746085e-5 |
| 768 | 1.70483698e-6 | 2.20070790e-9 | 4.61740877e-9 |
| 1024 | 1.70703768e-6 | not applicable | not applicable |

Changes use the finest original exchange scale. The successive change
reduction, including all faces, supports numerical probe-source convergence
on this sampled fold rule. Green residuals need not decrease strictly:
the small 768/1024 rise is much smaller than the remaining fold discrepancy.
The independently varied probe alone accounts for the earlier large W
movement, now without changing the prepared-source approximation.

The finest Stokes residual is 9.22622522e-8. At probe1024 the actual sums are

```text
I_volume = -4.82003758548072e-4 - 1.77967e-19 i,
I_Uface  = -4.82003803018829e-4 - 8.74896e-20 i,
I_Wface  = -4.47459318875590e-6 + 2.45988e-14 i,
I_Qface  = -4.77528387032761e-4 - 1.51082e-12 i,
I_Uface-I_Wface-I_Qface = -8.22797312e-10 + 1.48622e-12 i.
```

Q retains its sign and fraction .99071497785 of the original exchange
scale. The W between-face cancellation ratio is still about 64049.91;
the Q ratio remains 1.59309. Passing the finest algebraic balance does
not prove spatial convergence of these individually large W face terms.

Indeed the fold20/probe1024 row has Green residual 7.26463334e-4, and
fold20/28 changes are 7.28088734e-4 aggregate and 9.22767341e-4 maximum
face. The maximum is the LOWER-r W face. The upper-Y W face also fails
at 1.35060639e-4. The other W-face changes are 3.71142517e-5 (lower t),
6.37459016e-9 (upper t), 8.45906889e-5 (upper r), and 1.21479054e-5
(lower Y). All use the same original exchange scale; none is normalized
to the much larger face itself. Thus the remaining spatial failure is
specific and preserved, not inferred from a strict-monotonicity demand.

The new empirical uncertainty is 9.22767341e-4, determined by that lower-r
face change. Q is about 1073.63 times this quantity, so the new factor-ten
significance gate genuinely passes for its declared controls despite
failure of the separate spatial criterion. This does not erase the
earlier larger coarse failures or certify a prepared-source error bound.

No objection to ONE final spatial control at order40 on the same domain,
cap orders, preparation order, branch and derivative step. The comparisons
must remain independent: compare order28/probe1024 with order40/probe1024,
then order40/probe1024 with order40/probe1536 using the shared order40 cap
cache. Comparing order28/probe1024 directly with order40/probe1536 alone
would confound source and spatial changes. Retain both finest closure
tests, all six complex face comparisons and their absolute sums, and the
unchanged 1e-4 thresholds. No surface or endpoint may be dropped to meet
them. The original two failed reports remain frozen evidence. This review
stays open for that final spatial report and does not propose another
physics branch or preauthorize a passing outcome.

The parent subsequently supplied [projector_spatial.py](../scripts/holographic_bulk_projector_spatial.py)
and its [prospective protocol](holographic_bulk_projector_spatial_protocol_20261009.md).
Inspection confirms the two separate comparisons above, a regenerated
order40 cache, inherited independent Q construction, and unchanged
thresholds. The final gates use the probe1536 closure and both refinement
comparisons, including every face. Both order40 closure rows will also
be inspected directly. The reference is the frozen source report's last
row, confirmed above to be fold28/probe1024. No additional formula or
cache mutation is introduced by this thin orchestration. Its significance
quantity retains the same empirical, non-rigorous interpretation. Order40
is the explicit ceiling for this batch: if its spatial gate fails, record
the obstruction without escalating grids or changing criteria. The review
will finalize only after the terminal spatial report is available.

The supplied [results draft](holographic_bulk_projector_pairing_results_20261009.md)
and [conditional next steps](holographic_bulk_original_two_leg_next_20261009.md)
retain the wider scope and the two failed reports. At inspection, the
next-step phrase "completed one-source identity" was premature as numerical
qualification while the final spatial gate was pending; the analytic
identity is established but the numerical qualification is conditional.
The parent was also notified that the results draft's original-replay
status lagged its subsequent terminal replay update. No parent document
was edited by this reviewer.

### Terminal Spatial Report: Bounded Qualification

The reviewer directly read the [terminal spatial report](../data/derived/holographic-bulk-projector-spatial-v1/report.json)
after it appeared, with SHA-256
`83b1cdd9412a0cd84134bedd8bcf8a07f84c4debe0796242168f409de75b200d`.
All six spatial provenance entries match. All six source-report entries
and all eleven original-report entries also still match, including the
two frozen failed reports themselves through the provenance chain.
The final report has `all_gates_pass=True`: six of six gates pass.
Both order40 closure rows pass; there is no need or authorization for
further grids in this batch.

A final independent arithmetic pass, after the parent confirmed the
terminal spatial report, checked all thirteen saved rows across the three
reports. From the complex faces it reconstructed each aggregate, Stokes
and Green residual, projector fraction, omission ratio, absolute face sum
where stored, and canonical diagram factor. It then reconstructed every
source and spatial refinement, every individual-face difference, both
empirical uncertainty measures and ALL source/spatial gates without
calling either report-generating module. All checks matched: source six
of seven with its spatial failure retained, spatial six of six. All three
report hashes and all 23 provenance entries remained unchanged. This also
confirms that the orchestration examined before production is the code
identified by the frozen reports, not a later modified implementation.

The reviewer independently recomputed the fold28/40 and probe1024/1536
changes from the saved complex volume, aggregates and individual faces.
The aggregate and maximum-face values reproduce the saved report exactly:

| Final check | Relative discrepancy on the declared scale |
| --- | --- |
| Order40/probe1024 Stokes | 3.30986767e-10 |
| Order40/probe1024 Green | 1.75738854e-6 |
| Order40/probe1536 Stokes | 3.30984517e-10 |
| Order40/probe1536 Green | 1.75743486e-6 |
| Fold28/40 aggregate at probe1024 | 9.19394275e-8 |
| Fold28/40 maximum individual face | 2.37383227e-5 |
| Probe1024/1536 aggregate at fold40 | 4.63135123e-11 |
| Probe1024/1536 maximum individual face | 1.22682131e-10 |

The largest remaining fold change is the upper-Y W face; the lower-r
W-face change is 1.96802059e-5. Both now pass on the ORIGINAL exchange
scale, not a larger face-dependent denominator. In contrast to a check
of the aggregate alone, the individual-face gate exposes changes over
two orders of magnitude larger than the net fold change and still passes.

At fold40/probe1536, S=4.820038028631861e-4 and

```text
I_volume = -4.82003802863186e-4 + 6.72264e-20 i,
I_Uface  = -4.82003802703650e-4 - 1.09294e-19 i,
I_Wface  = -4.47454951043279e-6 - 6.52263e-15 i,
I_Qface  = -4.77528406103555e-4 + 1.03287e-12 i,
I_Uface-I_Wface-I_Qface = -8.47089662e-10 - 1.02634e-12 i,
D_EL/G = 2.15756121979034e-5 - 3.00921e-21 i.
```

The displayed digits identify the report, not certified rounding-error
bounds. The qualified conclusion is numerical closure at the prospective
1e-4 tolerance under the stated controls. The nonzero residual near
1.76e-6 is not explained away or extrapolated to exact zero. The identity
itself follows analytically from the actual TT cap convolution above.

Q's magnitude is .99071501774 times S; omitting Q produces discrepancy
.99071677517. The report's selected empirical error measure is
2.37383227e-5, and Q exceeds it by a factor 41734.84, comfortably above
the factor-ten criterion. Q has the same negative sign as I_U; its
physical contribution -lambda0 I_Q to the insertion is positive. This
is a verified substantial finite projector contribution within this
numerical test, not 99 percent of an entropy or of an exhausted diagram.

The final absolute face sums are 7.54279211e-4 (U), .286597273645 (W)
and 7.60747928e-4 (Q). Their respective between-face cancellation ratios
are 1.56488, 64050.53 and 1.59309. Thus the final qualification retains
and resolves the large W-face cancellation at the declared tolerance;
it does not silently remove any face or substitute a scalar current.

The factor 41734.84 compares with the FINAL REPORT'S controls. It is not
a claim about all historical failures: the old fold12/20 discrepancy
still gives Q/error about 4.32, and the original grouped-source and cap
controls keep their original status. Even the inherited cap refinement's
largest Q-face change (about 3.82e-5*S) is larger than the final report's
selected 2.37e-5 measure, though both are below 1e-4 and far below Q.
No rigorous global error bound or separately certified prepared-source
bound is inferred by combining these empirical comparisons.

No sign, raising, tensor-operator or circular-Q construction issue was
found. The actual Q came from differentiating the full cap convolution,
the current from independent first tensor jets, and the original exchange
from volume/U-face integrals. The fixed sources, original finite regions,
cap banks, all faces and canonical action factors have been retained.
The order40 result resolves the bounded numerical obstruction without
waiving the failed order20/28 gate or revising either earlier report.

At final reviewer inspection, original-v1 full replay agreement was
reported terminal by the parent. The source replay had not yet been
reported terminal, and the parent confirmed that full spatial replay had
STARTED with 16 workers; no terminal spatial-replay result was supplied.
The reviewer performed saved-report and provenance checks, not these
expensive production replays. Final parent closeout must state their
actual terminal outcomes separately; this bounded review does not claim
a replay that has not been observed.

The finite equation (6) numerical subproblem can now be treated as
qualified at its declared tolerance and used to motivate the conditional
two-leg source/contact task. Equation (3), the finite R_f-kH[q_A]
mismatch, both original projector legs, contacts, removed-cutoff limits,
actual modular-source extension, physical operator/surface identification,
matter and state-map ledger remain outstanding. The full objective is
unchanged. This ends the requested bounded analytic/code review, not
the broader reconstruction or a novelty assessment.

For the final decision, retain each fold face for U, W and Q, all complex
aggregate values, and the coarse rows. Compare the resolved Q flux and
omission residual with the observed refinements and closure residuals on
the common scale. If large face terms cancel, also inspect their absolute
sum and per-face convergence; a small aggregate can hide unresolved face
error. A nonzero local Q0 norm does not prove a nonzero integrated flux.
Conversely a failed `projector_required` gate could mean a resolved zero
or an unresolved effect; the other errors must decide which.

## Scope and Archived Evidence

The actual finite A0 is not Codazzi in general. The special descendant
identity reducing the Einstein current to a pure edge charge cannot be
used on its whole off-slice history. To compare with the original fixed
causal fold R_f, retain r_f=R_f-kH[q_A] and subtract Omega0(M,r_f) from
the direct formula for D_EL-Omega0(M,kH[q_A]). Its sourced balance carries
the second projector. Only the established ordered LOCAL Cauchy limit
removes the initial mismatch; finite cutoffs do not do so automatically.

No terminal or lateral current is zero here merely by calling q_A compact.
A larger domain may remove a face only when the source support proof
places a neighborhood of that face outside all relevant probe jets.
The later conformal face can see the actual nonnormalizable source.
An initial normalizable estimate or a compact diagnostic separated from
RT does not remove the actual prepared nonzero RT profile or establish
uniform control for the preparation-derived modular source family.

No limit interchange, exhausted original inverse-pair estimate, advanced
window-contact cancellation, physical homogeneous graviton completeness,
entropy value, or completed source/state map is established here. Retain
both projector sources, gauge and source-stress charges, physical surface
and matter terms in the wider ledger. Internal review is not a novelty
assessment and does not authorize those missing identifications.

Local archived sources were used; no new source retrieval was required.
All eight PDF/text receipts declared in `holographic_bulk_exchange.py`
and `holographic_bulk_ward.py` matched SHA-256 checks during this review.
The archived inverse paper [hep-th/9902042 text](../data/derived/holographic-bulk-inverse-v1/hep-th-9902042v1.txt)
has the sourced TT inverse equation (5.13), with its spin-2 projector;
it supplies no reason to set L U_W to zero. The archived current paper
[1201.0463 text](../data/derived/holographic-bulk-ward-v1/1201.0463v4.txt),
equations (19)-(23), fixes the potential/current framework. Ordering and
sign here follow the explicitly declared prepared-review convention.
The other checked archives are 2512.11754v2 and gr-qc/9403028v1.

Final bounded outcome: equation (6)'s actual finite cap/fold accounting
passes the terminal spatial report's unchanged numerical criteria with
an independently evaluated, substantial Q flux. Both earlier failed
reports remain failed. No rigorous source-continuum bound, original
two-region inverse-pair closure, removed-cutoff result, entropy value or
full-objective completion is claimed. Replay status remains distinguished
from saved-report inspection as recorded above.
