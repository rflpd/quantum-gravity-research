# Current Findings

Latest cross-project checkpoint: [RESEARCH_STATE.md](RESEARCH_STATE.md).
This is a historical JWST-first findings log; later entries and the dated
research state supersede earlier counts and progress statements. Real GW250114
development fits have since been performed; independent-mode validation remains
incomplete. No GR violation found. See the [consolidated summary](RESEARCH_SUMMARY_20260915.md).

## Mercury Update (2026-09-14)

Real tracking/reference-model comparison now runs: atmosphere corrections reduce
January Doppler RMS from 43.1887 to 7.0172 mHz. An isolated February raw ODF
outlier is reproduced independently despite its valid archive flag. This is
calibration and data-quality progress, not a GR violation. No dilaton fit yet.
Follow-up TNF data now strongly attributes that outlier to a time/phase
discontinuity. A separate controlled rerun removes two ~1.8 Hz spikes by
addressing a 1 ms calibration gap in a diagnostic copy; all other residuals
remain unchanged. This is artifact identification, not a validated full-model fix.
The subsequent precise station-time adapter removes the large paired spikes
using unchanged calibration coefficients. Four smaller changes remain to audit;
attitude coverage and spacecraft event clocks are now verified, but antenna
origin mapping and orbit fitting remain outstanding.
Details: `mercury_precise_time_and_attitude.md`,
`mercury_tracking_artifact_audit.md` and `mercury_reference_model_results.md`.

## Short Answer

Yes: the local pilot has found a real, testable signal class in JWST data.

The strongest confirmed anchor remains Abell2744-QSO1a, a published z ~ 7.04
little-red-dot black-hole system with local JWST/NIRSpec IFU data downloaded.

The best new project-selected frontier candidate is currently MSA 10025 /
multiband 7802 at z_spec 7.882. It is not a confirmed black hole, but it is a
strong follow-up target because it combines:

- very high redshift,
- a compact red JWST/NIRCam counterpart,
- a continuum-tested [O III] emission feature in its JWST/NIRSpec PRISM
  spectrum.

The strongest comparison object is currently MSA 110003 / multiband 6015 at
z_spec 5.663. It has a clean, strong [O III] line complex and compact red
imaging, making it useful for calibrating the pipeline before making stronger
claims about z ~ 8 objects.

External context: Abell 2744 is already a known early-black-hole search region.
QSO1A is externally supported as a z ~ 7.04 black-hole/AGN anchor, and UHZ1 is
an X-ray detected z ~ 10.1 black-hole candidate behind Abell 2744. See
`docs/external_black_hole_evidence_abell2744.md`.

Verification context: see `docs/reproducibility_and_verification.md` and the
manifests in `data/verification/`. These record local checksums, FITS header
summaries, source URIs where available, and core rerun commands.

## Ranked Frontier Table

The current combined table is:

```text
data/index/frontier_targets.csv
```

Top entries:

```text
Abell2744-QSO1a  z=7.040  published black-hole anchor
MSA 110003       z=5.663  high-z red compact source with strong [O III]
MSA 10025        z=7.882  frontier-epoch red compact source with [O III]
MSA 301          z=3.990  strong lower-z emission-line comparison
MSA 90012        z=3.000  strong lower-z emission-line comparison
MSA 100004       z=7.884  red compact high-z comparison, weak line scan
```

The local spectral sample has been expanded from 15 to 35 downloaded spectra,
covering 34 unique follow-up targets. The updated line-window scan contains 395
line/candidate measurements.

The first model-ready evidence table is now:

```text
data/index/model_training_table.csv
```

It currently has 35 rows: one external confirmed anchor row for
Abell2744-QSO1a plus 34 local project-selected candidate/comparison rows. Labels
separate `external_confirmed_black_hole_anchor`, `frontier_high_z_candidate`,
`frontier_red_high_z_comparison`, `line_strong_comparison`, and
`comparison_or_low_evidence`.

## MSA 10025 Evidence

Files:

```text
data/derived/top_candidate_image_cutouts/msa_010025_rgb_f444w_f356w_f277w.png
data/derived/candidate_line_complex_fits/msa_010025_hbeta_oiii_complex_fit.png
data/derived/two_epoch_light_changes/msa_010025_two_epoch_flux.png
data/derived/light_wave_structure/msa_010025_light_wave_structure.png
data/index/candidate_line_complex_fits.csv
data/index/two_epoch_light_changes.csv
data/index/light_wave_structure.csv
```

Current measurements:

```text
z_spec: 7.882
F444W/F277W center-flux ratio: ~2.76
quick line-window SNR near [O III]5007: ~25.8
continuum-only chi2: ~1178.45
H-beta/[O III] line-complex chi2: ~463.22
delta chi2 vs continuum-only: ~715.24
fitted [O III]5007 center: ~4.448701 um
two-epoch image baseline: 2022-10-20 to 2022-12-06, ~46.86 observed days
rest-frame two-epoch baseline: ~5.28 days
two-epoch variability result: consistent with no change in F277W, F356W, F444W
```

Scientific read:

MSA 10025 is a high-priority early-universe emission-line source with red,
compact infrared morphology. That is consistent with the broad search direction
for early accretion/AGN-like systems, but it is not sufficient by itself to call
it a black hole.

