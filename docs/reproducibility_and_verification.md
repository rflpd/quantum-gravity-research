# Reproducibility And Verification

## Principle

Every scientific claim in this workspace should be traceable to:

1. a source archive or literature URL,
2. a local raw file,
3. a script,
4. a derived table or plot,
5. a stated caveat.

No local project-selected object should be called a confirmed black hole unless
there is external confirmation or a much stronger local multi-wavelength result.

## Verification Manifests

Run:

```bash
python scripts/build_verification_manifest.py
```

Outputs:

```text
data/verification/raw_file_manifest.csv
data/verification/derived_file_manifest.csv
data/verification/script_manifest.csv
data/verification/run_check.json
```

These files record local paths, sizes, modification times, SHA-256 checksums,
FITS header summaries, and source URIs where available.

## Core Rebuild Commands

From the repository root with the virtual environment active:

```bash
python scripts/scan_downloaded_candidate_spectra.py
python scripts/fit_candidate_line_complex.py --msa-id all --velocity-steps 41 --sigma-steps 24
python scripts/summarize_followup_targets.py
python scripts/build_frontier_target_table.py
python scripts/measure_two_epoch_variability.py --limit 15
python scripts/validate_epoch_astrometry.py --msa-ids 110003,10025,100004,301,90012,40048,80095
python scripts/validate_two_epoch_variability.py --msa-ids 110003,10025,100004
python scripts/analyze_light_wave_structure.py --msa-id 10025,110003,100004
python scripts/build_verification_manifest.py
```

## Claim Traceability

### Abell2744-QSO1A Is A Black-Hole Anchor

Status:

```text
externally supported black-hole/AGN anchor
```

Evidence:

```text
docs/external_black_hole_evidence_abell2744.md
docs/first_find_abell2744_qso1.md
data/raw/qso1a-5015/
data/derived/qso1a_ifu_line_maps/
data/derived/qso1a_ifu_velocity_maps/
```

External sources:

```text
https://arxiv.org/abs/2308.05735
https://arxiv.org/abs/2508.21748
https://science.nasa.gov/missions/webb/nasas-webb-reveals-black-hole-that-formed-before-its-galaxy/
```

### UHZ1 Supports The Region As An Early-Black-Hole Field

Status:

```text
external black-hole candidate behind Abell 2744
```

Evidence:

```text
docs/external_black_hole_evidence_abell2744.md
```

External sources:

```text
https://chandra.harvard.edu/photo/2023/uhz1/
https://www.nasa.gov/missions/chandra/nasa-telescopes-discover-record-breaking-black-hole/
https://arxiv.org/abs/2308.02654
```

### MSA 10025 Is A Local Project Candidate

Status:

```text
local high-priority candidate; not confirmed as a black hole
```

Evidence chain:

```text
data/raw/top-candidate-spectra/jw02756-o001_s000010025_nirspec_clear-prism_x1d.fits
data/raw/proposal2756-images/
scripts/scan_downloaded_candidate_spectra.py
scripts/fit_candidate_line_complex.py
scripts/make_candidate_cutouts.py
scripts/score_candidate_images.py
scripts/measure_two_epoch_variability.py
scripts/validate_epoch_astrometry.py
data/index/top_candidate_line_scan.csv
data/index/candidate_line_complex_fits.csv
data/index/candidate_image_feature_scores.csv
data/index/two_epoch_light_changes.csv
data/index/epoch_astrometry_validation.csv
data/index/frontier_targets.csv
```

Current claim:

```text
MSA 10025 is a z=7.882 red compact JWST source with a continuum-tested
[O III]-region emission feature and no detected two-epoch image variability.
```

Caveat:

```text
No external black-hole confirmation has been found for MSA 10025. The current
local X-ray crossmatch does not show a tight catalog match.
```

### MSA 110003 Is A Calibration/Comparison Target

Status:

```text
strong high-redshift line-emission comparison source
```

Evidence chain:

```text
data/raw/top-candidate-spectra/jw02756-o001_s000110003_nirspec_clear-prism_x1d.fits
data/index/candidate_line_complex_fits.csv
data/index/two_epoch_light_changes.csv
data/index/variability_sensitivity_summary.csv
data/index/epoch_astrometry_validation.csv
```

Current claim:

```text
MSA 110003 is a z=5.663 compact red source with a strong [O III] line complex.
It has an aperture-sensitive possible F356W fade that is not robust enough to
claim real variability.
```

## What Would Upgrade A Candidate To Stronger Evidence

