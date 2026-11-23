# Actual exterior response pilot: unresolved convergence

## Terminal result

All336 jobs and5376 spatial nodes completed with32 workers. The process
exited1 after writing its failed-gate report, as designed. Session17013 is
terminal and parentPID2016979 is absent. No live numerical work or reviewer
is left from this batch. This turn made concrete implementation and numerical
progress; the full research goal remains active and incomplete.

Report: `data/derived/holographic-bulk-exterior-response-probe-v1/report.json`

SHA256:
`ea60d3b3019f99d97edd2fef8a0ed39c55dfb8c76088bc9eb759c52254db8df3`

All64 input hashes and337 artifact hashes verified after termination.
The manifest digest, all336 payload digests and their manifest tokens were
checked. Reaggregation from the saved payloads exactly reproduces all totals,
changes, gates and threshold after JSON representation normalization. This
is aggregation replay, not a second numerical run.

## Actual numerical evidence

The tensor is the finite-domain contribution of the TT kernel, per unit G,
at (.8,.3,.4) and (1,0,0). The threshold is1e-3 on relative Frobenius change.
Each row compares one setting with the same coarse baseline; it is not a
jointly refined error estimate.

| Change | maximum relative difference | diagnostic |
|---|---:|---|
| integration radial4->6 | .0864555773730 | FAIL |
| polar4->6 | .177591591042 | FAIL |
| azimuth8->12 | .590832536261 | FAIL |
| source8->12 | .928833892195 | FAIL |
| Gaussian x8->12 | .000372142038705 | pass |
| Gaussian y8->12 | .000111959542817 | pass |
| radial-smear36->48 | 1.03126190836e-14 | pass |
| distance3->6 | .389297225685 | FAIL |

Source sampling and angular integration are demonstrably unresolved.
Radial integration is also unresolved. Passing the Gaussian and radial-smear
checks at this coarse baseline does not certify them at a later finer grid.
The domain difference mixes added domain with changed sampling of the shared
interior, because the Gauss interval is remapped. It is not a measured tail.

The largest relative matrix trace is3.20985415454e-16 and passes its1e-10
algebraic gate even though the physical integral is badly underresolved.
This is a useful explicit example of why tracefree alone does not establish
accuracy, transversality, the Einstein equation, or a completed metric.
An observer-centered truncated domain also has moving-boundary terms under
observer differentiation; it need not define a transverse truncated field.

Original center-weight masses are .06194184551488516 (source8) and
.06368682018747893 (source12). Neither was normalized to one. The common
radial denominator is Q36=.9991528223929708 for EVERY case, including the
radial-smear48 refinement. Continuous radial mass is not assumed to be one.
No amplitude adjustment, target fit or threshold change was attempted.

The report retains the actual partial tensors, but they are NOT accepted
predictions. Do not add them to the accepted finite-window collar result
and label the sum a completed metric. No replica entropy comparison is
licensed by this pilot.

## Review and tests

The independent static agent review found no blocking normalization,
source-measure or node-double-counting defect. Its explicit limitations are
in `holographic_bulk_exterior_response_probe_review_20261015.md`; it is not
external peer review or numerical certification. The reviewer is closed.

Initial driver tests:7 pass. A separate supplement leaves the frozen tests
and implementation untouched and adds4 passing tests for actual multi-chunk
accumulation, short last chunks, coverage errors after identity matches,
and comparison against the serial wrapper with the real kernel. The review
contains the parent follow-up and corrects a minor cache-configuration count
from six to five (capacity six remains sufficient).

Review SHA256:
`b5b7b44c3bc91ccba80a14711588a3279e1f1caadac496950c990f96fd777b14`

Supplement test SHA256:
`a694ec5baba6feddbfdbbf6d077b40ce0dc7062115a18be4f7581d9539ab6222`

## Disjoint shell geometry prepared

`scripts/holographic_bulk_exterior_shells.py` adds explicit radial panels
and shells without editing the frozen finite-ball generator. A cylinder-
crossing split is inserted where needed. Extending a domain using an added
shell can now preserve every previously computed interior node exactly.
Seven tests pass: old-ball agreement, exact interior/shell node additivity,
analytic full-sphere shell volume, distance/support and invalid edges.
No physical shell response has been computed with this new helper yet.

Final grouped check:18 tests passed in1.27 seconds, using one numerical
library thread, across the driver, multi-chunk supplement and shell tests.
This is focused verification, not a historical full-suite pass.

Script SHA256:
`946842c93dd3e66150a42f5f3f93abc99e90604556d566c4e9ade7668d4c3f3c`

Test SHA256:
`c7c6319526eaf50e827e35a6f5e6f7fbe1271e5f783ae6e8541c233085e6e480`

## Next actions, preserving the full goal

1. Resolve source and angular integration together with higher source orders
   (at least16/24 as an initial sequence, not assumed sufficient), finer
   polar/azimuth sampling and explicit radial panels. Include a jointly
   refined reference instead of relying only on one-setting comparisons.
2. Avoid blindly multiplying the costly scalar point evaluator by a much
   larger grid. A candidate acceleration is batched Fourier evaluation of
   paired planar points at each common-depth geodesic ring. Outside R the
   same finite radial measure gives P=N/2*sum w_r*(exp(-p*(s-r))+
   exp(-p*(s+r))) and P_s=-p*P. Preserve each capped source leg and form
   stress before the original weighted sum. This is NOT implemented or
   benchmarked: validate against direct image/Gaussian evaluation and refine
   Fourier cutoff, cap transform and momentum quadrature before use. No
   periodic zero mode, source compression or alternate state is authorized
   by this acceleration idea.
3. Compare actual disjoint shells with fixed interior nodes. Only attach an
   ideal-source analytic tail bound after matching its source/regulator and
   controlling the numerical source approximation. The current source8/12
   distance3/6 pilot does not satisfy those conditions.
4. Continue the missing collar spatial-tail checks and uniform-depth source/
   momentum checks. The selected modular volume AND surface contribution,
   state dictionary, metric/shape/matter/counterterm/entropy ledger and
   unfitted replica comparison remain the end requirements. No full order-G
   result, novelty, empirical discovery or unification is asserted.
