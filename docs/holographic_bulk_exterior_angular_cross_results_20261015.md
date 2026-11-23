# Crossed angular controls and interleaved node reuse

## Status

Previous/current goal turns made concrete progress. This turn completed256 new
ring jobs, each at Fourier24/32, with32 workers and declared one-thread
numerical libraries. Source48/64 were crossed with rotated8 and independent
midpoint16 at both observers. The finite-domain angular checks fail, while
source and momentum checks pass on each grid. An algebraic aligned32 rule
was then built from those saved fields, with no further field evaluations.
Its angular checks also fail at the off-axis observer. Failures are retained.

Full goal ACTIVE and unchanged. These are fixed radial4/polar4/distance3
partial exterior calculations. No full metric, actual modular volume/surface
reproduction, complete entropy, novelty, empirical or unification claim.

## Crossed run and replay

Runner/protocol/tests share `holographic_bulk_exterior_angular_cross`.
Session4795 terminal exit1, parentPID2046617 absent. All256 jobs completed;
94 input hashes,257 artifact hashes,256 payload digests and manifest identities
verified. Full aggregation replay exactly matches the stored terminal report.
Report `data/derived/holographic-bulk-exterior-angular-cross-v1/report.json`,
SHA256 `a70982b31d0b97f2e2e646160ced0da5589a7df83aa791eb99c9579c6887db95`.

Independent angular review by Locke the 2nd, closed:
`docs/holographic_bulk_exterior_angular_cross_review_20261015.md`, SHA256
`08b08c243abdddd35bcf3de83a800fd9096c385302f89336535a99dafa9106e3`.
No blocking arithmetic defect was found for actual generated jobs. The reviewer
independently checked geometry/receipts but not terminal numerical replay;
parent supplies the latter. This is agent review, not external peer review.

At source64, comparisons against original baseline8:

| Case | Observer | Spatial relative / absolute change | Source48->64 relative | Source absolute-node ratio |
| --- | --- | --- | ---: | ---: |
| rotated8 | (.8,.3,.4) | .2106107504 / .00237511711 | .0003311170 | .0005587787 |
| rotated8 | (1,0,0) | .1236639905 / .00125257875 | .0005603012 | .0005844328 |
| midpoint16 | (.8,.3,.4) | .1007156805 / .00113545639 | .0001416049 | .0005105258 |
| midpoint16 | (1,0,0) | .0654862836 / .00062416471 | .0002779122 | .0005169530 |

Source48 spatial changes are likewise large: rotated8 .2108415755/.1232588253,
midpoint16 .1008976158/.0656690039. All source integrated/absolute-node gates
pass1e-3. Both spatial gates fail. Mixed source/spatial ratios are
.0005976694/.0005283326 for rotated8 and.0003745716/.0003244110 for midpoint16,
so they pass despite substantial spatial bias. A small mixed difference
cannot replace the independent spatial comparisons.

Fourier24->32 maximum integrated/absolute-node ratios:
rotated8 2.3485366382e-10 /4.9754707657e-10;
midpoint16 2.3659157402e-10 /5.1427719743e-10. These pass conditional on fixed
cutoffs, panels, cap/radial approximation and sampled geometry only.

## Supplementary semantic audit

Review found that strict per-case geometry checks alone did not bind a case's
observer and phase to the baseline rule; tests also did not exercise the actual
generated rotation angle, midpoint phases/half-weights or exact mixed tensor
normalization. These are reusable validation gaps, not detected corruption.
The frozen production scripts/tests were not edited.

New `scripts/holographic_bulk_exterior_angular_geometry_audit.py` independently
reconstructs expected coordinates from baseline radii and explicit phases,
without calling the production exterior node generator. It requires exact
observers, exact uniform angular measures and complete distinct depth rings.
All256 actual manifest jobs pass: max coordinate difference8.881784197e-16,
compared with declared absolute/relative tolerance5e-14. This tolerance concerns
floating geometry formulas, not an integration error bound.

Audit SHA256 `796bfab90c156f4aba97dd7e48fa03119ca7842f6ba453fe90e4d7f24895038a`;
supplement test SHA256 `e3e19d860758e32fcff729ea7591ab51cfbae03002d163d3f4cabb11b29408d6`.
Seven tests pass, including identity/wrong phases, incorrect weights/observer,
exact mixed tensor and fine64 denominator, and cancelling source changes.
Future production runners should explicitly apply this semantic audit.

