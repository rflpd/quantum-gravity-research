# Isolated library build pilot

Previous goal turn: progress (source/clock verification completed).
This batch: built Tempo2 and SOFA static libraries in
.tools/pulsar-reconstruction-v1/tempo2; no global installation, network
acquisition, data evaluation, optimization or fit. Work directory195MiB.
Original sources/archives preserved. Bootstrap and configure executed locally.

Nutimo's supplied installer configures Tempo2 without float128 and disables
Tempo2 OpenMP. Nutimo uses long double itself. First reconstruction uses
Tempo2's matching long double type, not an unvalidated float128 ABI change.
This is a reconstruction choice, not authentication of the author's binary.
The residual acceptance threshold still applies regardless of build success.

Initial pilot (scripts/pulsar_sep_build_pilot.py) configured successfully and
built SOFA, then failed at libtempo2.la because the targeted invocation skipped
BUILT_SOURCES generation. Preserved failure receipt/logs:
data/derived/pulsar-sep-build-v1/. Follow-up
scripts/pulsar_sep_build_headers.py explicitly built TKlongdouble.h,
TKcholesky.h and enum_str.h, then libtempo2.la with8workers. Success receipt:
data/derived/pulsar-sep-build-headers-v1/checks.json. Pin all artifact hashes.
Original session52238terminal1; follow-up99442terminal0. No live jobs.

Verification: all28 pulsar tests pass in6.941s, including retained library/log
hashes and a compiler-checked longdouble/long double type identity with at
least64 mantissa bits. Test session36435terminal0. These are build/interface
checks, not residual reproduction or physical accuracy validation.

## Remaining gates

The attempted ac_cv_prog_*_openmp configure overrides were ineffective:
the local macro uses ax_cv_*_openmp, and generated Makefile contains
-fopenmp and -DHAVE_OPENMP after -UHAVE_OPENMP. Thus these libraries are
OpenMP-enabled. OMP_NUM_THREADS/BLAS thread settings were1, and no timing
evaluation ran. Do not describe this as the author's serial Tempo2 build.
Preserve these artifacts; produce a separate serial build with correctly
disabled OpenMP before using the minimal Nutimo evaluator.

Bundled T2runtime/earth/eopc04_IAU2000.62-now ends at MJD59133;
1976/12474 selected site arrival records are at or beyond that epoch.
Their data end is59480.159759980791637. initialise.C selects this table
by default; get_obsCoord.C calls get_EOP with warning suppression2.
eop.C moves out-of-range times to an endpoint, then uses isamp and isamp-1;
at the upper endpoint the search can leave isamp==nelem. This is a static
out-of-bounds risk, not demonstrated execution or evidence against the paper.
Do not use this stale table in a data evaluation or silently extrapolate it.
The supplied Nutimo installer explicitly updates Earth-orientation data, so
the stale source bundle does not establish what the authors actually used.

Next: qualify a pinned full-coverage Earth-orientation table, record its
format and provenance; serial rebuild in a separate directory; compile the
minimal fixed-parameter evaluator without Minuit/acor/MCMC. Stage the frozen
five-clock route and DE430, verify ordered input identities, then attempt
the previously scoped PL3 baseline with no fitting to force agreement.
The reconstruction has not yet reproduced the model's residuals.
No new physics or gravity constraint established; full goal remains active.
