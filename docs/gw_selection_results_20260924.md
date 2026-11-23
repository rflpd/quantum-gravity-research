# Real injection selection audit, 2026-09-24

## Outcome

The published cumulative injection file was downloaded and checksum verified.
The selection adapter was exercised on all 2,504,653 stored rows. Seven focused
tests and an exact full-file replay passed. This is a bookkeeping diagnostic,
not a population fit, independent reproduction of published inference, or new
physics. The standing quantum-gravity research objective remains open.

## Provenance and resources

- Scope: `docs/gw_selection_scope_20260924.md`.
- Source: https://zenodo.org/records/19500052, file
  `mixture-semi_o1_o2-real_o3_o4a_o4b-polar_spins_20260410130052UTC-clipped.hdf`.
- Raw file: `data/raw/gw-selection-v1/`, original retained unchanged.
- Receipt: `data/derived/gw-selection-v1/receipt.json`, including exact URL.
- Size: 1,142,135,648 bytes; publisher MD5 verified:
  `1498cc813a770e6b5da86c8fbf2b3126`.
- SHA256: `b16eb0c0fd4e6799303b204f5612485211f269993b8142a898986cab44ae75b6`.
- Results: `data/derived/gw-selection-v1/diagnostic.json`, including script and
  unmodified source README hashes, fields and HDF attributes.
- Cumulative acquisition: 3,590,815,143 bytes, below the 10 GiB cap. This batch
  is below its 1.2 GiB source-payload cap. Free disk checked after replay:
  129,879,851,008 bytes, above the 100 GiB floor.
- No additional acquisition, deletion, package installation or sampler run
  during replay. Both verification processes exited successfully.

## Estimator and measured diagnostics

For a declared detection mask D, the selection estimator is

`sum_i D_i * weights_i * exp(log_p_target_i - log_p_draw_i) / N_generated`.

This audit sets target equal to draw symbolically: both log arrays are zero.
It therefore tests masks, mixture weights, denominator and accumulation, but
does NOT evaluate or validate the actual draw-density field or a physical
target population. The diagnostic thresholds are strict SNR > 10 OR any
listed search FAR < 0.25/year. These are not certified author production cuts.

| Quantity | Result |
| --- | ---: |
| Stored rows | 2,504,653 |
| HDF num_accepted attribute | 2,527,165 |
| HDF total_generated attribute | 1,568,035,640 |
| HDF total_analysis_time (seconds) | 96,114,016 |
| Selected rows | 1,478,693 |
| SNR branch | 369,995 |
| FAR branch | 1,108,698 |
| Both branches | 0 |
| Weighted draw-self selection | 0.0013744317502292491 |
| Unweighted selected/stored fraction | 0.5903783877447295 |
| Weight-concentration ESS | 666443.9790994575 |
| Log-space vs direct long-double sum relative error | 2.927345865710862e-18 |

Neither selection number is a universal astrophysical detection efficiency.
The selected/stored fraction ignores omitted generated samples and mixture
weights. The ESS is not a calibrated mixture-estimator variance. The accepted
attribute differs from the stored count; time clipping is documented in the
release, but this audit has not established the reason for this discrepancy.
Neither count replaces total_generated in the estimator.

## Verification

Commands, run with one native thread and main `.venv`:

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_selection_audit.py --test
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_selection_audit.py --verify
```

Seven tests pass: strict detection boundaries, mixture weights and generated
denominator, density-ratio coordinate invariance, addition of log densities,
mass/distance Jacobian, polar-spin Jacobian, and invalid/empty inputs.
Finite differences independently check the coordinate determinants:
`(1+z)^2 * dD_L/dz` and `a^2 * sin(theta)` away from singular coordinates.
Replay rehashes the original file, scans every stored row and reproduces the
retained JSON exactly. An independent direct sum checks log-space accumulation.
These are implementation checks, not independent scientific confirmation.

The unchanged release README's illustrative VT snippet multiplies `foo` and
`bar` despite defining them as log-density terms (lines 254-261). Under those
stated conventions they should be added. A regression test preserves this
distinction. This is not evidence that collaboration production code or
published results used that illustrative expression.

## Next scientific gate

Do not repeat self-density scans or prior-grid refinements. Specify one
explicitly normalized reference population with bounded support, evaluate its
density against the real injection draw-density field, and independently check
normalization and coordinate invariance. Report support coverage and weight
concentration; do not infer calibrated uncertainty from naive ESS alone.
Confirm the exact authors' injection file, run cuts and production configuration
before claiming reproduction. Population-prior, calibration and catalog-scale
validation remain open. No all-catalog download is authorized by this result.

The earlier heavy-curvature prerequisite and its limitations remain in
`docs/heavy_curvature_results_20260918.md`; this batch does not strengthen that
bound or establish a GR/quantum bridge.
