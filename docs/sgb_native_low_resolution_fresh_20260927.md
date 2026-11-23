# Lower-resolution frozen off-grid and horizon probes

## Scope and Prior Progress

The previous goal batch completed the low-resolution full assembly replay,
four QR fits, coefficient recoveries, and 18-point diagnostics. This batch
evaluates the unchanged four low-resolution fits at the 30 locations already
frozen for the baseline comparison. No source, fit, point, precision gate,
or solver cutoff was changed. These are manufactured numerical checks, not
observational evidence or physical-source qualification.

## Implementation and Regression Control

`scripts/sgb_native_resolution_fresh.py` adapts the preserved v2 probe runner
to each candidate's degree and coefficient count. The original target remains
n26,L30. The explicit-row background matrix construction, ingoing-coordinate
map, exact Kerr metric transformation check, and tensor round-trip check are
unchanged. The earlier v1 matrix-constructor defect and its failed artifacts
remain preserved; no old output was overwritten.

`scripts/sgb_native_resolution_fresh_control.py` evaluates all 30 baseline
locations with the adapted evaluator using the unchanged baseline parameters.
Every complete point record exactly matches the saved v2 result: all four
fits, 100/120-digit outputs, 40-digit jet/mixed/ingoing errors, transformation
checks, and pass flags. Build and complete replay both exited 0 (sessions
25818 and 68748). This is a software regression control, not independent
physical validation. Both new scripts passed syntax compilation.

## Commands and Artifacts

Prefix these commands with `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1`:

```sh
python3 scripts/sgb_native_resolution_fresh_control.py
python3 scripts/sgb_native_resolution_fresh_control.py --verify
python3 scripts/sgb_native_resolution_fresh.py --level low
python3 scripts/sgb_native_resolution_fresh.py --level low --verify
```

Low build and full replay exited 0 (sessions 33341 and 52848). All 30 point
records and the report match exactly on replay. Reports:

- `data/derived/sgb-native-resolution-fresh-control-v1/report.json`
- `data/derived/sgb-native-resolution-fresh-v1/low/report.json`

The low directory also retains all 30 individual point records. All arithmetic
checks pass at 100/120 digits with 40-digit serialized agreement. Maximum
absolute Kerr transformation error: 8.66731429994752e-80; maximum tensor
round-trip error: 3.2944368572595385e-83; fixed gate: 1e-60.

Coordinates are unique and disjoint from the 2313 training points, 18 earlier
diagnostic points, and 24 reserved physical points. This is the recorded
disjointness scope, not an exhaustive history search or independent blinding.
Repeated fitted fields/errors are identical within each arm. All 18 off-grid
and 12 horizon points strictly improve in maximum scaled mixed-equation error
under the correction. No fit or point was selected away.

## Results

Off-grid maxima over 18 points (both repetitions give the same values):

| Error measure | Low raw | Low corrected | Baseline corrected |
| --- | ---: | ---: | ---: |
| Scaled mixed equation | 7.780877225976291e-7 | 1.5442324904956167e-10 | 1.7539392730324446e-10 |
| Ingoing equation | 3.697296704899258e-5 | 2.971438115049794e-10 | 6.845416139556603e-10 |
| Any of 24 field jets | 4.043655590587306e-5 | 8.522859884714775e-10 | 1.0695139017969897e-9 |

The ratio of raw to corrected maximum off-grid mixed-equation error is 5038.67.
These different error measures have different coordinate/scaling conventions;
do not compare their numerical magnitudes as equivalent physical observables.

Maximum ingoing equation error over three angles at each true-horizon approach
radius r=root*(1+epsilon):

| Epsilon | Low raw | Low corrected | Baseline corrected |
| --- | ---: | ---: | ---: |
| 1e-5 | 0.011864365667736083 | 2.9782169631701114e-10 | 6.979706159529716e-10 |
| 1e-7 | 118.98754670354468 | 2.9786389120689276e-10 | 6.988110756104225e-10 |
| 1e-9 | 1189905.44156427 | 2.9786431330869584e-10 | 6.988194859475199e-10 |
| 1e-11 | 11899057408.667793 | 2.978643175275677e-10 | 6.988195700489638e-10 |

At epsilon=1e-11, the low corrected mixed-equation maximum is
1.674205441856173e-11, versus baseline 1.2016218706066842e-11: the baseline
does better on this measure even though low does better on the ingoing maximum.

Pointwise comparison across matching corrected-0 records at all 30 locations,
using maximum absolute component error at each point (corrected-1 identical):

| Measure | Low smaller than baseline | Equal | Low larger than baseline |
| --- | ---: | ---: | ---: |
| Any field jet | 23 | 0 | 7 |
| Scaled mixed equation | 13 | 0 | 17 |
| Ingoing equation | 24 | 0 | 6 |

Thus improvement with increasing resolution is not uniform. Do not select the
smaller-resolution maximum as a preferred result or infer convergence from it.
The correction removes the sampled near-horizon growth in this benchmark at
two resolutions. Sampled leveling is not a global regularity theorem, an
invariant-curvature test, a continuum limit, or evidence against GR.

## Next

High resolution still has only six full-grid pilot columns. Resume its full
assembly with `sgb_native_resolution_design.py --level high --resume`, then
complete numerical replay and structural/action checks before any fit. The
resolution-aware QR, recovery, 18-point, and 30-point runners are ready, but
their high-resolution results are not yet available. Retain all three
resolutions and all four fit outcomes. Broader manufactured targets and
physical-source qualification remain separate outstanding requirements.

No discovery, qualified black-hole metric, or quantum-gravity bridge is claimed.
