# Rotating Resolution Study

## Setup

New assembly at spin 0.85: 180 training points (18 radial by 10 angular),
36 fresh off-grid points including negative angles, and nine stress-test points
at compact radii 0.012, 0.985, 0.995 and angles 0.011, 0.547, 0.991. These are
exterior samples, not evaluations on the horizon, axis, or infinity. Eight
worker processes built the cache with one BLAS thread each.

All eight potentially nonzero mixed-Ricci components are fitted. Necessary
boundary conditions and constant first-order surface gravity are imposed.
Each degree pair uses row-norm and component-RMS weights. Mixed components
are not eight algebraically independent equations; these residual measures
are coordinate-dependent diagnostics, not physical relative errors.

Run `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_refinement.py`.
The `--verify` option re-solves from the hashed cache and compares the report;
it does not freshly rebuild that cache. Full coefficient vectors, points,
component residuals and hashes are saved under
`data/derived/sgb-rotating-refinement-v1/`.

Exact `--verify` replay failed because floating results were not bit-for-bit
identical. The original script/report are preserved. A separate audit,
`env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_rotating_refinement_replay.py`,
compares every report field with atol=1e-10 and rtol=1e-8 for floats and exact
equality for hashes/discrete metadata. It passed, recording 579 changed float
fields and maximum absolute difference 1.257e-10 (a near-boundary rr residual).
See `numerical-replay.json` for every difference and its tolerance. This
documents numerical reproducibility, not exact determinism, and does not relax
physical validation criteria. The cause of the last-bit differences has not
been independently established.

## Results

Maximum absolute off-grid residuals (test / edge):

| Radial / angular degree | Row norm | Component RMS |
| --- | ---: | ---: |
| 6 / 6 | 0.47036 / 1.67805 | 0.44680 / 2.28170 |
| 10 / 6 | 1.03172 / 4.82114 | 0.46309 / 5.21119 |
| 6 / 10 | 0.27209 / 0.25623 | 0.05221 / 0.18226 |
| 10 / 10 | 0.09839 / 0.32627 | 0.01064 / 0.06766 |
| 14 / 10 | 0.10848 / 0.38310 | 0.16855 / 1.96862 |
| 10 / 14 | 0.00435 / 0.02294 | 0.00914 / 0.03270 |

All twelve least-squares systems retain full column rank at rcond=1e-11.
Condition numbers reach 1.11e8 for component-RMS weighting, versus 1.18e5
for row normalization. Boundary residuals are below 8.1e-14; imposed surface
gravity variations are below 9.3e-12 on a separate 47-angle grid.

## Interpretation

Angular truncation contributes materially to the poor low-order fits: at radial
degree 10, raising angular degree from 6 to 10 to 14 reduces the row-normalized
test residual from 1.03172 to 0.09839 to 0.00435. Increasing radial degree alone
does not show similar improvement. This is evidence about this discretization,
not proof that angular truncation is the only cause or that the equations and
boundary formulation are correct.

The component-RMS degree 14/10 case improves training residuals while worsening
off-grid errors substantially. That warns against trusting training fit alone.
Near-boundary samples remain worse than interior tests; no global convergence
or regularity has been established. All-component fitting has no withheld
equation-component test. The observed weighting dependence also remains open.

Decision: DIAGNOSTIC_ONLY. No qualified rotating metric, ringdown prediction,
observational inference, or new physics.

## Next Experiment

Increase training density with a radially clustered grid before raising orders
further; include degree 14/14 and 10/18 to distinguish angular truncation from
radial under-resolution and collocation sampling. Preserve both weighting
controls. Check field/derivative stability as well as residuals on a new grid,
including near-boundary samples. Independently derive the constant-kappa
condition and audit the remaining horizon regularity assumptions before any
promotion to a validated metric.
