# Actual Probe Initial Constraint Response

October 4, 2026. The initial matter-constraint commutator is now identified
for the ACTUAL compact advanced probe after global angular/parity projection.
An independent analytic review and two numerical representations agree.
This is a physical-field matching input, not the unprojected contour cut,
selected modular diagram, QES charge, full entropy correction or new physics.
The full reconstruction goal remains active.

## What Is Established

Keep the fixed normalized composite Q=:O^2:/sqrt(2), the canonical minimally
coupled real scalar, and the existing plane probe j_P. The global cylinder
source transformation fixes

```text
T_b=atan(s+b)+atan(s-b),
Omega=sqrt((1+(s+b)^2)(1+(s-b)^2))/2,
B_E=integral ds db j_P(s,b) Omega^-3 exp(i E T_b),
E_k=3+2k,
R_k=(-1)^k (k+1)(k+2)/2 A^-3/2 P_k^(0,2)((1-r^2)/A),
q_bar(t,r)=-2 Im sum_k B_(E_k) R_k(r) exp(-i E_k t).
```

The plane measure is already present; multiplying by another source
Jacobian would be wrong. The observation angular average supplies its own
1/(2pi), not an additional factor in B_E. The scalar bulk field receives
no coordinate Weyl rescaling.

The [completed internal review](holographic_bulk_initial_commutator_review_20261004.md)
derives the complete scalar-pair shell identity, not merely its KG equation:

```text
sum_ordered_pairs_in_shell c_a c_b S_mn(u_a,u_b)
    =3 H_mn[R_k exp(-i E_k t)]/(32pi),
i <[:T_mn:(t,r),Q_P(j)]>_projected
    =3 H_mn[q_bar]/(16pi sqrt(2)).
```

Both real-field Wick contractions and the normalized composite are included.
This explains why high-shell evaluation can use the Jacobi collapse while
retaining every opposite-angular-momentum pair. Explicit complete pair
sums at shells0,1,3,8 verify the identity below8.24e-16 relative error.
No normalization was fitted.

The causal convention is i<[field,Q]>=-2 Im W for the real probe. It
matches the frozen advanced plane distribution -pi z^3 delta''(D).
The canonical causal stress and TT metric coefficients are positive;
the minus sign of Euclidean source differentiation does not apply here.

The resulting constrained metric coefficient, divided by G, is

```text
kappa_c=+3/sqrt(2),  I=integral_r^infinity u q_bar/(1+u^2)^2 du,
C_rr=kappa_c(r q_r/A-r^2 q_bar/A^2),
C_tt=kappa_c(q_bar+A I_tt),  C_tr=C_phiphi=0.
```

This is the regular-center/fixed-clock, reflection-even axisymmetric
constraint response. Its first time derivative is retained. It is not a
new free m=0 graviton or a complete interacting operator identity.

## Exact Interior Diagnostic

The probe's global time support is
atan(7/29)<T_b<atan(13/11). For r<11/13 at global time zero, all local
scalar causal and Hessian jets vanish exactly, in an open time neighborhood.
There is nevertheless a nonzero boundary-clock-fixed areal lapse.

The reviewed Jacobi integral and source-smeared odd-mode sum give

```text
I_k(0)=3 W_k/[E_k(E_k^2-4)], W_k=(k+1)(k+2)/2,
I_tt(0)=9pi Re B_2/16,
I_ttt(0)=9pi Im B_2/8,
C_tt/A=27pi Re B_2/(16sqrt(2)) = 0.025325523439741593,
(partial_t C_tt)/A=27pi Im B_2/(8sqrt(2)) = 0.0750428367512152,
C_rr=partial_t C_rr=0.
```

These values use an independent direct-plane quadrature of B_2. The
review also proves their strict positivity analytically using the actual
bump symmetry; it does not rely on the numerical values. The unsmeared
odd-mode series is interpreted with an Abel regulator/distributions.
The probe lies away from both endpoint distributions, and its smooth
Fourier decay justifies removing the regulator after smearing.

Inside this region the lapse is locally Lie_v g with
v^t=-kappa_c I_t/2 and v^r=0. Its local Einstein curvature response is
zero. This is a coordinate/clock effect, NOT acausal curvature, an extra
graviton oscillator, or evidence of new physics. Removing it locally
does not license deleting a finite entangling-surface charge. Its frequency
two in this source-free interval does not define a new physical mode.

## Numerical Qualification

The [original prospective protocol](holographic_bulk_initial_commutator_protocol_20261004.md)
and [repair record](holographic_bulk_initial_commutator_refinement_20261004.md)
specify the unchanged probe, sign and tolerances. Results at r=.2,.8,2,5:

