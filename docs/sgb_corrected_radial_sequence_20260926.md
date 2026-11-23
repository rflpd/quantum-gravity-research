# Controlled radial refinement after boundary correction

## Setup

Fit radial degrees22,26,30 at fixed angular26 and spin .85, using the same
1152 training points,25 interior holdouts and16 corner points. Use Chebyshev
angular/axis boundary nodes, coefficient-space kappa constraints, the same
asymptotic rows, r^4 frame scaling and rank threshold1e-11. The component-RMS
normalization and column-equilibration algorithms are unchanged; their numeric
factors are recomputed for each degree, not frozen physical component weights.
Three independent worker processes run with single-threaded BLAS.

All fits have full rank, with1127,1347,1567 free coefficients. The degree26
row reproduces the prior axis-Chebyshev reference within existing tolerances.
Apply the same analytic nullness/kappa/omega corrections when comparing
near-horizon residuals and exterior fields; do not mix in old boundary variants.

## Results

| Radial degree | Cached interior scaled max, uncorrected | Cached corner scaled max, uncorrected | Corrected near-horizon max over3angles |
|---|---:|---:|---:|
| 22 | 5.42725e-8 | 2.01361e-6 | 8.49322e-5 |
| 26 | 6.36804e-8 | 2.48473e-6 | 1.40081e-4 |
| 30 | 2.76197e-7 | 7.10741e-6 | 8.04946e-5 |

The corrected horizon maxima are at exact-root offset1e-10 and angles
.137,.731,.9999. At .137 the signed rr sequence is2.53522e-6,3.41045e-6,
3.56976e-6; at .731 it is2.36722e-6,4.79230e-6,1.10538e-5. The reduction
of the worst near-axis value at degree30 is therefore not uniform improvement.
The two-offset scans also include1e-8, and all signed component results are saved.

On12 common corrected exterior field probes:

| Difference |22->26|26->30|
|---|---:|---:|
| Max field value difference |1.25755e-9|8.27030e-9|
| Max radial derivative difference |5.35341e-8|3.55711e-7|
| Max second radial derivative difference |5.15494e-6|2.54449e-5|
| Max mixed derivative difference |3.61445e-7|5.82230e-6|
| Max second angular derivative difference |1.22885e-7|1.01012e-6|

These coordinate derivatives are not invariant curvature-error bounds. The
larger successive differences and nonmonotonic residuals do NOT establish
convergence. No degree in this batch is qualified as a physical metric.

## Verification and execution notes

All three fit replays, the degree26 reference check, both90/110digit horizon
scan replays, and the comparison replay passed unchanged tolerances. Signed
rr/metric/source scan values agree at the saved50-digit precision. Transformation
regression errors<=1.206e-70 at90digits and<=7.133e-91 at110digits.

During initial script construction, the aggregate writer emitted a literal
backslash-n suffix. It was corrected and the batch regenerated before using
the aggregate report. The initial degree22 execution also gave corner scaled
max2.01373509e-6 versus canonical2.01361111e-6, a difference1.240e-10;
canonical replay then reproduced the saved values. This small variation is
not evidence of physical convergence and no tolerance was relaxed. JSON
point-list normalization was fixed before final diagnostic replay. These
implementation fixes do not explain the much larger cross-degree differences.

## Decision and next batch

Radial refinement alone has not demonstrated convergence, even after the
dominant boundary-induced poles are removed. Do not continue escalating radial
degree without another controlled test. Next fix radial26 and vary angular
degree22/26/30 with the same fit algorithm, common corrected horizon/field
probes and a fresh exterior residual grid. Then test weight sensitivity,
including numerically fixed component weights to distinguish degree effects
from re-normalization. Monitor rank and condition number throughout.
Preserve this failed convergence sequence; do not select only the favorable
axis result. No QNM prediction, observational departure or new physics.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_radial_sequence.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_radial_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_radial_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_corrected_radial_diagnostic.py
```

Each accepts `--verify`. Outputs and provenance are in
`data/derived/sgb-corrected-radial-sequence-v1` and
`data/derived/sgb-corrected-radial-horizon-v1`. The former stores all coefficient
vectors and cached residual metrics; the latter stores corrected tensors,
field jets and comparison diagnostics. Prior scientific variants are untouched.
