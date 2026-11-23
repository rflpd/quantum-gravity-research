# Physics Bridge Execution Checkpoint

Date: 2026-09-14. Approved by the user's "lets go". All products remain local.
This records a completed development batch, not completion of all ten steps.
No new black hole, GR violation, quantum bridge or final theory was discovered.

## Progress Against The Approved Plan

| Step | Current status |
| --- | --- |
| 1. Freeze evidence/protocol | Frozen v1 protocol, classified Mercury/GW evidence manifest and validation register written. Other legacy indices are inventoried but quarantined pending individual review. |
| 2. Mercury measurement model | Four small timing changes traced to floating-point rounding. Antenna origin clarified; physical phase-center mapping and precision convergence remain open. |
| 3. Mercury orbit baseline | Not completed. Reconstructed-SPK residuals are not a dynamical orbit fit. |
| 4. Ringdown reproduction | Two converged real-strain development fits; published settings, native data and reference covariance acquired. Exact reproduction still open. |
| 5. Light-based alternatives | Current two-epoch temporal search deferred; discriminating-measurement table recorded below. No new light-curve fit. |
| 6-7. Theory and external constraints | Prior source review retained. No alternative family fitted, no new laboratory likelihood evaluated. |
| 8. Sensitivity | Arbitrary-error forecast not upgraded to calibrated sensitivity. No end-to-end null/injection ensemble. |
| 9. Independent validation | No new validation observations selected or evaluated. Pilots remain development data. |
| 10. Archive | This batch's methods, evidence and limitations checkpointed locally. Entire-cycle completion remains pending. |

Protocol: `config/physics_bridge_protocol_v1.json`, SHA256
`ad3b5b3b23b043369e072920ee943b2cc84a2bda12965df975f77fadac0dfc8e`.
Never overwrite it to accommodate later results. Discovery threshold is unset;
no discovery claim is permitted before a calibrated, frozen amendment.

Evidence manifests: `data/index/physics_bridge_evidence_*.json`.
Validation register: `data/index/physics_bridge_validation_register_v1.json`.
Indexing a legacy file does not validate its scientific claims. In particular,
the old synthetic Mercury equation searches are not unexplained observations.

## Real GW250114 Development Fits

Environment: isolated `.tools/ringdown`, Python 3.12, ringdown 1.1.0, JAX 0.6.0,
NumPyro 0.19.0. Full dependency lock is the saved pip freeze, not the main venv.
Established ringdown likelihood; double precision enabled; no custom QNM solver.

Both H1 and L1 data pass DATA/CBC quality flags across the entire selected
512-second conditioning window. No gap filling. Continuous-wave hardware
injections remain flagged present; no injection removal or calibration-error
marginalization is claimed. Noise was estimated from a separate, contiguous
120-second pre-event interval with median Welch PSD, not from gapped full files.

Frozen development setup: `config/gw250114_ringdown_development_v1.json`.
Single Kerr 220 mode, 4 kHz input/output, reference start +10.5 remnant mass
units, 0.05-second likelihood duration, free mass/spin and mode quadratures.
The full-signal GR posterior was NOT used as a prior on mass/spin. Reference
sky position and timing are shared model-dependent choices, not independent
information. The flat-amplitude option requires the non-marginalized model.

Runs, each four chains, 1,000 warmup and 1,000 retained draws per chain:

- `data/derived/gw250114-ringdown/20260914T121809424356Z_seed2026091401`
- `data/derived/gw250114-ringdown/20260914T121810565517Z_seed2026091402`

| Quantity | Pooled median | Equal-tailed 90% interval |
| --- | ---: | ---: |
| Detector-frame remnant mass, solar masses | 73.41 | 65.91 to 80.19 |
| Dimensionless remnant spin | 0.7520 | 0.6189 to 0.8360 |
| 220 frequency, Hz | 245.95 | 239.69 to 251.59 |
| 220 decay time, ms | 4.606 | 3.897 to 5.419 |

Maximum Rhat: 1.00327 and 1.00411. Minimum bulk ESS: 2067 and 1975.
Minimum tail ESS: 1407 and 2032. Zero divergences in either run. Each run
meets the frozen sampling checks, including diagnostics on stored derived
quantities. Combined-chain diagnostics are also saved. This establishes sampler
convergence for this model, not astrophysical model validity or independence.

Published 10.5M 220 reference mass median: 72.38, 90% interval 65.08-79.03;
spin median 0.7444, interval 0.6079-0.8266. Overlapping posteriors are a sanity
check, not a statistical test or evidence of a new effect. Our duration, noise
estimate, timing resolution and runtime differ from that reference.

[Comparison figure](../data/derived/gw250114-ringdown/development_v1_comparison/ringdown_comparison.png)
and its `comparison.json` are local. Waveform panels whiten both the data and
each posterior waveform using the same covariance factor; the bands are then
computed in whitened space. Whitening changes waveform shape and is not another
measurement. No amplitude significance or search-wide false-alarm rate assigned.

Each fit saves source/config/input hashes, exact command, versions, seed,
affinity, timestamps, diagnostics and posterior NetCDF checksum. These are
estimates from gravitational strain, NOT optical light waves.

## Native-Rate And Reference Audit