The "light wave" evidence is wavelength-domain structure, not time oscillation.
After continuum removal, MSA 10025 shows two strong residual peaks, dominated by
the [O III] region around rest-frame 0.50 microns. The residual periodogram does
not show a convincing broad repeating oscillation. In plain terms: the signal
we see is energetic gas emitting at specific wavelengths.

## MSA 110003 Evidence

Files:

```text
data/derived/top_candidate_image_cutouts/msa_110003_rgb_f444w_f356w_f277w.png
data/derived/candidate_line_complex_fits/msa_110003_hbeta_oiii_complex_fit.png
data/derived/two_epoch_light_changes/msa_110003_two_epoch_flux.png
data/derived/light_wave_structure/msa_110003_light_wave_structure.png
```

Current measurements:

```text
z_spec: 5.663
F444W/F277W center-flux ratio: ~2.35
quick line-window SNR near [O III]5007: ~46.0
line-complex delta chi2 vs continuum-only: ~3962.26
two-epoch image baseline: 2022-10-20 to 2022-12-06, ~46.86 observed days
rest-frame two-epoch baseline: ~7.03 days
two-epoch variability result: possible moderate F356W fade, ~-3.8 sigma
```

Scientific read:

MSA 110003 is a stronger line-emission object than MSA 10025, but it is at a
lower redshift. It is valuable as a calibration and comparison target for
learning what compact red, line-strong systems look like in this Abell 2744
dataset.

The possible F356W change is not enough to claim variability yet. It should be
treated as a flag for repeat measurement with PSF-matched image subtraction,
aperture-size sensitivity tests, and neighboring-source contamination checks.

## Two-Epoch Time-Lapse Result

The local data contains two JWST/NIRCam epochs:

```text
Epoch 1: 2022-10-20, observation jw02756-o003
Epoch 2: 2022-12-06, observation jw02756-o002
Observed separation: ~46.86 days
Filters: F277W, F356W, F444W
```

`scripts/measure_two_epoch_variability.py` uses `photutils` aperture photometry
with a local annular background estimate. It wrote:

```text
data/index/two_epoch_aperture_measurements.csv
data/index/two_epoch_light_changes.csv
data/derived/two_epoch_light_changes/
```

Current read:

- MSA 10025 is consistent with no two-epoch image variability.
- MSA 110003 has a possible moderate F356W fade, but this is not yet robust.
- Most measured targets are consistent with no change at this crude aperture
  stage.

Astrometric validation was added:

```text
script: scripts/validate_epoch_astrometry.py
table: data/index/epoch_astrometry_validation.csv
plots: data/derived/epoch_astrometry_validation/
```

For MSA 10025, MSA 110003, and MSA 100004, the two epochs are measuring the same
catalog-coordinate source in all three filters according to the current
centroid-offset check. Some lower-redshift comparison sources show possible
centroid mismatch or contamination and should be treated carefully.

Variability sensitivity testing was added:

```text
script: scripts/validate_two_epoch_variability.py
table: data/index/variability_sensitivity.csv
summary: data/index/variability_sensitivity_summary.csv
plots: data/derived/variability_validation/
```

MSA 110003's F356W fade is aperture-sensitive: median late-minus-early SNR is
about -2.66 across tested settings, ranging from about -5.00 to -0.28. That is
interesting, but not robust enough to call real variability yet.

## What This Means For The Bigger Hypothesis

The data is starting to separate into a usable phase-space:

- published black-hole anchor: Abell2744-QSO1a,
- frontier high-z candidate: MSA 10025,
- high-z line-strong calibrator: MSA 110003,
- lower-z strong emission-line comparison sources: MSA 301, 90012, 307,
- red high-z but weak-line comparison source: MSA 100004.

This is the right structure for an AI model. We should not train a model to
"find black holes" directly yet. We should train it to map a multi-observatory
phase space:

```text
redshift
compactness
infrared color
emission-line strength
line ratios
velocity/width proxies
lensing-field context
X-ray/time-domain matches or limits
```

Black-hole likelihood can then be inferred as one label or latent axis inside
that phase space.

## Next Scientific Steps

1. Finish the UHZ1 multi-observatory reproduction: match the local JWST cutout
   aperture to the published photometry and add Chandra/X-ray product or upper
   limit context.
2. Add a physically better line model: PRISM line-spread function,
   non-negative amplitudes, line-ratio priors, and local contamination checks.
3. Compute morphology metrics from the cutouts: half-light proxy,
   concentration, neighbor density, and color gradient.
4. Search for public Abell 2744 HLSP mosaics that cover the remaining candidates
   still missing full RGB image coverage.
5. Replace the hanging broad HEASARC query with a resumable X-ray lookup that
   writes per-candidate results as it goes.
6. Cross-match the frontier table with deeper X-ray exposure maps or upper
   limits, not just catalog detections.
7. Add at least one outside field, such as JADES or CEERS, so the model does
   not merely learn Abell 2744-specific selection effects.

## WIDE Data Expansion

The search has now added an outside-field JWST/NIRSpec comparison lane from
the NIRSpec Wide GTO Survey HLSP.

Local products:

```text
HLSP index: data/index/jwst_hlsp_index.csv
WIDE scored manifest: data/manifests/wide_hlsp_products.csv
WIDE all-scored manifest: data/manifests/wide_hlsp_products_all_scored.csv
download manifest: data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv
spectrum scan: data/index/wide_spectra_pilot_scan.csv
unique-target summary: data/index/wide_spectra_pilot_unique_targets.csv
plots: data/derived/wide_spectra_pilot_scan/
```

