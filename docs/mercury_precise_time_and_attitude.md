# Mercury: Precise Time And Attitude Checkpoint

Date: 2026-09-14. Status: observation-model validation, not an orbit fit.

## Timing Change

The pinned TudatPy 1.0.0 implementation passes station TDB through a TT-to-UTC
routine for the tabulated ionosphere. The earlier interval-extension experiment
diagnosed its impact; that modified table remains a diagnostic only.

`native/messenger_media_time.cpp` is now a local, version-specific adapter
linked to the installed kernel. It reverses the TT-for-TDB approximation at the
reference-manager interface and applies Tudat's full terrestrial time converter
using the same approximate DSN positions as ingestion. The original CSP parser,
coefficients and calibration files remain unchanged. No installed kernel was
patched. Python verifies source/kernel/extension hashes before loading it.

Scope is only the reviewed January-February 2015 pilot epochs and DSN stations.
Genuine uncovered calibration intervals raise an error. At endpoints only,
roundoff within eight double-precision ULPs may snap to the table boundary;
this cannot fill the real 1 ms gap. Neither completed pilot run required a snap.
The numeric date guard is a conservative implementation restriction around the
pilot, not a general leap-second/time-scale conversion service.

## Completed Paired Runs

Source: `data/derived/messenger_reference_residuals/precise_time_comparison.json`.

- January: 164 compressed observations retain identical times, values, links and
  residuals. RMS remains 0.0070172074 Hz. 1,968 reference evaluations, no warning.
- February: 4,721 uncompressed observations retain identical identities.
  At 10:47:57.5 UTC the residual changes from -1.793383598 to +0.020126343 Hz;
  at 10:48:02.5 from +1.829933168 to +0.016422273 Hz.
- Four further residuals change by about 0.000192 Hz, in paired observations
  around 14:19 and 20:29 UTC. The later read-only trace identifies one-ULP
  round-trip rounding changes at their shared integration boundaries. Both
  4,721-observation trace runs reproduce their original CSVs bit-for-bit. See
  `data/derived/messenger_reference_residuals/doppler_roundoff_audit.json`.
- The remaining 4,715 February residuals are exactly unchanged in saved values.
  There are 56,652 reference evaluations and no boundary warning or snap.
- The enormous raw ODF/TNF discontinuity remains in the data. February RMS is
  therefore still dominated by it; no cleaning or anomaly significance claimed.

Six native tests check conversion against Astropy at four station/epoch pairs,
the polynomial endpoint, real-gap rejection, narrow roundoff policy and native
settings compatibility. Astropy and Tudat share SOFA ancestry: this is an
independent library-call check, not independent underlying time physics.

## Attitude And Clock Audit

January CK: 212,849,664 bytes, SHA256
`f52fdb95766d4dac4d47aba9a0b3c2e0360cf07c3727568c092f28140e67d11c`.
February CK: 192,603,136 bytes, SHA256
`64a147161709229a3c7fead3f628d217d1250f02763dd549550e23a134229f50`.

Both have continuous spacecraft attitude coverage across their pilot arcs plus
one-hour buffers. 1,198 sampled rotations are finite, orthogonal and proper;
maximum determinant error is about 1.3e-15. This verifies usability, not
independent truth of spacecraft attitude. Publisher checksums were not supplied;
HTTP range checks, local hashes and SPICE validation have separate purposes.

The antenna archive's UTC columns are explicitly **Earth reception time**.
The MET column must be converted with the spacecraft clock kernel to identify
the actual switch. Selected ERT-minus-spacecraft offsets are roughly 589-599 s
in January and 332-335 s in February. Do not apply ERT directly as spacecraft
phase-center switch time. The older coverage table was event association only.

Crucially, FK `msgr_v231.tf` documents two mechanical origins separated by
0.89662 m along Z. A SPICE frame rotation describes orientation, not this
translation or changing center of mass. Although the IK supplies antenna
offsets, we have not established their transformation to the SPK trajectory
center. **No phase-center correction has been applied.**

Later source check: official IK v111 explicitly identifies the adaptor-ring
origin and the 0.89662 m separation, without changing numerical antenna offsets.
It does not establish the exact time-dependent 2015 trajectory center of mass.
See the new [execution checkpoint](physics_bridge_execution_20260914.md).

Results: `data/index/messenger_attitude_verification.json`.
Source kernels and labels are recorded in the attitude download/support
manifests. Official source directory:
https://naif.jpl.nasa.gov/pub/naif/pds/data/mess-e_v_h-spice-6-v1.0/messsp_1000/data/

## Build And Run

Build dependencies: system g++ 13, Eigen 3.4.0 headers in `.tools/tudat-build`,
pybind11 3.0.1 headers in `.tools/native-build-deps`, existing TudatPy 1.0.0.
Initial attempts failed on missing Eigen headers and a pybind11 ABI mismatch;
the separately installed 3.0.1 headers resolve the latter without changing
the installed Tudat kernel. A namespace mismatch during compilation was fixed.

```bash
.venv/bin/python -m pip install --target .tools/native-build-deps pybind11==3.0.1
.tools/bin/micromamba create -y -r .tools/mamba -p .tools/tudat-build -c conda-forge eigen=3.4.0
.tools/tudat/bin/python scripts/build_messenger_media_time.py
.tools/tudat/bin/python -m unittest discover -s tests/tudat -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --media --compression-ratio 1 --precise-ionosphere-time
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python scripts/messenger_reference_residuals.py --product mess_rs_15006_006_odf --media --precise-ionosphere-time
.venv/bin/python scripts/compare_messenger_precise_time.py
.venv/bin/python scripts/download_messenger_kernel.py --attitude-month 1501
.venv/bin/python scripts/download_messenger_kernel.py --attitude-month 1502
.venv/bin/python scripts/fetch_messenger_attitude_support.py
.venv/bin/python scripts/verify_messenger_attitude.py
```

Build commands and exact binary hashes: `data/index/messenger_media_time_build.json`.
Legacy artifact evidence and its immutable earlier archive are retained.
