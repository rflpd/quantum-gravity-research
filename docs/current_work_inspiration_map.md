# Current Work Inspiration Map

Last updated: 2026-09-14.

## Why This Exists

The project should not chase a vague black-hole label. It should borrow the
sharpest tests from adjacent frontier work and convert them into local,
verifiable scoring passes.

## 1. Narrow-Line Little Red Dots

Relevant idea:

```text
Some compact red JWST sources do not show broad H-alpha, but may still be AGN,
dense star-forming systems, or early super-Eddington growth objects.
```

Use locally:

```text
MSA 10025 should stay in the narrow-line LRD / extreme-ionization lane unless
broad-line evidence appears.
```

Executable implication:

```text
score compact red objects with:
  narrow/broad line comparison
  local 2D line contrast
  O32 / R23 / [O III]/H-beta
  X-ray weakness or detection
  morphology and red continuum checks
```

Reference:

```text
Zhang et al. 2025, "JWST Insights into Narrow-line Little Red Dots"
https://arxiv.org/abs/2506.04350
```

## 2. Dense Ionized Cocoons Around Young Black Holes

Relevant idea:

```text
Some LRD spectra may be dominated by dense ionized gas around young, rapidly
growing black holes, which can suppress ordinary X-ray/radio signatures and make
standard broad-line mass interpretations misleading.
```

Use locally:

```text
Do not reject accretion solely because X-ray evidence is weak.
Do not claim accretion without dense-gas spectral tests.
```

Executable implication:

```text
add dense-gas/accretion lane features:
  electron-scattering-like broad wings where spectral resolution permits
  narrow core plus red compact continuum
  weak X-ray/radio score
  high [O III] and high O32
  MIRI/hot-dust excess if available
```

Reference:

```text
Rusakov et al. 2025, "JWST's little red dots: an emerging population of young,
low-mass AGN cocooned in dense ionized gas"
https://arxiv.org/abs/2503.16595
```

## 3. Obscured AGN As Strong [O III] Engines

Relevant idea:

```text
Extreme [O III] emitters can be powered by obscured AGN without obvious broad
H-beta, and classical optical diagnostics may not cleanly separate low-metallicity
star formation from AGN.
```

Use locally:

```text
MSA 10025's strong [O III] and weak [O II] should be tested against obscured AGN,
dense gas, and low-metallicity starburst models rather than forced into one bin.
```

Executable implication:

```text
replace toy lane weights with a grid:
  stellar ionizing spectrum
  obscured AGN ionizing spectrum
  metallicity
  ionization parameter
  gas density
  dust/continuum suppression
```

Reference:

```text
Zhu et al. 2025, "The Physical Origin of Extreme Emission Line Galaxies at High
redshifts: Strong [O III] Emission Lines Produced by Obscured AGNs"
https://arxiv.org/html/2410.12198v2
```

## 4. Extreme Emission-Line Galaxies And Reionization

Relevant idea:

```text
High O32 objects are linked to hard radiation fields and possible ionizing photon
escape, but O32 alone is not a black-hole proof.
```

Use locally:

```text
MSA 10025's O32 result is a pressure signal, not a final classification.
```

Executable implication:

```text
keep the O32 stress test as a gate:
  exact O32 value may vary
  qualitative strong-[O III]/weak-[O II] survival matters more
  require controls at similar redshift and wavelength coverage
```

Reference:

```text
A&A 2024, "Physical properties of extreme emission-line galaxies at z ~ 4-9"
https://www.aanda.org/articles/aa/full_html/2024/11/aa49904-24/aa49904-24.html
```

## 5. AI For Physics: Symbolic Regression Plus World Models

Relevant idea:

```text
AI is strongest when it turns data into interpretable formulas or compressive
features, but black-box prediction is not enough for a theory-level discovery.
```

Use locally:

```text
Continue the Mercury-style hidden-variable search, but require cross-domain
compression before treating any variable as fundamental.
```

Executable implication:

```text
build a residual feature table with:
  dimensionless potential / compactness
  geometry or orbit-shape factor
  accumulation baseline
  ionization hardness
  density/opacity proxy
  residual after ordinary model
  control survival score
```

References:

```text
Quanta 2025 interview with Miles Cranmer on PySR, symbolic regression, and
scientific foundation models
https://www.quantamagazine.org/the-physicist-working-to-build-science-literate-ai-20250228/

"Can AI Follow in Einstein's Footsteps?", 2026
https://arxiv.org/html/2607.27794v1
```

## Near-Term Local Experiments Inspired By This

1. Run archive-scale `s2d` downloads for more compact red high-z candidates and
   score them with `scripts/build_2d_line_contrast_sample.py`.
2. Add MIRI/hot-dust availability flags to MSA 10025-like objects.
3. Add a dense-cocoon/obscured-AGN lane to the physical classifier.
4. Build a line-ratio grid table that can falsify:
   ordinary star formation,
   low-metallicity high-ionization starburst,
   dense gas,
   obscured AGN,
   shock/feedback.
5. Extend Mercury controls to high-eccentricity bodies, then connect the same
   residual-schema machinery to Sgr A*, black-hole shadows, and gravitational
   waves.
