# External Black-Hole Evidence In The Abell 2744 Region

## Bottom Line

Yes, there are independent external sources confirming black-hole activity in
the Abell 2744 field/line of sight. The two strongest anchors are:

1. Abell2744-QSO1 / QSO1A, a z ~ 7.04 little-red-dot AGN/black-hole system.
2. UHZ1, a z ~ 10.1 X-ray detected black-hole candidate behind Abell 2744.

This does not confirm that our project-selected MSA 10025 is a black hole. It
does confirm that Abell 2744 is a scientifically live field for early
black-hole searches.

## Abell2744-QSO1 / QSO1A

External evidence:

- JWST/NIRSpec spectroscopy confirmed a highly reddened broad-emission-line AGN
  at z = 7.0451 +/- 0.0005.
- H-beta line width was used to infer a black-hole mass of roughly
  4e7 solar masses in the earlier virial estimate.
- Later direct/dynamical work reports a point-mass interpretation of about
  5e7 solar masses and an extremely high black-hole-to-stellar-mass ratio.

Useful sources:

```text
https://arxiv.org/abs/2308.05735
https://arxiv.org/abs/2508.21748
https://science.nasa.gov/missions/webb/nasas-webb-reveals-black-hole-that-formed-before-its-galaxy/
https://esawebb.org/news/weic2609/
```

Local status:

```text
data/raw/qso1a-5015/
data/derived/qso1a_ifu_line_maps/
data/derived/qso1a_ifu_velocity_maps/
docs/first_find_abell2744_qso1.md
```

## UHZ1

External evidence:

- Chandra detected X-ray emission from UHZ1, a galaxy behind Abell 2744 at
  z ~ 10.1.
- NASA/Chandra describe the X-rays as a telltale signature of a growing
  supermassive black hole.
- The object has been interpreted as an overmassive/outsize black-hole-galaxy
  candidate, potentially connected to heavy seed/direct-collapse scenarios.

Useful sources:

```text
https://chandra.harvard.edu/photo/2023/uhz1/
https://www.nasa.gov/missions/chandra/nasa-telescopes-discover-record-breaking-black-hole/
https://arxiv.org/abs/2308.02750
https://arxiv.org/abs/2308.02654
```

Local status:

UHZ1 is now in the local external anchor table and frontier/model tables:

```text
data/index/external_black_hole_anchors.csv
data/index/frontier_targets.csv
data/index/model_training_table.csv
```

Local JWST products have been downloaded:

```text
data/raw/uhz1-program2561/
data/raw/uhz1-program2561-nircam/
data/index/uhz1_line_scan.csv
data/index/uhz1_nircam_photometry_1p5arcsec.csv
data/derived/uhz1_cutouts_1p5arcsec/
```

Current local read:

```text
UHZ1 is an externally supported z=10.073 X-ray black-hole candidate. Our local
JWST/NIRSpec spectrum and NIRCam cutouts reproduce the data lane needed for
inspection, but the black-hole evidence should still be attributed mainly to
the Chandra/X-ray and heavy-obscuration interpretation in the literature.
```

Do not describe UHZ1 as locally confirmed by JWST light oscillation. The local
JWST spectrum shows only weak-to-moderate line-window peaks in the first-pass
scan, and the NIRCam aperture colors are not a standalone black-hole diagnostic.

## What This Means For MSA 10025

MSA 10025 is still only a candidate from our local workflow:

```text
z_spec: 7.882
local evidence: red compact NIRCam counterpart + continuum-tested [O III]
current external confirmation: none found yet
local X-ray crossmatch: no tight HEASARC match in the first-pass 5 arcsec check
```

The right claim is:

> MSA 10025 is a high-priority JWST-selected early-universe emission-line
> candidate in a field that already contains externally confirmed or strongly
> supported early black-hole systems.

The wrong claim would be:

> MSA 10025 is confirmed as a black hole.

## Next Literature/Data Move

1. Add UHZ1 as a named external anchor in `data/index/frontier_targets.csv`.
2. Query MAST/Chandra products around UHZ1 and QSO1A.
3. Search literature for MSA 10025 / multiband 7802 aliases in GLASS,
   UNCOVER, and Abell 2744 catalogs.
4. Add a column separating:

```text
external_confirmed_black_hole
external_black_hole_candidate
local_project_candidate
comparison_source
```
