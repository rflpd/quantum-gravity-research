# Direct metric-row replica coefficient: actual-source and actual-cap checkpoint

2026-10-28. The direct geodesic metric row now has a controlled replica
derivative, including its changing geodesic coefficient and scalar legs.
Its scalar-closed coefficient extends continuously to the ACTUAL cap in
the FIXED reference tensor/angle/window/word pairing. This is a necessary
part of the gravitational calculation, not its complete mixed response,
an entropy value, new physics or external peer review.

The previous goal turn was progress: it established and froze the actual
finite scalar geodesic family with395 provenance hashes. This turn advances
the metric dependence of that original family; it does not redefine the
goal around a more convenient source or smooth radial profile.

## What is now controlled

For g_n=z^-2 dz^2+gamma_n,ij dx^i dx^j, the defining-coordinate variation
obeys xi^z=z int_0^z s h_zz ds/2 and
xi^i=int_0^z gamma_n^{ij}(h_zj-s^-2 partial_j xi^z)ds.
The inverse embedding moves by -xi. Differentiating gamma^{-1} contributes
z^4 Hessian(sigma), which is generally nonzero even when h is held fixed
in original coordinates. A fixed target tensor instead also has the
Lie-derivative/Jacobian transport of h. These choices are distinguished.

The exact direct-row scalar source is

```text
R_c,n=T_n[div(F_c xi_n)-F_c xi_n^z/(2z)],
dot R_c=A_W[div(F_c xi_1)-F_c xi_1^z/(2z)]
                         +div(F_c dot xi)-F_c dot xi^z/(2z),
A_W G=-div(G W)+W^z G/(2z).
```

It has a strong Gaussian-weighted L2 derivative for the explicit smooth
metric class in MD4 of the source review. The ORIGINAL radial profile
supplies tau in W2,infinity: tau'' has finite jumps, but tau and tau'
match across the joins. No third weak tau derivative or smoothing
replacement is used; no zero extension through the bottom is imposed.
The direct scalar contraction therefore has the product-rule derivative
sqrt(2) C^2[B_D(dot R,F)+B_D(R,dot F)], with fixed C0 and C=sqrt(2pi).

More importantly, the source analysis and potential estimates also give
the actual scalar leg q_n=L_n/sqrt(z) a derivative in

```text
L(q)=sup [sum_(|alpha|<=2)|partial_X^alpha q|/z+|partial_z q|].
```

This stronger boundary norm follows from a directional horizontal weighted
W2,infinity source secant AT n=1, an elementary Dirichlet potential bound,
and the actual near-identity map. The proof uses p=U A and q=z lambda^(3/2)A
to retain the boundary factor. Terms involving a second normal derivative
carry two O(n-1) horizontal-to-radial Jacobians. One does not assume
unavailable uniform isotropic C3 regularity of the varying source.

After closing the two scalar slots, the exact coordinate coefficients are

```text
Ar=-sqrt(2) C tau f(q_z+q/(2z)), Ai=-sqrt(2) C tau f q_i,
Ti(s)=int_s^R Ai(r)dr,
Czj=gamma_n^{ij}(s)Ti(s),
Czz=(s/2)int_s^R r Ar(r)dr
                   +(s/2)partial_j int_s^R gamma_n^{ij}(u)Ti(u)/u du.
```

Both their derivative and their secant error satisfy the original Gaussian
bounds on Czz/s and Czi/s^2, with the error constant tending to zero.
In the fixed reference frame this is the old z^2 preparation-density
behavior, hence the v^-1 angular bound. The remainder pairs with the
actual cap with error o(1) N_EP(H). This admits that field by continuity;
it does not define pointwise geodesics for an arbitrary rough quantum metric.

## Review composition and reproducibility

The [main argument](holographic_bulk_metric_mixed_replica_argument_20261028.md)
has SHA256 `7d4c9c95d5d14d6d9fcc6e22ff7e6a36623a72dc9b51e537641865e39ba5c85f`.
Its originally conditional MM9 is now supplied by the
[leg supplement](holographic_bulk_metric_mixed_leg_argument_20261028.md),
SHA256 `34b467e0989f8504dfa78ef7646eb787cd4d250fffff295e3bdbc31cd744322f`,
and these complementary INTERNAL reviews, fully read by the parent:

