# Multi-Observatory Plan

JWST is only one layer of the black-hole light-cycle study. It gives infrared
images and spectra, but black-hole accretion, jets, gas reservoirs, and
oscillation-like variability often appear more clearly in other wavelengths or
time-domain surveys.

## Why Add Other Telescopes

Different observatories expose different parts of the physical cycle:

```text
gravity -> gas collapse -> star formation -> black-hole feeding
-> high-energy radiation / jets / winds -> gas heating or removal
-> cooling / return -> renewed collapse
```

No single telescope sees all of that.

## Priority Layers

### 1. JWST / MAST

Role:

- Infrared imaging.
- Infrared spectroscopy.
- High-redshift galaxies.
- Dust-obscured star formation and AGN candidates.
- Deep-field morphology.

Use JWST to ask:

- Is there a compact red/infrared nucleus?
- Is the host galaxy disturbed or merging?
- Are there spectra with high-ionization or broad-line features?
- Does the object sit in an early-universe phase of the cycle?

### 2. X-Ray / HEASARC

Missions:

- Chandra.
- XMM-Newton.
- NuSTAR.
- Swift.
- Fermi.
- NICER.
- XRISM.

Role:

- Confirm accreting black holes.
- Detect high-energy AGN and quasars.
- Identify obscured sources that optical/infrared data may miss.
- Provide variability and transient context.

Use X-ray data to ask:

- Is the JWST source powered by an accreting black hole?
- Is there hard X-ray emission indicating obscured AGN activity?
- Does high-energy variability line up with optical or infrared variability?

### 3. Millimeter/Submillimeter / ALMA

Role:

- Cold gas.
- Dust.
- Molecular lines.
- Star-forming fuel.
- High-redshift galaxy structure.

Use ALMA to ask:

- Is there enough gas to feed both star formation and the central black hole?
- Are outflows disturbing the gas reservoir?
- Does dust emission support an AGN or starburst interpretation?

### 4. Optical Time Domain / ZTF and Rubin-LSST

Role:

- Light curves.
- AGN flickering.
- Quasar variability.
- Tidal disruption events.
- Periodic or quasi-periodic candidates.

Use time-domain data to ask:

- Does the source vary like an AGN?
- Are there repeated brightenings or dips?
- Is there a lag between optical variability and infrared dust response?
- Are any lensed quasar images varying with time delays?

ZTF is the practical near-term public source. Rubin/LSST should be added when
appropriate public products are available.

### 5. Hubble / MAST

Role:

- Optical and near-infrared historical baseline.
- Morphology before JWST.
- Deep-field comparisons.

Use HST to ask:

- Did the same source have a different apparent structure before JWST?
- Does optical morphology clarify whether JWST sees dust, old stars, or an AGN?

### 6. CMB / LAMBDA

Missions:

- Planck.
- WMAP.
- COBE.

Role:

- Early-universe boundary conditions.
- Large-scale cosmological context.
- Baryon acoustic oscillation and structure-growth context.

Use CMB data as context rather than direct black-hole evidence.

## Cross-Match Strategy

Build one source table with:

- Right ascension.
- Declination.
- Positional uncertainty.
- Observation time or epoch.
- Redshift.
- Survey/catalog source.
- Object identifier.
- Wavelength band.
- Flux or magnitude.
- Variability statistics where available.
- Quality flags.

Initial match keys:

```text
sky position
search radius
redshift when available
time window when variability matters
catalog identifier when available
```

## First Cross-Archive Milestone

1. Build the JWST HLSP index.
2. Select one pilot field, likely JADES/GOODS-S or CEERS/EGS.
3. Extract candidate source positions from catalogs.
4. Cross-match those positions against HEASARC X-ray catalogs.
5. Cross-match against ZTF light curves where sky coverage allows.
6. Add ALMA matches for gas/dust context.
7. Produce a combined table of candidate black-hole light-cycle systems.

## Data Discipline

Keep the first cross-archive table small. Download catalogs and light-curve
summaries before images, event files, or large calibrated products.

The first useful result is not a model. It is a ranked table like:

```text
source_id
ra
dec
redshift
jwst_dataset
xray_match
alma_match
ztf_variability_score
agn_probability
cycle_phase_candidate
recommended_next_download
```
