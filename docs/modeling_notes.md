# Modeling Notes

## Central Modeling Idea

Treat black holes as part of a coupled physical cycle:

```text
gravity -> gas collapse -> star formation -> black-hole feeding
-> radiation/winds/jets -> gas heating/removal -> cooling/return
-> renewed collapse
```

JWST observes light, so the model must infer hidden physical state from images,
spectra, and catalogs.

## What Counts As A Black-Hole Trace

Possible observables:

- Compact bright nucleus.
- Broad or high-ionization emission lines.
- AGN-like line ratios where available.
- Hot dust infrared excess.
- Disturbed host morphology.
- Quasar-like colors.
- Variability when cross-matched with time-domain surveys.
- Lensed quasar candidates or multiple-image systems.

## What Counts As Oscillation-Like Evidence

Do not expect clean periodic waves in most JWST data. Look instead for:

- Repeated loops in learned phase space.
- Population-level trajectories across redshift.
- State transitions between starburst, AGN, feedback, and quenching.
- Delayed relationships between star formation and AGN indicators.
- Separate but recurring clusters of physical state.

## Baseline Models

First-pass baselines:

- Gradient boosted trees or random forest on catalog features.
- CNN or vision transformer embeddings for image cutouts.
- 1D CNN or transformer encoder for spectra.
- UMAP/PCA/t-SNE for exploratory phase-space visualization.
- Simple clustering before complex generative models.

## Validation

Compare model outputs against:

- Published redshifts.
- AGN labels.
- Spectroscopic line identifications.
- Stellar mass and star formation rate estimates.
- Known lensing or quasar catalogs.
- Simulation predictions when available.

The goal is hypothesis generation plus falsifiable ranking, not automatic
cosmology from raw pixels.

## Equation Workbench

The next layer of modeling equations is documented in
`docs/equation_workbench.md`. The key move is to score multi-observable
tension, not isolated features:

```text
T_BH = w . robust_z(x_BH | normal galaxies at same redshift)
```

where `x_BH` includes compactness, infrared color, line evidence, X-ray excess,
variability, morphology, and lensing context. This keeps the project creative
without letting a single noisy feature become an unsupported discovery claim.

The workbench also includes a string-theory-inspired section. This should be
used as a source of search priors, not as a direct claim: hidden latent
dimensions, resonance-like residual modes, holographic compression, rare-seed
priors, and dual explanations that every candidate must beat.
