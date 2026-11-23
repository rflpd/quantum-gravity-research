# Near-horizon source comparison fails pointwise

## Bounded experiment

The preceding startup batch passed and made progress. This batch extends from
r=1.8 down to horizon gap1e-5, keeping M=1,a=.7,s=-2,l=m=2,omega=+/- .5 and
the existing source/window conventions. It does not extend to the full taper
endpoint or establish a complete waveform.

Use21 panels in log(gap), split at the production horizon-series switch gap.01
and the taper boundary rstar=-20, gap0.00022272601639883175. Gauss16/32 gives
1,008 nodes. Weights integrate the log-span9.05785513789061. The source measure
is gap*Jt=dt/dy/(2y). All sampled tortoise coordinates are inside the independent
radial solver's [-40,400] integration domain.

Fresh KerrGeoPy coordinates pass existing gates: max time difference9.00616e-9,
phi1.82857e-9, radius4.57412e-14, theta0. No warnings. Two concurrent single-thread
Julia jobs complete at unchanged linear/Vern9, tolerance1e-12, asymptotic order12.

The local source uses the actual production split: direct radial solution and
reduced coefficients above gap.01; explicit-gap regularized source and order12
horizon expansion below it. The comparison uses fresh Julia radial values and
derivatives with60-digit unreduced coefficients, independent trajectory and
the direct log-gap Jacobian. Shared angular inputs/GR equations remain shared.

Scripts: `direct_wave_nearhorizon_prepare.py`, `direct_wave_nearhorizon_local.py`,
`direct_wave_nearhorizon_radial.jl`, `direct_wave_nearhorizon_radial_run.py`,
`direct_wave_nearhorizon_compare.py`. Artifacts are the corresponding
`data/derived/direct-wave-nearhorizon-*-v1` folders.

## Failure retained

Both frequencies FAIL the unchanged1e-6 pointwise criterion, despite close
integral agreement and quadrature convergence:

| omega | Fine integral relative difference | Independent quadrature change | Max pointwise difference |
| --- | --- | --- | --- |
| +.5 | 5.60112e-10 | 5.02688e-11 | 2.22701e-5 |
| -.5 | 1.73271e-9 | 1.70032e-9 | 3.70135e-5 |

Local quadrature changes are1.47924e-15 and8.29091e-15. Wronskian differences
<=1.79839e-12; Jacobian differences<=1.51892e-11; window absolute differences
<=3.17191e-13. Close integrals do not override the failed pointwise gate.
No threshold was loosened, and no failing nodes or regions were discarded.
Two regularized-source regression tests pass, but do not repair this failure.

## Component diagnosis

`scripts/direct_wave_nearhorizon_diagnose.py` verifies all receipts and compares
the fresh Julia radial functions with a native C++ MST evaluation and the
production horizon series. Output:
`data/derived/direct-wave-nearhorizon-diagnosis-v1/report.json`.

- MST versus production R/R': maximum6.58927e-11 (+.5),9.68967e-11 (-.5).
  Both pass the predeclared1e-8 diagnostic threshold.
- Julia versus production R/R': maximum2.37362e-5 and7.78406e-5, in derivatives
  near gap1e-5. The discrepancy is already present before source assembly.
- For gap>=1e-4, Julia radial differences fall below6e-7; for gap>=.01 they
  are <=1.318e-10. Source discrepancies follow the same near-horizon growth.

This triangulation supports numerical loss in the Julia radial path, not a
new physical anomaly or a phase/window problem. It does not yet prove which
internal operation is responsible, nor prove that the production path is exact.
The MST and production checks share physical conventions; they are a diagnostic,
not a replacement independent source validation.

Pinned Julia source confirms that the linear GSN solution is converted to
Teukolsky R/R' by an explicit matrix applied to X and dX/drstar:
`src/Homogeneous/Solutions.jl`, functions
`Teukolsky_radial_function_from_Sasaki_Nakamura_function_conversion_matrix`
and `Teukolsky_radial_function_from_Sasaki_Nakamura_function`.
The Teukolsky wrapper applies the transmission conversion factor separately.
Conversion conditioning and ODE accuracy are hypotheses to distinguish, not
established causes from this batch.

## Next diagnostic

Use a small fixed-radius/frequency control to separate conversion arithmetic
from GSN solution error. Evaluate the pinned conversion matrix in ordinary and
higher precision on the same inputs; test round-trip conversion of independently
checked Teukolsky data and record sensitivity to rounding the GSN vector. If
input rounding alone is amplified, higher-precision conversion alone will not
repair the solver. Only then choose higher-precision integration or a supported
direct-Teukolsky method. Do not rerun the full grid unchanged or weaken the gate.

`scripts/direct_wave_prefix_audit.py` was prepared to aggregate passed source
pieces, but was NOT executed: its prerequisite check requires this comparison
to pass. There is no combined validated-prefix report. This preserves the failed
region instead of hiding it in an integrated total.

## Status and reproduction

All processes are terminal. The prior startup and exterior passes remain valid
within their scope. The near-horizon comparison and the smaller-gap tail remain
unvalidated. No full source, waveform or quantum-gravity result is established.
The broader goal remains active; a concrete controlled diagnostic remains.

```sh
.venv/bin/python scripts/direct_wave_nearhorizon_prepare.py
.tools/pybhpt/bin/python scripts/direct_wave_nearhorizon_local.py
.venv/bin/python scripts/direct_wave_nearhorizon_radial_run.py
.venv/bin/python scripts/direct_wave_nearhorizon_compare.py
.tools/pybhpt/bin/python scripts/direct_wave_nearhorizon_diagnose.py
```

Use BLAS/OMP threads1 for Python jobs. Julia jobs have600s per-job limits and
kill/reap timed-out groups. Reports hash executed inputs and outputs. Scripts
refuse existing output folders; repetitions require new versioned paths.