The [discovery supplement](https://arxiv.org/html/2509.08054v1#A3) specifies
native 16 kHz sample selection followed by 4 kHz downsampling, a 634-second
conditioning segment and 0.6-second likelihood duration. Both native detector
files are now verified locally. They are another representation of the same
event, not new independent observations.

The [companion release](https://zenodo.org/records/17018009) supplies actual
configurations and results. An explicit allowlist extracts seven small files;
no archive code, shell scripts or pickles are executed. A released 10M 220
result embeds the high_f_cal autocovariance despite its configuration pointing
to private ACF paths. The separately supplied bilby_prod PSD must NOT silently
replace that covariance. Its runtime was ringdown `1.0.1.dev312+gdee4418`, not
our 1.1.0. Its amplitude-scale prior and start time differ from the discovery
10.5M reference; do not merge the two benchmarks.

`scripts/audit_gw250114_reference_noise.py` independently conditions native
public strain at that 10M target. Both detectors have exactly matching 2,458
sample timestamps and positive-definite released covariance, but conditioned
strain values are not identical. See `data/index/gw250114_reference_noise_audit.json`.
Resolve window boundaries, conditioning implementation and calibration-version
differences before declaring a sample-level reproduction. Do not overwrite
public strain with the released processed series and call it independent recovery.

Native long-duration development v2 selected the published 10.5M sample times
(H1 1420878141.2225342, L1 1420878141.2200317 GPS). Its 32-warmup/32-draw smoke
run was terminated after 612 wall seconds / 1,888 CPU seconds, about 1.85 GiB
resident memory, without a posterior. It used unmatched provisional noise and
proved far more expensive than the short pilot. Inputs and `termination.json`
are retained. It does not pass convergence or reproduction. No production
long-duration batch was launched after that throughput warning.

## Mercury Rounding Audit

New read-only extension: `native/messenger_doppler_trace.cpp`. Original Tudat
kernel, calibrations and observations are unchanged. Repeated legacy and
precise-time full arcs each reproduce every one of their original 4,721 saved
residuals bit-for-bit. Eight traced observations include four adjacent controls.

Indices 389/390 and 4533/4534 share integration boundaries. Corrected media
terms change by approximately 2e-17 to 5e-17 seconds per leg. At those two
boundaries, adding a tiny correction to the much larger geometric light time
crosses a double rounding boundary in the downlink: one downlink ULP becomes
one summed round-trip ULP, 1.1368683772161603e-13 seconds. The geometry is
unchanged. The computed Doppler changes match the saved residual changes with
opposite sign, including the approximately 0.000192 Hz paired shifts. Neighbor
controls remain unchanged. This identifies a numerical effect, not new gravity.

Audit: `data/derived/messenger_reference_residuals/doppler_roundoff_audit.json`.
A full high-precision convergence experiment and production precision repair
remain separate work. This does not close other antenna/force-model gaps.

The official [radio-science IK v111](https://naif.jpl.nasa.gov/pub/naif/pds/data/mess-e_v_h-spice-6-v1.0/messsp_1000/data/ik/msgr_rs_v111.ti)
clarifies that antenna offsets use the adaptor-ring origin, with a guidance
origin near the center of mass separated by 0.89662 m. The numerical antenna
offsets did not change from v110. [Verma and Margot's published reduction](https://seti.ucla.edu/jlm/publications/VermaMargot16.jgr121.MercuryGravity.pdf)
also discusses the origin correction. Neither establishes the exact 2015
time-dependent center of mass for our trajectory. No phase-center translation
has been applied based merely on a guessed sign.

## Light-Based Branch Decision

| Ordinary explanation | Useful discriminant | Current decision |
| --- | --- | --- |
| Accretion/plasma variability | Well-sampled multiband time series, X-ray context, spectral evolution | No periodicity inference from two epochs |
| Stellar variability or transient | Repeated photometry, color evolution and resolved counterpart checks | Require additional epochs before fitting a cycle |
| Star formation, dust and nebular lines | Calibrated line ratios, continuum and host morphology | Preserve spectral candidates; not horizon or quantum-gravity evidence |
| Blending, PSF or registration error | Repeat reductions, neighbor controls, astrometric association and aperture stability | Required controls, not optional cleaning |
| Instrumental/selection effect | Detector masks, exposure-level checks, recovery through the selection pipeline | No astrophysical claim until measured sensitivity |

This is a measurement-selection table, not a fitted competing-model score.
Plasma/laboratory scaling and CERN model applicability remain as documented in
`physics_bridges_and_laboratory_constraints.md`; no new laboratory data were fit.

## Resources, Tests And Next Work

New bulk acquisitions total 2,108,172,893 bytes (about 1.96 GiB), plus a small
reviewed subset and metadata. This includes both published bundles, both native
strain files and IK v111. Publisher MD5 is checked for Zenodo archives; GWOSC
strain has structural/transport checks and local SHA256, not a claimed publisher
digest. Total transfer concurrency stayed at most three, at most two per host.
About 136 GiB remained free at this checkpoint; recheck before new acquisitions.

The two completed GW fits ran concurrently on disjoint four-CPU affinities,
eight parallel chains total. Each took about 29.5 seconds and 67-68 CPU seconds.
Mercury trace runs used separate single-CPU affinities. The long smoke test used
four CPUs. We did NOT claim continuous utilization of all 32 logical CPUs.
Allocate the remaining capacity only to useful, independently ready work.

Verification: 29 Python tests plus six Tudat adapter tests pass. New coverage
includes missing/partial quality flags, NaNs, coverage, sample rates, safe
archive member access and floating-point step accounting. Full-arc A/B regression
and two real-data sampler runs complement the unit tests; they do not replace
independent scientific validation.

Next decisive work: (1) explain conditioned-strain mismatch and match the chosen
released likelihood/runtime; (2) profile that exact likelihood before a large
chain batch; (3) finish Mercury phase centers and force-model baseline; (4) run
noise/injection sensitivity tests before alternative theories or held-out data.
No automatic raw-data deletion, paid compute, publication or outreach occurred.
