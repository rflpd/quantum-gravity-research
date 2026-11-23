# First Find: Abell2744-QSO1a

This is the first concrete target found for the black-hole light-cycle study.

## Target

Abell2744-QSO1a is a strongly lensed little red dot behind the galaxy cluster
Abell 2744. NASA describes it as a z = 7.04 source whose light dates from about
700 million years after the Big Bang. Recent JWST/NIRSpec IFU analysis reports
velocity structure consistent with a central black hole of about 50 million
solar masses.

Coordinates used locally:

```text
RA  = 00:14:19.16 = 3.579833333 deg
Dec = -30:24:05.66 = -30.401572222 deg
z   = 7.04
```

Primary public context:

- NASA Science asset page for Abell2744-QSO1a.
  https://science.nasa.gov/asset/webb/little-red-dot-abell2744-qso1a-nircam-image-with-nirspec-ifu-velocity-map/
- NASA Science release, "NASA's Webb Reveals Black Hole That Formed Before Its
  Galaxy", 2026-05-27.
  https://science.nasa.gov/missions/webb/nasas-webb-reveals-black-hole-that-formed-before-its-galaxy/
- Nature/PMC article, "A direct black-hole mass measurement in a little red dot
  at high redshift".
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13215880/

## Why It Matters

This object sits right on the frontier of the project:

- Early universe: z about 7.04.
- Black-hole candidate: direct/dynamical JWST IFU evidence has been reported.
- Little red dot: one of the hot unresolved categories in JWST science.
- Strong lensing: Abell 2744 magnifies and triples the source.
- Light-cycle relevance: line variability and accretion signatures have been
  reported in the literature, making it a strong test case for spectral and
  variability-aware modeling.

## Local Data Downloaded

GLASS-JWST HLSP catalog files:

```text
data/raw/glass-jwst/hlsp_glass-jwst_jwst-hst_multi_abell2744_multiband_v1.0_cat.fits
data/raw/glass-jwst/hlsp_glass-jwst_jwst_nirspec_abell2744_v1_cat.fits
data/raw/glass-jwst/hlsp_glass-jwst_jwst_nirspec_abell2744_v1_spec-template.fits
```

Proposal 5015 QSO1A spectra:

```text
data/raw/qso1a-5015/jw05015-o022_t022_nirspec_g395h-f290lp_x1d.fits
data/raw/qso1a-5015/jw05015-o022_t022_nirspec_prism-clear_x1d.fits
data/raw/qso1a-5015/jw05015-o022_t022_nirspec_g395h-f290lp_s3d.fits
data/raw/qso1a-5015/jw05015-o022_t022_nirspec_prism-clear_s3d.fits
```

## Local Indexes Created

```text
data/index/jwst_hlsp_index.csv
data/manifests/glass_jwst_product_links.csv
data/index/qso1_nearby_glass_rows.csv
data/index/glass_nirspec_highz_candidates.csv
data/index/frontier_proposals_2561_5015_observations.csv
data/index/qso1a_proposal5015_products.csv
data/manifests/qso1a_proposal5015_recommended_products.csv
data/index/qso1a_line_window_scan.csv
```

## Catalog Anchor

Using the NASA QSO1A coordinate, the GLASS multiband catalog contains a source
that aligns extremely closely:

```text
GLASS multiband catalog ID: 5156
Separation from QSO1A coordinate: about 0.02 arcsec
RA:  3.579831 deg
Dec: -30.401568 deg
```

This gives the project a local catalog anchor for QSO1A.

## MAST Observation Anchor

A MAST query around the QSO1A coordinate found JWST proposal 5015 target
`Abell2744-QSO1a` with NIRSpec/IFU products:

```text
Proposal: 5015
Target: Abell2744-QSO1a
Instrument: NIRSPEC/IFU
Filters/gratings: CLEAR;PRISM and F290LP;G395H
Products found locally in index: 768
```

Top recommended products from the manifest:

```text
jw05015-o022_t022_nirspec_g395h-f290lp_s3d.fits   ~154.8 MB
jw05015-o022_t022_nirspec_g395h-f290lp_x1d.fits    ~0.7 MB
jw05015-o022_t022_nirspec_prism-clear_s3d.fits     ~40.5 MB
jw05015-o022_t022_nirspec_prism-clear_x1d.fits     ~0.3 MB
```

The two `x1d` spectra have already been downloaded. The two `s3d` IFU cubes are
small enough to download next if spatial/velocity analysis is needed.

Update: the two `s3d` IFU cubes have now been downloaded.

## First-Pass Line Scan

A cautious line-window scan was run on the two downloaded extracted spectra at
z = 7.04. Output:

```text
data/index/qso1a_line_window_scan.csv
```

Strongest local-window results included:

```text
PRISM H-alpha expected 5.2767 um, peak near 5.2775 um, local SNR ~122.9
G395H H-beta expected 3.9082 um, peak near 3.9264 um, local SNR ~33.0
G395H [O III] 4959 expected 3.9870 um, peak near 3.9796 um, local SNR ~18.6
```

Important caveat: this scan is only a quick local baseline check. It does not
replace continuum modeling, proper line fitting, aperture checks, IFU velocity
analysis, or comparison with the published reduction.

## Next Step

Build a velocity / line-map notebook or script from the downloaded cubes:

```text
jw05015-o022_t022_nirspec_g395h-f290lp_s3d.fits
jw05015-o022_t022_nirspec_prism-clear_s3d.fits
```

Then fit H-beta, [O III], and H-alpha spatially to test whether the local data
reproduce the reported rotating gas structure around the black-hole candidate.

## First IFU Line Maps

Script:

```text
scripts/qso1a_ifu_line_maps.py
```

Output:

```text
data/derived/qso1a_ifu_line_maps/qso1a_ifu_line_summary.csv
data/derived/qso1a_ifu_line_maps/line_flux/
data/derived/qso1a_ifu_line_maps/snr/
data/derived/qso1a_ifu_line_maps/peak/
```

The first pass generated continuum-subtracted line maps and SNR maps for 17
line/cube combinations. Strongest approximate SNR peaks:

```text
PRISM H-alpha:    max SNR ~51.7, peak pixel (25,25)
G395H H-beta:     max SNR ~47.3, peak pixel (16,20)
PRISM [O III]5007 max SNR ~43.0, peak pixel (8,20)
PRISM [O III]4959 max SNR ~35.5, peak pixel (8,20)
```

Important caveat: these are quick-look line maps. The next scientific step is
proper spatially resolved line fitting, velocity-centroid maps, and comparison
with the published analysis.

## First Velocity Maps

Script:

```text
scripts/qso1a_ifu_velocity_maps.py
```

Output:

```text
data/derived/qso1a_ifu_velocity_maps/qso1a_ifu_velocity_summary.csv
data/derived/qso1a_ifu_velocity_maps/velocity_kms/
data/derived/qso1a_ifu_velocity_maps/centroid_um/
```

The first pass generated approximate wavelength-centroid and velocity-centroid
maps. Strongest summary rows:

```text
PRISM H-alpha:     max SNR ~51.7, valid pixels 1513, p10-p90 span ~454 km/s
G395H H-beta:      max SNR ~47.7, valid pixels 566,  p10-p90 span ~657 km/s
PRISM [O III]5007: max SNR ~43.0, valid pixels 260,  p10-p90 span ~2364 km/s
```

Important caveat: these are moment maps, not full velocity fits. The large
[O III] PRISM span likely needs careful line blending, continuum, and
low-resolution-systematics checks.