## Interleaved32 result without new field evaluations

Baseline8 and rotated8 interleave into aligned16; midpoint16 fills its phase
gaps to produce aligned32. The correct weighted tensor is

    H32 = H_baseline8/4 + H_rotated8/4 + H_midpoint16/2.

Only volumes and contracted terms are scaled. Fields, scalar-square values,
source weights and normalization are unchanged. At every depth,32 unique
phases, equal positive weights and unchanged circle geometry are checked.

Runner/protocol/tests share `holographic_bulk_exterior_angular_union`.
Session53722 terminal exit1. It replayed the angular report, applied the
semantic audit, then assembled the union.101 input hashes verified and every
union aggregate independently reassembled exactly. Output:
`data/derived/holographic-bulk-exterior-angular-union-v1/report.json`, SHA256
`ea746c4ab4dfdb76fffa0bcf970a6017a86fcbc912b79cd3db81e8a6188063bc`.
It references existing authenticated checkpoints, not new field jobs.

| Source | Observer | midpoint16->aligned32 relative / absolute | aligned16->midpoint16 relative |
| --- | --- | --- | ---: |
| 48 | (.8,.3,.4) | .0032974281 / .000037224201 | .0066033621 |
| 64 | (.8,.3,.4) | .0033238183 / .000037521530 | .0066563657 |
| 48 | (1,0,0) | .0001023409 / .000000975483 | .0002046615 |
| 64 | (1,0,0) | .0002419835 / .000002306491 | .0004839861 |

Both angular gates fail across the observer set, although the axial observer
alone passes. On aligned32, source48/64 integrated ratios are
.00006727673/.00003069228, with absolute-node ratios.00050018464/.00051784760.
Fourier maxima2.3640906111e-10 integrated and5.1470488289e-10 absolute-node.
Those source/momentum checks pass. All earlier angular failures remain attached.

Independent union review by Boole the 2nd, closed:
`docs/holographic_bulk_exterior_angular_union_review_20261015.md`, SHA256
`92cd4de57e12d29c37a1557864a83b7d9315530073160cbb74fe5e72e9f23858`.
No blocking interleaving or scaling issue. Key caveat: if A=aligned16,
M=midpoint16 and U=aligned32, U=(A+M)/2. Thus U-M=(A-M)/2; the two reported
spatial checks are correlated, not independent confirmations. cos(32*phi)
is an example of a higher harmonic missed by all these rules. No alias-free
or rigorous error claim follows.

The review noted missing union gate tests. Before freezing the union report,
parent added direct evaluate/gate tests and opposing-node source/momentum
changes. Removing an unused cross-test import exposed an accidental sys.path
dependency: one collection failed with ModuleNotFoundError. Explicit local
script-path setup fixed it before production; no numerical threshold changed.
Eight union tests now pass. Final grouped run:88 focused tests pass in14.32s;
the full historical suite is not claimed green.

## Parallel analytic progress

See `docs/holographic_bulk_exterior_atomic_tail_results_20261015.md` for the
independently reviewed positive radial-atom moment certificate. It transfers
the existing source64 ideal-boundary-leg tail majorants to the frozen radial36
atomic target. The14 direct hashes and exact moment replay pass. This does not
cover finite Fourier/cap quadrature, float arithmetic or continuous-radial
equivalence, and cannot turn the failed finite-ball calculation into a complete
metric. All owned numerical sessions and reviewers are terminal/closed.

## Next actual calculation

Compute a complementary midpoint32 grid at the same radial/polar/domain rule,
with source48/64 and Fourier24/32 controls. Compare midpoint32 with aligned32.
Their properly half-weighted interleaving also supplies aligned64 without
another field run; audit phases/weights and retain correlation caveats again.
If this still fails, increase angular order rather than fitting/extrapolating.
Once angular changes are controlled, cross radial-only, polar-only and joint
refinement at fixed domain, retaining source/evaluator checks on new nodes.

Then extend by fixed disjoint shells and close omitted-domain/evaluator/source
errors for one stated target. Collar completion, physical metric/equations,
actual-state modular volume AND surface, state mapping, independently challenged
matter feasibility, same-order shape/counterterms/entropy and an unfitted replica
comparison remain mandatory. No success criterion has been narrowed.
