# Selected SXS waveform pair acquired

Date: 2026-09-26. Previous turn: progress (known-mode filter convention control).
Current batch: acquired and verified actual known-GR waveform products. No
decoded waveform, horizon comparison, or new physics result yet.

## Pinned inputs

Prespecified moderate/high remnant-spin pair, highest listed resolution in the
chosen archived records, extrapolation order N2:

| Simulation | Record | Resolution | Remnant mass | Spin magnitude | Samples |
| --- | --- | --- | --- | --- | --- |
| SXS:BBH:0305 | Zenodo13182440 | Lev6 | 0.952032939704 | 0.692085186818 | 13869 |
| SXS:BBH:0178 | Zenodo13147668 | Lev5 | 0.886688798558 | 0.949930612567 | 19901 |

Each includes metadata.json, Strain_N2.json and Strain_N2.h5 in
`data/raw/direct-wave-sxs-pair-v1/`, with URL/SHA256/size/time receipts.
The six files total about3.6MB. No full simulation catalog or finite-radius
waveforms acquired. The compressed files contain multiple harmonic modes;
their names are not a claim that only22 is stored.

`scripts/direct_wave_sxs_manifest.py` verified publisher size/MD5 for all six
files, plus the HDF checksums in their sidecars. Result:
`data/derived/direct-wave-sxs-manifest-v1/report.json`.

## Version and access qualification

The critique cites a newer [Caltech0178 record](https://data.caltech.edu/records/yknbh-qqp67).
Its public page is readable through browsing, but local API retrieval returned
403. No bypass or retry attempted. The independent public Zenodo search API
located an archived release. This pair is therefore a version-pinned independent
control, NOT yet an exact reproduction of the paper's simulation versions.
The archived records are [0305](https://zenodo.org/records/13182440) and
[0178](https://zenodo.org/records/13147668).
Earlier0305 record3301877 metadata was inspected but its large legacy HDFs were
not downloaded. Keep the record IDs in every later result.

## Decode and units gate

Both sidecars specify `rotating_paired_diff_multishuffle_bzip2`, strain h,
spin weight -2, ell2..8, with mass and radius scaled out. The sidecars preserve
processing history including transformations, memory addition and compression
tolerance. These bytes are not direct arrays of inertial-frame h22.

The main and nonlinear runtime environments do not currently have sxs installed.
Use the official SXS decoder in an isolated environment, pin its version and
dependencies, and load the local files without automatic catalog substitution.
Recover the inertial-frame22 mode before applying the reviewed filter.

The metadata reference mass sums are1.000016001308 and1.000223095217, not exactly
one. Do not independently renormalize these numbers without the release's unit
definition. The upstream filter multiplies waveform angular frequency by
remnant_mass; this must be consistent with the decoded time coordinate.
Horizon rates expressed in remnant-mass units must likewise be converted to
waveform units before comparison. Peak alignment in the reviewed SXS helper
uses the full waveform norm, not automatically the peak of abs(h22).

Next: qualify the decoder and its time/frame conventions, save a checksummed
decoded control product, then execute the existing two-case filter test with
explicit boundaries. No new target selection, spin scan, real-data sampler,
or claim that this acquisition independently validates the published critique.
All jobs terminal; broad goal incomplete.