The current WIDE pilot contains:

```text
downloaded spectra: 250
unique targets: 125
strong-line-control-high-priority targets: 20
strong-line-control targets: 14
single-line-or-check targets: 20
red-continuum-control targets: 1
baseline-comparison targets: 70
```

Top unique WIDE strong-line controls:

```text
aegis-2017003839  max SNR ~67.78  peaks>4sigma: 9
aegis-2017004369  max SNR ~64.61  peaks>4sigma: 14
aegis-2017000687  max SNR ~58.44  peaks>4sigma: 10
aegis-2017002457  max SNR ~48.34  peaks>4sigma: 9
aegis-2017001355  max SNR ~46.04  peaks>4sigma: 6
```

Interpretation: WIDE is not a new black-hole discovery lane yet. It is a
valuable outside-field control sample for strong emission lines, spectral
residual structure, and false-positive behavior. The next step is to attach
redshifts/catalog properties to these WIDE spectra before adding them to the
black-hole tension table.

## JADES Spectral Pilot

JADES now has a partial, compact pilot download. The MAST product query found
15,089 JADES observations and 34,154 products, then selected 600 compact
NIRSpec/PRISM x1d spectra totaling about 14.8 MB. A first interrupted download
landed 242 spectra and wrote a resumable manifest.

Local products:

```text
JADES scored manifest: data/manifests/jades_hlsp_products_spectra_catalogs.csv
download manifest: data/raw/jades-spectra-pilot/downloaded_jades_spectra_pilot.csv
spectrum scan: data/index/jades_spectra_pilot_scan.csv
unique-target summary: data/index/jades_spectra_pilot_unique_targets.csv
plots: data/derived/jades_spectra_pilot_scan/
```

The current partial JADES pilot contains:

```text
downloaded spectra: 242
unique targets: 242
strong-line-control-high-priority targets: 47
strong-line-control targets: 56
baseline-comparison targets: 139
```

Top unique JADES strong-line controls:

```text
goods-n-mediumhst-00001165  max SNR ~90.19  peaks>4sigma: 8
goods-n-mediumhst-00001940  max SNR ~87.37  peaks>4sigma: 14
goods-n-mediumhst-00003008  max SNR ~76.39  peaks>4sigma: 9
goods-n-mediumhst-00000896  max SNR ~71.19  peaks>4sigma: 10
goods-n-mediumhst-00001048  max SNR ~70.96  peaks>4sigma: 9
```

Interpretation: JADES is now confirmed as a usable source of compact spectra.
Like WIDE, it should first be used to calibrate emission-line and residual
false positives. It becomes much more powerful once we attach JADES redshift,
photometry, and emission-line catalog columns.

## JADES Redshift/Line Context

The GOODS-N JADES prism line-flux catalog has been downloaded directly from
the STScI JADES HLSP page. STScI notes that JADES catalogs are direct-download
files, and that the spectroscopic catalogs provide target information,
redshifts, and line fluxes.

Local products:

```text
direct catalog manifest: data/manifests/jades_direct_catalog_downloads.csv
line catalog: data/raw/jades-catalogs/hlsp_jades_jwst_nirspec_goods-n_prism-line-fluxes_v1.1_catalog.fits
join script: scripts/join_jades_catalog_context.py
joined table: data/index/jades_spectra_catalog_context.csv
X-ray loose crossmatch: data/index/jades_frontier_xray_crossmatch.csv
X-ray strict crossmatch: data/index/jades_frontier_xray_crossmatch_r3arcsec.csv
```

The local join matched all 242 downloaded JADES spectra to catalog redshift and
line-flux rows.

Current JADES pilot catalog counts:

```text
catalog-matched spectra: 242 / 242
z >= 5: 42
z >= 6: 21
z >= 7: 8
z >= 8: 2
z >= 10: 1
```

The strongest current JADES high-redshift/high-ionization follow-up rows are:

```text
goods-n-mediumhst-00003991  z=10.606  best line Ne3_3869 SNR~19.28
goods-n-mediumhst-00001899  z=8.279   best line O3_5007 SNR~70.84
goods-n-mediumhst-00001129  z=7.087   best line O3_5007 SNR~63.63
```

External literature context: the z~10.6 source corresponds to the known
GN-z11/JADES-GN 3991 lane, where JWST/NIRSpec work has discussed strong
high-ionization line behavior and notes that an AGN contribution cannot be
conclusively ruled out. Treat this as an externally known frontier object, not
a new local discovery.

X-ray context:

```text
10 arcsec HEASARC crossmatch: loose nearby X-ray catalog rows exist for some
targets, but separations are mostly too large for confident association.
3 arcsec HEASARC crossmatch: 0 matches for the eight z>=7 JADES targets plus
one high-ionization control.
```

Interpretation: the JADES catalog join gives us a strong outside-field
frontier/control sample. It does not yet give a new black-hole detection. The
best use is to test whether Abell 2744/UHZ1-like residual and phase-cycle
features survive comparison against known high-redshift JADES line emitters.

## JADES Photometric Frontier Scan

The GOODS-N JADES photometry catalog has now been joined to the downloaded
spectra and scanned independently for high-photo-z frontier leads.

Local products:

```text
photometry join script: scripts/join_jades_photometry_context.py
photometry rank script: scripts/rank_jades_photometric_frontier.py
spectra+photometry table: data/index/jades_spectra_photometry_context.csv
photometric frontier table: data/index/jades_photometric_frontier_candidates.csv
plots: data/derived/jades_photometry_context/
plots: data/derived/jades_photometric_frontier/
```

