# Derivative Controls Expose a Source Resolution Failure

October 9, 2026. Previous turn: verified progress. This batch advances
the real two-leg calculation by testing its previously unqualified
derivatives. The full research objective remains ACTIVE and incomplete.

The [prospective protocol](holographic_bulk_response_jets_protocol_20261009.md),
[implementation](../scripts/holographic_bulk_response_jets.py) and
[frozen report](../data/derived/holographic-bulk-response-jets-v1/report.json)
retain105 rows: center and six face centers, three positive regulators,
five independent configurations. Every row saves the actual field, full
covariant first jet and independently differentiated operator. Thus both
trace and divergence can be reconstructed from saved tensors.

## Outcome

FIVE of six gates pass. Source-integration refinement FAILS at eps=.04.
The smaller regulator was not dropped and no threshold was changed.

| Comparison, maximum over all sampled fields/jets/operators | Error | Gate |
| --- | ---: | --- |
| Source integration order20 to28 | 4.38498301e-4 | FAIL |
| Compact probe order768 to1024 | 3.99639126e-10 | pass |
| Derivative step .002 to .001 | 1.30323235e-5 | pass |
| Independently differentiated volume vs six-face route | 3.64521341e-6 | pass |
| Normalized response trace | 2.40306576e-14 | pass |
| Normalized response divergence | 1.84255233e-6 | pass |

The first four gates require1e-4, the final two1e-5. The order comparison
changes integration over the bulk source region D; it is NOT variation
of the compact boundary probe-source rule. Those are separate controls.
The finer volume/face agreement is useful independent evidence but does
not waive the failed order comparison or certify continuum convergence.

All failed point/configuration comparisons are at eps=.04:

| Observation label | Value change | First-jet change | Operator change |
| --- | ---: | ---: | ---: |
| center | 2.657951e-6 | 1.883009e-4 | 4.384983e-4 |
| final time face 0:1 | 8.907883e-6 | 3.802584e-4 | 3.115166e-4 |
| inner radial face 1:0 | 2.644657e-6 | 3.064392e-4 | 2.718648e-4 |
| outer radial face 1:1 | 9.611797e-7 | 3.756474e-5 | 1.521693e-4 |
| lower Y face 2:0 | 4.281337e-6 | 1.988301e-4 | 2.839660e-4 |
| upper Y face 2:1 | 3.765616e-6 | 1.699279e-4 | 2.186082e-4 |

Field-value convergence had hidden a derivative-resolution problem.
Changing the derivative step did not diagnose it; increasing the compact
probe order would not address the observed bulk-source order sensitivity.
These data do not isolate the error to a particular source face or prove
which of the two bulk orders is inaccurate. No physical anomaly follows.

At eps=.08 and .12 the largest source-order changes are4.745408e-7 and
4.119383e-7 respectively at these seven probes. They support a finite
two-leg trial there, not a uniform slab estimate or an eps-removal limit.

## Verification and Scope

Three new focused tests pass. They test all six face centers, independent
derivative-error detection and reconstruction of divergence from saved
jets. No old implementation or accepted report was edited. The full
suite was not rerun; its previous438/439 result includes the retained
coarse Ward failure. All six report provenance entries match.
Full replay is terminal: it regenerates the fields/jets, matches the
frozen report and reproduces5/6 gates. Exit1 retains the scientific
source-refinement failure, not a replay mismatch. The
[bounded internal review](holographic_bulk_response_jets_review_20261009.md)
is complete, read and its agent closed. It independently reconstructs all
105 rows,252 comparisons and42 TT residuals, confirming five failed
first-jet and six failed operator comparisons. All batch compute is terminal.
This is internal verification, not external review or novelty certification.

Review SHA256:
fb6c7971bb7ff8cf1f98af8494f200f14054cd3a6a52c1e6861517f75f99246b

Report SHA256:
d229586ad157fa8d23c86c5fd80befb3355f4c003c97b0b447ad2ea7cb68cfec

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B scripts/holographic_bulk_response_jets.py --verify --workers 32
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B -m unittest discover -s tests -p test_holographic_bulk_response_jets.py
```

A matching replay should retain the failed gate and exit1. A scientific
gate failure is not a replay mismatch. All samples, failures and complex
tensors are retained. No integrated two-leg identity, initial pairing,
causal limit, selected entropy, physical surface, complete matter/reference
ledger, state map or unfitted replica sum has been computed by this batch.

## Next Action

Follow the [prospective slab protocol](holographic_bulk_two_leg_slab_protocol_20261009.md).
Evaluate the actual two-leg identity at fixed eps=.08, controlling BOTH
fields/operators and first jets on the actual integration nodes. This is
a finite-regulator development step, not a substitute for resolving .04
or for the full reconstruction. Preserve both source volumes, every
observation face, initial/terminal currents and the original kernel defect.

For eps=.04 first diagnose bulk-source integration by retaining the six
individual source-face derivative contributions and comparing them with
the differentiated source volume. A separately declared panelled or adaptive
source rule can test localized resolution. Do not keep increasing a global
order blindly or use a fitted residual to manufacture Q_R. The present
protocol authorizes no further grid escalation. The next slab test must
retain this unresolved smaller-regulator case explicitly.
For any panel/adaptive experiment, freeze a shared source mesh over each
entire observation stencil; independently changing meshes between shifted
observations can contaminate the numerical derivatives. Use the full
complex invariant to guide panels, not a replaced kernel or principal
value prescription. The review derives useful local resolution scales
and explains why they are guides rather than error bounds.
