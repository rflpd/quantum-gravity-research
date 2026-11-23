# Multiscale Coverage Protocol And Pilot Failure

Frozen fixedn26,L30 coverage protocol:
`docs/sgb_multiscale_coverage_protocol.json`.
Five geomspace x nodes1e-4 to1e-2 and four nodes1-geomspace(1e-4,1e-3)
are crossed with the original36 sorted angular nodes, yielding324 new
training points. All are unique and disjoint from the existing1989points.
The24 predeclared decimal validation points are disjoint from both sets.
No validation residuals have been evaluated and no coverage refit exists.

## Pilot Outcome

Six prescribed points (indices0,179,180,215,288,323) were assembled at
100/120 digits with complex steps1e-45/1e-55 and75-digit serialization.
All six fail exact operator-string agreement. All source target vectors
agree at75digits. Both precision arrays are retained in the report.

| Pilot index | Differing operator entries | Largest absolute gap |
| --- | --- | --- |
| 0 | 14 | 7.03664e-106 |
| 179 | 18 | 1.08973e-101 |
| 180 | 18 | 4.78408e-94 |
| 215 | 14 | 7.37788e-95 |
| 288 | 18 | 5.66334e-96 |
| 323 | 16 | 3.74936e-97 |

The mismatches involve extremely small operator entries, often zero at
one precision and tiny nonzero at the other. For example, pilot0 row0
column12 changes from about1.1382e-113 to-1.4366e-133. This suggests
cancellation noise in structural zeros, but does not prove those entries
are analytically zero. Do not silently threshold them or treat source
agreement alone as a successful operator audit.

Full replay reproduces all arrays and the same failure exactly. It exits1
at the retained acceptance assertion. No full324point operator cache or
new expanded matrix was built. This is a verification issue, not evidence
for a physical anomaly.

## Artifacts

`scripts/sgb_multiscale_coverage_pilot.py`.
`data/derived/sgb-multiscale-coverage-pilot-v1/points.npz` freezes training
and validation coordinates. report.json retains both precision operators,
targets, source/input/protocol hashes and failed statuses.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_multiscale_coverage_pilot.py --verify
```

This completed with matching replay and expected exit1. The existing fits
and earlier protocols remain unchanged.

## Next

Check the mismatched entries against an analytic or exact-arithmetic
linearized operator to establish which are structural zeros. Only proven
zeros may be set to exact zero in a new explicitly documented assembly
variant, with raw complex-step controls retained. Alternatively derive a
physically meaningful error bound rather than claiming exact significant
digits for numerical zero. Do not keep increasing precision expecting
arbitrary cancellation noise to gain stable relative digits. Preserve the
original gate failure and do not proceed to a fit without a justified
operator validation. No new physics or qualified metric.