- [Source-domain review](holographic_bulk_metric_mixed_source_domain_review_20261028.md),
  SHA256 `bd60263ec05888cf90fea54266c77de420159ff82e194ea3db5107766bb8b810`:
  actual radial regularity, explicit smooth-metric norm, strong mixed-row
  source derivative, scalar-closure factors, and ML1 source secant. It does
  not independently certify the potential/pullback or rough-cap extension.
- [Geometry and leg review](holographic_bulk_fg_metric_mixed_geodesic_review_20261028.md),
  SHA256 `b136590713bb6ca5b68fe0b7287236b31729ff46d817d9fe5a7688ae43525d9a`:
  finite-FG geodesic formulas, density tails, MM9=>MM10, and corrected
  ML2--3 conditional on ML1. The source review supplies that input. The
  normalized embedding's finite higher coordinate/n bounds supply MD8;
  C1 closeness alone would not. Intermediate read hashes in this review
  are read history; these FINAL hashes define the integrated evidence.

One sentence in the leg proof needed precision about the BASE third
horizontal derivative. All three horizontal derivatives must be moved
onto the original F before the normal kernel derivative is used. The
parent corrected it, and the geometry reviewer independently identified
the same issue and verified the corrected exact version. No new radial
regularity assumption was inserted. The completed review composition
supersedes the working-draft conditional language in the two arguments.

[Twelve exact algebra controls](../data/derived/holographic-metric-mixed-replica-20261028/checks-v1.json)
pass: defining-coordinate/gauge signs, inverse-metric derivative, original
and mixed radial triangles, finite Piola scalar half-factor, density tails
and actual cutoff joins. Adverse controls show that dropping the geometry
term or the physical field half-factor is incorrect. Reproduce with
`python scripts/holographic_bulk_metric_mixed_replica_checks.py`.
No broad old campaign was rerun. Algebra checks do not prove continuum
limits; those are the scoped analytic proofs and internal challenges.

## What remains, and the next concrete step

The accepted result differentiates the direct scalar-closed coefficient
while the reference metric field, tensor chart, angular word and modular
window are held fixed. A changing metric direction adds the original row
on dot h. It does NOT complete the combined moving metric/window/geometry
identification, scalar-action Duhamel response, normalized state jets,
constrained-cut contacts or full Q_AB. Keep the two metric factors in
their original word W; never use the scalar closure to reorder D_W.

NEXT: derive the full finite-n mean-row placement from its finite-regulator
Frechet multiplier, with the actual angular period and metric frequency
normalization. Differentiate its window and the tensor/chart/metric slot
together, retaining the proved coefficient once. Seek an adjoint density
form before differentiating the rough actual cap: N_EP membership alone
does not grant a classical derivative of the metric field. Verify the
changed density/window still lies in the proven cap dual domain. Preserve
seam jumps, ordered contacts and reference centering, and distinguish a
fixed coordinate metric direction from a fixed transported target tensor.
Do not add the old fixed-cone thermal term to the already transported family.

The physical gravity/constraint/interface covariance, state dictionary,
E/L selection, surface/current/counterterms, and independent feasibility
gate before missing real-scalar matter remain obligations. No fitted
coefficient or full entropy result has been obtained. Goal ACTIVE/incomplete.

## Resource record

Live weekly allowance71% at19:22:31 and68% at19:37:31UTC. Reserve30%;
stop physics at35% or unknown, including agents. Parent direct checks
through this batch were at most120seconds apart; its45-second watcher
was confirmed and inspected. Geometry reviewer records compliant cadence;
source reviewer records a130-second gap at19:30:37--19:32:47. Monitoring
did not excuse that lapse. Both agents and their monitors are closed.
The continuation heads record parent monitor shutdown and final meter.

The [integrity receipt](../data/derived/holographic-bulk-metric-mixed-replica-audit-20261028/report-v1.json)
extends the395-file lineage and snapshots four continuation heads. It
preserves provenance; its green status is not evidence of new physics.
