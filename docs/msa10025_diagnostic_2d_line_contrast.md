# MSA 10025 Diagnostic 2D Line Contrast

Last updated: 2026-09-13.

## Purpose

The earlier 2D trace sanity check asked a loose question:

```text
is there source-trace flux at the expected wavelength?
```

That is useful, but it can over-read continuum or broad trace flux as line
support. This stricter check asks:

```text
is the source trace brighter in the expected line window than in nearby local
sidebands?
```

This is a harder test and should be preferred before making any line-detection
claim from the 2D spectrum.

## Files

```text
script: scripts/check_2d_line_contrast.py
MSA 10025 table: data/index/msa10025_diagnostic_2d_line_contrast.csv
MSA 10025 plot: data/derived/msa10025_diagnostic_2d_line_contrast/msa10025_diagnostic_s2d_contrast.png
MSA 100004 control table: data/index/msa100004_diagnostic_2d_line_contrast.csv
MSA 100004 control plot: data/derived/msa100004_diagnostic_2d_line_contrast/msa100004_diagnostic_s2d_contrast.png
```

## Commands

```bash
. .venv/bin/activate
python scripts/check_2d_line_contrast.py \
  --s2d data/raw/msa10025-spectrum-products/jw02756-o001_s000010025_nirspec_clear-prism_s2d.fits \
  --z 7.882 \
  --line-set diagnostic \
  --out data/index/msa10025_diagnostic_2d_line_contrast.csv \
  --plot data/derived/msa10025_diagnostic_2d_line_contrast/msa10025_diagnostic_s2d_contrast.png

python scripts/check_2d_line_contrast.py \
  --s2d data/raw/msa100004-spectrum-products/jw02756-o001_s000100004_nirspec_clear-prism_s2d.fits \
  --z 7.884 \
  --line-set diagnostic \
  --out data/index/msa100004_diagnostic_2d_line_contrast.csv \
  --plot data/derived/msa100004_diagnostic_2d_line_contrast/msa100004_diagnostic_s2d_contrast.png
```

## Result

MSA 10025:

```text
Ly_alpha   contrast SNR  0.57  weak
CIV_1549   contrast SNR  0.72  weak
HeII_1640  contrast SNR -0.34  weak
CIII_1909  contrast SNR -0.13  weak
MgII_2800  contrast SNR -0.16  weak
NeV_3426   contrast SNR -0.56  weak
OII_3727   contrast SNR  1.66  weak
H_gamma    contrast SNR  0.98  weak
H_beta     contrast SNR  0.40  weak
OIII_4959  contrast SNR  7.68  strong
OIII_5007  contrast SNR  8.24  strong
H_alpha    outside wavelength coverage
```

MSA 100004 same-redshift control:

```text
OIII_4959  contrast SNR -0.28  weak
OIII_5007  contrast SNR -0.15  weak
all other tested diagnostic lines weak or outside coverage
```

## Interpretation

This is a useful survived/falsified pair:

```text
MSA 10025 keeps strong 2D local contrast in the [O III] doublet.
MSA 100004, at almost the same redshift, does not.
```

The stricter test weakens the broad diagnostic-line story. The many UV/optical
features that looked trace-supported in the loose 2D check do not survive as
local line-contrast detections. That means the robust claim should remain narrow:

```text
MSA 10025 is a z=7.882 source with strong [O III] contrast and weak [O II],
consistent with an extreme-ionization narrow-line object.
```

It is not a confirmed black hole, not a confirmed broad-line AGN, and not yet a
new-physics result. It remains a good target because the oxygen-line residual is
specific, repeatable, and falsifies against a same-redshift control.

## Next Test

Search for more objects with the same survived signature:

```text
high redshift
strong [O III] local 2D contrast
weak [O II]
narrow-line profile
compact red imaging
same-field and independent-field controls
```
