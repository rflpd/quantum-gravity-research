# Captured Einstein-delay integral reference

Previous turn: progress (three local geometric splines checked). Preflight
baseline log gave458938nodes at spacing~0.0065176days. Four16byte arrays
require29,372,032bytes, avoiding dense global solves and remaining below
128MiB capture cap. Recompiled only instrumented Delay_brut.cpp. Original
source matched released archive bytes. Raw arrays captured on second call
to the Einstein-enabled nogeometric branch, after cumulative integration
but before truefreq adjustment. Both compile and evaluation succeeded;
session77542terminal0. Residual TSV byte-identical to baseline.

Data/patch/logs/receipts:data/derived/pulsar-sep-einstein-v1/.
Scripts:pulsar_sep_einstein_capture.py/.inc and pulsar_sep_einstein_replay.py.
No new astronomical data/packages, physical parameter changes or fitting.
Native binary capture is explicitly nonportable:little-endian16byte long
double with64mantissa bits, four arrays of458938finite values. Metadata
records epoch0and bracketing index253. Replay rejects other layouts and
validates strict node ordering/reference bracket. Preserve raw capture hash;
long-double padding bytes are not scientific content or cross-run identity.

## Results

First reference analytically integrates the captured cubic coefficients per
interval and cumulatively sums using long double, then subtracts the partial
reference-epoch primitive. This differs from Spline::Integrate's branching
and repeated accumulation while sharing the captured node values/curvatures.
Maximum difference from native cumulative delay2.5157e-8ns.

Second reference obtains independent natural-spline coefficients with SciPy
1.18.1 CubicSpline using shifted float64 abscissae, then integrates using the
same native-precision reference primitive. Maximum difference1.7153e-7ns
over all458938nodes. Coefficient solve is linear-memory, not a dense matrix.
Analytic linear-function tests validate partial-reference and sign handling.

These checks strongly narrow fixed-spline accumulation as an explanation
of the19ns discrepancy, but do not certify accuracy of the orbit-generated
derivative samples, continuous-time interpolation error, post-integral
truefreq correction, phase evolution or calibration. Second reference has
float64 coefficients, and neither is a global high-precision physical oracle.
Do not extrapolate a rigorous bound or infer new physics from agreement.
Existing reproduction remains failed; frozen acceptance criteria unchanged.

Next bounded diagnosis: trace the post-integral truefreq/linear-term removal
and verify algebra at captured inputs; then decide whether the dominant
remaining uncertainty is upstream orbit integration/toolchain or runtime
calibration. Avoid repeatedly checking already-agreeing spline primitives.
Predeclare a finite control and stop condition for either path. No automatic
grid refinement, best-chi2 selection or physical refitting. Full goal active;
no running jobs or discovery.

Verification:44pulsar tests pass in14.668s (55875terminal0), including full
capture replay and analytic linear-integral tests. Audit success does not
change the failed reproduction verdict.
