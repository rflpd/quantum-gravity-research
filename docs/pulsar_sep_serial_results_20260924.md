# Serial timing-library build verified

Previous turn: progress (full-coverage EOP candidate qualified).
Fresh verified source extraction and bounded build completed in45.441seconds
with8compile workers and native thread environment1. No download or global
installation. No prior pinned artifact overwritten.

Script:scripts/pulsar_sep_build_serial.py.
Receipt/logs:data/derived/pulsar-sep-build-serial-v1/.
Libraries:.tools/pulsar-reconstruction-serial-v1/tempo2/.libs/libtempo2.a
and sofa/.libs/libsofa.a. Their hashes and header hash are in checks.json.
Use these for the next evaluator, not the OpenMP-enabled pilot.

Correct ax_cv_cxx_openmp=unknown and ax_cv_c_openmp=unknown configure
settings worked: C/C++ flags contain -UHAVE_OPENMP without a following
definition, and no -fopenmp. nm -u reports no GOMP_ or omp_ dependencies.
The generated longdouble header is byte-identical to the prior long double
header. No source-level physics change was made.

Two focused tests pass: artifact/log replay plus symbol inspection, and a
compiled probe linking formBatsAll against static Tempo2/SOFA and system
lapack/blas/gfortran/m/dl. Probe checks longdouble==long double with at least
64mantissa bits. It returns whether the linked function address is null;
it does not call formBatsAll or evaluate data. No Minuit/acor required for
this link probe; this does not yet prove the complete Nutimo evaluator links.

Build session11538terminal0. Full pulsar regression session47381terminal0:
32tests pass. No live jobs or physics result. Goal active.

Next: compile the12core Nutimo translation units listed in makefile-original
and a minimal fixed-parameter driver against these serial libraries. Do not
use Compute_chi2_and_prior.cpp unchanged: it includes unavailable acor.h
and prior wrappers not needed for the residual replay. Source Fittriple.h
provides Reconstruct(parfile,timfile,sorted=true), Compute_lnposterior(0),
Get_sat/Get_frequency/Get_turn/Get_toa_double/Get_residual_double/Get_error_double.
Inspect constructor/reconstruction sequence before choosing calls so turn
initialization and mean removal agree with the saved product.

Stage a separate runtime using verified DE430, qualified14C04 and frozen
five-clock route; leave raw archives and bundled EOP unchanged. Pin parameter
file path substitutions separately without changing physical parameter values.
Verify row identity and runtime routing before one PL3 baseline. No parameter
fit, clock tuning or broader inference until reproduction is assessed.
