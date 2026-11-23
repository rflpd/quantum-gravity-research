# Finite Generalized Entropy Shape Results

October 4, 2026. The quadratic shape-dependent contribution for the actual
compact Euclidean scalar-pair source is now checked geometrically,
numerically and by a separate internal analytic review. This completes a
subpiece, not the fixed-surface entropy, physical modular diagram, or full
order-G reconstruction. No new physics or originality is established.

Sources: [prospective protocol](holographic_bulk_finite_shape_protocol_20261004.md),
[script](../scripts/holographic_bulk_finite_shape.py),
[frozen report](../data/derived/holographic-bulk-finite-shape-v1/report.json),
[internal review](holographic_bulk_finite_shape_review_20261004.md), and
[previous canonical matter-shape calculation](holographic_bulk_entropy_shape_results_20261004.md).

## Result and Accounting

Use g(lambda)=g0+lambda h+lambda^2 j/2, k=-3G/sqrt(2), h=kH[F],
V=-k grad(F)/2 and the previously qualified canonical continuum cut.
The regular AdS metric has g_YY=1+pm. Its normal area Hessian is
B(v)=integral(v^p v^m+v'^p v'^m)dY, so the Jacobi operator is
J=1-partial_Y^2, not the derivative-only operator. This Lorentzian
normal Hessian is not positive for arbitrary normal variations.

With s_a=kF_a/(8G), the linearized quantum stationary surface has
v^p=-kF_m and v^m=-kF_p. Decay at both ends fixes its homogeneous
ambiguity. Write M for the mixed metric/shape area coefficient. Then

```text
C_shape = B/(8G) + M/(4G) + integral s_a v^a dY
        = -k^2/(8G) integral (F_p F_m + F_pY F_mY) dY,
Delta S_gen'' = 2 C_shape.
```

For the actual reflection-even source, the converged numerical values are:

| Quadratic coefficient contribution divided by G | Value |
| --- | ---: |
| B/(8G^2) | +6.440928473908296e-7 |
| M/(4G^2) | -6.337584993839415e-7 |
| integral s.v/G, also the retained bare Q2/G | -6.544271953977177e-7 |
| C_shape/G | -6.44092847390829e-7 |
| Second derivative Delta S_gen''/G | -1.288185694781659e-6 |

Q2 is ONE quadratic-coefficient contribution. It is not the whole shape
answer and must not be added again as a separate charge. In particular,
do not compare Q2 directly to a second derivative without the factor two.
The report field mixed_area_second is 2M; matter_shape is integral s.v.
The numerical closeness of Q2 and C_shape here is not an identity.

## Independent Checks

Direct symbolic expansion for general manufactured h and V agrees exactly
with the full flow pullback j_tilde=j+2Lie_V h+Lie_V^2 g0. Independently
integrated actual-source ambient flows transport both the point and its
tangent Jacobian. Their central second derivatives converge with step
halving; final relative errors are at most 1.119e-6, below the frozen
1e-5 threshold. Omitting the second pullback gives relative errors
between 0.789 and 1.179. Setting common j=0 in these auxiliary paths
tests the difference only; it does not set physical j to zero.

At finite endpoints the area identity retains
[V^Y h_YY+(V.partial V)^Y]. At Y in [-2,2] this is
6.845888739957598e-8 in G=1 geometric normalization. Omitting it changes
the finite area difference by about 41.55 percent. The normal stationarity
boundary term is separately 2.7551084542959877e-9. Final exhausted-area
and stationary-shape relative residuals are 2.05e-14 and 3.29e-16.
An open finite segment alone does not define a matter entropy: these are
interior shape integrals until the boundary completion or exhaustion is fixed.

The actual gapped source gives F=O(sech^3 Y) and F_p,m=O(sech^4 Y),
also after finitely many Y derivatives. Thus geometric endpoints vanish
as at least sech^6 Y and normal stationarity endpoints as sech^8 Y.
These bounds justify this exhaustion with fixed source gap, not an
infinite-boost or zero-gap interchange.

Source refinement 40x80 to 64x128 changes aggregates by at most 1.70e-9
relatively; independent Y order 128 to 192 changes them by at most
1.91e-14. The report's field refinements.tail compares BOTH order and
cutoff. For a pure cutoff comparison use integrals rows 3 and 5
(zero-based): both have order 192, cutoffs 8 and 10; maximum change is
1.12e-15. Rows 4 and 3, cutoffs 6 and 8 at order 192, differ by at most
8.28e-13. These numerical differences are not rigorous error bounds.
The protocol mentioned orders 96/128/192; the executed independent order
test uses 128/192, not a claimed additional 96-point run.

All 12 frozen gates and a fresh full replay pass. All 360 bulk unit tests
pass in 120.663 seconds, including five new tests. The separate reviewer
derived the Jacobi operator, finite endpoint formulas and power counting;
its symbolic checks are independent, but it did not rerun parent numerics.
This is internal AI review, not external specialist validation.

## Limitations and Next Decision

At fixed renormalized Newton coupling and fixed matter content, omitted
vacuum matter shape Hessians and metric corrections to the leading matter
shape force first enter at O(G^2) in this shape difference. Divergent
area counterterms still require a common allocation before claiming the
complete renormalized answer. The unknown physical j and fixed-surface
matter/state/edge contributions do NOT cancel from the full entropy.

The review finds that a literal derivative-only reading of the reference
paper's early area formula misses ambient curvature in this normal graph.
A constant normal plateau supplies a local check. This is a convention or
import obstruction pending resolution, not a refutation of the paper's
full physical conclusions. Earlier contour, sign, and weak purification
limit questions remain open.

NEXT: [fixed-surface physical remainder decision](holographic_bulk_fixed_surface_next_20261004.md).
Do not spend another batch refining this shape number without a concrete
effect on that decision. All original goal completion criteria remain active.

## Reproduction and Integrity

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_finite_shape.py --workers 12 --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py' -q
```

Report SHA256:
748d06965c550f12e9afcce033b7a62c61eef0f7695b61aeee96583f812dc68c

Review SHA256:
90c5c9762a3c12e84a172a577bbed446d1a2b053b54ac4584a06139903847fe0
