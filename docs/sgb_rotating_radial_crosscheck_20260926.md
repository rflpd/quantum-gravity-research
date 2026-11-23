# Radial Cross-Refinement: Corner Failure

## Experiment

Fix angular degree26; test radial degrees18,22,26 with r^4 and row-normalized
weights, all column-equilibrated. New training grid48x24=1152 points preserves
the compact interval (0.01,0.99). Assemble25 fresh interior and16 corner points,
including x=.9997 and abs(u)=.998. Sixteen worker processes build the cache with
one BLAS thread each. All fits share the existing horizon and equation-derived
asymptotic constraints; the asymptotic radial scale remains free.

The corner points lie outside the training interval and deliberately test
extrapolation toward the horizon. Compare fields/derivatives on the same522
points used by the angular study. This is not a physical-observation fit.

## Residuals

| Radial degree / weight | Interior raw | Interior r^4-frame | Corner raw | Corner r^4-frame |
| --- | ---: | ---: | ---: | ---: |
| 18 / r^4 | 4.832e-7 | 3.951e-5 | 1.218e-5 | 5.729e-4 |
| 18 / row norm | 4.179e-9 | 7.379e-5 | 1.354e-5 | 6.625e-4 |
| 22 / r^4 | 1.030e-6 | 1.092e-4 | 1.883e-4 | 9.458e-3 |
| 22 / row norm | 3.361e-9 | 9.936e-5 | 1.846e-4 | 9.220e-3 |
| 26 / r^4 | 1.323e-7 | 1.686e-5 | 2.016e-4 | 1.000e-2 |
| 26 / row norm | 3.561e-10 | 1.058e-5 | 2.028e-4 | 1.008e-2 |

All systems retain full column rank (907,1127,1347). Equilibrated r^4 condition
numbers reach3.93e6; row-norm reaches1.27e6. Boundary constraint residuals
remain below4.8e-16. Neither full rank nor precise boundary satisfaction is
sufficient to validate the metric.

Free radial scales stay close to-1.118738 across fits. At degree26 the weights
agree in sampled field values to3.154e-7, yet second-derivative disagreements
reach0.00484 at the horizon-axis endpoint.

For r^4 radial22->26, field changes are2.286e-6 and rr/ru/uu changes are
0.01097/0.01916/0.01350. Row-norm changes are smaller, with field3.374e-7 and
rr/ru/uu0.0003730/0.0006465/0.0006573, but its independently tested corner
residual worsens just like the r^4 fit. Do not prefer it merely because one
derivative comparison looks better.

## Decision

The hypothesis that radial degree increases alone resolve the corner problem
is not supported. This is a failed convergence test, preserved in full.
No metric/QNM qualification or new physics follows from excellent interior
residuals, nearly identical scales, or small field differences.

Stop increasing global polynomial degree without diagnosing the corner.
Next localize the dominant component and its scaling with distance from the
horizon/axis for these fixed fits. Transform the source-subtracted tensor into
a horizon-regular coordinate representation, accounting for background and
perturbation orders correctly. Check the leading horizon field-equation limits
and compare source/operator precision at the new extreme points if needed.
Distinguish coordinate amplification from failure to enforce the equations;
neither a coordinate blow-up nor its removal is automatically new physics or
a valid solution. Test denser near-boundary sampling only after this audit.

## Reproduction

Numerical replay FAILED the unchanged atol1e-10/rtol1e-8 tolerance. A separate
non-overwriting audit recorded5230 changed floating fields and15 failures:
12 residual values, one derivative maximum, and two mirrored angular locations
selected as maxima. All coefficients, hashes and discrete metadata passed their
comparisons. Largest residual difference was3.914e-8 in a corner scaled residual
of0.00922. The two location changes swap approximately+/-0.916667, consistent
with reflection-related maxima; their magnitudes remain stable. No tolerance
was widened, and the original report is unchanged.

`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_radial_replay_audit.py`
retains all differences in `replay-audit.json`. Its successful process exit means
the audit was saved, not that numerical replay passed: the report explicitly
sets `numerical_replay_passed=false`. The replay variation does not erase the
much larger corner-convergence failure, but reproducibility at the requested
tolerance is not established. Diagnose residual evaluation order/sensitivity
when constructing the next regular-coordinate audit.

`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_radial_crosscheck.py --verify`

All coefficients, points, derivative maxima, cache and provenance are retained
in `data/derived/sgb-rotating-radial-crosscheck-v1/`. Replay refits the frozen
cache with atol1e-10,rtol1e-8 and exact metadata/hashes; it is not independent
reconstruction of source/operator tensors.
