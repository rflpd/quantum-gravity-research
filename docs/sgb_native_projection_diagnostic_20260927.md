# Corrected Projection Diagnostic

## Question

The previous rounding-budget batch was concrete progress: it separated selected
fixed-fit assembly rounding from stored-action residuals. It did not establish
whether the corrected constrained map can represent the exact target accurately.
This batch tests the existing coefficient-space projection as a candidate
representation, rather than silently treating its error as an irreducible floor.

The earlier `sgb-manufactured-representation-v1` report contains a fixed QR
projection of the target coefficients into the rounded baseline n26,L30 map.
Its maximum coefficient error is about 1.2764e-14. Its recorded solve/recovery
replay passed. Here those unchanged recovered parameters are evaluated through
both the raw map and the present native horizon correction.

No new solve is performed. This projection minimizes a coefficient-space
objective, NOT the corrected-field or equation-error objective. It is only one
constructive candidate in the corrected space, not its best representation.

## Experiment

Four arms: raw projection, corrected projection, original raw source fit,
and original corrected source fit. All use the unchanged known target.
Evaluate all original18 and frozen30 probes, including18 off-grid and12
true-horizon points. Evaluate at100/120 digits and retain40-digit signed
jet, mixed-equation and (where defined) ingoing tensor errors.

The two source-fit arms are controls: every record must reproduce the existing
baseline artifacts exactly at both precisions. All four arms use the same
existing evaluator. This is not an independent implementation of the physics.
The24 reserved probes remain untouched.

## Results

| Diagnostic maximum | Corrected projection | Corrected source fit |
| --- | ---: | ---: |
| Original18 mixed-equation | 2.294629055e-8 | 1.807757103e-10 |
| Original18 any jet component | 2.652166039e-9 | 6.918085964e-9 |
| Off-grid18 mixed-equation | 1.813341515e-8 | 1.753939273e-10 |
| Off-grid18 ingoing tensor | 9.580078697e-8 | 6.845416140e-10 |
| Horizon eps1e-11 mixed-equation | 1.855402172e-8 | 1.201621871e-11 |
| Horizon eps1e-11 ingoing tensor | 9.720361754e-8 | 6.988195700e-10 |

Projection versus source-fit mixed-equation pointwise maxima:
2 smaller,0 equal,46 larger over48 points. Ingoing maxima are larger for the
projection at all30 points where evaluated. Original18 jet maxima favor the
projection at12 points and the fit at6; field/derivative closeness and equation
closeness are different criteria, not interchangeable quality measures.

Both corrected candidates avoid the raw near-horizon growth in the tested
sequence. That observation is not a horizon-limit theorem or invariant norm.

## Interpretation And Decision

The coefficient projection is not a useful lower bound on the solver's error:
the actual corrected source fit already beats it in equation accuracy at46/48
points. We have NOT separated the best attainable representation error from
solve error. The result also does not rule out basis or conditioning effects.
Do not promote this projection as a replacement solution, infer that its
coefficient error is physically negligible, or label its residual a numerical
floor. Retain the two locations where it beats the fit.

This closes evaluation of this particular projection as an error-floor proxy.
Rather than additional degree sweeps or repeated residual refinement on the
same polynomial target, the next useful batch is an independently differentiated
smooth non-polynomial known-answer target. Freeze its formula, source generation,
boundary behavior and probe set before fitting; include a check that the target
is not constructed as design-matrix times chosen coefficients. Boundary/charge
controls remain required separately. A better projection algorithm could be
investigated later if evidence warrants it; none was tested here.

## Verification And Artifacts

- All48 records agree at40 digits between100/120-digit evaluations.
- Every original raw/corrected fitted-field record reproduces the earlier
  baseline exactly, including the30 ingoing records and coordinate checks.
- Input/script hashes checked before and after calculation.
- Complete build and read-only replay both exit0; reports match exactly.
- 32 worker processes configured; no claim of measured32 hardware threads.

Script: `scripts/sgb_native_projection_diagnostic.py`.
Report: `data/derived/sgb-native-projection-diagnostic-v1/report.json`.
Report SHA256:
`f638b5a2f1690284fc75b0703c725a6962c974586dfdb60ec071d3047965729d`.
All48 signed records, all four arms, per-group comparisons and provenance
hashes are retained. Prior scripts, projections and failures are unchanged.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_native_projection_diagnostic.py --verify
```

No independent physical-source qualification, new physics, observational
discovery or GR/quantum bridge. All numerical quantities above are errors in
a manufactured benchmark, not measurements of a real black hole.
