# Research Plan: Black-Hole Traces in Cosmic Light Cycles

## Core Question

Can JWST infrared observations reveal phase-cycle structure linking gravity,
star formation, black-hole feeding, feedback, cooling, and renewed collapse?

The goal is not to assume a perfect periodic wave. The goal is to test whether
objects occupy repeatable regions or trajectories in a physical state space
defined by light, spectra, morphology, and catalog measurements.

## What We Hope To Find

- Repeating phase patterns in galaxy evolution.
- Evidence that black-hole activity appears at predictable points in those
  phases.
- Infrared signatures of dust heated by active nuclei.
- Spectral signatures of AGN, accretion, outflows, or extreme excitation.
- Early-universe galaxies that appear to host unexpectedly mature black-hole
  or feedback behavior.
- Outliers that challenge standard evolution tracks.

## Data Strategy

Start with MAST high-level science products and catalog metadata before
downloading large FITS files.

Priority JWST sources:

- JADES: deep early-universe fields, imaging, spectra, redshifts.
- CEERS: early galaxies and AGN candidates.
- GLASS-JWST: deep/lensed high-redshift candidates.
- FRESCO: slitless spectra and emission-line galaxies.
- SMILES: infrared GOODS-S data useful for dusty galaxies and AGN signals.
- PHANGS-JWST: nearby galaxies for lower-redshift feedback-cycle analogs.

## Cycle Variables

The first modeling table should include:

- Redshift.
- Stellar mass.
- Star formation rate.
- Dust indicators.
- Compactness.
- Morphology or disturbance score.
- Emission-line strength.
- AGN probability.
- Lensing indicators.
- Environment density where available.
- Variability indicators from cross-matched time-domain surveys.

## Model Tracks

### Image Model

Input: JWST image cutouts.

Targets: compact cores, morphology, mergers, lensing arcs, disturbed structure,
and high-redshift candidates.

### Spectral Model

Input: NIRSpec, MIRI, or slitless spectra.

Targets: redshift, broad or high-ionization lines, line ratios, dust/metallicity
proxies, and AGN-like excitation.

### Phase-Space Model

Input: catalog variables plus image and spectral embeddings.

Targets: system phase labels such as early assembly, rapid star formation,
black-hole feeding, feedback dominated, dusty growth, quenching, and recovery.

## First Milestone

1. Build a JWST HLSP metadata index.
2. Rank datasets by relevance to black holes, AGN, high redshift, spectra,
   variability, and manageable file size.
3. Create a pilot manifest capped at 20-40 GB.
4. Download catalogs and a small number of image/spectral products.
5. Build a baseline notebook or script that embeds objects into phase space.

