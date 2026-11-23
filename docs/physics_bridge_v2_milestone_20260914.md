# Revision 2: First Milestone

2026-09-14. Executed after the user's approval of
[revision 2](physics_bridge_next_steps_v2.md). This batch delivered the requested
benchmark comparison, calculation profile, Mercury geometry/reach decision and
initial theory cards. **It did not complete the ten-step programme. No new
black hole, GR violation or quantum-gravity discovery.**

## Progress And Decisions

| Revision 2 step | This batch | Gate remaining |
| --- | --- | --- |
| 1. Claims and reach | Claim-to-test table, dimensional screen and nuisance-projection specification written | Actual nuisance-projected observational sensitivity not yet measured |
| 2. GW reproduction | Full source commit resolved; public native files now publisher-MD5 verified; released likelihood checked; eight detector/window reductions completed | Native conditioned samples still differ; original dependency stack and private input channel provenance unresolved |
| 3. Throughput | Equivalent whitened marginal likelihood passes 37-point numerical checks; approximately 5.5x faster gradient evaluation in the final profile | Not integrated into production sampler; no chain ESS/CPU or 4/8/16/32 layout benchmark yet |
| 4. Mercury | Full SPK comments extracted; nominal origin-rotation component evaluated with three derivative steps | Exact phase-center mapping, dynamical fit and usable new-force sensitivity remain open |
| 5. Independent BH constraints | No new mode or pre-merger fit | Depends on validated baseline |
| 6-7. Theory and applicability | Two provisional families mapped to primary sources; scalar/eikonal shortcuts flagged | Tensor accuracy, full consistency and external likelihood mappings still require work |
| 8-9. Calibration and validation | Not executed | No held-out observations inspected or new inference threshold set |
| 10. Documentation | This batch recorded and checkpoint scope expanded | Future batches and independent review still required |

## Likelihood Result

Reference: `ringdown_220_10M_source.nc`, SHA256
`e350badbcf052c5b99c683efc35c0ab8a1022246c26dada5944e99b7650dc2e8`.
This is the 10M companion analysis, not the earlier 10.5M discovery comparison.
Its 2,458 samples per detector, stored autocovariance, antenna responses and
relative times are reused explicitly for software verification.

Resolved source commit: `dee4418be70f4b1d644486b1a791fd0d991238ac`.
The archived source is under
`data/raw/physics-bridge-references/ringdown-source-dee4418/` with URL/hash
manifest and license. No downloaded code was installed or executed.
AST comparisons show identical `make_model`, `condition`, `condition_data` and
QNM coefficient code. The design-matrix difference only adds warnings for
aligned/single-polarization options, neither active in this benchmark.
Source agreement does not reconstruct all original dependencies.

The published Gaussian quadrature prior is preserved. Conditional on nonlinear
parameters, one quadrature vector is shared across detectors. With whitened
design matrices `W_i` and data `y_i`, an equivalent Gaussian marginalization is:

```text
A = I + sum_i W_i^T W_i
b = sum_i W_i^T y_i
log L = noise_constant + 0.5 b^T A^-1 b - 0.5 log det A
```

The local checker uses SciPy independently of the library's sequential-detector
algebra. A JAX evaluation uses the same identity and existing ringdown QNM/design
code. Unit tests also compare against the full dense covariance
`block_diag(C_i) + M M^T`, including cross-detector signal covariance.
No new hand-written black-hole mode solver or amplitude prior is introduced.

Final 37-point profile:
`data/derived/gw250114-reference/profile_20260914T131430436144Z/profile.json`.

- Maximum library-versus-SciPy log-likelihood-ratio difference: `4.21e-9`.
- Maximum library-versus-whitened-JAX ratio difference: `4.21e-9`.
- Maximum componentwise gradient difference: `3.97e-8`.
- Predeclared numerical checks: ratio error `<1e-7`, gradient error `<1e-6`.
- Median gradient call: library 0.1161 s, whitened 0.02107 s, ratio 5.51.
- Covariance factorization/data whitening: 0.432 s. JIT value/gradient
  compilation: 6.07 s library, 5.51 s whitened. Loading reference: 0.0034 s.
- Entire audit: 30.19 wall s, 34.71 CPU s, peak RSS 1,627,808 KiB.

Earlier five-point and expanded-check runs are retained alongside it. Their
script revisions differ; the final run matches the checkpointed script and
explicitly gates both optimized and independent likelihood ratios. This is
not an independent scientific replication, full parameter-space proof, sampler
speedup, evidence calculation, posterior-convergence claim or new GR test.

Decision: validate the optimized expression through sampler-level comparisons
before production use. Do not forecast ensemble runtime from gradient speed
alone; tree length, adaptation and memory bandwidth matter.

## Native-Input Audit

