# Precision feasibility assessment

Previous turn: progress (bounded convergence ladder closed without passing).
This batch measured local precision and a pulse-count scale using retained
records. No scientific evaluation, fitting, source change or download.
Receipt:data/derived/pulsar-sep-precision-v1/checks.json; reproducible script
scripts/pulsar_sep_precision.py. Existing baseline failure remains in force.

## Measured scale and limits

Local NumPy long double has64mantissa bits, epsilon1.084202172485504434e-19;
the prior C++ ABI probe independently required at least64bits. Largest recorded
pulse turn94471261615 has adjacent long-double spacing7.450580596923828125e-9
cycles. Dividing by model spinfreq365.95333790224458081Hz gives20.359ps.
The frozen norm budget corresponds to1.141ps if every row has equal absolute
error. A half-spacing, per-row scale envelope has whitened norm0.000502167,
6.254times that budget. This uses pulse-count magnitude, not captured phase
intermediates, and ignores spin/Doppler evolution in the scale conversion.
It is NOT a measured error, certified error bound or irreducible lower bound.
Correctly correlated rounding may cancel. It cannot explain the18.94ns
reproduction discrepancy by itself.

Fittriple-compute.cpp:423-446 forms large phases, subtracts reference phase
and integer turns, then converts to microseconds; weighted mean is removed
at454. It is a suitable isolated high-precision comparison boundary. Inputs
must be captured before subtraction at full native precision, not through
double getters or float64 NPZ. Existing saved relative BAT spacing39.29ns
makes those unsuitable as a new high-precision truth oracle.

## Conversion feasibility

Do not change value_type globally as the first experiment. Constants.h
contains explicitly long-double constants; Parameters.cpp reads values via
%Le into pointers; Fittriple-init.cpp allocates scalar arrays with malloc/
realloc and handles value_type pointers. A nontrivial multiprecision C++ type
would require object-lifetime-aware storage and typed parsing, not a typedef
substitution. Built-in __float128 would also require corrected parsing,
formatting and math calls. Tempo2's structs remain long double; changing that
ABI independently would corrupt interoperability. Existing Boost headers
provide a possible component-level reference without installing a new stack,
but compatibility/performance must be tested, not assumed.

## Next bounded experiment

Capture actual phase-stage inputs using a separately versioned instrumented
copy of Fittriple-compute.cpp, leaving originals and all parameters untouched.
Retain exact binary-friendly hexadecimal long-double output for emission times,
reference time, spinfreq/spinfreq1, DopplerF, dphase0, conversion period, turns
and weights. Preserve both fractional initialization and final stages. Require
instrumented residual output byte-identical to baseline before interpreting
the capture. Export after RN_PL corrections but before phase subtraction.

Then replay ONLY the final phase/weighted-centering calculation in a typed
higher-precision capsule, promoting the same native inputs exactly. This
isolates arithmetic in that stage; it cannot recover error already introduced
by integration, barycentering or parsing and is not an independent physical
model. Compare native replay first; require same turn numbers/weights/order.
Keep any differing phase0 formula between fractional/final code paths exactly
as supplied for this diagnostic, not silently repaired.

Budget:one translation-unit rebuild plus relink, one16s-scale evaluation
with600s hard ceiling, <=128MiB new capture/output,100GiB free reserve;
component test compile<=60s and reference replay<=120s. No new packages or
network. If capsule explains negligible error, retain that negative result and
cost an orbit/integration reference separately. No additional automatic grids,
physical parameter fitting, gate relaxation or claim that higher precision
alone will reproduce the published data. Full goal active; no active jobs.

Verification:38pulsar tests pass in13.624s (41317terminal0), including exact
scale-receipt replay and explicit checks that it is not labeled an error bound.
