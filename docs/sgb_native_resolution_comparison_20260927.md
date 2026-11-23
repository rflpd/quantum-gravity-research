# Completed manufactured resolution comparison

## What Was Established

Low (n22,L26), baseline (n26,L30), and high (n30,L34) now have completed
paired matrices, full numerical replays, structural/action checks, all four
fixed-cutoff fits, coefficient recovery, and the same 18+30 diagnostics.
All prescribed repetitions and outcomes are retained. The higher-resolution
full replay used an explicitly recorded GMP backend against a Python-backend
build; fits and diagnostics stayed in the original production environment.

The horizon correction improves the sampled mixed-equation error at all
48 unique diagnostic locations at each resolution. That does not make these
independent observations: the target is manufactured, several points had
already been inspected, and repetitions are identical within each arm.
The 24 reserved physical validation points remain untouched.

## Reproduction

```sh
python3 scripts/sgb_native_resolution_comparison_control.py
python3 scripts/sgb_native_resolution_comparison.py
python3 scripts/sgb_native_resolution_comparison.py --verify
```

The focused control passes full-decimal discrimination beyond 28 digits,
non-finite input rejection, and the earlier low/baseline pointwise counts.
Comparison build/replay sessions 89071/47022 both exited 0. The complete
report and PNG bytes match exactly on replay. Plot inspected visually:
axes, labels, and legends are legible and do not obscure the plotted curves.

The comparison checks input hashes, replay receipts, common target/probe
definitions, all fit reports, and every saved extra-point record. Pointwise
rankings use the saved decimal error strings, not rounded display values.
All four fits are included in the JSON; the plot merges only exactly identical
repetitions, explicitly labeled as both runs. No winner is selected.

Artifacts:

- `data/derived/sgb-native-resolution-comparison-v1/report.json`
- `data/derived/sgb-native-resolution-comparison-v1/horizon-errors.png`
- PNG SHA256: `774e67614be792ebab6688aadab44cb660899defc35b7b2bd7ab174466b2b6d1`.

![Manufactured horizon error at three resolutions](../data/derived/sgb-native-resolution-comparison-v1/horizon-errors.png)

These are coordinate-dependent errors against a known field, not telescope
measurements, invariant curvature bounds, or a black-hole discovery.

## Corrected Error Summary

Maxima over the same points and components, with identical repetitions:

| Measure | Low | Baseline | High |
| --- | ---: | ---: | ---: |
| Original 18-point mixed-equation error | 1.0183900575230306e-10 | 1.807757103380041e-10 | 3.2750364826003844e-10 |
| Original 18-point field value error | 2.9691253978881037e-13 | 9.21733103509481e-13 | 3.755463206510139e-12 |
| Extra 18-point mixed-equation error | 1.5442324904956167e-10 | 1.7539392730324446e-10 | 8.285812510421141e-11 |
| Extra 18-point ingoing error | 2.971438115049794e-10 | 6.845416139556603e-10 | 2.1493149810435394e-9 |
| Horizon ingoing error, epsilon=1e-11 | 2.978643175275677e-10 | 6.988195700489638e-10 | 2.2263696948360375e-9 |

Different rows have different coordinate/scaling conventions and are not
interchangeable physical error norms. More coefficients do not uniformly
improve accuracy. In particular, high improves the extra-point mixed-equation
maximum but worsens the original-point maximum and the ingoing maxima.

Pointwise changes in corrected errors, using the maximum absolute component
at each matching location. Entries are improved / equal / worsened relative
to the preceding resolution:

| Points and measure | Low to baseline | Baseline to high |
| --- | --- | --- |
| Original 18, any jet | 1 / 0 / 17 | 5 / 0 / 13 |
| Original 18, mixed equation | 1 / 0 / 17 | 5 / 0 / 13 |
| Extra 30, any jet | 7 / 0 / 23 | 8 / 0 / 22 |
| Extra 30, mixed equation | 17 / 0 / 13 | 10 / 0 / 20 |
| Extra 30, ingoing equation | 6 / 0 / 24 | 20 / 0 / 10 |

Thus even a worsened maximum can coexist with improvements at most locations.
Keep both the maxima and the full pointwise comparisons; do not choose a
preferred error measure after seeing which one improves.

## Exploratory Localization

A post-result inspection at epsilon=1e-11 gives corrected ingoing maxima:

| u | Baseline | High |
| --- | ---: | ---: |
| .119 | 4.417875372069943e-10 | 1.43699945341979e-10 |
| .563 | 5.015359397457847e-10 | 2.4638496183118954e-10 |
| .9917 | 6.988195700489638e-10 | 2.2263696948360375e-9 |

The largest component is flattened index 5, the rr diagonal component, in
each of these cases. This localizes a diagnostic, not a cause; the .9917 point
must not be excluded. Across all four horizon offsets, high has 8 smaller and
4 larger pointwise ingoing errors than baseline. All 12 mixed-equation peak
errors at those horizon points are larger at high resolution.

## Decision and Next Work

The frozen three-resolution study for this target is complete. It supports
the correction's removal of the sampled near-horizon error growth at all
three resolutions, but does not demonstrate general spectral convergence,
global regularity, a physical metric, or improved gravity theory.

The oracle is already supported by the low-degree unconstrained polynomial
layout; exact representability in the corrected constrained map is a separate
question. More resolution runs on this same oracle are not the next priority.
Finite precision, conditioning, and representation effects are hypotheses to
distinguish, not diagnosed causes from these data alone.

1. Inspect earlier precision/refinement work before repeating it. Freeze a
   bounded precision/conditioning control at the pre-existing baseline degree,
   not at a resolution selected for its smallest error. Preserve every result.
2. Add independently differentiated smooth non-polynomial known-answer fields
   and the outstanding nonzero boundary/charge controls, with sources not
   constructed as the fitted matrix times an answer vector.
3. Only after those checks, qualify physical scalar-Gauss-Bonnet sources,
   conservation/GR-limit behavior, and predicted observables. Independent
   implementation or external review remains necessary for a significant claim.

No new physics or GR/quantum bridge has been established. The broad research
goal remains active; completing this numerical study does not complete it.
