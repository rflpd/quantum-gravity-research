# JADES 1175619 Candidate Note

This note records the first photometric-only JADES lead that triggered a
strict X-ray catalog proximity flag.

## Candidate

```text
JADES NIRCam ID: 1175619
RA: 189.213159 deg
Dec: 62.1817925 deg
EAZY photo-z: 14.82
68 percent photo-z interval: 11.326-16.168
red/blue NIRCam stack ratio: 6.52136
F277W/F115W ratio: 8.35899
F444W/F277W ratio: 0.679938
F444W SNR proxy: 5.20039
catalog FWHM: 0.0982164 arcsec
downloaded spectrum: no
```

Local ranking table:

```text
data/index/jades_photometric_frontier_candidates.csv
```

## X-Ray Proximity Check

Strict 3 arcsec HEASARC crossmatch returned catalog rows near this target:

```text
data/index/jades_photometric_frontier_xray_crossmatch_r3arcsec.csv
```

The strongest named match is:

```text
2CXO J123651.2+621051
separation from JADES 1175619: 2.947 arcsec
catalog flux: 1.5350566201547e-15
catalog significance: 6.365177447199493
```

Multiple `xray` rows repeat the same nearby source family at separations of
roughly 2.2-3.0 arcsec.

## Local Image Check

Downloaded JADES/NIRCam Program 1181 images:

```text
data/raw/jades-1175619-nircam/jw01181-o007_t008_nircam_clear-f277w_i2d.fits
data/raw/jades-1175619-nircam/jw01181-o007_t008_nircam_clear-f356w_i2d.fits
data/raw/jades-1175619-nircam/jw01181-o007_t008_nircam_clear-f444w_i2d.fits
```

Cutout products:

```text
data/derived/jades_1175619_cutouts/jades_1175619_rgb_f444w_f356w_f277w_xray_overlay.png
data/derived/jades_1175619_cutouts/jades_1175619_f277w_cutout.png
data/derived/jades_1175619_cutouts/jades_1175619_f356w_cutout.png
data/derived/jades_1175619_cutouts/jades_1175619_f444w_cutout.png
data/index/jades_1175619_nircam_photometry.csv
```

Local aperture check on the image tile:

```text
F277W aperture SNR from annulus:  1.24
F356W aperture SNR from annulus:  0.67
F444W aperture SNR from annulus: -2.43
```

## Interpretation

This is not a black-hole candidate promotion.

The target remains an interesting photometric high-redshift/dropout lead, but
the X-ray catalog positions are visibly offset toward a brighter neighboring
source in the local RGB cutout. The strict 3 arcsec X-ray result is therefore
best interpreted as a nearby-source contamination warning, not a counterpart
detection.

Scientific use:

```text
status: de-prioritize as X-ray counterpart
keep as: photometric frontier/control lead
lesson: strict catalog-radius matches can still be false positives in crowded
        GOODS-N imaging; image-level overlay is required before promotion
```

## Reproducibility

### Raw Frame Retirement (2026-09-25)

Following user authorization to remove completed dead-end search inputs, the
three full-frame NIRCam FITS files listed above were deliberately deleted.
This retires the rejected X-ray-counterpart promotion, not every possible use
of the target or surrounding field. All original plots, photometry, catalog
matches and this interpretation are retained.

`data/retention/jades1175619-retired-v1/retirement.json` records original sizes,
SHA256 hashes, source URIs, restoration commands, successful endpoint HEAD
responses and hashes of preserved evidence. `deletion_events.jsonl` records
each deletion; `completed.json` records completion. These records supersede
the old review-only rows in `data/retention/retention_ledger.csv`, retained as
history rather than silently rewritten.
The exact pre-retirement version of this note is preserved as
`candidate_note_before_retirement.md` alongside the manifest; its hash matches
the original evidence receipt. The retirement integrity test passes, checking
deletion records, retained evidence and numerical FITS checksums.

Three 12-arcsecond numerical FITS cutouts retain all matching two-dimensional
image planes and local WCS. Their pixels were verified equal to the originals
before deletion. Reduced products total2825280bytes versus910154880bytes of
removed full frames. Existing raw-frame scripts require restoration first;
the cutouts do not replace full-field data for unrelated analyses. After
restoration compare SHA256 with the retirement manifest; archive products
could change upstream, so a working URL alone does not guarantee identity.

Scripts used:

```text
scripts/rank_jades_photometric_frontier.py
scripts/crossmatch_jades_xray.py
scripts/query_jades_frontier_products.py
scripts/download_hlsp_manifest.py
scripts/make_jades_1175619_cutout.py
```
