# Hubble Data Fetch Plan

Last updated: 2026-09-14.

## Two Meanings Of "Hubble Data"

This project can use both:

```text
Hubble tension data: H0 / expansion measurements from multiple methods.
Hubble Space Telescope data: HST images/spectra from MAST for candidate follow-up.
```

The immediate "final theory" value is the Hubble tension lane, because it gives
cross-domain constraints that any modified-gravity or cosmology idea must face.

## Priority Hubble-Tension Measurement Sets

### 1. Early-Universe CMB Inference

Use:

```text
Planck 2018 base LCDM:
H0 ~= 67.4 +/- 0.5 km/s/Mpc
Omega_m ~= 0.315 +/- 0.007
sigma8 ~= 0.811 +/- 0.006
```

Why:

```text
This is the clean early-universe anchor for the Hubble tension.
```

Source:

```text
Planck Collaboration 2018/2020:
https://arxiv.org/abs/1807.06209
```

### 2. Local Distance Ladder

Use:

```text
SH0ES Cepheid + Type Ia supernova H0 measurements.
```

Why:

```text
This is the main late-universe anchor in tension with CMB-inferred H0.
```

Fetch target:

```text
Pantheon+/SH0ES public data tables and covariance files where available.
```

### 3. BAO / DESI

Use:

```text
BAO distance-scale measurements, especially DESI releases.
```

Why:

```text
BAO helps decide whether a proposed solution changes early physics, late
expansion, or both.
```

Source:

```text
DESI data portal:
https://data.desi.lbl.gov/
```

### 4. Strong-Lens Time Delays

Use:

```text
H0LiCOW / TDCOSMO lens time-delay distances.
```

Why:

```text
This is an independent late-universe H0 route with different systematics from
Cepheids and supernovae.
```

Source:

```text
H0LiCOW:
https://shsuyu.github.io/
TDCOSMO literature/data products as available.
```

### 5. Standard Sirens

Use:

```text
gravitational-wave standard-siren H0 constraints.
```

Why:

```text
This connects the cosmology lane to black-hole/neutron-star merger data and
gravity propagation.
```

## Local Implementation Plan

1. Create a compact summary table:

```text
data/index/hubble_tension_measurements.csv
```

Columns:

```text
measurement_id
method
probe
redshift_regime
H0_km_s_Mpc
H0_sigma
depends_on_LCDM
main_systematics
source_url
download_status
```

2. Create a fetch manifest:

```text
data/manifests/hubble_tension_fetch_manifest.csv
```

3. Build a residual calculator:

```text
scripts/build_hubble_tension_table.py
```

It should compute:

```text
delta_H0_vs_planck
combined_sigma
tension_sigma
```

4. Only after the compact table works, download larger likelihood products:

```text
Planck chains/likelihoods
Pantheon+/SH0ES covariance files
DESI BAO likelihoods
TDCOSMO lens posterior samples
GW standard-siren posterior samples
```

## How This Connects To The JWST Hunt

JWST MSA 10025 is an astrophysical residual. Hubble tension is a cosmological
residual. They only become part of the same theory hunt if one compact variable
helps both without breaking:

```text
Solar System GR
binary pulsars
black-hole ringdowns
CMB/BAO/SNe
early black-hole growth
```

That is the bridge condition.
