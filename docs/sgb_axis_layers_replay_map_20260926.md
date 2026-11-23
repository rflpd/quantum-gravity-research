# Axis Coverage Replay and Wider Map

## Batch

Previous batch made progress: near-axis equations improved the three-angle
horizon checks at fixed26/30. This batch replays fits from saved added rows and
maps the original HP fit and its replay over seven angles and three radial
offsets, using the retained radial-only fit as baseline. No training changes.

Scripts: `sgb_axis_layers_replay.py`, `sgb_axis_layers_map.py`,
`sgb_axis_layers_map_diagnostic.py`. Outputs are corresponding
`sgb-axis-layers-replay-v1` and `sgb-axis-layers-map-v1` folders in data/derived.

## Fit Replay

Both axis-added arms reproduce their coefficients exactly and pass the unchanged
row comparator. The retained radial-only baseline fails: corner maximum
5.678562208459168e-7 ->5.296159753165078e-7, coefficient change4.052e-15.
Thus aggregate replay exits1, with all outcomes retained. It is not an overall
pass. Added expanded rows are loaded from hashed files; original-grid matrices
and all solves are recomputed. Historical failures remain unchanged.

## Wider Map

Angles u=.901,.963,.987,.996,.9993,.99993,.999993, radial offsets.02,1e-5,1e-10
from exact Kerr horizon, and three retained solutions produce63 cases.
Maximum magnitude of corrected ingoing covariant rr over these seven angles:

| Offset | Radial-only baseline | Added HP axis rows | HP replay difference |
|---|---:|---:|---:|
| .02 | 1.064106e-6 | 9.503620e-8 | 0 |
| 1e-5 | 7.240073e-6 | 1.128542e-6 | 0 |
| 1e-10 | 7.245586e-6 | 1.130307e-6 | 0 |

At1e-10 all seven sampled magnitudes improve. The remaining maximum is at
u=.963, not the most axis-adjacent point. At u=.999993, beyond the newly added
training angles, the residual is-3.675805e-7 instead of-7.245586e-6. The overall
seven-angle maximum improves about6.4x at the smallest radial offset and11.2x
at offset.02. These are finite coordinate-component checks, not invariant
error bounds, a global regularity proof, or resolution convergence.

## Verification

Both map numerical replays and the diagnostic replay pass.90/110digit variants
with complex steps1e-45/1e-55 match exactly in saved50digit rr/metric/source
strings across all63 identity-matched cases. Transformation checks stay below
1.156e-70 and1.109e-90 respectively. HP fit/replay agreement reflects identical
saved binary64 coefficients here, not a guarantee of future deterministic fits.

## Next Bounded Test

Freeze this coverage and return to radial22/26/30 at angular30, keeping numeric
weights and boundary formulation fixed. Build and retain reusable high-precision
local operators/sources for the261 added points rather than redoing geometry for
each polynomial degree; test their expansion against the saved26/30 added rows.
Then test corrected exterior/horizon/field convergence and retain failed replays.
Do not add or tune more points based on these validation results. The old1728
rows remain double, an explicit possible precision floor to audit if refinement
again stalls. No qualified metric, ringdown prediction or new physics established.
