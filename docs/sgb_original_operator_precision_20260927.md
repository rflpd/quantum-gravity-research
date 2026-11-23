# Original-Grid Operator Precision

## Motivation

The previous angular-contracted evaluator batch made implementation progress.
The original 1728-point grid still used binary64 local equation operators.
This batch tests their numerical effect and constructs a separately versioned
high-precision replacement. It does not change the physical or manufactured
source, old fits, coordinate policy, component scaling, or reserved24 points.

## Fixed Pilot

`scripts/sgb_original_operator_precision_pilot.py` fixes indices
0,35,864,899,1692,1727: inner/middle/outer grid radii at both angular extremes.
All24 field-jet directions are evaluated by complex-step mixed Ricci at
100/120 decimal digits with steps1e-50/1e-60. All raw operator entries are
retained, including near-zero numerical tails; none are masked or asserted
to be exact zeros. Coordinates retain the existing binary64-rounded policy.

For each point, the six previously fixed native corrected map columns are
evaluated through both local-operator contraction and a fresh full metric
perturbation calculation. The gate for operator precision and scaled action
closure is1e-65, using abs(delta)/(1+abs(reference)). This is not an exact
80-digit equality test or a relative-accuracy claim near zero.

Build and full replay exited0:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_original_operator_precision_pilot.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_original_operator_precision_pilot.py --verify
```

Saved pilot: `data/derived/sgb-original-operator-precision-pilot-v1/report.json`.

| Pilot maximum | Value |
| --- | --- |
| Operator 100/120 scaled difference | 1.7067651634359084e-95 |
| Scaled local/fresh action closure | 5.562867410442656e-94 |
| Old operator scaled coefficient difference | 2.1627595986654587e-13 |
| Old operator absolute scaled-action difference | 1.0672984130838103e-8 |

The old-action difference is a per-basis-direction diagnostic, not a fitted
solution error or evidence of new physics. It establishes that promoting
the old float entries to higher precision does not reproduce fresh operator
actions. The new path still shares geometry routines with the direct action
check; this is not independent physical validation.

## Full Cache

`scripts/sgb_original_high_precision_cache.py` extends exactly these tests
to all1728 original training points with32worker processes. It retains a
JSON record of both precision calculations and the six direct action checks
at each point. If all gates pass, it exports the unmasked100-digit operators
as80-digit strings in a compressed array with point ordering verified against
the original cache. Both per-point and dependency hashes are retained.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_original_high_precision_cache.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_original_high_precision_cache.py --verify
```

Full build exited0 with all1728points passing. Exported artifact:
`data/derived/sgb-original-high-precision-cache-v1/operators.npz`, SHA256
`59aa7255c8bfb6ad0665596ae108dc7430e345aa6c9320a3d65ed30d96579f8c`.
Process inspection confirmed32workers each using approximately one CPU
during assembly. Full replay exited0: all1728 point records, exported arrays,
array hash and complete report match exactly. No failures were discarded.

| Full-cache maximum | Value |
| --- | --- |
| Operator 100/120 scaled difference | 2.5815584294657806e-95 |
| Scaled local/fresh action closure | 6.844665264497239e-93 |
| Old operator scaled coefficient difference | 2.5695182299584368e-11 |
| Old operator absolute scaled-action difference | 1.0672984130838103e-8 |

Additional descriptive summaries from all saved120-digit records:
old-action error median7.47941905485168e-13,90thpercentile1.4988615768918386e-10,
99thpercentile1.1197264473615775e-9,maximum at original index35.
Old coefficient error maximum occurs at index1712. These diagnostics do
not quantify global fitted error, and the r^4 frame scaling is not a
coordinate-invariant physical observable.

## Next Step

After full cache verification, combine this path with the later261/324point
high-precision caches, verify coordinate ordering and native action agreement,
and build the corrected2313point design using the unchanged direct manufactured
source. Recompute column norms; test rank and fitted known-answer recovery.
No global corrected matrix, fit, continuum convergence, qualified physical
metric, ringdown prediction or discovery has been established.

### Target Compatibility Detail

The manufactured polynomial contains `(1-x)^3` with x=p/r, where p is the
existing rounded production radius. The native correction uses the true Kerr
root, so the original target must not be described as exactly compliant with
the new horizon conditions. A100-digit diagnostic with the saved target
coefficients measured p-root=-6.2877959388890416e-17. At the three existing
pilot angles, maximum target null defect was6.921695796773621e-50 and maximum
slope-profile correction was6.328458340318235e-33. At those angles crossed
with x=.0001,.5,.9999, the largest of24 correction jets was2.900616027793467e-32.
This was a single diagnostic command, not a complete target-compatibility
certificate or a bound on equation-action error. Quantify this representation
mismatch explicitly in the end-to-end benchmark; do not change the target
source or claim exact corrected-space representability on that basis.
