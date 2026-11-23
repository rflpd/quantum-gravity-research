# Independent Radial Runtime: Setup Complete, Import Unresolved

## Progress And Evidence

The previous goal turn independently checked selected exterior trajectory
points. This batch prepares an independent radial implementation. It does
not produce an independent radial accuracy result and is not new physics.

Acquired 31 files, 1455093 bytes, from GeneralizedSasakiNakamura.jl commit
`c21fd88704aec780543a7af3b98c9d6b5b0b4f2e`, version 0.9.0. Git blob SHA-1
and local SHA-256 checks passed. Source unchanged after setup.
Runtime: existing verified Julia 1.10.10; no new Julia download.

New project `.local-tools/direct-wave-gsn-env-v1` resolved and instantiated
successfully. New writable depot `.local-tools/direct-wave-gsn-depot-v1`
precedes the existing ORCA depot as a cache fallback. The ORCA project was
not activated or changed. Automatic precompilation was disabled for this
bounded setup. Eight Julia threads, BLAS/OpenMP one thread each.
The resolved Manifest SHA-256 is
`d89e3c4945a0fb2f0c4911a827e9f8c468f0756ecbc48cd88b41326fd870562e`.
This is a new local resolution of pinned-source dependencies, not an author's
original exact environment. Setup logs and copied Project/Manifest retained.

## Convention Contract

Static source inspection establishes that the Julia API exposes both R and
dR/dr, converts GSN solutions to Teukolsky functions and uses unit transmission
amplitude. Its tortoise-coordinate formula matches the local convention.
This permits a proposed direct comparison without fitted complex scaling.
It does not establish numerical agreement before execution.

Prepared eight cases: omega=+/-.5, IN/UP, two numerical settings. Settings
are rstar boundaries (-30,200), tolerance1e-10 and (-40,400), tolerance1e-12,
with expansion orders12, method="linear", six radii1.8,2,2.2,2.5,3,3.5.
The comparison runner declares 1e-6 relative value/derivative/refinement and
Wronskian gates, 1e-10 eigenvalue, 1e-12 coordinate and transmission checks.
No result has been tested against those gates yet.

## Retained Runtime Failures

1. Full radial runner, compiled modules disabled and optimization O1: 300-second
   limit reached before any case was written. Process group killed and reaped,
   child exit -9. No `radial.toml` produced. The comparison script was not run.
2. Import-only diagnostic, compiled modules disabled, compile=min and O0:
   120-second limit reached after the explicit before-import marker but before
   the after-import marker. Process group killed and reaped, child exit -9.

Both logs retain a DiffEqNoiseProcess/StochasticDiffEqCore identifier-conflict
warning. It is not established that this warning caused either timeout.
The second attempt shows import alone is unresolved under its tested settings;
it does not prove the exact stage of the first attempt. No duplicate process
was launched while a prior attempt was still live.

Local reference preflight only: unchanged pybhpt/piecewise radial solutions
at the same six radii have Wronskian relative constancy2.39e-13 for omega+.5
and6.34e-14 for omega-.5. These are internal controls, not independent checks.

## Next Bounded Action

Do not repeat the same uncached full runner or change physical parameters.
Use staged dependency imports with explicit markers, or controlled parallel
precompilation in the new depot, to determine whether the cost is cold loading,
compilation or a specific dependency failure. Preserve the manifest/source pins.
Only then execute a small radial smoke case before the full eight-case matrix.
Any eventual radial agreement must be labelled radial-only; particle-source
normalization and a full matched waveform remain separate validation gates.

This is the first goal turn encountering this runtime limitation. Safe
diagnostic actions remain; the broad goal is active, not completed or blocked.
Frequency refinement remains closed. All owned processes are terminal.

## Records

- Acquisition: `scripts/direct_wave_gsn_runtime_acquire.py`, raw
  `data/raw/direct-wave-gsn-runtime-v1/receipts.json`.
- Setup: `scripts/direct_wave_gsn_setup.py`,
  `data/derived/direct-wave-gsn-setup-v1/`.
- Failed radial attempt: `scripts/direct_wave_gsn_radial_run.py`,
  `data/derived/direct-wave-gsn-radial-v1/`.
- Failed import probe: `scripts/direct_wave_gsn_import_probe.py`,
  `data/derived/direct-wave-gsn-import-probe-v1/`.
- Prepared, unexecuted comparator: `scripts/direct_wave_gsn_compare.py`.

Runners refuse completed-directory overwrite. Use a new versioned experiment
for any subsequent diagnostic. No independently validated radial result yet.
