# Overnight Progress Report

## Summary

The project advanced from one confirmed frontier anchor, Abell2744-QSO1a, to a
small Abell 2744 candidate-search pipeline.

New scripts:

```text
scripts/query_candidate_products.py
scripts/download_top_candidate_spectra.py
scripts/scan_downloaded_candidate_spectra.py
scripts/crossmatch_heasarc_xray.py
scripts/summarize_followup_targets.py
scripts/plot_candidate_spectra.py
```

New data products:

```text
data/manifests/proposal2756_spectral_products.csv
data/raw/top-candidate-spectra/
data/index/top_candidate_line_scan.csv
data/index/top_candidate_xray_crossmatch.csv
data/index/followup_targets.csv
data/derived/top_candidate_spectrum_plots/
```

## What Was Downloaded

From JWST proposal 2756, 15 small NIRSpec PRISM extracted spectra were
downloaded for the top-ranked Abell 2744 candidates. Total planned download
size was only about 9.2 MB.

## Spectral Scan Result

The batch line-window scan produced 172 line/candidate rows.

Strongest follow-up targets:

```text
MSA 301    z=3.990   max line SNR ~101.1  top line [O III]4959/[O III]5007 blend
MSA 90012  z=3.000   max line SNR ~74.3   top line [O III]5007
MSA 110003 z=5.663   max line SNR ~46.0   top line [O III]5007
MSA 10025  z=7.882   max line SNR ~25.8   top line [O III]5007
MSA 307    z=3.990   max line SNR ~40.4   top line [O III]5007
```

The highest-redshift follow-up object with meaningful line signal is:

```text
MSA ID: 10025
Multiband ID: 7802
z_spec: 7.882
Detected scan signal: [O III]5007 / [O III]4959 region
Recommended next step: inspect spectrum and query image/cutout products
```

## X-Ray Cross-Match

The top 15 candidates were cross-matched against HEASARC catalogs:

```text
csc
xmmssc
xray
```

Using a 5 arcsec radius, there were no direct X-ray catalog matches.

Interpretation:

- This does not rule out black-hole activity.
- These are faint/high-redshift/lensed JWST-selected sources.
- X-ray limits may still be useful.
- A field-level Chandra/XMM exposure-depth check should be added next.

## Quick-Look Plots

PNG spectrum plots were generated for the 15 downloaded top-candidate spectra:

```text
data/derived/top_candidate_spectrum_plots/
data/derived/top_candidate_spectrum_plots/plot_index.csv
```

Each plot overlays expected line positions at the catalog redshift, making it
easier to inspect whether the automated line-window hits are plausible.

## Current Scientific Read

Abell2744-QSO1a remains the strongest black-hole anchor because it has external
published IFU/dynamical evidence and local JWST spectra/cubes.

The broader candidate search found a second class of useful objects:

- strong emission-line galaxies,
- high-redshift line emitters,
- possible AGN-like spectral-flag objects,
- lensed-field comparison systems.

These objects are useful even if they are not all black holes, because they give
the phase-space model a comparison set around star formation, excitation,
redshift, and lensing.

## Next Best Move

Build the next image and depth checks for the top follow-up targets:

1. Pull image cutout metadata or FITS cutouts for the top 5.
2. Add field-level X-ray exposure/depth checks instead of only source matches.
3. Start a combined table:

```text
source_id
ra
dec
z_spec
jwst_line_score
jwst_morphology_status
xray_match_status
xray_depth_status
variability_status
followup_priority
```

## Morning Image Expansion

The first NIRCam imaging layer has now been added for the proposal 2756
candidate set. Six long-wavelength Level 3 JWST/NIRCam images were downloaded:

```text
data/raw/proposal2756-images/jw02756-o002_t001_nircam_clear-f277w_i2d.fits
data/raw/proposal2756-images/jw02756-o002_t001_nircam_clear-f356w_i2d.fits
data/raw/proposal2756-images/jw02756-o002_t001_nircam_clear-f444w_i2d.fits
data/raw/proposal2756-images/jw02756-o003_t001_nircam_clear-f277w_i2d.fits
data/raw/proposal2756-images/jw02756-o003_t001_nircam_clear-f356w_i2d.fits
data/raw/proposal2756-images/jw02756-o003_t001_nircam_clear-f444w_i2d.fits
```

These add about 1.8 GB of raw image data. Local free disk after the expansion
was about 167 GB.

Two scripts were added:

```text
scripts/make_candidate_cutouts.py
scripts/score_candidate_images.py
```

