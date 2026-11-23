# Strict SXS decoding and frame checks

Date: 2026-09-26. Previous turn: progress (six verified simulation files).
Current batch: decoded both archived waveforms, checked frame consistency,
and retained derived h22/time/full-norm arrays. No direct-wave fit yet.

## Environment and provenance

Isolated environment: `.tools/direct-wave`, not the main research environment.
Installed SXS2026.0.6 and qnm0.4.4. Full dependency versions and pip installation
report, including package download hashes, are retained in
`data/derived/direct-wave-decoded-v1/report.json` and `install.json`.
No Julia runtime was started; offline Julia setting was used.

Script: `scripts/direct_wave_decode.py`. Uses the official RPDMB decoder
directly on local paths. Socket connections are disabled during decoding,
preventing automatic catalog retrieval/substitution. Decoder source hash is
recorded. Explicit `ignore_validation=False` selects strict validation according
to the implementation; its parameter docstring reverses the boolean meanings.

The first run rejected the absent generic metadata.json, because our two
metadata files have simulation-specific names. Passing the matching SXS
Metadata object fixed the layout issue without disabling validation. No output
directory was created by that failed run.

## Results

| Check | 0305 | 0178 |
| --- | --- | --- |
| Time samples | 13869 | 19901 |
| Decoded modes | 77 | 77 |
| Full-norm peak time | 3692.748009530485 | 6443.132402416128 |
| abs(h22) peak time | 3692.6480234158453 | 6442.033048157452 |
| Frame-path relative error | 0 | 0 |
| Rotation norm error | 1.604e-15 | 1.339e-15 |

Direct inertial decoding matches stored-frame decoding followed by rotation.
This is a same-library consistency check, NOT an independent decoder.
Time axes strictly increase; all complex samples are finite. Sampling is
nonuniform: dt ranges0.04928..0.89089 for0305 and0.03887..1.01895 for0178.
Therefore feeding the original arrays directly into an ordinary FFT is invalid.

NPZ products retain original time, inertial h22 and full waveform norm, with
SHA256s in the report. Original HDF5 and sidecars remain untouched. The remaining
76 modes were used for the norm and frame checks, not saved as another large
derived copy. Values retain native waveform units; no SI conversion performed.

## Implication for the next test

The peak definitions differ by about0.100 and1.099 native time units. Match the
reviewed helper's full-norm convention first; report changes under h22 alignment
separately. Do not tune the peak definition to obtain horizon agreement.

Next apply the prespecified multimode rational filter after controlled uniform
resampling of these two h22 series. Use metadata remnant masses to map QNM
frequencies into waveform units, and compare horizon rates in the same units.
Test boundary/padding and interpolation stability before interpreting frequency
or damping differences. Existing known-mode control does not validate these
new waveform operations. No detector data, parameter scan, or discovery claim.

All jobs terminal; broad goal incomplete.