| Check | Maximum or range |
| --- | --- |
| Exact advanced versus spectral tensor, nonzero points | 1.47e-8 relative |
| Prearrival local jet, where exact target is zero | 5.61e-10 absolute |
| Shell2048 to3072 change, nonzero points | 1.71e-10 relative |
| Source512 to768 change, nonzero points | 1.04e-9 relative |
| Time32768 to65536 change, nonzero points | 1.52e-10 relative |
| Prearrival source/time/shell changes | 4.60e-9 absolute |
| Light-cone panel angular48 to64 change | 8.09e-6 relative |
| Panel source96 to128 change | 1.14e-11 relative |
| Lapse polynomial quadrature1537 to1793 | 3.71e-10 relative |
| Interior metric jet versus exact B_2 formula | 8.83e-9 relative |

These are numerical residuals/refinements, not certified global error
bars. Large reported relative ratios at exact-zero points are not evidence
of support; those points use the predeclared absolute thresholds.
The tensor comparison includes the independent scalar time derivative
and every transformed covariant H component. Ordinary tensor time
derivatives in a moving coordinate basis require derivatives of the
Jacobian, as the review explains; none are silently omitted from a claim
of an independently computed full tensor time jet.

The refined v2 report passes all nine gates and a fresh complete replay.
Its numerical bank uses extended-precision source-density arithmetic and
FFT, followed by complex128 coefficients; each mode's radial derivatives
are analytic. Effective configurations are in v2's `numerical.configurations`.
The inherited `conventions.configurations` entry records the original v1
settings, not the effective v2 numerical settings; do not use it to rerun v2.
The executable refined driver and numerical field specify the actual run.

A separate [metric-jet protocol](holographic_bulk_initial_metric_jet_protocol_20261004.md)
tests each of C_tt,C_rr,dt C_tt,dt C_rr under shell, source and time
refinement. Its three gates and a fresh full replay pass. The largest
relative change of a nonzero
component is3.54e-8; exactly zero prearrival components change by at most
1.62e-9 absolute. This avoids hiding a small component behind a larger
one in a combined norm. It is still numerical qualification of this
projected response, not equivalence with a covariant graviton inverse.

Nineteen new tests and the fresh340-test bulk regression pass in111.365
seconds. The19 are included, not additive. Platform: Python3.12.3,
NumPy1.26.4, SciPy1.11.4, long-double mantissa63 bits. Four independent
radius workers are used; nested BLAS threads are capped at one.

## Retained Failure

V1 is preserved unchanged and its full failure replay reproduces the
recorded output before intentionally exiting with status1. Uniform
angular256/512 quadrature badly undersampled the light-cone derivatives:
at r=2 the relative angular change was1.527, with spurious nonzero angular
gradient averages. Scalar agreement alone would not have detected this.
Its shell512-to1024 and prearrival checks also failed.

The repair integrates both exact angular light-cone crossings for each
source position, splits at their coalescences, improves Fourier precision,
and separately refines the high-shell and source resolutions. A subsequent
pre-freeze check strengthened the prearrival refinement gates rather than
relaxing them. No failed v1 input, value or threshold was overwritten.

## Consequence and Remaining Work

This computes the initial matter term identified by the previous operator
review, together with its initial derivative, for the projected actual
probe. A completion using only the free global graviton projector and
zero initial particular data cannot reproduce it. The
[published interacting calculation](https://arxiv.org/abs/2512.11754v2)
is not refuted: its inverse, initial contour, constraints or gauge/boundary
terms may already encode the response. The next task is to locate it,
not automatically add another copy.

Global angular projection cannot be interchanged with restriction to an
interval wedge. The full unprojected probe, original contour, all finite
boundary currents, stress-volume contributions and QES charge still need
to be reconciled. See the [next boundary matching task](holographic_bulk_initial_boundary_next_20261004.md).
The state dictionary, complete same-order scheme/ledger, missing-matter
feasibility gate and unfitted full entropy comparison remain incomplete.

## Reproduction and Receipts

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_initial_commutator_refined.py --workers 4 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_initial_metric_jets.py --workers 4 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk*.py'
```

All18 input hashes in the metric-jet report are checked, including the
frozen v1/v2 chain and finalized internal review. The review was read and
its agent closed. It is internal AI mathematical checking, not external
expert review. Exact series, causal-radius and positivity bounds were
checked by the parent; no empirical or originality claim follows.

```text
initial-commutator-v1/report.json (FAIL, preserved)
7f5d0a6709e98b55200de24fee5a55833f8b6e4b5e5b7dd41461727007585c42
initial-commutator-v2/report.json
e23fa09159b6e4f7b0c733d4acffcb4316cd623922e02ec3d7e405d4624af0eb
initial-metric-jets-v1/report.json
8146564fffc832c4bd5d28c9bc38d7a0a400e1e78f786da8872315fb7e778d2d
docs/holographic_bulk_initial_commutator_review_20261004.md
acd657c6b61459354617ff83bbcb2eebd82125221f74565a1f134b1e85b4013a
```

Report directories above are under data/derived/holographic-bulk-.
