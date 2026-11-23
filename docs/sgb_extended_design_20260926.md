# Extended Design Rebuild: Gate Failure

## Full construction

Built the entire15912x1543 design from1989fixed training points using
extended-precision map multiplication, physical scaling and column norm
calculation, then rounded at the normalized binary64 solver inputs. Same
binary64 basis-expanded operators, map, physical weights and coverage.
Sixteen workers compute independent point blocks.

All13captured point expansions match the old expanded arrays exactly.
A second full construction reproduces every saved design entry, rhs,
column scale, selected product and point array exactly. Artifact hashes
also match. This is full reconstruction, not only spot verification.

## Prespecified MP gate

Checked the same16scalar rows from the arbitrary-precision design audit.
Recomputed their MP products and matched the existing60-digit fingerprints.
The old alpha is frozen to compare the same field after new column scaling.
Longdouble columns/products are converted through exact integer ratios,
not through binary64.

The entrywise gate is abs(approx-exact)/(1+abs(exact))<1e-12. Two further
gates require the scaled product action error and final normalized solver
action error each to be<1e-9 for the frozen alpha.

The action gates pass:

- Maximum product action error:8.86916e-11.
- Maximum final normalized solver action error:8.45519e-11.

However,9of16rows FAIL the entrywise gate. Largest relative entry error
is2.07379e-11 at training index1988,component0; next largest1.06219e-11
at index1802,component0. Failed rows/components are1728/4,1802/0,1804/0,
1816/0,1820/4,1835/4,1986/4,1987/4,1988/0.

No fit was run from this matrix. A small action error for one old solution
does not prove that other solve directions are accurate. The original
gate is retained; no tolerance was relaxed to accept the rebuild.
The full16-row MP check replay reproduces the failure, including every
reported metric and fingerprint; its exit1 remains intentional.

## Next action

Test pairwise or compensated extended summation on the same prescribed
rows before another full rebuild. Large cancellation may need a better
accumulation order even with63-bit mantissas. If that fails, use arbitrary-
precision products in bounded blocks or revisit the coordinate map.
Do not simply patch only tested entries: the entire product algorithm
needs the correction before fitting.

The reduction in direct action error is useful evidence, but it is not a
qualified design matrix under the chosen gates, let alone a converged
black-hole metric. No new physics.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_extended_design.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_extended_design_check.py --verify
```

The MP check exits1 when the retained gate fails, including on a successful
reproduction of that failure. Artifacts reside in
`data/derived/sgb-extended-design-v1/`: `design.npz`, `report.json`, and
`mp-check.json`. Prior designs, fit failures and all provenance are retained.
