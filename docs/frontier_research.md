# Frontier Research Direction

This project should stay close to the current edge of black-hole, JWST,
time-domain, and multi-wavelength astronomy. The research goal is not only to
repeat standard AGN classification. The goal is to ask whether the newest data
reveal black-hole activity as a phase in cosmic feedback cycles.

## Current Frontier Themes

### Little Red Dots

JWST deep surveys have uncovered a population of compact red high-redshift
sources often called little red dots, or LRDs. Current literature treats them
as a major clue to early black-hole growth, but their physical nature is still
being debated. They may involve heavily enshrouded accreting black holes,
unusual nuclear gas environments, strong Balmer features, thermal continuum
components, and host galaxies that are difficult to explain with ordinary
stellar populations alone.

This project should treat LRDs as a primary edge case, especially in JADES,
CEERS, UNCOVER/Abell 2744, GLASS-JWST, and related deep-field products.

Key questions:

- Are LRDs an early phase of black-hole and galaxy formation?
- Do they show line variability, compact nuclei, or spectral signatures of
  accretion?
- Are they dusty starbursts, AGN, dense-gas nuclear systems, or mixed systems?
- Do they occupy a distinctive region in phase space relative to normal
  high-redshift galaxies?

Starting references:

- Inayoshi & Ho, 2026, "A critical evaluation of the physical nature of the
  little red dots", Nature Astronomy.
  https://www.nature.com/articles/s41550-026-02934-2
- "A direct black-hole mass measurement in a little red dot at high redshift",
  Nature, 2026.
  https://www.nature.com/articles/s41586-026-10579-4

### Direct And Dynamical Black-Hole Evidence At High Redshift

The frontier is moving beyond broad-line candidate selection toward direct or
dynamical constraints in special systems, especially strongly lensed sources.
The project should score lensed systems highly because lensing can expose
kinematic information and smaller physical scales than would otherwise be
accessible.

Key questions:

- Can lensing plus deep spectra distinguish black holes from nuclear star
  clusters?
- Are some high-redshift systems dominated by black-hole mass relative to
  stellar mass?
- Are virial mass estimates reliable for unusual early AGN populations?

### Multi-Wavelength Accretion Confirmation

Infrared evidence alone can be ambiguous. X-ray, radio, and millimeter data are
needed to separate star formation, dust, and accretion.

Priority add-ons:

- Chandra and XMM-Newton for deep X-ray fields and AGN confirmation.
- NuSTAR for hard X-ray evidence of obscured accretion.
- XRISM for high-resolution X-ray spectroscopy, especially Fe-K emission and
  absorption from hot gas, outflows, and extreme environments.
- ALMA for gas, dust, and molecular-line context.
- VLA/LOFAR where jets or radio-mode feedback matter.

XRISM should be tracked as a living frontier source. It entered extended
mission operations in September 2026 and is approved through March 2030, with
Resolve providing strong Fe-K spectral performance even while the gate valve
remains closed.

Starting references:

- NASA/HEASARC XRISM page.
  https://heasarc.gsfc.nasa.gov/docs/xrism/index.html
- JAXA XRISM extended mission notice, 2026.
  https://www.xrism.jaxa.jp/en/topics/news/1370/

### Time-Domain Frontier

For actual light oscillation, variability, duty cycles, lags, and transient
behavior, JWST is not enough. Time-domain surveys are essential.

Near-term sources:

- ZTF public light curves and alerts.
- Rubin/LSST early science products and alert brokers.
- TESS for selected AGN or compact-source variability.
- Swift monitoring for high-energy/UV variability where available.

Rubin/LSST formally started its 10-year survey on 2026-06-29. Early Science
products are available before Data Release 1, with DP2 early products released
in July 2026 and DR1 anticipated by the end of June 2028. Treat Rubin as a
forward-looking data source that will become central to variability work.

Starting references:

- Rubin LSST start announcement.
  https://rubinobservatory.org/news/action-rubin-lsst-begins
- Rubin Early Science Program.
  https://rubinobservatory.org/for-scientists/resources/early-science

## Edge-Pushing Model Ideas

### 1. LRD-Focused Multimodal Embedding

Build embeddings combining JWST images, spectra, catalog photometry, redshift,
line widths, Balmer features, infrared colors, and X-ray/radio matches. Use the
embedding to compare LRDs with ordinary high-redshift galaxies, quasars, dusty
starbursts, and lower-redshift analogues.

### 2. Phase-Space Cycle Discovery

Represent each source in a physical state vector:

```text
redshift
stellar mass
AGN probability
line width
line ratios
dust/attenuation indicators
infrared color
star-formation rate
compactness
morphology disturbance
xray luminosity
radio/mm gas indicators
variability features
```

Then look for loops, branches, delays, and repeating state transitions rather
than simple labels.

### 3. Variability Plus Spectral State

Combine optical light-curve features from ZTF/Rubin with JWST spectral class.
This tests whether infrared/spectral AGN candidates show variability patterns
consistent with accretion, tidal disruption, lensing delays, or possible
quasi-periodic behavior.

### 4. Lensing-Enhanced Black-Hole Candidates

Score strongly lensed JWST sources highly because they can reveal smaller
physical scales and may allow dynamical constraints. Track Abell 2744-like
fields and other cluster-lensing surveys.

### 5. Simulation-Aware Validation

Compare discovered phase-space patterns with hydrodynamic simulations such as
IllustrisTNG, SIMBA, EAGLE, and newer early-black-hole seeding models. The
point is to identify where simulations fail, not simply to train on them as
truth.

## Research Posture

Push the edge, but separate evidence levels:

- Observed: direct catalog/image/spectral/light-curve measurement.
- Inferred: AGN probability, dust state, phase candidate, feedback state.
- Speculative: oscillation/cycle interpretation, early black-hole seed scenario,
  population trajectory.

The strongest deliverable is a ranked candidate table with uncertainty and
recommended follow-up, not an overconfident claim of discovery.
