# Sampled geometric-delay spline reference

Previous turn: progress (exact-input phase replay). This batch captures the
actual geometric-delay node grids at observations0,6237,12473, both during
fractional initialization and final evaluation. No physics parameters or
original model source modified; separate versioned instrumentation compiles
one replacement translation unit. Instrumented residual TSV is byte-identical
to baseline, session88308terminal0. No packages/downloads or live jobs.

Inputs, patch, build/evaluation logs and hashes:
data/derived/pulsar-sep-spline-v1/checks.json. Source scripts:
pulsar_sep_spline_capture.py/.inc and pulsar_sep_spline_replay.py.
Initial source analysis identifies natural cubic boundary conditions in
Spline.cpp (endpoint second derivatives zero). Captures contain32nodes per
grid in hexadecimal long-double format and the actual initial query ta used
in timing inversion. Restricted bracket and full-grid native evaluations
are identical for all three final-stage queries.

Independent references at the same captured nodes/query:
- SciPy1.18.1 CubicSpline with bc_type='natural', abscissa shifted before
  conversion to float64 to avoid unnecessary large-epoch cancellation.
- Dense natural-spline equations solved by mpmath1.3.0 lu_solve at50and80
  decimal digits, preserving exact hexadecimal inputs through Decimal120.
  This differs from the author's specialized tridiagonal implementation.

Maximum native versus80digit difference across these queries4.893e-9ns.
Maximum SciPy versus80digit difference1.1733e-5ns. Maximum50versus80digit
difference5.001e-40ns. These are deterministic component comparisons, not
statistical significance or a global error bound. Known linear-function
reference test also passes. No change to the failed scientific baseline.

Limitations:three sampled local geometric grids only; initial inversion query,
not all later iterations; fixed already-rounded nodes. Does not test whether
interpolating the continuous physical trajectory is accurate, the accumulated
Einstein-delay integral, the global delay grids, orbit integration or timing
calibration. Do not generalize to all splines or claim interpolation globally
ruled out. Neither these tiny differences nor final-phase arithmetic alone
explain the19ns reference discrepancy.

Next bounded component: inspect/capture the Einstein-delay cumulative integral
from Delay_brut.cpp and Spline::Integrate at a fixed small set of endpoints.
Use independent integration of the same natural spline, distinguish endpoint
selection/index errors from node-generation error, and require unchanged
baseline bytes. Preflight node count/output/runtime cost before capture; do
not perform a huge dense solve of a global trajectory grid. No more automatic
resolution refinement or physical fitting. Full goal active, no discovery.

Verification:42pulsar tests pass in14.475s (74997terminal0), including the
independent linear-spline oracle and replay of all captured comparisons.
