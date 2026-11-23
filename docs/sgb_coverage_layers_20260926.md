# Full-Angular Coverage Control

## Setup

Previous batch made progress by confirming the sparse pilot's reproducibility
and horizon trade-offs. This batch appends three radial layers
x=.9923,.9967,.9987 at all36 angular nodes from the original training cache.
Thus108 new points add864 scalar equations, with no overlap with existing
cached points. Radial26/angular30, old rows, numeric component weights and
boundary nullspace remain fixed. Sixteen workers assemble the new rows.

Scripts: `sgb_coverage_layers.py`, `sgb_coverage_layers_exterior.py`,
`sgb_coverage_layers_horizon.py`, `sgb_coverage_layers_replay.py`.
Outputs use matching `sgb-coverage-layers-*` directories under data/derived.

All108 expanded rows and sources pass80/100digit agreement below1e-30 absolute;
the largest observed difference is7.308e-76. This includes angular extremes.
HP means new local operators, sources and expansion into a frozen binary64
basis are evaluated at high precision before storage as doubles. Old rows,
nullspace reduction and solves remain double precision. It is not an HP solve.

## Mixed Numerical Outcome

| Arm | Cached interior max | Cached corner max | Fresh corrected exterior max |
|---|---:|---:|---:|
| Baseline | 6.381047e-8 | 7.145428e-7 | 1.420413e-7 |
| Added double | 6.591439e-8 | 5.557562e-7 | 8.942122e-8 |
| Added HP | 6.478505e-8 | 5.296160e-7 | 1.783891e-8 |

All fits have rank1543. The condition estimate rises from4.590e6 to1.111e7.
HP improves the fresh12probe exterior maximum about8x from baseline, but the
corrected horizon residual tells a different story. Signed ingoing covariant
rr at offset1e-10 from the exact Kerr root:

| Arm | u=.137 | u=.731 | u=.9999 |
|---|---:|---:|---:|
| Baseline | 7.472950e-7 | -8.762040e-7 | 2.936249e-6 |
| Added double | 3.422031e-7 | -1.348412e-6 | -3.197008e-5 |
| Added HP | 4.181623e-7 | -6.199397e-7 | -7.102213e-6 |

Both added arms worsen the sampled near-axis magnitude; HP by about2.4x and
double by about10.9x. More radial equation coverage improves selected exterior
diagnostics but does not produce uniform improvement or establish convergence.
These are coordinate-component diagnostics, not invariant errors. Neither arm
is a qualified metric or a physical discovery.

## Replay and Provenance

- Original baseline matches the previous reference.
- Fit replay rebuilds old-grid matrices and solves with hashed saved added rows.
  Baseline passes exactly, but both added arms FAIL unchanged comparator.
- Double corner maximum changes5.557562174639604e-7 ->5.555558256201772e-7;
  maximum coefficient change6.505484085456148e-16.
- HP corner maximum changes5.296159753165078e-7 ->5.678562208459168e-7;
  maximum coefficient change4.052314039881821e-15.
- Replay exits1; original and recomputed reports plus comparison.json are
  retained separately. No retry to select a pass and no tolerance change.
- All three fresh exterior numerical replays pass. Both horizon scan replays
  pass, with90/110digit results identical in saved50digit rr/metric/source strings
  across18 matched cases. Artifact hashes also verify. These checks do not clear
  the failed fits. Replay progress text says 'assembled' through a reused runner,
  but the added rows were loaded, not reassembled, as comparison.json states.

## Next Bounded Test

Keep all arms; do not promote HP based on exterior improvement alone. Map the
retained original and replay HP solutions on fresh angular probes approaching
the axis, at both exterior and near-horizon radii, to separate the angular
extrapolation trend from replay sensitivity. Reuse the saved solutions rather
than adding further training layers immediately. This will guide a targeted
angular-coverage or boundary-representation control instead of blind refinement.
No ringdown prediction, convergence certificate or new physics established.