JADES spectra with photometry:

```text
photometry matches: 233 / 242 spectra
z >= 7 spectra with photometry: 8
spec/photo-z supported frontier rows: 7
```

Best spectroscopic frontier anchor after the photometry join:

```text
goods-n-mediumhst-00003991 / JADES NIRCam 1005591
z_spec: 10.606
EAZY photo-z: 10.27
normalized spec/photo-z delta: 0.0289505
red/blue stack ratio: 35.8245
high-ionization line SNR max: 19.2824
```

The full GOODS-N photometry ranking produced:

```text
photo-z window: 7 <= z <= 15
candidate rows passing filters: 1689
ranked output rows: 500
already-downloaded spectra in top 500: 5
```

The first strict X-ray proximity flag from this photometric-only list was:

```text
JADES NIRCam ID: 1175619
EAZY photo-z: 14.82
red/blue stack ratio: 6.52136
nearest 2CXO separation: 2.947 arcsec
```

Follow-up imaging was downloaded and checked:

```text
manifest: data/manifests/jades_1175619_products.csv
downloaded images: data/raw/jades-1175619-nircam/
cutouts: data/derived/jades_1175619_cutouts/
note: docs/jades_1175619_candidate_note.md
```

Interpretation: `1175619` should not be promoted as an X-ray counterpart. The
X-ray catalog positions are visibly offset toward a brighter neighboring
source in the local RGB cutout. This is a useful false-positive control and a
reminder that image-level overlays are required before treating strict-radius
catalog matches as black-hole evidence.

The image-sanity survivors were then joined back to the JADES prism line-flux
catalog:

```text
script: scripts/join_jades_image_sanity_line_catalog.py
table: data/index/jades_image_sanity_line_context.csv
image-sanity rows: 120
spectroscopic line-catalog matches: 3
```

The useful promotion from this pass is:

```text
JADES NIRCam ID: 1074111
JADES NIRSpec ID: 74111
JADES spectroscopic redshift: 8.60253
z_spec flag: C
image status: image-survives-basic-check
strict 3 arcsec X-ray matches: 0
```

MAST products for NIRSpec ID 74111 were downloaded and scanned:

```text
manifest: data/manifests/jades_1074111_spectra_products.csv
downloaded spectra: data/raw/jades-1074111-spectra/
scan table: data/index/jades_1074111_spectrum_scan.csv
plots: data/derived/jades_1074111_spectrum_scan/
note: docs/jades_1074111_followup_note.md
```

Current spectral read for `1074111`:

```text
max residual SNR: 4.65 in G235M
PRISM max residual SNR: 2.85
scan label: comparison-spectrum
```

Interpretation: `1074111` is promoted from photometric-only lead to clean
spectroscopic high-z follow-up/control. It is not promoted as a black-hole or
accretion candidate because the checked spectra and strict X-ray pass do not
provide accretion evidence.

## Theory-Pressure Ranking

The end goal is to hunt for observational pressure on the missing bridge
between gravity, quantum behavior, black holes, spacetime, and early-universe
structure. A dedicated ranking layer now keeps that goal visible without
over-promoting weak leads.

Local products:

```text
script: scripts/build_theory_pressure_table.py
table: data/index/theory_pressure_targets.csv
plots: data/derived/theory_pressure/
```

Current top verified or semi-verified pressure points:

```text
goods-n-mediumhst-00003991  score~4.00  spectroscopic z>10, high-ionization, photo-z supported
UHZ1                        score~2.75  external high-z black-hole-candidate anchor
goods-n-mediumhst-00001899  score~2.73  z~8.28, high-ionization, photo-z supported
MSA 110003                  score~2.44  strong-line / structured-spectrum comparison object
JADES 1074111               score~2.43  clean z~8.6 spectroscopic high-z control
MSA 10025                   score~2.16  local JWST-only early-universe tension object
```

Photometric-only JADES leads are deliberately verification-discounted until
they gain spectra or cleaner external evidence. The best current photometric
targets to pursue for spectra are:

```text
JADES 1098726
JADES 1075414
JADES 1179419
JADES 1052701
JADES 1036731
```

Interpretation: this is not a quantum-gravity claim. It is the current compass:
prioritize systems where early redshift, compactness, high-ionization,
X-ray/accretion evidence, and image sanity checks point in the same direction.

## UHZ1 Local Anchor Update

UHZ1 has now been added as a local external black-hole-candidate anchor using
the JWST/NIRSpec confirmation-paper coordinate:

```text
RA: 3.56707080 deg
Dec: -30.37786060 deg
z: 10.073
```

Local products:

```text
manifest: data/manifests/uhz1_program2561_products.csv
spectrum pilot: data/raw/uhz1-program2561/
NIRCam images: data/raw/uhz1-program2561-nircam/
line scan: data/index/uhz1_line_scan.csv
photometry: data/index/uhz1_nircam_photometry_1p5arcsec.csv
cutouts: data/derived/uhz1_cutouts_1p5arcsec/
```

The MAST query found 46 JWST Program 2561 observations within 10 arcsec of
UHZ1. A partial/resumable product manifest currently records 30 observation IDs
and 23,180 scored product rows. The useful downloaded subset is:

