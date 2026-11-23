# Canonical Metric Batch Results

October 4, 2026. **PROGRESS, not goal completion.** The unchanged
[independent bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md)
remains active. We have a runnable particular metric solution, a nontrivial
compact-source horizon functional, and a local surface-gauge vector.
We do not yet have the complete mixed metric response or selected diagram.

## What Was Established

The canonical stress contraction and linearized Einstein equation agree
exactly for h_Q^part=3G(nabla nabla-g)u^3. The unit composite, source sign
and half-vertex are tracked explicitly. A deliberately doubled vertex is
rejected. The symbolic calculation checks trace, divergence, scalar
equation, conformal connection variation and the Hessian Lie identity.

For the unchanged compact source and interval |phi|<pi/4, direct integration
along the horizon agrees with an endpoint derivative. A separate analytic
angular integration in global coordinates reproduces both the source
scalar and its derivative. The reported component is LOWERED V_plus/G,
per unit source parameter, in a specified coordinate gauge:

| Y | Direct horizon integral | Global-coordinate derivative |
| --- | --- | --- |
| 0 | -0.0007017649073058404 | -0.0007017649073058450 |
| 0.5 | -0.0005722276461999516 | -0.0005722276461999325 |
| 1 | -0.0002739134486700617 | -0.0002739134486700154 |

At the finest source grid, direct/plane-endpoint differences are below
9.3e-18. The final two source grids differ by less than 3.3e-13. The
semicircle control is below 1e-17, consistent with its symmetry protection.
The main interval's nonzero result prevents that symmetry from making the
test vacuous. These are floating-point convergence checks, not rigorous
rounding bounds or a gauge-invariant physical displacement measurement.

For C=3G/sqrt(2), V=(C/2)grad FJ makes h_part+Lie_V g=C FJ g.
A generic scalar Taylor jet verifies the surface value and all relevant
normal/mixed derivative conditions. The independent reviewer confirms
the analytic construction. No HW surface charge has been evaluated.

## Independent Qualification

The [boundary review](holographic_bulk_metric_boundary_review_20261004.md)
derives a sharper source-supported asymptotic test. For the full smeared
scalar FJ=pi J/(2z)+pi z Delta J/8+..., the nominal z^-3 tangential
metric terms cancel, but a generic traceless-Hessian term of order z^-1
remains on source support. Separated falloff therefore cannot prove that
the Green boundary term vanishes. This is a missing boundary-domain test,
not proof that the particular solution is physically wrong.

The review supplies the canonical inverse normalization and a regulated
Green boundary bilinear, conditional exclusions of homogeneous modes,
and explicit causal-joining requirements. It independently checks the
horizon endpoint and local HW jet analytically. It did not rerun the
parent numerical tests. The review's note that regression was still
running describes its evidence cutoff; the completed parent results below
supersede that pending status. Its child session had no attached goal;
the parent goal API and repository both retain the active objective.

Next: evaluate the renormalized boundary bilinear, or an equivalent
well-posed inverse argument, in a stated source/composite scheme. Only
then qualify the causal folded response and compute the actual surface
charge and diagram. No missing contribution may be fitted to the replica
answer. Boundary-graviton and matter contributions are not silently zero.

## Reproduction and Evidence

Files: [protocol](holographic_bulk_metric_protocol_20261004.md),
[argument](holographic_bulk_metric_argument_20261004.md),
[script](../scripts/holographic_bulk_metric.py),
[tests](../tests/test_holographic_bulk_metric.py), and
[frozen report](../data/derived/holographic-bulk-metric-v1/report.json).
The protocol records the original controls and the prospective global and
HW addenda separately. No failed comparison was overwritten.

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_metric.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_holographic*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_entropy*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p 'test_citation*.py'
```

The focused suite passed 17 tests. The full suites passed **362 distinct
tests = 285 holographic + 67 entropy + 10 citation**; the focused tests
are included, not additional. A cache-validation refinement was checked
again with the full focused suite. All 31 computational report checks
pass. The report validates archived primary-source receipts and hashes
the final review, protocols, argument, source report, script and tests.
The standalone report replay passed after creation. All parent command
sessions are terminal and the independent reviewer is finalized and closed.

Report SHA256:
`f11804f3a1a91890ab2dff59240c288604252904e84a9da0db6022c3ca7e298d`.
Final independent review SHA256:
`359f01791fa8ed074a48408e2851a945b1f0d6a50c90f94cf25f0c3f0af0f487`.

The complete-metric, causal-fold-equivalence, HW-charge, selected-diagram,
full-order-G, certified-rounding, empirical-evidence and new-physics flags
remain FALSE. This is not a string-theory completion, many-worlds result,
new astronomical discovery, or a bridge between GR and quantum mechanics.
