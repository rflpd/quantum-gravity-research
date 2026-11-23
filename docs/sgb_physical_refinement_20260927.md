# Physical Frozen-Matrix Refinement

Previous goal turn: progress, completing the full physical action-defect
decomposition. This batch tested whether lowering the frozen least-squares
stationarity defect also improves the actual physical equation residual.

## Protocol

The frozen corrected baseline matrix, physical weighted RHS, cutoff1e-11 and
initial corrected fit were held fixed. Three residual corrections were computed
with longdouble residual/accumulation and binary64 `scipy.linalg.lstsq(...,
gelsy)` corrections. Initial plus all three iterates were retained. No iterate
was selected as a replacement fit.

The first implementation run was retained in `data/derived/sgb-physical-refinement-v1`
but is not a qualified result: its high-precision spot-check formula accidentally
repeated the RHS once per matrix column. A versioned rerun fixed that audit
formula; only `v2` is used below.

## Results

| Iterate | Residual L2 | Max residual | Gradient max |
| ---: | ---: | ---: | ---: |
| 0 | 1.331948454e-13 | 1.417259275e-14 | 1.530478e-14 |
| 1 | 1.256668144e-13 | 1.376934e-14 | 2.311744e-18 |
| 2 | 1.256665025e-13 | 1.376937e-14 | 1.919e-18 |
| 3 | 1.256665622e-13 | 1.376920e-14 | 1.575e-18 |

The first correction lowers L2 by about5.65% and reduces the gradient by about
six orders of magnitude. Later corrections barely change L2. The largest
coefficient change is4.914e-10. Corrected-run spot residual errors against
80-digit sums are at most1.76e-19 for the first three states and3.51e-20 for
the fourth.

All four recovered iterates were evaluated at original18 plus frozen30
locations with fresh physical sources. All48 records pass40-digit
cross-precision and geometry gates; the full diagnostic replay passes.

| Group | Iter0 | Iter1 | Iter2 | Iter3 |
| --- | ---: | ---: | ---: | ---: |
| Original18 scaled Ricci | 9.78805e-9 | 9.82030e-9 | 9.81763e-9 | 9.82188e-9 |
| Offgrid18 scaled Ricci | 5.22033e-9 | 4.72502e-9 | 4.72502e-9 | 4.72504e-9 |
| Horizon1e-11 scaled Ricci | 4.87334e-9 | 4.86647e-9 | 4.86644e-9 | 4.86648e-9 |
| Horizon1e-11 ingoing Einstein | 1.63235e-7 | 1.63517e-7 | 1.63453e-7 | 1.63519e-7 |

Refinement slightly improves off-grid and near-horizon scaled Ricci residuals,
but worsens the original18 maximum and does not improve the ingoing near-horizon
residual. No best iterate is selected. These are coordinate-dependent
diagnostics, not invariant physical error bars.

## Decision

Lower frozen-matrix stationarity is not sufficient reason to replace the
original fit. Stored RHS rounding is not the dominant remaining issue, and
blindly applying more corrections is not justified. Keep the original fit as
the primary protocol outcome and retain all iterates as controls.

The current scalar-Gauss-Bonnet model remains a numerical investigation branch,
not a qualified rotating physical metric. The String/M-theory branch remains a
separate derivation and consistency test.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_refinement.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_physical_refinement_diagnostics.py --verify
```

Valid rerun artifacts are create-only and versioned `v2`.

```text
refinement script b21de0e59b8a71e838eda985a2e54a00dda83ffab751a64c5aca7aef322f5fce
refinement report 831b88063c1997d4a3cd3a2680667ad614535f78314ecbcea3bea9805eb2dc73
refinement archive fe9c620eed6d5ebfc9f34b225228e0b7e4b93f6f52c42ce2557b6770bf4f0094
diagnostics script f1d6b8b72fd162f453aa4fdfbe6d395fdd6573b41beaf7cbf9ce0b35252324a2
diagnostics report 293f8adc6ba009f11ddc83e5e957d5d1a7f4eec7a828dc8bf6112605f69dcf75
```

No new physics, observation, QNM prediction or GR/quantum bridge was
established.
