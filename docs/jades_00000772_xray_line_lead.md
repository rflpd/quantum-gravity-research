# JADES 00000772 X-Ray/Line Lead

Last updated: 2026-09-13.

This is a follow-up lead, not a discovery claim.

## Why It Surfaced

The expanded parallel JADES spectrum/X-ray sweep found one strict 3 arcsec
HEASARC X-ray association in the JADES frontier/high-ionization set:

```text
target: goods-n-mediumhst-00000772
JADES NIRSpec ID: 772
JADES NIRCam ID: 1004829
RA, Dec: 189.09526435, 62.23970347
z_spec: 3.8476
z_spec flag: A
catalog label: high-ionization-control
X-ray match: 1BMC 123622.8+621423
X-ray catalog lane: HEASARC xray
separation: 0.431 arcsec
```

Local evidence rows:

```text
data/index/jades_frontier_xray_crossmatch_r3arcsec.csv
data/index/jades_spectra_catalog_context.csv
data/index/jades_spectra_photometry_context.csv
data/index/jades_spectra_pilot_scan.csv
data/index/jades_spectra_pilot_unique_targets.csv
```

Local raw spectrum:

```text
data/raw/jades-spectra-pilot/hlsp_jades_jwst_nirspec_goods-n-mediumhst-00000772_clear-prism_v1.0_x1d.fits
```

Local spectrum plot:

```text
data/derived/jades_spectra_pilot_scan/hlsp_jades_jwst_nirspec_goods-n-mediumhst-00000772_clear-prism_v1.0_x1d_EXTRACT1D.png
```

## Spectrum Context

The downloaded JADES PRISM x1d spectrum has:

```text
instrument: JWST/NIRSpec
grating/filter: PRISM/CLEAR
proposal: 1181
exposure: 6127.3338 s
date: 2023-02-07
DOI: 10.17909/8tdj-8n28
```

First-pass spectral scan:

```text
max positive SNR: 55.9711 at 2.4276512 um
peaks with SNR > 4: 10
best catalog line: H-alpha
H-alpha SNR: 71.745
H-beta SNR: 16.1601
high-ionization max SNR: 6.42634
read: multi-peak-strong-line-candidate
```

Photometry context:

```text
photo-z: 4.26
photo-z 68% range: 4.091 to 4.265
spec/photo-z normalized delta: 0.085073
FWHM: 0.299644 arcsec
Gini: 0.663556
```

## Caution

This is not currently a black-hole claim.

The strict X-ray match appears only in HEASARC's broad `xray` lane in the local
crossmatch. The same 3 arcsec check records:

```text
CSC: no_match
CXO GSG source catalog: no_match
XMMSSC: query_error
HEASARC xray: match at 0.431 arcsec
```

That makes this a candidate for verification, not promotion. The next step is
to identify the exact origin catalog behind `1BMC 123622.8+621423`, recover its
band/flux/significance fields, and test whether the source is a real accretion
counterpart or a broad-catalog positional coincidence.

## Follow-Up Tests

1. Query the named X-ray source directly and record its origin catalog,
   positional uncertainty, flux band, and detection significance.
2. Crossmatch against Chandra/XMM/NuSTAR catalogs with explicit catalog names
   rather than the generic HEASARC `xray` lane.
3. Inspect local or archive imaging for neighbor contamination at the
   0.431 arcsec offset.
4. Fit expected observed line wavelengths at z=3.8476 and confirm the PRISM
   peaks correspond to a normal galaxy/AGN line family.
5. Add this target to the bridge-pressure table only if the X-ray association
   survives source-catalog verification.

## Current Interpretation

This is a good lead because it combines a secure JADES redshift, strong
multi-line JWST spectrum, compact/structured photometry, and a close X-ray
catalog association. It is not yet a bridge to new physics. It is a concrete
place where ordinary star formation, feedback, and accretion explanations can
be tested against each other with verifiable data.
