# Lower-resolution replay and manufactured fits

## Scope

The previous batch completed full low-resolution assembly and structural and
sampled-action checks. This batch replays all 1127 paired columns, then runs
the frozen two-per-arm QR fits, coefficient recovery, and 18 already-inspected
known-answer diagnostics. The ultimate research goal remains unachieved.
These calculations do not test a quantum-gravity theory against observations.

Lower resolution is n=22, L=26. The target remains the original n=26, L=30
manufactured field with exactly the same coefficients/source. Neither the
sampling grid nor the solver cutoff changes. The high-resolution and 30-point
fresh-probe comparisons remain required; do not select only the best result.

## Controls

- New `sgb_native_resolution_qr.py` preserves baseline gelsy/1e-11 settings,
  four retained solves, longdouble residuals/gradients, and library hashes.
  It requires the full assembly replay receipt and structure/action reports.
  A missing-receipt negative test exited successfully as a test: fitting was
  refused with FileNotFoundError before any fit output directory was created.
- New `sgb_native_resolution_benchmark.py` recovers the candidate using its
  own map and coefficient count. It evaluates the reference independently at
  its original degree. All four outcomes are retained, even if worse.
- `sgb_native_resolution_reference_control.py` passed at low and high levels:
  the reference embeds without discarding nonzero coefficients and gives
  exactly zero raw jet/equation diagnostic errors at two points at 100/120
  digits. Three coefficient rows per level also pass an exact-ratio unscaling
  control. These are limited software controls, not whole-field proofs.
- New QR and benchmark scripts passed syntax compilation.
- Observed 32 replay worker processes each consuming approximately one CPU
  thread. No claim that environment settings alone enforce BLAS thread use.

## Commands

Use prefix `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` for every command.

```sh
python3 scripts/sgb_native_resolution_reference_control.py
python3 scripts/sgb_native_resolution_design.py --level low --verify
python3 scripts/sgb_native_resolution_qr.py --level low
python3 scripts/sgb_native_resolution_qr.py --level low --audit
python3 scripts/sgb_native_resolution_qr.py --level low --audit --verify
python3 scripts/sgb_native_resolution_benchmark.py --level low --stage recovery
python3 scripts/sgb_native_resolution_benchmark.py --level low --stage recovery --verify
python3 scripts/sgb_native_resolution_benchmark.py --level low --stage diagnostic
python3 scripts/sgb_native_resolution_benchmark.py --level low --stage diagnostic --verify
```

## Status

All commands above completed successfully. Full assembly replay session 28452
exited 0: all 1127 raw/corrected column pairs, final arrays, and report matched
exactly. A receipt was written only after that observed terminal result to
`data/derived/sgb-native-resolution-design-v1/low/replay.json`.
Array SHA256 remains
`13fc309764de7bca935c1ad816b627108aa542fe4ca41876eaf93202cc34d52e`.

The four QR solves (session 97577) all returned rank 1127 at the fixed 1e-11
cutoff. Audit and audit replay (57510, 55690) exited 0, with exactly equal
solution vectors within each arm. These are audit replays, not additional
fresh QR solves beyond the two prescribed repetitions per arm.

Recovery and full recovery replay (39080, 33725) exited 0. All 1170 recovered
coefficients per solve agree at 70 saved digits between 100/120-digit working
precision. Retained 80-digit mismatches: 38 for each raw run, 1087 for each
corrected run. No failed precision outcome was suppressed or retried.

Diagnostic and full diagnostic replay (70083, 61273) exited 0, all 18 points
agree at 40 saved digits between 100/120-digit calculations. Repeated fields
and errors are exactly equal within each arm. All 18 points strictly improve
in maximum equation error after correction; smallest pointwise improvement
is about 3325.19. Both repetitions give the same table:

| Quantity | Raw | Corrected |
| --- | ---: | ---: |
| Max normalized training residual | 5.20374143460143e-11 | 1.6876110319575738e-16 |
| Training residual L2 | 1.715720377176366e-10 | 2.6696236248554676e-15 |
| Max stationarity residual | 2.4008418502335707e-16 | 2.8758544586308846e-16 |
| Max sampled equation error | 2.8248619759826286e-6 | 1.0183900575230306e-10 |
| Max field value error | 1.4262899184730574e-8 | 2.9691253978881037e-13 |
| Max rr derivative error | 2.3298658144341204e-5 | 7.817727468508728e-11 |
| Max ru derivative error | 1.542074706799348e-5 | 2.4294543660818977e-10 |
| Max uu derivative error | 6.998054308397182e-6 | 5.47465353980112e-9 |

The ratio of maximum equation errors is 27738.51 and of value errors 48037.38.
These are benchmark error ratios, not observational sensitivity or new physics.
The corrected baseline n26,L30 equation maximum is 1.807757103380041e-10,
larger than the lower-resolution value here. Thus these results do NOT show
monotonically improving error as the number of coefficients increases. Do not
infer the cause without further evidence or select low resolution as a winner.

Artifacts are under `data/derived/sgb-native-resolution-qr-v1/low` (all four
solves, reports, residuals/gradients, comparison) and
`data/derived/sgb-native-resolution-benchmark-v1/low` (all four recovery records
and the complete diagnostic report). Prior baseline artifacts remain unchanged.

## Next Batch

1. Evaluate the lower-resolution fits on the unchanged 30 fresh-probe definitions,
   including ingoing-coordinate transformation controls, and replay them.
2. Resume the high-resolution assembly (six pilot columns currently exist),
   then complete full replay and structure/action checks before its fits.
3. Run all four high-resolution fits, recoveries, and both diagnostic sets;
   retain every outcome and compare all three resolutions without retuning.
4. Assess broader known-answer target content before any physical-source
   qualification. Do not substitute training residuals for field validation.

## Interpretation Limits

Same-code replay is reproducibility evidence, not independent physical review.
Small training residuals alone do not qualify a metric. The 18 diagnostic
points have already been inspected; the other frozen probes and high-resolution
comparison remain separate. Radial/angular degrees change together on a fixed
grid, so this study alone cannot establish continuum convergence. Physical
source qualification, broader target content, and observational predictions
remain outstanding. The reserved 24 physical points are untouched.
