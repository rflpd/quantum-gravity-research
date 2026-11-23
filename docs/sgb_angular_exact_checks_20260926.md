# Angular Exact-Row Checks

Both angular designs pass the same16 prescribed full product-row checks
used for the radial sequence. Products are calculated using exact dyadic
integer arithmetic; first/middle/last columns are cross-checked with
mpmath at80/100 digits. Normalized entries are checked using the saved
extended column scales. Both complete audit replays pass exact report
equality, including product fingerprints and source/input hashes.

| Angular degree | Max product entry error | Max normalized entry error | Unit-vector action bound |
| --- | --- | --- | --- |
| 26 | 5.401146288e-20 | 2.097809431e-17 | 1.687054998e-16 |
| 34 | 5.382905713e-20 | 2.127202608e-17 | 2.030053708e-16 |

Entry errors use abs(actual-reference)/(1+abs(reference)); both gates
remain1e-12. The unit-vector bound is the Euclidean norm of the normalized
row error, not a fitted physical residual bound. Column scales have not
been independently recomputed at arbitrary precision. This checks16 rows,
not full-matrix accuracy or continuum equations.

## Artifacts

Script: `scripts/sgb_angular_exact_check.py`, reusing the established
dyadic arithmetic and row checker without changing its gates.
Reports: `data/derived/sgb-angular-design-v1/angular-{26,34}/exact-check.json`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_exact_check.py --lmax 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_exact_check.py --lmax 34 --verify
```

Both commands completed successfully. No prior files were overwritten.

## Next

Fit both fixed matrices with rcond1e-11 and retain solve vectors before
parameter recovery. Require100/120 recovery agreement at70 saved digits,
fit replays, then the actual fitted-vector scaled-action gate1e-9. After
those checks, evaluate existing regression probes and the predeclared
validation points with angular-degree-aware native jets. Compare all
three angular resolutions without selecting a best retry. No new fit or
physical result in this batch; previous nonconvergence remains unresolved.