```text
NIRSpec/PRISM source-specific s000036792 x1d and s2d products
NIRCam F277W, F356W, F410M, F444W i2d mosaics
```

First-pass spectral scan result:

```text
spectrum range: 0.601-5.301 um
strongest checked rest-frame line-window peaks:
H_delta expected 4.542 um, peak SNR ~3.31
Ne_III_3869 expected 4.284 um, peak SNR ~2.67
O_II_3727 expected 4.127 um, peak SNR ~1.52
```

Interpretation: this agrees with the published caution that the JWST
rest-UV/optical spectrum mainly confirms the high-redshift galaxy and does not
by itself show an obvious AGN signature. The black-hole interpretation is
external/multi-observatory: Chandra X-ray luminosity, heavy obscuration, and the
high inferred black-hole-to-stellar-mass ratio.

First-pass NIRCam aperture result at the exact UHZ1 coordinate:

```text
F277W aperture SNR ~19.9
F356W aperture SNR ~22.3
F410M aperture SNR ~19.3
F444W aperture SNR ~22.8
F444W/F277W background-subtracted aperture ratio ~1.01
```

This simple aperture measurement detects a faint central source in all four
long/red filters, but it does not show a large monotonic F444W excess. Treat it
as a reproducibility hook, not a final photometric measurement.

## UHZ1 Chandra Local Stack Update

Public Chandra products for the UHZ1/Abell 2744 field were downloaded from the
HEASARC mirror:

```text
observation index: data/index/uhz1_chandra_observations.csv
download script: scripts/download_chandra_evt2_pilot.py
all-observation manifest: data/manifests/chandra_uhz1_evt2_all.csv
raw products: data/raw/chandra-uhz1-all/
downloaded products: 104 observations, 208 evt2/count-image files, 245 MB
nominal listed exposure: 2.23 Ms
evt2 exposure measured locally: 2.20 Ms
```

Simple same-coordinate aperture counts at the exact JWST/NIRSpec UHZ1 position
produce only a weak stacked excess. With a 2 arcsec source aperture and a 6-20
arcsec local background annulus:

```text
soft 0.5-2 keV: source=147, scaled background=120.5, net=26.5, simple SNR=1.62
hard 2-7 keV: source=164, scaled background=144.5, net=19.5, simple SNR=1.11
full 0.5-7 keV: source=311, scaled background=265.0, net=46.0, simple SNR=1.92
```

An offset scan over +/-3 arcsec finds a modest nearby maximum:

```text
full 0.5-7 keV best: dx=-0.5 arcsec, dy=+0.5 arcsec, net=57.0, simple SNR=2.36
hard 2-7 keV best: dx=+0.5 arcsec, dy=+2.0 arcsec, net=45.0, simple SNR=2.50
scan table: data/index/uhz1_chandra_offset_scan.csv
plots: data/derived/uhz1_chandra_offset_scan/
```

Interpretation: the local Chandra quick look is not a formal reproduction of
the published UHZ1 X-ray detection. It does, however, establish a verifiable
public-data trail and a weak nearby stacked X-ray excess worth reducing
properly. The next upgrade must use Chandra exposure maps, PSF/aperture
corrections, astrometric registration to JWST sources, and Poisson/background
statistics with trial-factor accounting.

An empirical local-control aperture check was added after the offset scan:

```text
script: scripts/compare_uhz1_chandra_local_background.py
positions: UHZ1 plus 72 coarse local controls, repeated in three bands
output: data/index/uhz1_chandra_local_control_positions.csv
summary: data/index/uhz1_chandra_local_control_summary.csv
```

Using the same 2 arcsec aperture and 6-20 arcsec annulus, UHZ1 ranks as
unusual but not unique:

```text
full 0.5-7 keV: target SNR=1.92, control p95=1.73, empirical p~0.041
soft 0.5-2 keV: target SNR=1.62, control p95=1.38, empirical p~0.055
hard 2-7 keV: target SNR=1.11, control p95=1.55, empirical p~0.137
```

Several nearby control apertures are stronger than UHZ1, so the next reduction
must mask known X-ray sources and account for non-uniform cluster/background
structure. This preserves the working lead but prevents overclaiming it.

## Equation And Phase-Cycle Update

The project now has a first equation-side scoring layer and phase-cycle feature
table:

```text
equation notes: docs/equation_workbench.md
tension script: scripts/build_black_hole_tension_table.py
tension table: data/index/black_hole_tension_scores.csv
phase script: scripts/build_phase_cycle_features.py
phase table: data/index/phase_cycle_features.csv
phase plots: data/derived/phase_cycle_features/
```

The first black-hole tension score ranks multi-observable disagreement with
ordinary galaxy behavior. Top current scores:

```text
MSA 10025: 53.80
UHZ1: 53.17
MSA 110003: 50.42
```

The phase-cycle table separates these into different physical hypotheses:

```text
UHZ1: anchored-early-accretion-candidate
MSA 10025: frontier-compact-line-emitter
MSA 110003: line-dominated-feedback-proxy
```

Interpretation: MSA 10025 is not promoted to a black-hole claim. It is the
strongest local JWST-only pressure point for the unknown-equation search, while
UHZ1 remains the stronger externally anchored black-hole-candidate lane.

A first competing-explanation fit was added:

```text
script: scripts/fit_candidate_physical_states.py
table: data/index/candidate_physical_state_fits.csv
plots: data/derived/candidate_physical_state_fits/
```

Current top-object model comparison:

