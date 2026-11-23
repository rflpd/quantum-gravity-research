# Coverage Pilot Replay and Horizon Trade-Offs

## Batch

Previous batch made progress: a controlled six-point coverage change reduced
the fresh exterior maximum about4.5x, while cached metrics remained mixed.
This batch replays all three fits from saved added rows and evaluates their
corrected horizon behavior. No outcomes or earlier failures were overwritten.

Scripts: `sgb_coverage_pilot_replay.py`, `sgb_coverage_pilot_horizon.py`.
Results: `data/derived/sgb-coverage-pilot-replay-v1/` and
`data/derived/sgb-coverage-pilot-horizon-v1/`.

## Fit Replay

Baseline, added-double and added-HP rows all pass the unchanged comparator.
Their coefficient arrays reproduce exactly (maximum difference0). The replay
reconstructs original-grid fit matrices and reruns the solves; added expanded
rows are loaded from the hashed saved cache, not reassembled. Separate original
and observed reports plus comparison.json preserve this scope. This does not
clear the historical degree22/26 failures or the v1 construction failure.

## Horizon Results

Signed ingoing covariant rr residual at offset1e-10 from the exact Kerr root:

| Arm | u=.137 | u=.731 | u=.9999 |
|---|---:|---:|---:|
| Baseline | 7.472950e-7 | -8.762040e-7 | 2.936249e-6 |
| Added double | 1.082922e-6 | -1.279388e-6 | 3.087332e-6 |
| Added HP | 5.483732e-7 | -1.131833e-6 | 2.666775e-6 |

The added-double arm worsens all three magnitudes. Added-HP improves u=.137
and the near-axis u=.9999 value, but worsens u=.731. The near-axis magnitude
improves only about9.2% in HP, while the middle-angle magnitude worsens about29%.
Thus the exterior gain is not a uniform horizon improvement. Finite-offset
coordinate components are not invariant error norms or an all-angle regularity
proof; no convergence or metric qualification follows.

## Precision and Verification

The scans cover three angles and offsets1e-8/1e-10 for all three arms (18cases).
90digits/step1e-45 and110digits/step1e-55 agree exactly in the saved50digit rr,
metric-part rr and source-part rr strings. Angle/offset/arm identities and input
hashes were checked before comparison. Both numerical scan replays pass.
Transform/roundtrip/trace checks remain below1.206e-70 and7.133e-91 respectively.
Higher precision evaluates saved binary64 coefficients; it is not an HP fit.

## Next Bounded Control

The sparse pilot is reproducible but mixed. To distinguish sparse angular
coverage from a failure of the coverage hypothesis, use the same three added
radial layers with the existing36 angular training nodes at fixed26/30. Audit
operator/source accuracy at the new angular extremes, preserve all existing
holdouts, weights and boundaries, and keep both double/HP arms. Compare common
exterior and horizon diagnostics, including worsened angles, rather than choosing
the best individual number. Do not extrapolate a single-degree improvement to
resolution convergence. No ringdown prediction or new physics established.
