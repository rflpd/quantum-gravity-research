# Physical Field Recovery and Equation Checks

## Status

Previous goal turn: progress, completing four actual-model-source baseline fits
and their input/repetition audits. This batch recovers their field coefficients
and tests full model-equation residuals at the prescribed 48 coordinates.
The heavy-field reach route remains closed under its recorded assumptions.
No new physics, physical metric qualification or observational claim.

## Recovery

`scripts/sgb_physical_recovery.py` uses the retained recovery worker with explicit
physical-fit input and output paths. The older hashed drivers and frozen pilot
protocol are unchanged. Map, design, source, comparison and dependency hashes
are checked. All four repetitions are recovered separately.

- 1592 parameters per fit, 6368 total, 32 configured workers.
- Every parameter agrees at 70 saved digits between 100/120-digit calculations.
- 80-digit working precision differs at that saved precision for 228 raw and
  677 corrected coefficients per repetition. These differences are retained.
- Both repeated recovery pairs are exactly equal.
- Build session20833 and full reconstruction replay27713 exited0.

This is recovery of a frozen binary64 solve through a frozen rounded map,
not a new arbitrary-precision solve or a physical error bound.

## Physical Equation Diagnostic

`scripts/sgb_physical_diagnostics.py` evaluates all four recovered fields at
original18 plus frozen30 coordinates. Source terms are freshly calculated from
the unchanged scalar interpolant at each diagnostic coordinate. It evaluates
full L[h]-S_R, not a difference from a manufactured known metric. Coupling
remains factored out; no astronomical observations enter this calculation.

100/120-digit calculations agree at 40 saved digits for source tensors and
residual arrays at all48points. All repeats match. Geometry checks include
explicit known ingoing background metric, tensor transformation round trip,
and symmetry after lowering the second index. For the ingoing residual the
mixed Ricci residual is trace-reversed before index lowering/transformation.
This implements the pilot protocol's explicit field_checks entry; no trace
reversal was used in the Ricci fit.

Build88071 and full fresh replay31449 both exited0. All48records pass their
arithmetic gates. Diagnostic processes were observed:32workers, each one
thread. Reserved24 coordinates are untouched.

Maxima across both precisions and all coordinates:

| Check | Maximum |
| --- | --- |
| Known ingoing background metric difference | 8.6673e-80 |
| Residual tensor round trip | 2.5172e-83 |
| Covariant residual antisymmetric part | 3.4372e-79 |
| Background vacuum residual | 5.8430e-70 |
| Scalar equation remainder | 3.1729e-15 |

These checks do not establish global regularity, independent tensor-convention
validation, or a bound on scalar-truncation amplification in the fitted metric.

## Results

Correction reduces the maximum absolute scaled mixed Ricci residual at48/48
points for both repetitions. These are coordinate-dependent diagnostics,
not invariant norms. The table uses maxima within each prescribed group.

| Group | Raw scaled Ricci | Corrected scaled Ricci | Corrected ingoing Einstein |
| --- | --- | --- | --- |
| Original18 | 3.74791e-6 | 9.78805e-9 | 9.03078e-7 |
| Offgrid18 | 4.29172e-6 | 5.22033e-9 | 1.57242e-7 |
| Horizon epsilon1e-5 | 2.65184e-3 | 4.86475e-9 | 1.62878e-7 |
| Horizon epsilon1e-7 | 2.65854e1 | 4.87325e-9 | 1.63231e-7 |
| Horizon epsilon1e-9 | 2.65852e5 | 4.87334e-9 | 1.63235e-7 |
| Horizon epsilon1e-11 | 2.65852e9 | 4.87334e-9 | 1.63235e-7 |

The corrected sampled near-horizon residual approaches a nonzero level while
the raw fitted residual grows sharply. This is evidence for the correction
method on this particular model fit, not physical black-hole divergence or
new physics. Only one fit resolution is tested here. No field error against
a known physical solution is available. The original18/frozen30 coordinates
were used in earlier method studies; they are not an independent blinded set.

Training residuals divide by large component normalization factors; these
diagnostics do not. Do not compare the training1.417e-14 directly to the
table as if both were the same error measure. Ingoing values also differ in
tensor convention from earlier manufactured Ricci-error diagnostics.

## Reproduction and Provenance

From `/home/rfl/jwst`, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```bash
python3 scripts/sgb_physical_recovery.py --verify
python3 scripts/sgb_physical_diagnostics.py --verify
```

Initial commands omitted `--verify`; output directories are create-only.
SHA256:

```text
recovery script f226df25f82edb9d34f8dcea7a7bd9ed979ab88ffeb3fa8462e1ca0dd0f32d6e
recovery report 5cf3290a78d0e29739a9c65e57e95244c9308ff8415fc1d2a688d824fe6b929b
diagnostic script cc2beb0d2de4b443ad0dadf24e7d067678a6ccad899111842b008c9a4015e584
diagnostic report fc8d0e7339ebef998ad5b19ea4c50c0bf6f138a88b271dfb04b39fce8da1e411
```

## Next Gate

Complete the fixed pilot's true-horizon boundary diagnostics: null condition,
kappa/omega angular variation and preservation of each field's own reference.
Retain the constants as outputs, not prescribed synthetic values or certified
physical charges. Then assess whether the observed residual can be bounded
or reduced by a targeted error-source test. Do not jump to another unguided
degree sweep, observations, or waveform claims. A small residual without
conditioning/error control is not a certified accurate solution.
