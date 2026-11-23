# Near-Axis Equation Coverage

## Setup

Previous batch made progress by locating a coverage-dependent near-axis trend
larger than retained replay variability. This batch adds the prespecified
u=.9963,.9996,.99996 layers across the48 original radial nodes and the three
new radial nodes:153points/1224scalar equations. The prior108 HP radial points
remain in every arm, as do old equations, weights, boundaries and degree26/30.
New points do not overlap existing cached points or prior added rows. Their
angles differ from the validation angles. Sixteen workers assemble new rows.

Scripts: `sgb_axis_layers.py`, `sgb_axis_layers_exterior.py`,
`sgb_axis_layers_horizon.py`. Outputs: matching `sgb-axis-layers-*` folders
under data/derived. Baseline here means the retained HP radial-coverage fit,
not the earlier fit with no added coverage.

All153 high-precision source/expanded-row checks meet the1e-30 absolute80/100digit
criterion; maximum measured difference9.682e-77. New HP rows are subsequently
stored/reduced/solved in double precision. Old rows and basis remain binary64.

## Outcomes

| Arm | Cached interior max | Cached corner max | Fresh corrected exterior max |
|---|---:|---:|---:|
| Retained radial HP baseline | 6.479166e-8 | 5.678562e-7 | 1.784248e-8 |
| Added double axis rows | 6.545774e-8 | 5.889954e-7 | 1.805227e-8 |
| Added HP axis rows | 6.582720e-8 | 5.556824e-7 | 1.824899e-8 |

All ranks1543; condition estimate rises1.111e7 ->1.309e7.
Signed corrected ingoing rr at exact-horizon offset1e-10:

| Arm | u=.137 | u=.731 | u=.9999 |
|---|---:|---:|---:|
| Retained radial HP baseline | 4.190796e-7 | -6.180454e-7 | -7.109431e-6 |
| Added double axis rows | 3.755533e-7 | -5.236601e-7 | -3.021970e-7 |
| Added HP axis rows | 3.873092e-7 | -5.373339e-7 | -3.425261e-7 |

Both added-axis arms improve all three sampled horizon magnitudes. HP improves
the near-axis point about20.8x and the worst of these three rr magnitudes about
13.2x. Its fresh exterior maximum worsens about2.3%. This supports insufficient
angular equation coverage as a contributor to the prior deterioration, without
establishing that coverage is the only error source or that the solution converges.
Do not select double assembly solely because one table entry is slightly better.

## Verification and Qualifications

- Initial no-added-row reference matches. The retained radial HP baseline does
  NOT match the earlier original row under the unchanged comparator: its corner
  maximum again gives5.678562208459168e-7 instead of5.296159753165078e-7, the
  already recorded replay outcome. The discrepancy is retained in the report.
- Both new axis-added fits remain to be replayed; hash verification is not a
  solve replay. The current baseline and all new outcomes are saved separately.
- All three fresh exterior audits and numerical replays pass. Both horizon
  scan replays pass;90/110digits with different complex steps agree exactly in
  saved50digit rr/metric/source strings over18 matched cases.
- These finite coordinate-component checks are not invariant error bounds or
  an all-angle horizon limit. Higher-precision evaluation does not make the
  fitted coefficients high precision. All historical failures remain.

## Next Batch

Replay new fits from saved added rows with outcomes retained. Apply the wider
fresh angular/radial map to the original and replay HP fits, including points
beyond the new angular coverage. If the improvement survives, repeat controlled
resolution tests with this frozen coverage; do not call fixed-degree gains
convergence. For efficient refinement, retain reusable high-precision local
operators rather than repeatedly assembling geometry for each polynomial degree.
No qualified metric, ringdown prediction or new physics established.
