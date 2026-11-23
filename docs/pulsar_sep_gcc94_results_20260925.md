# Documented Compiler Contrast

## Acquisition and Scope

The exact documented compiler package version9.4.0-1ubuntu1~20.04.2 was
acquired from Ubuntu focal-security. gpgv verified the signed InRelease with
the installed Ubuntu archive keyring; signed SHA256 metadata authenticated
Packages.xz, which authenticated all six downloaded compiler packages.
They were extracted locally, not installed into the host package database.
The missing libisl22 dependency was similarly acquired using signed focal
metadata. Acquisition receipts retain signatures, indexes, package metadata,
URLs and hashes. Original compiler9.5 already installed on the host was not
substituted for9.4.

The local9.4 frontend works with local libisl. Include probing confirms the
extracted GCC9 C++ headers; host C headers and libraries remain in use. This
is not a reconstruction of the complete historical OS, standard-library
runtime, libm, or Tempo2 build environment.

## Build and Link Repair

All12core units and minimal driver compiled with the same gnu++11/O2 flags,
verified Boost1.55 headers, and already validated bounds-order correction.
The first link failed because -lgfortran was not found. Its complete logs and
FAILED receipt remain in `data/derived/pulsar-sep-gcc94-build-v1/`.

A separate control reuses those compiled objects, substitutes the explicit
existing host libgfortran shared-library path for -lgfortran, and writes its
executable outside the failed build. All other link arguments remain unchanged.
The repair records object and consumed-header hashes, checks exact core-source
agreement with the Boost1.55/GCC13 build, rejects mixed Boost/C++ headers,
checks staged-input hashes and records ldd output. The runtime list includes
host LAPACK, BLAS/ATLAS, libm, libgcc, libc and libgfortran. It does not list a
dynamic libstdc++; do not assume identical standard-library linkage to GCC13.

## Result

The fixed evaluation completed successfully. Its residual TSV is byte-for-byte
identical to the prior GCC13 plus Boost1.55 control. Both hashes:
`47d72fad7962f87a064086969009eeadf1d6dc598a3318eb87d1d031ad267d6f`.

- Chi-squared15511.782192558136; publication drift-0.10406543655.
- Whitened residual difference0.2340353711; frozen allowable8.029112706e-5.
- Both scientific reproduction gates still fail.
- Row/turn/error/BAT checks unchanged; no refit or threshold changes.

Thus this actual compiler/header/linkage contrast does not account for the
remaining mismatch. It does not establish that every environment difference
is irrelevant. Close compiler/flag searches absent new specific evidence.

## Next Evidence Check

Inspect the released analysis code and metadata for the exact relationship
between the best-fit parameter export and saved residual arrays. Establish
whether they are the same evaluation state, or whether export precision,
parameter representation, centering or a different saved state can account
for a comparison mismatch. Use source-backed provenance, not parameter fitting
or changing acceptance. If identity cannot be established, label that limit
explicitly and stop interpreting a reconstruction mismatch as physical evidence.

Artifacts: `data/raw/pulsar-sep-gcc94-v1/`, `data/raw/pulsar-sep-gcc94-isl-v1/`,
`.tools/pulsar-gcc94-v1/`, `.tools/pulsar-gcc94-isl-v1/`, failed build above,
and `data/derived/pulsar-sep-gcc94-control-v1/`.
Scripts: `pulsar_sep_gcc94_source.py`, `pulsar_sep_gcc94_isl.py`,
`pulsar_sep_gcc94_build.py`, `pulsar_sep_gcc94_link_run.py`.
Build9887terminal1 retained; link/evaluation69357terminal0. No active jobs.
No new physics established; full research objective remains active.

Verification: all58pulsar regression tests passed in20.215seconds
(6281terminal0), including receipt replay and exact residual-file equality.
This is verification of the control, not successful scientific reproduction.