The official [GWOSC MD5 listing](https://gwosc.org/archive/md5/O4b_16KHZ_R1/strain-hdf.txt)
now verifies the existing H1 and L1 native files. H1 MD5:
`e5816e8bf0284065c6732f27079ca74a`; L1:
`96ebfa3f9b1f0ca54aba1c04f5a85ac8`.
The downloaded listing and its SHA256 are retained. See
`data/index/gw250114_publisher_hash_verification.json`. This supplements the
earlier local SHA256; it verifies public-file identity, not calibration truth.

Four windows were reduced for each detector on four worker processes:
634 s and 512 s, centered either on the reference peak or integer seconds.
All eight have exactly matching reference sample epochs and pass input flags.
Their whitened mismatch RMS remains about 0.189775 (H1) and 0.179132 (L1),
varying by less than `5e-9` across these window choices. This does not explain
away the discrepancy, and mismatch norm is not an astrophysical significance.

All local strain/difference arrays and flags are retained under
`data/derived/gw250114-reference/windows_20260914T130545116197Z/`.
Decision: stop repeating these boundary choices. Next inspect exact input
channel/cleaning/calibration provenance, sample conventions and original
dependencies; use noise-weighted residual structure to guide a finite diagnostic.

Native HDF metadata identifies `DCS-CALIB_STRAIN_CLEAN_AR01`. The
[official alternate-strain documentation](https://gwosc.org/O4/o4b_alternate/)
distinguishes cleaning variants and explains that the C01 interval ended in
November 2024. Therefore the January 2025 mismatch must not be attributed to
that particular reprocessing interval without further evidence. Access routes
exist for channel-specific data, but no alternate strain was acquired here.

## Mercury Decision

Output:
`data/derived/messenger_reference_residuals/geometry_20260914T130856859366Z/`.
All 640 SPK comment lines were extracted with SPICE and hashed. They describe
GEODYN reconstruction from DSN plus MLA observations and a detailed force model;
they do not specify the exact antenna-to-2015-mass-center mapping. This
strengthens the reason not to use the SPK as an independent gravity test.

The illustrative 0.89662 m translation was rotated at 767 February and 191
January sample epochs using existing verified CK/SCLK inputs. Central
differences at 1, 0.5 and 0.25 s quantify a rotational contribution only.
The largest successive derivative changes remain about `1.48e-4 m/s` (February)
and `8.91e-5 m/s` (January). No uniform precision target was demonstrated by
these three differences; interpolation/attitude behavior needs further review.

The stored instantaneous Doppler scales are not predicted DSN corrections:
they omit sightline geometry, switching, integration and nuisance fitting.
**No phase-center correction applied and no gravity limit inferred.** Continue
bounded calibration work; do not spend a new observation allowance on Mercury
until a physical baseline and useful reach can be demonstrated.

## Theory Decision

See [claims and reach](physics_claims_and_reach.md) and
[initial applicability cards](physics_theory_applicability_v1.md).
The dimensional Planck ratio is about `2.45e-80` for an illustrative 70-solar-mass
source; it is not a prediction for every theory. Classical higher-curvature
tests remain a plausible measurement programme, not a guaranteed quantum bridge.

The provisional choices are parity-even cubic curvature and the specified
massless-dilaton weak-field model. No alternative was fitted. Recent high-spin
scalar results cannot be substituted for spin-2 strain; large-angular-momentum
approximations need low-multipole error control. New coefficients do not become
physically meaningful merely because a sampler can fit them.

## Resources And Verification

Source subset: 204,261 bytes. Official checksum listing: 1,249,176 bytes.
New saved remote material totals 1,453,437 bytes, plus the small commit-resolution
request/browser metadata overhead. **No new observation files downloaded.**
Previous bulk acquisition count remains 2,108,172,893 bytes; combined counted
bulk/source/listing bytes are 2,109,626,330, excluding previously disclosed
metadata overhead. This is the same cumulative 10 GiB cycle, not a new allowance.
Last `df -h` reports 136 GiB available, above the 100 GiB reserve.

Window reductions used four distinct workers on CPUs 8-11. Profiling was capped
at CPUs 0-3 with inner numerical threads set to one. Mercury and unit checks
were small serial jobs. There was no claim of continuous 32-thread saturation;
the full production layout comparison remains unfinished. All numerical jobs
in this batch finished; no background hunt is implied after this report.

Verification: **37 Python tests and 6 Tudat adapter tests pass**. New tests cover
Gaussian marginalization, shared quadratures, detector permutation, rescaling,
bad input, and dimensional scaling. Saved logs:
`data/verification/physics_bridge_v2_python_tests_20260914.log` and
`data/verification/physics_bridge_v2_native_tests_20260914.log`.
The frozen v1 protocol remains byte-identical. No paid services, deletion,
publication, external outreach or held-out-data inspection.

## Reproduction And Next Batch

```bash
.venv/bin/python scripts/fetch_ringdown_reference_source.py
.venv/bin/python scripts/verify_gw250114_publisher_hashes.py
timeout --signal=TERM --kill-after=10s 900s .tools/ringdown/bin/python scripts/profile_gw250114_reference.py --cpus 0,1,2,3 --extra-points 32
timeout --signal=TERM --kill-after=10s 900s .tools/ringdown/bin/python scripts/audit_gw250114_conditioning_windows.py --workers 4 --cpus 8,9,10,11
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/audit_messenger_geometry_reach.py
.venv/bin/python scripts/physics_reach_screen.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python -m unittest discover -s tests/tudat -v
.venv/bin/python scripts/checkpoint_research.py
```

Next: (1) isolate native/reference input provenance without tuning to a desired
residual; (2) compare bounded sampler runs using the verified likelihood on the
same processed benchmark, then choose a useful parallel layout; (3) resolve
Mercury phase-center and integrated-observable convergence; (4) audit tensor
coefficients and theory errors before committing to a correction family. Keep
these development tasks separate from the later frozen validation experiment.
