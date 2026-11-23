# Data Expansion And Search Plan

## Current State

The project has a real first anchor:

- Target: Abell2744-QSO1a.
- Type: strongly lensed little red dot / high-redshift black-hole candidate.
- Redshift: about z = 7.04.
- Local catalog anchor: GLASS multiband source ID 5156, within about 0.02 arcsec
  of the NASA QSO1A coordinate.
- Local spectra: JWST proposal 5015 NIRSpec/IFU PRISM and G395H extracted
  spectra.

Current local footprint has grown from the first small pilot into a
multi-observatory workspace:

```text
Free disk after UHZ1, Chandra, and WIDE expansion: about 146 GB
```

This still leaves room for careful pilot expansion, but large mosaics should
remain manifest-first and explicitly budgeted.

## Search Goal

Build a multi-observatory candidate finder for unusual space objects and
physical states:

- High-redshift black-hole candidates.
- Little red dots.
- Strongly lensed galaxies and quasars.
- AGN and obscured AGN.
- Variable quasars or AGN.
- Tidal disruption event candidates.
- Extreme emission-line galaxies.
- Early galaxies with unexpectedly mature structure.
- Possible feedback-cycle systems.
- Outliers that do not fit standard galaxy evolution tracks.

## Guiding Rule

Do not download huge images first. Grow in this order:

1. Catalogs.
2. Product metadata.
3. Small extracted spectra.
4. Cutouts or small cubes around selected targets.
5. Full mosaics only when justified.

## Phase 1: Finish The First Target

Status: the two Level 3 IFU cubes for Abell2744-QSO1a have been downloaded.

```text
jw05015-o022_t022_nirspec_prism-clear_s3d.fits
jw05015-o022_t022_nirspec_g395h-f290lp_s3d.fits
```

They have been used to create:

```text
data/derived/qso1a_ifu_line_maps/
data/derived/qso1a_ifu_line_maps/qso1a_ifu_line_summary.csv
```

Questions to test:

- Does H-alpha appear where expected for z = 7.04?
- Do H-beta and [O III] show spatial/velocity structure?
- Is there line broadening or asymmetry consistent with nuclear activity?
- Can we reproduce a rough version of the published velocity-map signal?

Next for this phase: build centroid/velocity maps from H-alpha, H-beta, and
[O III] line fits.

## Phase 2: Expand Within Abell 2744

Use GLASS-JWST, UNCOVER, and proposal 2561/5015 metadata to build an Abell 2744
candidate table.

Candidate ranking features:

- Redshift above 5.
- Compact red source.
- Strong H-alpha, H-beta, [O III], C IV, He II, or Ne V windows.
- Lensing field membership.
- NIRSpec/IFU availability.
- Multiple JWST epochs or repeated observations.
- X-ray/radio/ALMA matches.

Output:

```text
data/index/abell2744_candidate_sources.csv
```

## Phase 3: Add More JWST Frontier Fields

Add fields in this order:

1. GLASS-JWST / Abell 2744.
2. UNCOVER / Abell 2744.
3. JADES GOODS-S and GOODS-N.
4. CEERS / EGS.
5. FRESCO GOODS-S and GOODS-N.
6. CANUCS lensing clusters.
7. SMILES GOODS-S.

For each field, collect:

```text
source_id
ra
dec
redshift
photometry
spectral flags
line detections
catalog class
dataset
available product URIs
recommended next download
```

## Phase 4: Add Other Telescopes

### X-Ray

Use HEASARC/Chandra/XMM/NuSTAR where available.

Purpose:

- Confirm accretion.
- Find obscured AGN.
- Separate black-hole activity from star formation.

### Time Domain

Use ZTF first, then Rubin/LSST when suitable public products are available.

Purpose:

- Find AGN flickering.
- Find quasar variability.
- Search for repeating or quasi-periodic light behavior.
- Identify tidal disruption event-like rise/fade patterns.

### Radio And Millimeter

Use ALMA, VLA, and LOFAR when available.

Purpose:

- Trace gas and dust.
- Find jets.
- Look for feedback signatures.

## Phase 5: Build The Finder

The first useful model should be simple and explainable.

Create candidate scores:

```text
frontier_score
black_hole_evidence_score
high_redshift_score
lensing_score
spectral_line_score
variability_score
outlier_score
download_priority_score
```

Then produce:

```text
data/index/space_thing_candidates.csv
```

This table should tell us what to inspect next.

Status: `scripts/rank_space_candidates.py` now creates this first-pass table
from the local GLASS NIRSpec and multiband catalogs. The initial run produced
118 candidates in Abell 2744.