```text
UHZ1: best_explanation=externally_anchored_black_hole
MSA 10025: best_explanation=dusty_compact_growth
MSA 110003: best_explanation=feedback_line_dominated
```

Interpretation: this is a useful brake on overclaiming. MSA 10025 has high
multi-observable tension, but the current transparent templates fit it better
as dusty compact growth than as accreting black-hole activity. It remains a
priority target because a future X-ray, broad-line, or robust variability
signal would change that comparison.

## Performance Update

The project now has a documented fast-hunt workflow:

```text
docs/performance_plan.md
```

Local FITS-heavy scripts can run broad no-plot passes with 32 workers:

```text
scripts/batch_jades_image_sanity.py --workers 32 --no-plots
scripts/scan_wide_spectra_pilot.py --workers 32 --plot-top 0
scripts/analyze_light_wave_structure.py --workers 32 --no-plots
```

Network-bound scripts now support conservative parallelism:

```text
scripts/download_hlsp_manifest.py --workers 4
scripts/crossmatch_jades_xray.py --workers 4
```

Test runs on 2026-09-13 verified that the parallel download manifest mode,
parallel no-plot light-wave mode, parallel no-plot image sanity mode, and a
small parallel HEASARC crossmatch complete successfully. This improves search
throughput without changing the evidentiary bar: candidates still need local
file provenance, positional consistency, spectrum/image checks, and
cross-observatory support before they can be promoted.

## Retention Ledger Update

The project now tracks disposable raw data separately from durable evidence:

```text
script: scripts/build_retention_ledger.py
plan: docs/retention_plan.md
ledger: data/retention/retention_ledger.csv
```

The ledger records local path, file size, source URI, resumable redownload
command, local handling status, handling records, and a keep/review/reclaim
recommendation. The first run produced 810 rows and identified about 868 MB of
reviewable reclaim candidates, mostly the JADES 1175619 NIRCam images whose
candidate lane is already documented as neighbor-contaminated rather than a
clean black-hole lead.

Policy: delete raw FITS data only after its ledger row records how to
redownload it and which local CSV/doc/derived outputs handled it. Keep
manifests, scripts, docs, derived CSVs, and active science anchors.

## JADES 00000772 Follow-Up Lead

The expanded parallel JADES spectrum/X-ray sweep found one strict 3 arcsec
HEASARC X-ray association:

```text
target: goods-n-mediumhst-00000772
z_spec: 3.8476, flag A
JWST spectrum: strong multi-peak PRISM source
best line: H-alpha, SNR 71.745
X-ray match: 1BMC 123622.8+621423
separation: 0.431 arcsec
```

This is documented in `docs/jades_00000772_xray_line_lead.md`. It is a
follow-up lead, not a discovery claim, because the match currently appears in
the broad HEASARC `xray` lane while CSC/CXO-GSG show no match and XMMSSC
returned a query error in the local run. The next task is to identify the exact
origin catalog and positional uncertainty for the X-ray source.

## Strategy Adaptation

The active search strategy has shifted from collecting strong-line objects to
ranking explanation instability. The new operating note is:

```text
docs/strategy_adaptation_2026_09_13.md
```

The current bridge-pressure queue is:

```text
data/index/bridge_pressure_candidates.csv
```

This reflects the current frontier literature: compact red JWST sources can be
AGN, extreme star-forming systems, dense-gas black-hole envelopes, or mixed
central-engine/host systems; X-ray weakness is informative but not decisive.
Therefore candidates are now promoted when they combine verifiable data with
model ambiguity, not merely high line SNR.

After adding the 2D trace evidence, the active top of this queue is:

```text
MSA 10025  score=4.85  z=7.882   local JWST target with 2D H-beta/[O III] trace support
UHZ1       score=4.79  z=10.073  external high-redshift black-hole-candidate anchor
MSA 100001 score=3.34  z=7.8756  high-redshift comparison target
MSA 110003 score=3.16  z=5.663   strong-line structured-spectrum comparison target
MSA 202    score=3.14  z=9.793   high-redshift frontier-red comparison target
MSA 100004 score=3.10  z=7.884   demoted/control target after 2D trace falsification
```

This ranking is an observing-analysis queue, not a discovery claim. It says
where the next local computation should spend effort.

## Mercury Benchmark

The project now includes a classical residual benchmark:

```text
script: scripts/mercury_precession_benchmark.py
note: docs/mercury_benchmark.md
table: data/index/mercury_precession_benchmark.csv
plot: data/derived/mercury_precession_benchmark/mercury_residual.png
```

Purpose: verify that the project can reproduce the known pattern that made
general relativity compelling: a small, stable residual in Mercury's perihelion
precession. The benchmark computes the standard GR precession term and compares
it with the famous approximate anomalous residual of 43 arcsec/century.

The same residual logic is now applied to candidate physical-state fits:

```text
script: scripts/build_mercury_style_residuals.py
table: data/index/mercury_style_bridge_residuals.csv
plot: data/derived/mercury_style_bridge_residuals/mercury_style_residual_ranking.png
```

## MSA 10025 vs MSA 100004 Falsification Check

The first Mercury-style rawer-data test compared MSA 10025 and MSA 100004 with
downloaded x1d/s2d/cal/crf products from proposal 2756:

```text
note: docs/msa10025_vs_msa100004_residual_check.md
script: scripts/check_2d_spectrum_trace.py
summary: data/index/spectrum_2d_trace_evidence.csv
```

