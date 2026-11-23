# Nonlinear Runtime Dependency Qualification

## Completed

The released PyCBC 2.10.0 wheel dependency set resolves on Python 3.12 with
NumPy 2.3.5, SciPy 1.16.3 and LALSuite 7.26.4. The resolver selected 48 wheels.
This was `pip install --dry-run --ignore-installed --only-binary=:all:` in the
existing ringdown interpreter, with a JSON report; no packages were installed
or removed. Pip downloaded/cached wheel artifacts during resolution.

`data/derived/nonlinear-ringdown-inventory-v1/runtime_resolution.json` records
the environment, versions, source URLs and hashes. Its SHA256 is
`32419a11602d9f5f76fa9af01f101658dfa2f6be4516ba08209c82144f109de9`.
`scripts/nonlinear_runtime_lock.py` creates `runtime_wheels.lock` with exact
wheel URLs and SHA256 requirements. Exact lock regeneration passed.

IMPORTANT: this is a feasibility baseline, NOT the author-pinned custom
PyCBC commit. It neither builds that fork nor supplies dynesty for production
inference. The complete author requirements also specify plotting/notebook
packages not necessary for a waveform-only check. Do not claim an exact author
environment from this report. Fork source build and import checks remain.

## Coupling Tables

The pinned plugin loads NumPy object arrays using pickle during module import.
All 15 `spin_*_interpolation.npy` files were acquired from commit
`93f98891ab2eb3431dcff3727116eca8eb5dc1a2`, totaling 10,590 bytes. Git blob
SHA1 and local SHA256 checks pass; exact inventory replay passes.

`scripts/nonlinear_coupling_inventory.py` reads only NPY headers and pickle
opcodes. No pickle deserialization or plugin import occurred. The receipt
records object-array structure and GLOBAL/STACK_GLOBAL counts. This is not a
pickle security certificate or validation of the numerical coupling values.
Use an appropriately restricted numeric-data loader or a reviewed isolated
runtime before loading the object payloads; do not treat hash identity as
proof that serialized code is safe.

Artifacts: `data/raw/nonlinear-coupling-v1/receipt.json` and the 15 tables.
No large auxiliary QQNM HDF files or example notebooks were downloaded.

## Status and Next Action

Core LAL surrogate tests remain passed, but the custom plugin has still not
been executed. This batch removes dependency-resolution and table-availability
uncertainty, not the scientific stochastic-likelihood concern.

Next create an isolated runtime, using the lock only as a dependency baseline;
build/install the exact custom PyCBC commit and pinned plugin there, with source
and installed-version receipts. Cap additional source/wheel acquisition at
512 MiB and environment/build footprint at 2 GiB while preserving 100 GiB free.
If the fork cannot build within that budget, record the actual error rather
than silently replacing it with the released wheel. Then perform the frozen
one-binary repeat/seed/amplitude-zero controls. No sampler or evidence run.

Retained scientific-source total is 4,185,796,058 bytes. Package-manager cache
is not included in that scientific-source ledger; it is real disk use. Free
disk after resolution is 128,988,626,944 bytes, above the floor. No environments
changed, no background job remains, and no discovery is claimed.
