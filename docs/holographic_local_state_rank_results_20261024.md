# Local source-state obstruction: results and decision

Date: 2026-10-24. The previous goal turn made progress by recording the
approved strategy and changing authoritative restart priorities. This turn
adds a scoped continuum argument, a separate adversarial derivation,
numerical controls and a concrete state-mapping decision. The full active
bulk-reconstruction objective remains unfinished.

## Decision

For the fixed free real scalar, the positive smooth local Euclidean
double-trace source cannot have the same restricted G=0 tangent as the
one-particle/vacuum affine mixture on the local bulk matter algebra of the
interval. A nonzero amplitude rescaling or sign flip cannot repair it.
The argument establishes existence of smooth local measurements showing
the mismatch; it does not rely on global parity or energy differences.

Consequently, do not transplant the source-state diagram into the affine
entropy calculation by asserting those tangents match. This changes a
previously unresolved identification into a rejected identification for
this particular source class. It is not a theorem against all Euclidean
preparations, a failure of holography or evidence of new physics.

The scalar entropy coefficients could still agree accidentally: the result
does not prove they differ. A boundary-interval inference assumes the same
leading bulk algebra on both sides. Full order-G state, reference, dressing,
regulator and counterterm requirements are untouched by this G=0 result.

## Analytic evidence and review

- [Argument frozen before numerical execution](holographic_local_state_rank_argument_20261024.md).
- [Separate model review and bounded local separator](holographic_local_state_rank_review_20261024.md).
- [Prospective numerical protocol](holographic_local_state_rank_protocol_20261024.md).

The affine covariance change has real rank<=2. The source covariance change
is -2sqrt(2) times a positive Gram matrix of Euclidean kernels. Analytic
independence and continuity under smooth spatial smearing establish rank3
for some three observables within the same region. The review supplies a
bounded Hermitian observable, cos(tX), whose affine derivative vanishes
while its source derivative is nonzero.

The separate reviewer found no blocking defect within these assumptions.
This is not human peer review, an originality assessment or evidence of
unification. Related general state preparation by nonlocal multi-trace
sources is already established research:
[Haehl et al., 1904.01584v2](https://arxiv.org/html/1904.01584v2).
The limited searches performed here do not establish novelty.

## Numerical evidence, including the failed gate

The original run completed 28 retained quadratures at source32/48/64/96,
using point diagnostics and compact smooth bulk bumps of halfwidth0.01/0.02
with orders12/20/28. It exited2 because its strict all-positive binary64
weight gate failed. The original report remains overall FAIL.

All other original gates passed. All 28 computed three-observable matrices
have resolved positive eigenvalues; the smallest/largest ratio is at least
0.00041001736880337156. For source96, width0.02, bump28, eigenvalues are

```text
3.0995037840446124e-08
1.776204121790586e-06
7.559442912732407e-05
```

The largest source64/96 relative change in the tested minimum eigenvalues
is 1.6681e-12. The largest bump20/28 change at source96 is 1.1224e-7.
These are grid comparisons, not certified continuum error bounds. The
smooth-bump existence statement comes from the analytic argument; no
particular numerical bump width has been interval-certified.

Direct three-mode Fock calculations at occupation cutoffs4 and5 reproduce
the affine formula to relative5.304e-16 and the full reflected-source
formula to1.211e-16. Both cutoffs agree. Omitting the bra yields relative
error0.5, as the negative control requires. Single-source-node and repeated
observable controls have rank1, so the rank3 result is not being applied
without its independence assumptions.

The separate saved-array replay verifies receipts and all28 contractions
using scalar math.fsum, with maximum relative difference4.936e-15. It exits0.

## Underflow diagnosis, preserved separately

The [post-run follow-up](holographic_local_state_rank_followup_20261024.md)
finds zero weights only in the first and last temporal quadrature rows at
source48/64/96, with no negative weights. Time-gap and compact-support checks
all pass. At80 decimal digits the omitted positive masses are approximately
3.673e-355, 5.926e-627 and 4.315e-1401, respectively. Every omitted weight
is below the minimum positive binary64 subnormal value. This explains the
strict positivity failure as underflow, without changing its recorded status.

A simple kernel bound estimates the largest omitted-node Gram norm at
3.007e-353 (source48). The evaluation is high precision, not outward-rounded;
it concerns those nodes, not the full quadrature error.

More directly, each saved kernel matrix has a rank3 witness formed from
three rows with positive stored weights. All28 determinants are nonzero
EXACT rational numbers when the stored binary64 entries are interpreted
exactly. A second scalar determinant expansion independently replayed every
witness and receipt. This certifies the rank of the finite saved matrices,
not the accuracy of their kernels or the continuum theorem. The supplemental
audit exits0; it does not retroactively pass the original run.

## Artifacts and reproducibility

The retained directory is approximately7.1MiB:
[holographic-local-state-rank-v1](../data/derived/holographic-local-state-rank-v1).
The raw NPZ files retain source coordinates, weights, kernels and matrices.
Input/module hashes were unchanged before and after the pilot. Frozen
earlier source, argument, protocol and production files were not edited.

| Artifact | SHA256 |
| --- | --- |
| report.json, original FAIL retained | 9e8bc92187ab86f1ca97222e0d78e81af44a8bc8bc1136ca2cf2154a08c77056 |
| replay.json | 30f54c28ca9c9ca36310f6bbb0e7b94897bd3421d250f864f75811133f9ab73e |
| followup.json | 1778d05acb6e5345dc864c08c71f2973077d03d77217415a814bff4df8dc4423 |

The pilot script is
[holographic_local_state_rank.py](../scripts/holographic_local_state_rank.py);
the separate audit is
[holographic_local_state_rank_followup.py](../scripts/holographic_local_state_rank_followup.py).
The original script refuses output-directory overwrite. To reproduce it,
choose a fresh directory with `--out`; the strict-positive gate is expected
to fail again. `--replay --out PATH` verifies that run and creates replay.json,
also refusing to overwrite that receipt. Use one BLAS thread for this small
calculation. No old dense production was started; the original672/2688
verified checkpoints remain the saved production state.

## Smallest alternatives and next action

The immediate defensible alternative is to reproduce the published
contribution in its OWN source state and retain the affine target as a
separate state family. Keep every same-order ledger requirement; the old
replica number cannot define a missing contribution.

A separable bilocal quadratic source has covariance derivative proportional
to v v^T and thus escapes this specific rank obstruction. Its reachability,
all-observable matching, admissible Euclidean support and order-G corrections
remain unproved. The next state-dictionary test should address these issues,
including field-momentum correlations, rather than fit only three field
covariances. No bilocal source is adopted by this report.

Under the broader approved reassessment, use this obstruction as one concrete
decision input while finishing the explicit string-model and relational
algebra briefs. The objection is to a state identification, so further
source-grid refinement cannot remove it. Any renewed dense production
needs a stated purpose within the source-state benchmark and its unresolved
regulator/metric/surface ledger. Do not resume it automatically to pursue
the rejected affine/source identification.