The current top candidate is:

```text
MSA ID: 10025
Multiband ID: 7802
z_spec: 7.882
Signals: C IV, He II, C III], H-beta, [O III]5007, [O III]4959
Reason: very-high-redshift; AGN-like line flags; multiple strong lines;
        Abell 2744 lensing field
```

## What "Finding Something" Means

A candidate is interesting if it has at least two independent signals:

- JWST spectral evidence plus high redshift.
- JWST compact red source plus X-ray match.
- Lensed morphology plus AGN-like spectrum.
- Time variability plus quasar/AGN colors.
- Strong line anomaly plus unusual morphology.
- A published frontier target plus locally reproduced data features.

Abell2744-QSO1a already qualifies as the first concrete find because it has:

- A published high-redshift black-hole interpretation.
- A local GLASS catalog match.
- Local JWST proposal 5015 spectra.
- Strong first-pass line-window detections near expected shifted wavelengths.

## Near-Term Download Budget

Keep the next wave below 5 GB.

Suggested budget:

```text
QSO1A IFU cubes:       ~200 MB
Abell 2744 catalogs:   <1 GB
JADES catalogs:        <2 GB if selective
ZTF/HEASARC metadata:  small
Reserve:              processing outputs
```

Do not cross 20 GB until the candidate scoring table is working.

## Immediate Next Commands

1. Keep using WIDE as the first outside-field spectral control sample:
   `data/index/wide_spectra_pilot_unique_targets.csv`.
2. Attach WIDE catalog redshifts/properties so the strong-line controls can be
   compared fairly against Abell 2744 and UHZ1.
3. Continue the JADES pilot from
   `data/raw/jades-spectra-pilot/downloaded_jades_spectra_pilot.csv`; the
   first partial run landed 242 of 600 selected compact spectra.
4. Finish the UHZ1 Chandra formalization: exposure maps, PSF/aperture
   correction, astrometry, source masking, and trial-factor accounting.
5. Add the top WIDE controls to the residual/phase-cycle null tests after
   redshift attachment.

## Current WIDE Pilot Status

The WIDE HLSP route is confirmed usable through MAST product URIs.

Commands:

```bash
python scripts/query_hlsp_products.py --provenance wide --out data/manifests/wide_hlsp_products.csv --min-score 85 --top 300
python scripts/download_hlsp_manifest.py --manifest data/manifests/wide_hlsp_products.csv --outdir data/raw/wide-spectra-pilot --downloaded-manifest data/raw/wide-spectra-pilot/downloaded_wide_spectra_pilot.csv --limit 250 --download
python scripts/scan_wide_spectra_pilot.py
python scripts/summarize_wide_spectra_pilot.py
```

Current output:

```text
downloaded spectra: 250
unique WIDE targets: 125
high-priority strong-line controls: 20
```

Scientific role:

```text
WIDE expands the comparison population outside Abell 2744. Use it to learn
ordinary and extreme emission-line behavior before claiming that a residual,
phase-cycle, or line pattern is black-hole-like.
```

## Current JADES Pilot Status

The JADES HLSP route is confirmed usable for compact spectra, but the full
archive is large. Keep using product scoring and partial manifests.

Commands:

```bash
python scripts/query_hlsp_products.py --provenance jades --out data/manifests/jades_hlsp_products_spectra_catalogs.csv --min-score 105 --top 600
python scripts/download_hlsp_manifest.py --manifest data/manifests/jades_hlsp_products_spectra_catalogs.csv --outdir data/raw/jades-spectra-pilot --downloaded-manifest data/raw/jades-spectra-pilot/downloaded_jades_spectra_pilot.csv --limit 600 --download
python scripts/scan_wide_spectra_pilot.py --manifest data/raw/jades-spectra-pilot/downloaded_jades_spectra_pilot.csv --root data/raw/jades-spectra-pilot --out data/index/jades_spectra_pilot_scan.csv --outdir data/derived/jades_spectra_pilot_scan --extraction EXTRACT1D
python scripts/summarize_wide_spectra_pilot.py --scan data/index/jades_spectra_pilot_scan.csv --out data/index/jades_spectra_pilot_unique_targets.csv
```

Current output:

```text
selected compact spectra: 600, about 14.8 MB
downloaded spectra so far: 242
unique JADES targets so far: 242
high-priority strong-line controls: 47
```

Scientific role:

```text
JADES provides an outside-field deep-survey population. Use it to attach
redshift/catalog labels and to test whether Abell 2744 candidates are truly
unusual or merely part of the normal high-redshift emission-line population.
```
