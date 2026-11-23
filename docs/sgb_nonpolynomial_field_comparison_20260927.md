# Non-Polynomial Field Comparison

## Completed Batch

The prior12-fit batch was concrete progress but measured training residuals
only. This batch recovered all12 fields, evaluated the frozen48 locations at
each resolution, checked the new evaluator against retained old results,
and replayed all calculations. These are manufactured known-answer tests,
not telescope observations or physical-source predictions.

## Recovery

All19360 coefficients were independently recovered through the proper rounded
map and exact stored normalization ratios:1170 per low fit,1592 per baseline,
2078 per high.100/120-digit arithmetic agrees at70 serialized digits for every
coefficient. There are zero80-digit disagreements in this batch. All six pairs
of repeated recovered fields match exactly; repeats were not collapsed before
checking. Build41647 and complete recovery replay52942 both exited0.

## Analytic-Target Diagnostics

All12 fields were checked against `sgb_nonpolynomial_target.jets` at the original
18 locations and the frozen30 additional locations (18 off-grid,12 near-horizon).
That target is differentiated independently of the spectral coefficient vector.
All144 level/location records, each containing four fits, agree at40 digits
between100/120-digit evaluations. Background ingoing-metric and tensor
round-trip gates pass at1e-60. All repeated fit diagnostics are exactly equal.
Build39556 and complete diagnostic replay17988 exited0.

The new evaluator was also exercised with the OLD polynomial reference and
old fitted coefficients at fixed indices0,18,47, at all three resolutions.
All nine cases reproduce the saved old40-digit values exactly for all four
fits and both precisions. Control21863 and its replay74595 exited0. This is
a regression control of evaluator routing, not independent physics validation.

## Corrected-Field Error Maxima

Each table row includes both identical repetitions. All raw outcomes are
also retained. Units/scalings are those of the manufactured benchmark; these
are coordinate-dependent errors, not invariant observables.

| Diagnostic | Low | Baseline | High |
| --- | ---: | ---: | ---: |
| Original18 field value |1.20341e-4|4.64245e-5|9.78876e-6|
| Original18 any field/derivative jet |2.13239|0.816151|0.245805|
| Original18 mixed-equation |0.0124714|0.00570133|0.00113131|
| Off-grid18 field value |1.11128e-4|4.56598e-5|1.07165e-5|
| Off-grid18 mixed-equation |0.0214499|0.00887326|0.00254646|
| Off-grid18 ingoing tensor |1.17340|0.446171|0.140146|
| Horizon eps1e-11 mixed-equation |0.00781109|0.00234816|0.000683507|
| Horizon eps1e-11 ingoing tensor |1.21166|0.466267|0.148779|

Field-value errors are separated from derivatives: the larger jet maxima
are not field-value errors. These maxima do not quantify relative accuracy
where the analytic target vanishes. No acceptance threshold was invented
after inspecting them.

## Pointwise Trends And Exceptions

For corrected fits, improved/equal/worsened pointwise maxima across resolutions:

| Diagnostic / group | Low to baseline | Baseline to high |
| --- | --- | --- |
| Field value, all48 |48/0/0|48/0/0|
| Mixed equation, original18 |16/0/2|18/0/0|
| Mixed equation, off-grid18 |18/0/0|18/0/0|
| Mixed equation, horizon12 |12/0/0|12/0/0|
| Any jet, original18 |15/0/3|17/0/1|
| Any jet, off-grid18 |16/0/2|16/0/2|
| Any jet, horizon12 |12/0/0|12/0/0|
| Ingoing tensor, off-grid18 |16/0/2|18/0/0|
| Ingoing tensor, horizon12 |12/0/0|12/0/0|

Thus baseline-to-high mixed-equation error improves at48/48 locations, but
derivative-jet error worsens at3/48. Low-to-baseline also retains two equation
regressions and five jet regressions. No points were dropped.

Correction versus raw mixed-equation error improves at28/48 low,22/48 baseline,
33/48 high locations, in both repetitions. It is not a universal improvement
for this target. At high eps1e-11 the raw ingoing maximum is6.191680714e9,
versus corrected0.148779487. The correction suppresses the tested near-horizon
growth, but the corrected error remains appreciable and finite-offset checks
are not a proof of a continuum horizon limit.

## Interpretation And Next Decision

This is positive approximation evidence on a genuinely non-polynomial known
answer: training improvements are accompanied by improvements away from the
training grid and near the horizon. It is stronger than the training-only
result, but NOT a proof of general or continuum convergence. The grid stays
fixed, n/L change together, tests share geometry conventions, and the target
has zero charge and vanishing horizon data. The older polynomial benchmark's
non-monotonic outcome remains valid and is not superseded or hidden.

The next missing qualification is a known-answer test with nonzero boundary
or asymptotic charge data. Inspect the existing map's supported modes first,
then freeze a compatible independently differentiated target rather than
silently forcing boundary values to zero. This should precede physical-source
promotion. Do not launch further degree sweeps on the current target merely
because its trend is favorable. No new-physics or GR/quantum bridge claim.

## Artifacts And Reproduction

Four new scripts with matching `data/derived/` output directories:

- `scripts/sgb_nonpolynomial_recovery.py`: `sgb-nonpolynomial-recovery-v1`.
- `scripts/sgb_nonpolynomial_diagnostics.py`: `sgb-nonpolynomial-diagnostics-v1`.
- `scripts/sgb_nonpolynomial_diagnostic_control.py`: `sgb-nonpolynomial-diagnostic-control-v1`.
- `scripts/sgb_nonpolynomial_comparison.py`: `sgb-nonpolynomial-comparison-v1`.

Comparison is a post-result descriptive extraction, not a modified protocol:
all arms, repetitions and48 points are retained, with exact-decimal comparisons
and100-digit signed differences. Its full replay passes. Reserved24 untouched.
Existing files and prior failures were not edited.

Report SHA256 values, in the same order:

```text
7458139f35bfa4ecbec7d4c3d247446a3c92d331469a8772f3d300df5d07ae88
952451b50ac882daf7777ffbd7a562faa24d5d3478c43a870046932d98bded6f
b8a59036a9aefe101c9cb6c8e462d14796652a2e1368fa6bfa58dbbb57050e65
c0ea6d59ed24d1fad9cb73228e8a00017309dc2fe30c869739aead4687fa89e3
```

Read-only reproduction:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_recovery.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_diagnostics.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_diagnostic_control.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_comparison.py --verify
```
