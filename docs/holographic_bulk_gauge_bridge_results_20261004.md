# Conserved Kernel Gauge Bridge Results

October 4, 2026. The previous turn established an operator obstruction to
the literal homogeneous-mode identification. This turn changes the
available next action by constructing and checking an explicit relation
between the fixed inverse and the conserved-current kernel in the cited
literature, with its boundary contribution retained. The full quantum
entropy reconstruction remains active and incomplete.

## What Is Established

For separated points on a common analytic sheet, the full Landau kernel
U_full=U-g_X g_Y G3/2 equals the conserved core C plus a symmetrized
gradient in each vertex. The vector coefficients are explicit functions
of the SAME frozen TT kernel, without a fitted normalization. Contracting
with the two actual conserved TT source tensors gives a finite-region
identity: the difference of the two bulk integrals equals twelve directed
boundary-volume integrals. The trace completion drops out of that double
TT contraction, not out of the uncontracted field equation.

The exact derivation and its internal challenge are in the finalized
[spinning review](holographic_bulk_spinning_review_20261004.md), especially
equations8-13 and17. Parent independent coordinate derivatives test the
gauge vector, not only the scalar generating equation. The same local
identity is checked on both Euclidean and complex analytic points. No
distributional extension across coincidence or a null caustic is inferred.

## Dimension Limit and Source

Reference52 of the selected modular-Witten paper is
[Spinning AdS Propagators](https://arxiv.org/abs/1404.5625v1), sections3.4
and4.4. Its conserved-current simplification drops total derivatives
under integration-by-parts hypotheses; its split representation is not
a homogeneous physical-state cut. The arXiv abstract page checked on
October4 lists only v1. The existing v1 PDF and extracted text were reused
and their receipts verified; no replacement of an archived source occurred.

Its equation82 has a nonuniform limit in AdS3. Setting d=Delta=2 before
evaluating the double primitive drops -1/(4pi). The correct core is

    G0=(Z/sqrt(Z^2-1)-1)/(4pi), H_core=-Z^2 G0,
    C_ab,cd=(M_ac M_bd+M_ad M_bc) G0/2+g_ab g_cd H_core.

The fixed-d mass regulator and the massless d->2+ dimensional regulator
both recover the constant. Parent incomplete-beta calculations verify
the latter; independent symbolic review verifies both limiting paths.
The uncorrected core leaves exactly1/(8pi Z^2) in the fourth coefficient
of the gauge bridge. This is a known-formula specialization requiring
care, not a discovery of a new interaction or an error attributed to the
paper. The constant is trace-only and cannot alone change our TT-source
functional or undo its restricted zero.

## Finite Boundary Calculation

The [prospective protocol](holographic_bulk_gauge_bridge_protocol_20261004.md)
fixes a Euclidean Rindler patch tau[.6,.8],r[2.3,2.5],Y[.2,.4] and the
Lorentzian patch T[0,.12],r[1.8,2.1],Y[.4,.6]. The fields are the actual
prepared continuum source H[F] and exact advanced compact H[q_A], evaluated
with separately refined source quadratures. They are not new trial states.
The displayed kernel integrals omit the common canonical vertex/Newton
prefactors and are diagnostics, not entropy coefficients.

At the finest qualified configuration (fold28,cap8,advanced-source512,
prepared-source96):

| Quantity | Complex value |
| --- | --- |
| U_full volume | -3.423556674000818e-7 -1.738795533893799e-6 i |
| Conserved-core volume | -3.202222135625216e-7 -1.235284326091362e-6 i |
| Direct difference | -2.213345383756019e-8 -5.035112078024373e-7 i |
| Twelve boundary terms | -2.213354168005473e-8 -5.035111557614600e-7 i |

Their relative identity discrepancy is2.02582e-7. The independent fold-grid
refinement is larger, at8.07e-6 worst across the four quantities; this,
not the identity residual, indicates the leading checked quadrature scale.
The advanced-source384->512 refinement is at most1.71e-7, cap6->8 at most
7.65e-13 and prepared-source64->96 at most1.64e-12. These are convergence
diagnostics, not certified numerical enclosures.

Discarding the gauge term changes this finite-patch volume by28.44% of
the full volume's magnitude. Omitting the cap-time faces produces an
error1.4047 times the gauge difference; omitting fold-time faces gives
0.8325; using the wrong cap-time Wick factor gives1.9866. These are
finite-region checks, not percentages of the physical entropy correction.

## Retained Failure and Verification

The unchanged [v1 report](../data/derived/holographic-bulk-gauge-bridge-v1/report.json)
FAILS its source-refinement gate: source128->256 changes the boundary sum
by2.0213%, although its finest volume/boundary identity is already6.82e-6.
That mismatch was not hidden behind the tensor trace or equation checks.
The [post-failure refinement protocol](holographic_bulk_gauge_bridge_refinement_20261004.md)
retains the same domains, fields, formulas and 1e-4 tolerances, increasing
only the quadrature orders. The original module/tests/report remain frozen.

The [v2 report](../data/derived/holographic-bulk-gauge-bridge-v2/report.json)
passes all seven gates and a fresh full saved-report replay. Its source
repair uses the original report builder with a scoped configuration
override restored on both success and failure; three focused tests check
that behavior. Eight additional tests check the underlying kernel bridge,
dimension limit, full coordinate derivatives and source traces.
The fresh bulk regression suite passes 305 tests in 108.963 seconds,
including those eleven new tests, not in addition to them. The older
548-test broader checkpoint is historical and was not rerun here.

## Next Decision

The next tasks are in the [physical-domain plan](holographic_bulk_gauge_bridge_next_20261004.md).
The finite current is now explicit; conservation alone is no reason to
discard it. Its original-region exhaustion, the physical eta prescription,
contact extension and role in the surface term remain unproved. Reading
reference52 does NOT identify the physical h operator, validate the bare
single-graviton cut, or complete the selected contribution.

The earlier ordered compact zero stays unchanged in its frozen scheme.
A legitimate change of representative includes its boundary current;
it cannot be used to manufacture a nonzero answer. All state-dictionary,
same-order ledger, missing-matter feasibility and unfitted full-sum
requirements remain. This is internal AI/project verification, not external
expert review or a novelty certification. No external contact was made.

## Reproduction and Receipts

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_gauge_bridge_refined.py --verify --workers 28
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic_bulk_gauge_bridge*.py'
```

The original driver with `--verify` is the command for replaying v1. Its
failed gate must remain false, so its final exit status is intentionally1.
Do not interpret a reproduced failure as a newly passing calculation.
That full failure replay was executed and reproduced the same failed gate.

The v2 report pins18 input receipts and4 primary receipts. SHA256 values:

- v2 report: `6f25c94f19b0f77a7535360b86e23e0db5e28fbab4c781067b3427807bdfee2d`.
- v1 failed report: `9ddd502279558b8f4dd7cf701a1766e3c13ac090e962a994912c217f30018497`.
- finalized review: `3c77fbcdd49c2286197da1e5edd2f26dc37b192324702ab465f5be76461610f3`.

The primary PDF/text receipts are included in each report. The review
adds an exact symbolic derivation but did not rerun the parent's numerical
integrals. Its boundary formula was subsequently tested by the parent.
All 22 current receipt entries and 15 local links in the results, review
and next-plan documents were checked. The reviewer is finalized and closed;
all parent calculation, replay and test sessions are terminal.