Result:

```text
MSA 10025:  H-beta/[O III] 2D trace supported; max 2D line SNR 17.49
MSA 100004: expected H-beta/[O III] 2D trace not supported; max 2D line SNR -6.04
```

Interpretation: MSA 100004 is demoted from bridge lead to high-redshift
red/compact control. MSA 10025 remains the strongest local bridge-pressure
target because its spectral evidence survives the 2D trace check.

The main bridge-pressure table now carries `trace_read`,
`n_2d_lines_supported`, and `max_line_snr_2d` columns so this falsification
evidence travels with each candidate row.

## MSA 10025 Broad/Narrow Line Check

The next model layer tested whether MSA 10025 needs a broad H-beta component:

```text
note: docs/msa10025_broad_narrow_line_model.md
script: scripts/fit_broad_narrow_line_models.py
table: data/index/broad_narrow_line_model_comparison.csv
plots: data/derived/broad_narrow_line_models/
```

Current result:

```text
MSA 10025:  narrow-model-sufficient; [O III]5007 / H-beta ~ 8.43
MSA 100004: no-broad-component-preferred
```

Interpretation: MSA 10025 is still the best local bridge-pressure target, but
the first broad-line AGN branch is not supported. The next branch should focus
on narrow high-ionization/dense-gas/shock/obscured-accretion explanations.

## Wide Narrow-Line Diagnostic Hunt

The broad/narrow fitter was expanded to a 28-target local spectrum pass with 32
workers:

```text
note: docs/narrow_line_diagnostic_hunt.md
target list: data/index/broad_narrow_target_list.csv
wide broad/narrow table: data/index/broad_narrow_line_model_comparison_wide.csv
wide diagnostic table: data/index/narrow_line_diagnostics_wide.csv
plot: data/derived/narrow_line_diagnostics/narrow_line_pressure_wide.png
```

Current two-lane result:

```text
MSA 10025: high-redshift extreme narrow-line / weak-X-ray pressure target
MSA 301:   lower-redshift broad-H-beta calibration lead
MSA 100004: same-redshift control, demoted by 2D trace falsification
```

MSA 301 was verified with downloaded s2d/cal/crf products:

```text
manifest: data/raw/msa301-spectrum-products/downloaded_msa301_products.csv
2D check: data/index/msa301_2d_trace_check.csv
plot: data/derived/msa301_2d_trace_check/msa301_s2d_trace.png
```

Its H-beta/[O III] complex is 2D-supported, so it is useful for calibration,
but it remains a lower-redshift comparison object rather than the main
early-universe bridge lead.

## Physical Line Classifier And Mercury Sandbox

The first broader physical line classifier has been run:

```text
note: docs/physical_line_classifier_and_mercury_sandbox.md
script: scripts/build_physical_line_classifier.py
table: data/index/physical_line_classifier.csv
plot: data/derived/physical_line_classifier/line_ratio_diagnostics.png
```

Current MSA 10025 result:

```text
physical lane: extreme_ionization_parameter_candidate
O32 = ([O III]4959 + [O III]5007) / [O II]3727 ~= 45.47
R23 = oxygen / H-beta ~= 25.66
[O III]5007 / H-beta model ratio ~= 8.43
[O III]5007 / [O III]4959 model ratio ~= 3.06
```

This sharpens the target: MSA 10025 is not currently a broad-line black-hole
claim. It is a high-redshift extreme narrow-line/ionization-pressure target.

The Mercury equation side now has two local sandboxes:

```text
script: scripts/mercury_equation_sandbox.py
table: data/index/mercury_equation_sandbox.csv
plot: data/derived/mercury_equation_sandbox/equation_guess_scalings.png

script: scripts/mercury_hidden_variable_search.py
table: data/index/mercury_hidden_variable_search.csv
plot: data/derived/mercury_hidden_variable_search/top_hidden_variable_scalings.png
```

The hidden-variable search fits candidate correction terms to Mercury and tests
them on Venus/Earth/Mars. The winning term is the GR-like scaling:

```text
per-orbit correction proportional to (GM / a c^2) * 1/(1 - e^2)
```

This is the methodological bridge for the JWST work: fit the target, then
punish candidate explanations against nearby controls.

## MSA 10025 Physical Lane Comparison

The first crude physical lane comparison for MSA 10025 has been run:

```text
note: docs/msa10025_physical_lane_comparison.md
script: scripts/compare_msa10025_physical_lanes.py
table: data/index/msa10025_physical_lane_comparison.csv
plot: data/derived/msa10025_physical_lane_comparison/lane_weights.png
```

Crude relative weights:

```text
dense_gas_extreme_emitter                  0.427
obscured_weak_xray_accretion               0.281
low_metallicity_high_ionization_starburst  0.224
shock_feedback_enhanced                    0.068
ordinary_star_forming_hii                  ~0
```

Current read: ordinary metal-enriched star formation is strongly disfavored by
the crude ratios. The surviving lanes are dense high-ionization gas,
obscured/weak-X-ray accretion, and low-metallicity high-ionization starburst.

The O II/O32 stress test has also been run:

```text
note: docs/msa10025_oii_o32_stress_test.md
script: scripts/stress_test_msa10025_oii_o32.py
table: data/index/msa10025_oii_o32_stress_test.csv
plot: data/derived/msa10025_oii_o32_stress_test/o32_robustness.png
```

Result:

