# Next Implementation Plan

This is the next practical build sequence after the initial documentation and
HLSP metadata script. The purpose is to turn the frontier research agenda into
a reproducible local workflow.

## Objective

Create a ranked, metadata-first candidate table for black-hole light-cycle
systems without bulk-downloading JWST data.

## Step 1: Run The JWST HLSP Index

Install dependencies and run:

```bash
python scripts/jwst_hlsp_index.py --mission jwst --out data/index/jwst_hlsp_index.csv
```

Expected result:

```text
data/index/jwst_hlsp_index.csv
```

Use the ranking to identify products and surveys connected to JADES, CEERS,
GLASS-JWST, FRESCO, SMILES, PHANGS-JWST, little red dots, AGN, spectroscopy,
and high-redshift galaxies.

## Step 2: Add File-Level Product Metadata

Extend the script or add a second script that collects file-level metadata:

```text
product URL
file size
file type
instrument
filter / grating
calibration level
proposal/program ID
target/field
```

Do not download the science files yet.

## Step 3: Create A Pilot Manifest

Generate:

```text
data/manifests/pilot_download_manifest.csv
```

The manifest should include only products that fit the first 20-40 GB budget.
Prioritize in this order:

1. Catalogs with coordinates, redshifts, photometry, line fluxes, or AGN flags.
2. Spectra for LRDs, high-redshift AGN candidates, or unusual compact sources.
3. Image cutouts or manageable mosaics around selected targets.
4. Cross-match-ready source tables.

## Step 4: Cross-Match Candidate Positions

Build a table keyed by sky position:

```text
data/index/candidate_sources.csv
```

Columns should include:

```text
source_id
ra
dec
redshift
jwst_dataset
jwst_evidence
xray_match_status
alma_match_status
ztf_match_status
rubin_match_status
agn_probability_initial
cycle_phase_candidate
recommended_next_download
```

## Step 5: Add HEASARC And ZTF First

The first cross-observatory expansion should be:

- HEASARC X-ray catalogs for Chandra, XMM-Newton, NuSTAR, Swift, and XRISM.
- ZTF/IRSA light curves or variability summaries where sky coverage allows.

This gives black-hole confirmation and actual variability signals before the
project spends disk on large images.

## Step 6: First Modeling Milestone

Train only simple baselines first:

- Catalog-feature classifier for AGN probability.
- Variability-feature classifier for AGN-like light curves.
- Unsupervised phase-space embedding for candidate cycle states.

Avoid large deep-learning models until the candidate table and labels are
coherent.

## Acceptance Criteria

The first implementation milestone is complete when the project can produce a
ranked table like:

```text
source_id
ra
dec
redshift
jwst_dataset
frontier_score
black_hole_evidence_score
variability_score
cross_archive_matches
recommended_files
estimated_download_gb
```

with total recommended download size below the pilot budget.
