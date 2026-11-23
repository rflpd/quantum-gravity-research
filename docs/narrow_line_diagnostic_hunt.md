# Narrow-Line Diagnostic Hunt

Last updated: 2026-09-13.

This pass follows the MSA 10025 vs MSA 100004 falsification step. The goal is
to separate two different signals:

```text
high-redshift narrow-line pressure
lower-redshift broad-line/accretion calibration
```

## Files

```text
target builder: scripts/build_broad_narrow_target_list.py
broad/narrow fitter: scripts/fit_broad_narrow_line_models.py
diagnostic builder: scripts/build_narrow_line_diagnostics.py

target list: data/index/broad_narrow_target_list.csv
wide broad/narrow table: data/index/broad_narrow_line_model_comparison_wide.csv
wide diagnostic table: data/index/narrow_line_diagnostics_wide.csv
plot: data/derived/narrow_line_diagnostics/narrow_line_pressure_wide.png
```

The wide broad/narrow pass ran across 28 local spectra with 32 workers.

## Main Result

MSA 10025 remains the best high-redshift local bridge-pressure target:

```text
z = 7.882
2D H-beta/[O III] trace = supported
max 2D line SNR = 17.49
broad/narrow read = narrow-model-sufficient
[O III]5007 / H-beta = 8.43
[O III]5007 / [O III]4959 = 3.06
diagnostic read = extreme-narrow-line-weak-xray-pressure
```

This means the current pressure is not a simple broad-line AGN signature. The
better question is whether this source is extreme star formation, dense ionized
gas, shocks/feedback, unusual metallicity/ionization, obscured accretion, or a
mixture.

## New Calibration Lead

MSA 301 is now a useful lower-redshift calibration source:

```text
z = 3.990
2D H-beta/[O III] trace = supported
max 2D line SNR = 37.99
broad/narrow read = broad-hbeta-supported
delta AIC, narrow minus broad = 21.61
delta BIC, narrow minus broad = 20.12
H-beta broad/narrow amplitude = 0.112
[O III]5007 / H-beta = 7.07
[O III]5007 / [O III]4959 = 2.61
```

This is not promoted as the main bridge target because it is lower redshift and
already fits the strong-line/feedback comparison lane. It is valuable because it
gives the pipeline a checked example of a broader Balmer-like component.

## Interpretation

The search has split into two useful lanes:

```text
MSA 10025: high-redshift narrow high-ionization pressure, weak local X-ray score
MSA 301: lower-redshift broad-line/accretion-like calibration lead
MSA 100004: same-redshift control, demoted by 2D trace falsification
```

In Mercury-method terms, MSA 10025 is still the residual-pressure object. MSA
301 is now a calibration object for the accretion-like branch.

## Next Computation

Build a narrow-line physical classifier for MSA 10025 using every available
line window in the local spectrum:

```text
O II 3727
Ne III 3869
H-gamma
[O III]4363
H-beta
[O III]4959
[O III]5007
H-alpha if covered
```

The classifier should compare extreme star formation, dense gas, shocks, and
obscured accretion without claiming any one of them unless multiple lines and
external evidence agree.