New image products:

```text
data/index/top_candidate_image_cutouts.csv
data/index/candidate_image_feature_scores.csv
data/derived/top_candidate_image_cutouts/
```

The cutout run produced full F277W/F356W/F444W RGB coverage for 9 of the top 15
spectral follow-up candidates.

## Best Current New Lead

The strongest non-QSO1A follow-up object is currently:

```text
MSA ID: 10025
Multiband ID: 7802
RA, Dec: 3.59609000, -30.38581000
z_spec: 7.882
Top spectral feature in quick scan: [O III]5007 region, max line SNR ~25.8
Image read: very-high-z; red-longwave-counterpart; compact-centered-source; strong-line-spectrum
F444W/F277W center-flux ratio: ~2.76
RGB cutout: data/derived/top_candidate_image_cutouts/msa_010025_rgb_f444w_f356w_f277w.png
```

Interpretation: this is not yet a black-hole detection. It is a high-priority
early-universe target because it combines very high redshift, a compact red
JWST/NIRCam counterpart, and a meaningful emission-line signal in the quick
NIRSpec scan. It should be treated as the next object for careful line fitting,
photometric SED checks, and comparison against little-red-dot/AGN criteria.

A first continuum-plus-line-complex fit was added for MSA 10025:

```text
script: scripts/fit_candidate_line_complex.py
table: data/index/candidate_line_complex_fits.csv
plot: data/derived/candidate_line_complex_fits/msa_010025_hbeta_oiii_complex_fit.png
continuum-only chi2: ~1178.45
line-complex chi2: ~463.22
delta chi2 vs continuum-only: ~715.24
fitted [O III]5007 center: ~4.448701 um
```

The diagnostic plot shows a sharp peak at the expected [O III]5007 position and
a smaller feature near [O III]4959. Because this is a quick PRISM-resolution
fit, do not interpret the fitted sigma or velocity offset as final physical
measurements yet. The fit is useful mainly as evidence that the top-ranked
target is not just a color-selected object; it has a continuum-tested emission
feature at the catalog redshift.

The second very-high-redshift comparison object is:

```text
MSA ID: 100004
Multiband ID: 8798
z_spec: 7.884
Image read: very-high-z; red-longwave-counterpart; compact-centered-source
F444W/F277W center-flux ratio: ~2.83
Quick spectral line signal: weak, max line SNR ~2.5
```

This makes MSA 100004 useful as a red high-z comparison source, but MSA 10025 is
currently the stronger black-hole/AGN-style follow-up candidate because it has
both red compact imaging and stronger spectral evidence.

## Next Best Move After Images

1. Add MSA 10025 and MSA 100004 to a hand-built "frontier target" table beside
   Abell2744-QSO1a.
2. Fit MSA 10025 with a better model: PRISM line-spread function, non-negative
   line amplitudes, local background, and optional H-beta/[O III] ratio priors.
3. Query whether there are deeper/broader public Abell 2744 HLSP mosaics that
   cover the 6 top candidates still missing RGB coverage.
4. Add morphology metrics from the cutouts: half-light radius proxy, central
   concentration, neighbor density, and color gradients.

## Two-Epoch Light-Wave Update

`photutils` and `scipy` were installed and added to `requirements.txt`.

`scripts/measure_two_epoch_variability.py` now measures two-epoch aperture flux
changes between:

```text
2022-10-20 / jw02756-o003
2022-12-06 / jw02756-o002
```

Outputs:

```text
data/index/two_epoch_aperture_measurements.csv
data/index/two_epoch_light_changes.csv
data/derived/two_epoch_light_changes/
```

MSA 10025 is consistent with no change in F277W, F356W, and F444W. Its observed
baseline is about 46.86 days, corresponding to about 5.28 rest-frame days at
z=7.882.

MSA 110003 has a possible moderate F356W fade, about -3.8 sigma over the same
observed baseline, corresponding to about 7.03 rest-frame days at z=5.663.
Treat this only as a variability/systematics flag until PSF-matched image
subtraction and aperture-sensitivity checks are done.

`scripts/analyze_light_wave_structure.py` now analyzes wavelength-domain
structure after continuum removal. It wrote:

```text
data/index/light_wave_structure.csv
data/derived/light_wave_structure/
```

MSA 10025 and MSA 110003 are both line-dominated. MSA 10025's strongest
structure is the [O III] region near rest-frame 0.50 microns; it does not show a
convincing broad repeating residual oscillation in the current PRISM spectrum.
