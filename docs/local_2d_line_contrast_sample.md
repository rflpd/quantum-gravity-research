# Local 2D Line-Contrast Sample

Last updated: 2026-09-13.

## Purpose

Run the stricter local-sideband 2D line-contrast test across every downloaded
local `s2d` spectrum with a known redshift.

The target pattern is:

```text
strong [O III]5007 local 2D contrast
supporting [O III]4959 contrast where covered
weak [O II]3727 contrast
```

This does not identify black holes by itself. It identifies extreme
ionization/narrow-line residuals worth comparing against physical models and
external X-ray/radio/sub-mm checks.

## Files

```text
script: scripts/build_2d_line_contrast_sample.py
line table: data/index/2d_line_contrast_sample_lines.csv
summary table: data/index/2d_line_contrast_sample_summary.csv
plot: data/derived/2d_line_contrast_sample/oiii5007_contrast.png
```

## Command

```bash
. .venv/bin/activate
python scripts/build_2d_line_contrast_sample.py --workers 32
```

## Result

```text
MSA 301        z=3.990    [O III]5007 SNR ~= 9.70  [O II] SNR ~= 1.60  strong-oiii-weak-oii
MSA 10025      z=7.882    [O III]5007 SNR ~= 8.24  [O II] SNR ~= 1.66  strong-oiii-weak-oii
JADES 1074111  z=8.60253  [O III]5007 SNR ~= 2.22  [O II] SNR ~= 0.28  not supported
JADES 1074111  z=8.60253  G395M [O III]5007 SNR ~= 0.17              not supported
MSA 100004     z=7.884    [O III]5007 SNR ~= -0.15 [O II] SNR ~= -0.90 not supported
UHZ1           z=10.073   [O III] outside local wavelength coverage
```

## Interpretation

The local 2D sample now has two objects with the strong-[O III]/weak-[O II]
contrast pattern:

```text
MSA 301: lower-redshift calibration object
MSA 10025: high-redshift frontier lead
```

This is useful because it separates a calibration lane from the frontier lane.
MSA 301 helps define what the instrumental/line-contrast signature looks like
when strong oxygen emission is obvious. MSA 10025 is the object that carries the
early-universe pressure because the same contrast appears at z=7.882 while the
nearby z=7.884 control MSA 100004 fails.

## Caveats

The current sample is small: eight local `s2d` files. It is not a population
result yet.

The line-contrast scorer is still a pragmatic test, not a full physical fit. It
uses a local sideband estimate and a simple aperture around the collapsed trace.
The next stronger version should use instrument-resolution line models and
object-specific extraction checks.

## Next

Expand from the eight local 2D files to a larger 2D spectral sample. Each new
downloaded spectrum should be scored with:

```text
local 2D line contrast
1D line model
O32 stress test where [O II] is covered
same-field control comparison
external X-ray/radio/sub-mm context where available
```
