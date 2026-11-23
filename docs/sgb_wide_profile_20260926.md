# Wider coupled-profile horizon scan

## Scope

Freeze the degree26/26 fit and the three analytically coupled boundary
corrections. Evaluate32 points: u=0,.137,+/-.463,.731,.941,.991,.9999 at
exact-root radial offsets1e-6,1e-8,1e-10,1e-12. The angular points are new
relative to the preceding three-angle horizon scan. Cache only the radial-
independent horizon correction jets within each angle; the equations, source
and background are freshly evaluated at every radius.

## Evidence

At the finest offset, signed ingoing rr residuals are:

| u | rr at1e-12 |
|---|---:|
| 0 | -2.30007535e-6 |
| .137 | 3.41045450e-6 |
| +/-.463 | -8.07405423e-6 |
| .731 | 4.79229962e-6 |
| .941 | -8.71439579e-6 |
| .991 | -4.28661867e-5 |
| .9999 | -1.40081287e-4 |

The rr component is also the largest ingoing covariant component at these
finest points. The maximum relative rr change between1e-10 and1e-12 is
2.05140e-8. The corresponding descriptive effective growth exponents are
about1.4e-9..4.5e-9, consistent with a plateau over the sampled interval,
not the previously observed inverse-distance growth.

The positive/negative .463 pair obeys reflection symmetry for the entire
saved matrix at each offset, with theta-index components changing sign as
required. The relative reflection discrepancy is zero at saved binary64
matrix precision. This checks the coordinate transformation and parity, not
independent correctness of the theory or all tensor operations.

90/110digit runs with steps1e-45/1e-55 agree in all saved50-digit signed rr,
metric and source strings. Maximum transformation regression errors are
1.64313e-66 and6.60858e-87. Both scan replays and the diagnostic replay pass
unchanged. Precision and parity assertions are explicit in the diagnostic.

## Interpretation

The nonzero plateau persists across this broader set, including a point much
closer to the axis. The larger axis-adjacent plateau highlights where global
approximation error is most demanding. These are chart-dependent residual
components, not dimensionless physical deviations or observational signals.
Finite offsets and eight angles do not prove an all-angle horizon limit,
absence of every subleading singular term, or an accurate metric.

This is enough evidence to move from diagnosing the dominant pole artifacts
to controlled convergence testing. Further polishing the same frozen fit's
boundary errors alone will not establish that its finite residual is small.

## Next batch

Use the same boundary-node/coefficient formulation to refit a bounded degree
sequence (for example radial22/26/30 at angular26), keeping the source cache,
weights and rank threshold fixed. Evaluate each with the identical coupled
correction at common interior, corner and near-horizon holdouts. Record field
and derivative changes as well as residual plateaus. If radial improvement
stalls, run a controlled angular sequence rather than assume convergence.
Require independent weighting checks before qualification; do not recycle old
equispaced-boundary fits as if they belonged to the corrected degree sequence.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_wide_profile.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_ingoing_wide_profile.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_wide_profile_diagnostic.py
```

Each accepts `--verify`. Data, individual matrices, comparison diagnostics and
input/code hashes are in `data/derived/sgb-ingoing-wide-profile-v1`.
No prior data were deleted or overwritten. No new physics or qualified metric.
