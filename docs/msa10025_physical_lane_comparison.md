# MSA 10025 Physical Lane Comparison

Last updated: 2026-09-13.

This is a first crude model comparison for the physical interpretation of MSA
10025 after the broad-line AGN route was not supported.

## Inputs

```text
classifier table: data/index/physical_line_classifier.csv
target: MSA 10025
z: 7.882
O32 ~= 45.47
R23 ~= 25.66
[O III]5007 / H-beta ~= 8.43
[O III]5007 / [O III]4959 ~= 3.06
2D H-beta/[O III] trace: supported
broad H-beta: not preferred
```

## Script

```text
scripts/compare_msa10025_physical_lanes.py
```

Outputs:

```text
data/index/msa10025_physical_lane_comparison.csv
data/derived/msa10025_physical_lane_comparison/lane_weights.png
```

## Result

Crude relative lane weights:

```text
dense_gas_extreme_emitter                  0.427
obscured_weak_xray_accretion               0.281
low_metallicity_high_ionization_starburst  0.224
shock_feedback_enhanced                    0.068
ordinary_star_forming_hii                  ~0
```

## Interpretation

This does not identify the final physical model. It does provide a sharper
claim:

```text
MSA 10025 is hard to treat as ordinary metal-enriched star formation.
The strongest current lane is compact dense gas with very high ionization.
Obscured/weak-X-ray accretion remains alive.
Low-metallicity high-ionization starburst remains alive.
Shock/feedback is less favored by the current O32 ratio.
```

The next decisive test is not another broad-line fit. It is a better physical
model grid with instrumental resolution and line-ratio priors.

## Falsifiers

Demote MSA 10025 if:

```text
the O II window is unstable under better extraction;
the high O32 ratio collapses under calibrated flux fitting;
the 2D trace check fails with a more careful extraction;
ordinary low-metallicity star formation explains the full spectrum, morphology,
and X-ray weakness without tension.
```

Promote it if:

```text
the extreme O32 and [O III]/H-beta ratios persist;
similar objects appear in independent JWST fields;
external data supports compactness, obscured accretion, or unusual ionization;
one hidden variable improves multiple high-z narrow-line objects at once.
```
