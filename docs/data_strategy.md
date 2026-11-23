# Data Strategy

## Why Metadata First

JWST products can be very large. With about 169 GB free locally, the project
should avoid direct bulk downloads. Metadata and catalog indexes are small and
can identify high-value products before storage is committed.

## Product Priority

Prefer this order for early iterations:

1. Catalogs with redshift, photometry, line flux, or AGN labels.
2. Spectral products for objects with catalog labels.
3. Image cutouts around selected targets.
4. Full mosaics only when needed.
5. Raw or low-level calibrated products only after the pilot is justified.

## Relevance Signals

Rank datasets and products higher when they include:

- AGN, quasar, active-galaxy, or black-hole keywords.
- High-redshift or early-universe keywords.
- Spectroscopy, grism, slitless, emission-line, or NIRSpec products.
- MIRI infrared products that may trace hot dust.
- Lensing or deep-field context.
- Existing published catalogs.
- Manageable file sizes.

## Pilot Budget

Target no more than 20-40 GB for the first real download. Keep at least 100 GB
free if possible because processing FITS files, making cutouts, and training
models can create temporary files.

## Future Cross-Matches

JWST should eventually be combined with time-domain and multi-wavelength data:

- ZTF or Pan-STARRS for variability history.
- Chandra/XMM for X-ray AGN confirmation.
- VLA/LOFAR or other radio catalogs for jets.
- ALMA for gas and dust where available.
- Rubin/LSST when suitable public data are available.

