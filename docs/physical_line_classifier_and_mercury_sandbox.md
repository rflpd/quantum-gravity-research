# Physical Line Classifier And Mercury Sandbox

Last updated: 2026-09-14.

This note records the first combined run of the space-data classifier and the
Mercury equation-guess sandbox.

## Space-Data Result

Script:

```text
scripts/build_physical_line_classifier.py
```

Outputs:

```text
data/index/physical_line_classifier.csv
data/derived/physical_line_classifier/line_ratio_diagnostics.png
```

Current top result:

```text
target: MSA 10025
z: 7.882
physical lane: dense_cocoon_or_obscured_agn_followup
O32 = ([O III]4959 + [O III]5007) / [O II]3727 ~= 45.47
R23 = ([O II]3727 + [O III]4959 + [O III]5007) / H-beta ~= 25.66
[O III]5007 / H-beta model ratio ~= 8.43
[O III]5007 / [O III]4959 model ratio ~= 3.06
2D [O III]5007 contrast SNR ~= 8.24
2D [O II]3727 contrast SNR ~= 1.66
```

The [O III] doublet ratio is close to the expected atomic ratio, which makes
the H-beta/[O III] model more credible. The O32 and [O III]/H-beta ratios are
high enough to keep MSA 10025 in the extreme narrow-line pressure lane.

Current interpretation:

```text
not a black-hole discovery
not a clean broad-line AGN
yes: high-redshift, narrow, extreme-ionization object worth deeper modeling
yes: dense-cocoon / obscured-AGN follow-up lane is now live
```

MSA 301 remains the lower-redshift calibration lead:

```text
target: MSA 301
z: 3.990
physical lane: broad_line_calibration
2D H-beta/[O III] trace: supported
broad-H-beta model: supported in the fast triage fit
```

MSA 100004 remains the same-redshift control:

```text
target: MSA 100004
z: 7.884
physical lane: falsified_or_control
2D H-beta/[O III] trace: not supported
```

## Mercury Equation Sandbox

Script:

```text
scripts/mercury_equation_sandbox.py
```

Outputs:

```text
data/index/mercury_equation_sandbox.csv
data/derived/mercury_equation_sandbox/equation_guess_scalings.png
```

The sandbox fits several guessed perihelion-correction scalings to Mercury's
43 arcsec/century anomalous precession and then checks what those same scalings
predict for Venus, Earth, and Mars.

Current result:

```text
gr_like                  RMS error vs GR for Venus/Earth/Mars ~= 0.002 arcsec/century
eccentricity_enhanced    RMS error ~= 0.229
inverse_a_per_orbit      RMS error ~= 0.244
inverse_a2_per_orbit     RMS error ~= 2.626
sqrt_inverse_a           RMS error ~= 2.734
constant_per_orbit       RMS error ~= 6.510
constant_per_century     RMS error ~= 38.514
```

This gives the equation side a discipline: a guessed law is not interesting
because it fits one object. It becomes interesting only if it fits one object
and does not break neighboring checks.

## Bridge To The JWST Hunt

The shared rule is:

```text
fit the target;
test nearby controls;
prefer equations or physical explanations that survive the controls.
```

For Mercury, the control set is Venus/Earth/Mars.

For MSA 10025, the control set currently includes MSA 100004, MSA 301, and the
28-target local broad/narrow pass.

Next computation: model MSA 10025's extreme narrow-line ratios against simple
physical lanes: very low metallicity star formation, high ionization parameter,
dense gas, shock/feedback, and obscured accretion.
