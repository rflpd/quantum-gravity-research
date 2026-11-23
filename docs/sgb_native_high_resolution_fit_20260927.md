# Higher-resolution replay and manufactured fits

## Scope

The previous batch completed the high-resolution assembly and structural and
sampled-action checks, plus isolated arithmetic-backend pilots. This batch
replays every high column before any fits, then intends to run the unchanged
four-fit, recovery, 18-point and 30-point workflow. No source, point, cutoff,
or acceptance gate is changed. The ultimate research objective is not achieved.

## Completed Replay

Session 90871 completed with observed exit 0:

```sh
python3 scripts/sgb_native_resolution_replay.py --level high --backend gmpy
```

The original assembly used the production Python arithmetic backend. The full
replay explicitly uses `.venv-mp-native-2.3.1/bin/python`, mpmath 1.2.1 with
gmpy2 2.3.1, after the recorded six-column, 30-point geometry, and reference
compatibility probes passed. It recalculates all 2023 pairs at 100 digits,
compares every stored raw/corrected value exactly, rebuilds all normalized
arrays, and compares the entire original build report. This is cross-backend
reproducibility, not independent physical validation.

The new wrapper streams and retains output at
`data/derived/sgb-native-resolution-replay-v1/high-gmpy/output.log`.
It verifies inputs remain unchanged and writes an attempt report regardless
of a normal child success/failure. Only a successful full replay creates
`data/derived/sgb-native-resolution-design-v1/high/replay.json`. No success
receipt was claimed while the process was running. The successful full replay
and unchanged-input audit now have retained reports and the canonical receipt.
All 2023 column pairs, final normalized arrays, and the build report matched.
Child wall time was 1427.5404313140025 seconds; this is not a controlled
performance comparison with the original assembly.

## Completed Commands After Replay

Use prefix `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1` below. Fits and
diagnostics remain in the original production interpreter, not implicitly
switched to the isolated environment.

```sh
python3 scripts/sgb_native_resolution_qr.py --level high
python3 scripts/sgb_native_resolution_qr.py --level high --audit
python3 scripts/sgb_native_resolution_qr.py --level high --audit --verify
python3 scripts/sgb_native_resolution_benchmark.py --level high --stage recovery
python3 scripts/sgb_native_resolution_benchmark.py --level high --stage recovery --verify
python3 scripts/sgb_native_resolution_benchmark.py --level high --stage diagnostic
python3 scripts/sgb_native_resolution_benchmark.py --level high --stage diagnostic --verify
python3 scripts/sgb_native_resolution_fresh.py --level high
python3 scripts/sgb_native_resolution_fresh.py --level high --verify
```

All commands exited 0. QR solve session: 31739; audit/replay: 9444/40663.
Recovery/replay: 89395/1834. Original 18-point diagnostic/replay: 49379/7444.
Frozen 30-point diagnostic/replay: 50056/9981. No failed outcome was removed,
no cutoff was retuned, and no fit was replaced by a preferred repetition.

## High-Resolution Results

All four fits have numerical rank 2023 at the fixed 1e-11 cutoff. Repeated
solution vectors and diagnostic fields are identical within each arm. All
2078 coefficients per fit agree at 70 serialized digits between 100/120-digit
recovery. Retained 80-digit mismatch counts: 37 per raw run and 1876 per
corrected run. All diagnostic 100/120-digit comparisons agree at 40 digits.

| Measure | Raw | Corrected |
| --- | ---: | ---: |
| Maximum normalized training residual | 1.34546922820103e-10 | 2.9373230370180683e-16 |
| Training residual L2 | 4.83001319998811e-10 | 4.810994050751797e-15 |
| Maximum stationarity residual | 8.803298780643966e-16 | 1.1124537219219889e-15 |
| Original 18-point maximum equation error | 7.234084420932445e-6 | 3.2750364826003844e-10 |
| Original 18-point maximum field value error | 5.958893516586355e-8 | 3.755463206510139e-12 |
| Original 18-point maximum rr jet error | 1.750221087553466e-4 | 7.193270677883374e-10 |
| Original 18-point maximum ru jet error | 6.585333910931849e-5 | 1.7984449861202549e-9 |
| Original 18-point maximum uu jet error | 7.933304733960516e-5 | 1.085684896463483e-8 |
| Off-grid maximum mixed-equation error | 1.91515948632397e-6 | 8.285812510421141e-11 |
| Off-grid maximum ingoing error | 8.310898868483186e-5 | 2.1493149810435394e-9 |

Both repetitions give these values. All 18 original points strictly improve
under correction; smallest pointwise equation-error improvement is 3616.69.
The ratio of maximum equation errors is 22088.56, and the value-error ratio
is 15867.27. These are numerical benchmark ratios, not observational reach.

All 18 frozen off-grid and 12 true-horizon points also strictly improve in
mixed-equation error. Maximum ingoing error at each horizon approach:

| Epsilon | Raw | Corrected |
| --- | ---: | ---: |
| 1e-5 | 0.0314925529283395 | 2.221770721848985e-9 |
| 1e-7 | 315.1288150171905 | 2.2263236677689705e-9 |
| 1e-9 | 3151261.6071363077 | 2.2263692391158762e-9 |
| 1e-11 | 31512613369.973454 | 2.2263696948360375e-9 |

At epsilon=1e-11 the corrected mixed-equation maximum is
3.1596885241130694e-11. Geometry gates pass with maximum metric transformation
error 8.66731429994752e-80 and round-trip error 6.588873714519077e-83,
both below 1e-60. All point records and complete reports replay exactly.

Tensor convention was inspected: `sgb_operator_precision_audit.mp_ricci`
returns `ricci*gi`, raising the second index. Multiplication of its linearized
mixed result by the background metric on the right is therefore the correct
lowering convention on the vacuum Kerr background, before applying J.T*cov*J.

Artifacts: `sgb-native-resolution-qr-v1/high`,
`sgb-native-resolution-benchmark-v1/high`, and
`sgb-native-resolution-fresh-v1/high` under `data/derived`.

## Comparison Scope

Before any high fit is available, the comparison is fixed to all three
resolutions and all four prescribed fits. Retain ranks, training residuals,
the original 18-point error measures, and every frozen 30-point group. Compare
matching points and all raw/corrected repetitions, and report counts of both
improvements and degradations. A near-horizon error plot may display the
maximum over the same three angles at each fixed epsilon; it must be labeled
as a manufactured, coordinate-dependent diagnostic, not observations.

No best-resolution selection, extrapolation to an invariant error bound,
or physical fit qualification follows from this comparison. The target is
already a low-degree polynomial in the unconstrained coefficient layout;
broader non-polynomial and boundary/charge controls remain separate work.

The [completed comparison](sgb_native_resolution_comparison_20260927.md)
retains all three resolutions and all four fits. Its report and PNG replay
exactly. No physical-source metric or new physics is qualified by this batch.