For MSA 10025 or similar targets, stronger black-hole evidence would require at
least one of:

```text
broad permitted emission line
robust AGN-like line ratios
unresolved nuclear component plus strong red continuum
reliable X-ray detection or meaningful X-ray upper limit analysis
repeatable variability after PSF-matched image subtraction
external catalog/literature confirmation
```

## What Must Not Be Claimed Yet

Do not claim:

```text
MSA 10025 is a black hole.
MSA 110003 is variable.
The spectral residuals show a cosmic oscillation.
The data proves a new theory of black holes or the Big Bang.
```

Supported phrasing:

```text
MSA 10025 is a high-priority early-universe emission-line candidate.
MSA 110003 is a useful high-redshift comparison/calibration object.
The Abell 2744 field contains independent external black-hole anchors.
The current light-wave signal is primarily wavelength-domain emission-line
structure, not a confirmed time oscillation.
```

### UHZ1 Verification Chain

UHZ1 has local raw, manifest, and derived products:

```text
scripts/query_uhz1_products.py
scripts/download_uhz1_pilot.py
scripts/download_uhz1_nircam_images.py
scripts/scan_uhz1_spectrum.py
scripts/make_uhz1_cutouts.py
data/manifests/uhz1_program2561_products.csv
data/raw/uhz1-program2561/
data/raw/uhz1-program2561-nircam/
data/index/uhz1_line_scan.csv
data/index/uhz1_nircam_photometry_1p5arcsec.csv
data/derived/uhz1_cutouts_1p5arcsec/
```

The local UHZ1 claim should be phrased as:

```text
UHZ1 is an externally supported z=10.073 X-ray black-hole candidate. The local
JWST data lane now contains source-specific NIRSpec/PRISM spectra plus NIRCam
F277W/F356W/F410M/F444W mosaics and cutouts for reproducible inspection.
```

The local UHZ1 claim should not be phrased as:

```text
The JWST light oscillation proves UHZ1 is a black hole.
The simple local aperture color proves an AGN.
```

### Chandra Expansion Verification

The public Chandra trail for UHZ1 is now locally reproducible:

```text
scripts/query_uhz1_xray_context.py
scripts/download_chandra_evt2_pilot.py
scripts/count_uhz1_chandra_photons.py
scripts/scan_uhz1_chandra_offsets.py
scripts/plot_uhz1_chandra_offset_scan.py
scripts/compare_uhz1_chandra_local_background.py
data/index/uhz1_chandra_observations.csv
data/index/uhz1_xray_catalog_matches.csv
data/manifests/chandra_uhz1_evt2_all.csv
data/raw/chandra-uhz1-all/
data/index/uhz1_chandra_all_photon_counts.csv
data/index/uhz1_chandra_all_photon_counts_r2arcsec.csv
data/index/uhz1_chandra_all_photon_counts_r3arcsec.csv
data/index/uhz1_chandra_offset_scan.csv
data/index/uhz1_chandra_local_control_positions.csv
data/index/uhz1_chandra_local_control_summary.csv
data/derived/uhz1_chandra_offset_scan/
```

Current conservative statement:

```text
The local public Chandra quick-look stack shows a weak aperture-count excess
near UHZ1, strongest in a 2 arcsec aperture and in a small offset scan. This is
not a formal X-ray detection and does not replace the published Chandra
analysis. It is a verifiable starting point for a proper PSF/exposure-corrected
reduction.
```

The empirical control-position check currently supports:

```text
UHZ1 is above the 95th percentile of a coarse nearby-control distribution in
the full Chandra band, but stronger nearby control apertures exist. The lead is
worth pursuing but not yet discovery-grade.
```

Do not claim:

```text
The local aperture script proves the UHZ1 black hole.
The offset-scan maximum is independent confirmation without trial-factor
correction.
The local control comparison proves uniqueness in the field.
```

### Equation And Fit Verification

The creative equation layer now has concrete reproducible outputs:

```text
docs/equation_workbench.md
scripts/build_black_hole_tension_table.py
scripts/build_phase_cycle_features.py
scripts/fit_candidate_physical_states.py
data/index/black_hole_tension_scores.csv
data/index/phase_cycle_features.csv
data/index/candidate_physical_state_fits.csv
data/derived/black_hole_tension_scores/
data/derived/phase_cycle_features/
data/derived/candidate_physical_state_fits/
```

Current conservative statement:

