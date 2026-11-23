# Radial conversion conditioning

## Purpose

The previous batch made progress by locating a failed1e-6 near-horizon source
gate in the independent Julia radial path. This batch separates conversion
arithmetic from differential-equation integration. It performs NO new ODE solve
and does not repair or relabel that failed source comparison.

All work uses the same pinned GSN commit
`c21fd88704aec780543a7af3b98c9d6b5b0b4f2e` and unchanged Julia manifest.
The executed function is the package's actual
`Teukolsky_radial_function_from_Sasaki_Nakamura_function_conversion_matrix`
in `src/Homogeneous/Solutions.jl`, not a rewritten approximation.

## Controlled experiment

Native C++ MST supplies rounded reference Y=(R,R') atomega+/- .5 and horizon
gaps1e-5,1e-4,1e-3,.01. These are synthetic round-trip targets; their use does
not turn this algebraic experiment into an independently solved physical wave.

For each target, construct the pinned conversion matrix M at128 and256 bits,
holding the exact binary64 a,omega,lambda,r inputs fixed. Solve X=M^-1 Y in
high precision. Then compare:

- M_high X_high: inverse/forward consistency control;
- M_high round64(X_high): error from rounding the GSN vector alone;
- M_ordinary round64(X_high): ordinary matrix evaluation and multiplication;
- high-precision product of the ordinary matrix and rounded vector: removes
  multiplication rounding while retaining matrix/input rounding;
- round64(M_high) round64(X_high): correctly rounded matrix coefficients,
  followed by ordinary arithmetic.

Record component sensitivity `sum_j |M_ij X_j| / |Y_i|`. This measures
cancellation in the conversion for these vectors; it is not a physical effect
or a universal normwise condition number.

All8 cases completed. Rounded matrices and GSN vectors agree between128 and256
bits. Round-trip controls pass predeclared1e-25 at128bits and1e-60 at256bits.
The diagnostic integrity flag is true. No tolerance was loosened.

## Results at gap1e-5

| omega | Ordinary R error | Ordinary R' error | R error from rounded X alone | R' error from rounded X alone |
| --- | --- | --- | --- | --- |
| +.5 | 1.18609e-6 | 1.31896e-5 | 2.13603e-8 | 2.33469e-9 |
| -.5 | 1.73594e-5 | 2.80662e-5 | 9.06970e-6 | 6.68366e-6 |

Thus ordinary conversion alone reproduces the scale of the earlier failure
without any ODE integration error. At negative frequency, even a high-precision
matrix cannot recover the information already lost by rounding the GSN vector:
the rounded-input error exceeds the source comparison's1e-6 criterion.

Correctly rounded high-precision matrix coefficients followed by ordinary
arithmetic give max error8.01769e-9 in the positive-frequency derivative
(R error5.58165e-8), but about4.87e-6 in negative-frequency R and4.84e-6 in R'.
Merely evaluating matrix coefficients more accurately is therefore not a
sufficient general repair of this control.

At negative frequency/gap1e-5, component sensitivities are1.32083e11 for R and
9.73349e10 for R'. The analogous positive-frequency values are1.62328e9 and
1.77425e8. Ordinary errors decrease rapidly at larger gaps, consistent with the
previous spatial pattern. The diagnostic does not assign every bit of the
actual solver discrepancy to conversion: ODE errors can still contribute.

## Decision

Do not repeat the same binary64 linear-GSN full grid with a tighter ODE tolerance
as the sole change. Do not claim that high-precision postprocessing of an
already-rounded GSN vector necessarily fixes it.

Pinned source inspection identifies an explicit direct route:
`Teukolsky_radial(...; method="ISEM", N=..., tol=...)`.
The public explicit ISEM branch calls the direct implementation, unlike
`method="auto"`, which can fall back to legacy Riccati/linear integration.
`ISEM._teukolsky_solution_real` constructs R and R' from a regular P solution
and transformation factors rather than this GSN conversion matrix. This is
source-review evidence only; no ISEM numerical pass was obtained in this batch.

Next bounded batch: a small ISEM control at the same frequencies and four gaps,
plus an exterior normalization anchor, with two explicit N values and unchanged
comparison tolerances. Record selector/default controls and all warnings. Check
the returned direct P solution and normalization so automatic fallback cannot
masquerade as a changed method. The pinned negative-frequency ISEM path uses
simultaneous m/omega reversal and conjugation; state that convention explicitly.
Only after this small control passes should it replace the independent sampler
for the failed full log-gap source check. Higher-precision full GSN integration
remains an alternative if the direct route fails, not a completed fallback.

## Artifacts and status

`scripts/direct_wave_conversion_inputs.py` writes hashed native reference data
to `data/derived/direct-wave-conversion-input-v1`.
`scripts/direct_wave_conversion_precision.jl` runs the pinned conversion tests.
`scripts/direct_wave_conversion_run.py` bounds runtime to120s and records logs,
exit status, source/input hashes, manifest and diagnostic result in
`data/derived/direct-wave-conversion-precision-v1`.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/pybhpt/bin/python scripts/direct_wave_conversion_inputs.py
.venv/bin/python scripts/direct_wave_conversion_run.py
```

Completed outputs and executed scripts remain immutable; repetitions need new
versioned output paths. All processes are terminal. The original near-horizon
comparison remains failed, the smaller-gap tail unvalidated, and the prefix
aggregation unexecuted. This is a numerical diagnosis, not new physics or a
quantum-gravity constraint. Broad goal active; concrete next action available.
