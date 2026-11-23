# Prior Work And Research Context

This project builds on established astronomy research. The novelty should not
be stated as "black holes affect galaxies" or "AGN vary". Those are mature
research areas. The possible novelty is combining JWST infrared data,
high-energy confirmation, radio/mm gas context, optical light curves, and AI
phase-space modeling to search for black-hole traces in cosmic feedback cycles.

## Established Research Areas

### Black-Hole And Galaxy Co-Evolution

There is a large field studying how supermassive black holes and galaxies grow
together. Observed correlations between black-hole mass and host-galaxy
properties motivate feedback models where accretion affects gas, star
formation, quenching, and galaxy structure.

Useful starting reference:

- Heckman & Best, 2014, "The Coevolution of Galaxies and Supermassive Black
  Holes", Annual Review of Astronomy and Astrophysics.
  https://www.annualreviews.org/content/journals/10.1146/annurev-astro-081913-035722

### AGN Feedback And Duty Cycles

AGN activity is often treated as intermittent rather than permanent. Feedback
can occur through radiation, winds, and jets across timescales ranging from
days/months of observed variability to much longer galaxy-scale heating and
quenching episodes.

Useful starting reference:

- "Observational Tests of Active Galactic Nuclei Feedback: An Overview of
  Approaches and Interpretation", Galaxies, 2024.
  https://www.mdpi.com/2075-4434/12/2/17

### Feeding Supermassive Black Holes

Observational work already studies how gas reaches central black holes through
mergers, secular processes, instabilities, and cooling flows. Feeding depends
on galaxy type, luminosity, environment, and gas availability.

Useful starting reference:

- Storchi-Bergmann & Schnorr-Mueller, 2019, "Observational constraints on the
  feeding of supermassive black holes", Nature Astronomy.
  https://www.nature.com/articles/s41550-018-0611-0

### JWST Early-Universe Black-Hole Candidates

JWST has already found evidence for accreting black holes in very early
galaxies. A key example is GN-z11 at redshift z = 10.6, where JWST/NIRSpec
spectral features support an accreting black-hole interpretation.

Useful starting reference:

- "A small and vigorous black hole in the early Universe", Nature, 2024.
  https://www.nature.com/articles/s41586-024-07052-5

### Machine Learning For AGN Variability

Machine learning has already been used to identify AGN candidates from optical
variability, including work with ZTF light curves and random-forest classifiers.
This supports the idea that variability features can help reveal accreting black
holes, especially when combined with color, morphology, and spectra.

Useful starting reference:

- "The success of optical variability in uncovering active galactic nuclei in
  low stellar mass galaxies", Astronomy & Astrophysics.
  https://doi.org/10.1051/0004-6361/202451870

## Where This Project May Add Something

The project should aim for this more specific contribution:

```text
JWST infrared images/spectra
+ X-ray accretion evidence
+ radio/mm gas and jet context
+ optical light curves
+ AI phase-space modeling
= candidate map of black-hole activity within cosmic feedback cycles
```

The interesting question is not simply whether black holes and galaxies are
related. The sharper question is:

> Can multi-observatory AI reveal repeatable phase-space patterns where
> black-hole activity appears as part of galaxy-scale cycles of collapse,
> feeding, feedback, quenching, cooling, and renewal?

## Claims To Avoid

Avoid claiming:

- No one has studied black-hole/galaxy co-evolution before.
- JWST directly observes gravity.
- The system must be a clean periodic oscillator.
- Any light variation is automatically a black-hole signal.
- AI can infer cosmology from pixels without physical validation.

## Claims That Are Reasonable To Test

Reasonable working claims:

- AGN activity can be treated as a phase or event in a galaxy life cycle.
- Black-hole feeding and feedback may leave multi-wavelength signatures.
- JWST can help identify infrared and spectral evidence of obscured or early
  black-hole activity.
- Time-domain surveys can add variability information that JWST alone often
  lacks.
- AI may help organize many observed systems into a phase-space map useful for
  hypothesis generation.