```text
The equation-side model ranks MSA 10025 as the highest JWST-only tension point,
but the competing-explanation fit currently prefers dusty compact growth over
accreting black-hole activity for that object. UHZ1 remains the strongest
externally anchored black-hole-candidate lane.
```

Do not claim:

```text
The equation workbench discovered a new physics law.
String-theory-inspired priors are evidence for string theory.
The phase-cycle curl proxy proves a cosmic oscillation.
```

### WIDE Outside-Field Spectral Controls

Status:

```text
outside-field JWST/NIRSpec comparison sample; not a black-hole discovery claim
```

Evidence chain:

```text
scripts/query_hlsp_products.py
scripts/download_hlsp_manifest.py
scripts/scan_wide_spectra_pilot.py
scripts/summarize_wide_spectra_pilot.py
data/manifests/wide_hlsp_products.csv
data/manifests/wide_hlsp_products_all_scored.csv
data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv
data/raw/wide-spectra-pilot/
data/index/wide_spectra_pilot_scan.csv
data/index/wide_spectra_pilot_unique_targets.csv
data/derived/wide_spectra_pilot_scan/
```

Current conservative statement:

```text
The WIDE pilot adds 250 downloaded JWST/NIRSpec spectra covering 125 unique
AEGIS targets. The scan identifies 20 high-priority strong-line controls and
14 additional strong-line controls. These are useful for null tests and model
calibration, but they should not be treated as black-hole candidates until
redshifts, line identities, morphology, and external evidence are attached.
```

Do not claim:

```text
The WIDE strong-line controls are black holes.
High SNR emission lines alone imply accretion.
The WIDE residual scan proves a new oscillation law.
```

### JADES Outside-Field Spectral Controls

Status:

```text
partial outside-field JWST/NIRSpec comparison sample; not a black-hole
discovery claim
```

Evidence chain:

```text
scripts/query_hlsp_products.py
scripts/download_hlsp_manifest.py
scripts/scan_wide_spectra_pilot.py
scripts/summarize_wide_spectra_pilot.py
data/manifests/jades_hlsp_products_spectra_catalogs.csv
data/raw/jades-spectra-pilot/downloaded_jades_spectra_pilot.csv
data/raw/jades-spectra-pilot/
data/index/jades_spectra_pilot_scan.csv
data/index/jades_spectra_pilot_unique_targets.csv
data/derived/jades_spectra_pilot_scan/
```

Current conservative statement:

```text
The JADES pilot query selected 600 compact JWST/NIRSpec spectra from the much
larger JADES HLSP product set. The first partial download landed 242 spectra
and identified 47 high-priority strong-line controls plus 56 additional
strong-line controls. These targets are useful for calibration and null tests,
not as black-hole claims.
```

Do not claim:

```text
The JADES strong-line controls are black holes.
The strongest line SNR targets are automatically AGN.
The partial JADES sample is statistically complete.
```

### JADES Catalog Redshift Join

Status:

```text
complete local join for the downloaded GOODS-N JADES spectral pilot
```

Evidence chain:

```text
data/manifests/jades_direct_catalog_downloads.csv
data/raw/jades-catalogs/hlsp_jades_jwst_nirspec_goods-n_prism-line-fluxes_v1.1_catalog.fits
scripts/join_jades_catalog_context.py
data/index/jades_spectra_catalog_context.csv
scripts/crossmatch_jades_xray.py
data/index/jades_frontier_xray_crossmatch.csv
data/index/jades_frontier_xray_crossmatch_r3arcsec.csv
```

Current conservative statement:

```text
All 242 downloaded JADES GOODS-N spectra are matched to the JADES prism
line-flux catalog. The joined table contains catalog redshifts and named line
flux SNRs. It identifies 8 z>=7 objects in the partial pilot, including 3
high-redshift/high-ionization follow-up rows. A strict 3 arcsec HEASARC
crossmatch finds no X-ray catalog matches for those top frontier rows.
```

Do not claim:

```text
The JADES high-ionization objects are black holes.
The loose 5-10 arcsec X-ray neighbors are counterpart detections.
The absence of 3 arcsec catalog matches rules out black-hole activity.
GN-z11/JADES-GN 3991 is a new local discovery.
```

## Latest Manifest Rebuild

Verification was rerun after the WIDE and JADES expansion:

```text
script: scripts/build_verification_manifest.py
raw manifest rows: 564
derived manifest rows: 325
script manifest rows: 39
run check: data/verification/run_check.json
status: py_compile OK, frontier target rebuild OK, spectrum scan OK
```
