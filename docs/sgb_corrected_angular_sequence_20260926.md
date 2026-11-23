# Controlled angular refinement

## Setup

Fix radial26 and vary angular degree22/26/30. Keep the same source/operator
cache, Chebyshev boundary-node rules, coefficient kappa constraints, r^4
weighting algorithm and rcond1e-11. Component-RMS factors are recomputed per
degree, as before; this is not yet a numerically fixed-weight experiment.
Three single-BLAS-thread worker processes fit the sequence. Free counts and
ranks are1151/1347/1543; all full rank. The26/26 reference is reproduced.

Apply the same coupled nullness/kappa/omega profiles to all physical comparisons.
Use common horizon points at u=.137,.731,.9999 and offsets1e-8,1e-10;
compare corrected fields on the prior12-point grid. Separately evaluate12
fresh exterior residual points: x=.053,.239,.487,.769,.981,.9993 crossed
with u=.319,.953. Fresh source and metric actions are evaluated at90digits.

## Results

| Angular degree | Cached scaled corner max, uncorrected | Fresh exterior scaled max, corrected | Corrected horizon max at1e-10 |
|---|---:|---:|---:|
|22|1.18995e-4|2.33783e-5|4.10321e-3|
|26|2.48473e-6|3.21950e-7|1.40081e-4|
|30|7.67624e-6|4.02391e-6|5.79789e-4|

The fresh exterior maximum improves by about73 times from22 to26, then
worsens by about12.5 times at30. The corrected horizon maximum shows the same
improve-then-worsen pattern. All three sampled horizon angles worsen from26
to30, so this is not only an artifact of choosing the worst angle.

Successive corrected field differences nevertheless decrease:

| Maximum difference |22->26|26->30|
|---|---:|---:|
|Field value|4.27825e-7|4.17618e-8|
|Radial derivative|6.51070e-6|7.25676e-7|
|Second radial derivative|9.88273e-4|9.24021e-5|
|Mixed derivative|1.29631e-4|1.96087e-6|
|Second angular derivative|4.71185e-5|1.42574e-6|

Shrinking field differences alone do not establish convergence of the field
equations, especially derivatives near a coordinate boundary. Neither the
degree26 minimum nor the degree30 field agreement qualifies the metric.

## Checks

All three fit replays, the reference check, both horizon scan replays, the
field-comparison replay and all three fresh exterior replays passed unchanged
tolerances.90/110digit horizon runs with steps1e-45/1e-55 agree in saved
50-digit signed residual/metric/source strings. Coupled boundary and jet checks
passed at all fresh exterior audit points. Evaluations share local tensor
helpers and are not external independent scientific validation.

## Decision and next batch

Angular resolution explains much of the22->26 improvement but does not restore
monotonic residual convergence. Stop blind degree escalation. Next isolate
component weighting: compute and save the26/26 component-RMS factors and use
those exact numeric factors for the angular sequence. Compare with the present
degree-dependent normalization using the same corrected holdouts. If the
reversal persists, test training-grid density and numerical source/operator
noise before increasing polynomial degree again. Keep conclusions tied to
residuals, derivative agreement, rank/conditioning and independently chosen
holdouts together. No metric qualification, QNM prediction or new physics.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_sequence.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_diagnostic.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_exterior.py --lmax 22
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_exterior.py --lmax 26
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_angular_exterior.py --lmax 30
```

Each accepts `--verify`. The three exterior jobs were also run as independent
subprocesses concurrently. Data and input/code hashes are in
`data/derived/sgb-corrected-angular-sequence-v1`,
`data/derived/sgb-corrected-angular-horizon-v1` and
`data/derived/sgb-corrected-angular-exterior-v1`. All prior variants are retained.