```text
48 / 52 window-and-threshold settings keep O32 extreme or lower-limit extreme.
```

Interpretation: the exact O32 value should not be over-read, but the qualitative
claim survives: [O III] is robustly strong, [O II] is weak, and MSA 10025 stays
in the extreme-ionization lane.

## MSA 10025 2D Line-Contrast Check

A stricter 2D line test has now been added:

```text
note: docs/msa10025_diagnostic_2d_line_contrast.md
script: scripts/check_2d_line_contrast.py
MSA 10025 table: data/index/msa10025_diagnostic_2d_line_contrast.csv
MSA 100004 control table: data/index/msa100004_diagnostic_2d_line_contrast.csv
```

This test compares each expected line window to nearby local sidebands on the
extracted 2D source trace. It is stricter than asking whether flux merely exists
at the expected trace position.

Current result:

```text
MSA 10025:
  [O III]4959 contrast SNR ~= 7.68
  [O III]5007 contrast SNR ~= 8.24
  O II contrast SNR ~= 1.66
  UV diagnostic lines weak under local-contrast testing

MSA 100004 same-redshift control:
  [O III]4959 contrast SNR ~= -0.28
  [O III]5007 contrast SNR ~= -0.15
```

Interpretation: MSA 10025 keeps a specific oxygen-line signal under the stricter
2D test, while the same-redshift control does not. This strengthens the
extreme-ionization narrow-line lead, but it does not make MSA 10025 a confirmed
black hole or new-physics discovery.

## Local 2D Contrast Sample

The stricter 2D contrast scorer has now been run across every local downloaded
`s2d` spectrum with a known redshift:

```text
note: docs/local_2d_line_contrast_sample.md
script: scripts/build_2d_line_contrast_sample.py
line table: data/index/2d_line_contrast_sample_lines.csv
summary table: data/index/2d_line_contrast_sample_summary.csv
plot: data/derived/2d_line_contrast_sample/oiii5007_contrast.png
```

Result:

```text
MSA 301        z=3.990    [O III]5007 SNR ~= 9.70  [O II] SNR ~= 1.60  strong-oiii-weak-oii
MSA 10025      z=7.882    [O III]5007 SNR ~= 8.24  [O II] SNR ~= 1.66  strong-oiii-weak-oii
JADES 1074111  z=8.60253  [O III]5007 SNR ~= 2.22  [O II] SNR ~= 0.28  not supported
MSA 100004     z=7.884    [O III]5007 SNR ~= -0.15 [O II] SNR ~= -0.90 not supported
UHZ1           z=10.073   [O III] outside local wavelength coverage
```

Interpretation: MSA 10025 is still special in the high-redshift local 2D sample.
MSA 301 provides a lower-redshift calibration version of the oxygen signature.
The current sample is small, so this is a target-selection result rather than a
population result.

## Community Tensions And Hubble Data

The project now has a local ledger of community-level pressure points:

```text
note: docs/community_tension_targets.md
Hubble fetch plan: docs/hubble_data_fetch_plan.md
script: scripts/build_hubble_tension_table.py
table: data/index/hubble_tension_measurements.csv
plot: data/derived/hubble_tension/h0_measurements.png
```

The compact H0 ledger currently records:

```text
Planck 2018 LCDM:        H0 ~= 67.40 +/- 0.50
SH0ES/JWST-HST summary:  H0 ~= 73.49 +/- 0.93, about 5.77 sigma above Planck
H0LiCOW time delays:     H0 ~= 73.30 +/- 1.75, about 3.24 sigma above Planck
TDCOSMO hierarchical:    H0 ~= 67.40 +/- 3.65
DESI BAO placeholder:    H0 ~= 67.50 +/- 1.00
```

This is a summary ledger, not a replacement for full likelihood analysis. The
next data task is to replace placeholders with primary public tables,
covariances, and chains.

The physical classifier has also been updated with the current LRD/dense-gas
inspiration. MSA 10025 now enters:

```text
dense_cocoon_or_obscured_agn_followup
```

because it combines high redshift, high O32, narrow-line preference, strong 2D
[O III], and weak [O II]. This remains a follow-up classification, not a
black-hole claim.

## WIDE/JADES Oxygen Analog Scout

The search has now expanded beyond the original small local 2D sample:

```text
note: docs/wide_jades_oxygen_scout.md
WIDE downloaded: 400 clear-prism 1D spectra, about 18.7 MB
JADES downloaded: 400 clear-prism 1D spectra, about 9.9 MB
high-z oxygen candidates: data/index/peak_pair_oxygen_candidates_highz.csv
JADES verified candidates: data/index/peak_pair_oxygen_candidates_jades_verified.csv
```

Result:

```text
73 high-z [O III] peak-pair candidates
33 strong-[O III]/weak-[O II] peak-pair candidates
many JADES blind redshifts confirmed against the local JADES catalog context
```

Top catalog-confirmed weak-[O II] JADES analogs:

```text
goods-n-mediumhst-00000721  z_catalog=5.17805
goods-n-mediumhst-00000954  z_catalog=6.75960
goods-n-mediumhst-00001066  z_catalog=6.74716
goods-n-mediumhst-00001899  z_catalog=8.27864
goods-n-mediumhst-00001223  z_catalog=6.59068
```

Interpretation: MSA 10025 now has a comparison population. This increases the
odds of useful science because future claims can be made relative to analogs,
not as one-off pattern matching.
