# JADES 1074111 Follow-Up Note

This note records the strongest new local-tile survivor after adding the
image-sanity and line-catalog enrichment pass.

## Candidate

```text
JADES NIRCam ID: 1074111
JADES NIRSpec ID: 74111
RA: 189.180487 deg
Dec: 62.1804636 deg
photometric redshift: 9.37
photometric 68 percent interval: 9.045-9.473
JADES spectroscopic redshift: 8.60253
z_spec flag: C
image sanity status: image-survives-basic-check
```

Local tables:

```text
data/index/jades_image_sanity_line_context.csv
data/index/theory_pressure_targets.csv
```

## Imaging

The object falls inside the downloaded JADES/NIRCam tile used for the 1175619
follow-up. Batch cutout:

```text
data/derived/jades_image_sanity_checks/jades_1074111_rgb_sanity.png
```

Image-sanity measurements:

```text
F277W aperture SNR: 12.9295
F356W aperture SNR: 13.8599
F444W aperture SNR: 11.1153
neighbor peak ratio: 2.02658
```

Interpretation: the image check is much cleaner than the downgraded 1175619
X-ray-proximity case. The source is locally detected and not dominated by a
single obviously offset X-ray-bright neighbor in this pass.

## Spectroscopy

MAST found four JADES/NIRSpec observations for NIRSpec ID 74111:

```text
clear-prism
f070lp-g140m
f170lp-g235m
f290lp-g395m
```

Downloaded products:

```text
data/raw/jades-1074111-spectra/
data/raw/jades-1074111-spectra/downloaded_jades_1074111_spectra.csv
```

Local x1d scan:

```text
data/index/jades_1074111_spectrum_scan.csv
data/derived/jades_1074111_spectrum_scan/
```

Current spectral read:

```text
max residual SNR: 4.65 in G235M
PRISM max residual SNR: 2.85
scan label: comparison-spectrum
```

The JADES line-flux catalog gives a spectroscopic redshift but no strong local
line-flux SNR in the checked major lines. This is therefore not a high-ionizing
AGN lead from the current local spectroscopy.

## X-Ray Context

Strict HEASARC 3 arcsec crossmatch:

```text
data/index/jades_1074111_xray_crossmatch_r3arcsec.csv
matches: 0
```

Interpretation: no local X-ray counterpart support in the catalog-level pass.

## Scientific Status

```text
status: promoted from photometric-only lead to spectroscopic high-z frontier follow-up
not promoted as: black-hole/accretion candidate
why it matters: it is a clean high-redshift control target for separating
                early-galaxy/dropout behavior from actual accretion evidence
```

This target is useful for the end goal because it strengthens the control side
of the pipeline: if an object has high redshift, clean imaging, and no X-ray or
high-ionization excess, then the model must learn not to over-read every
frontier galaxy as black-hole physics.
