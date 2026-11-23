# Coverage Angular Map

## Scope

Previous batch made progress through a full-angular coverage control, exposing
exterior gains but near-axis deterioration and failed fit replays. This batch
uses retained baseline, HP and HP-replay solutions, without fitting anything.
Seven fresh angles u=.901,.963,.987,.996,.9993,.99993,.999993 are crossed with
exact-horizon radial offsets.02,1e-5,1e-10 (63cases over three solutions).

Scripts: `sgb_coverage_axis_map.py`, `sgb_coverage_axis_diagnostic.py`.
Outputs: `data/derived/sgb-coverage-axis-map-v1/`.

## Results at Offset1e-10

Signed corrected ingoing covariant rr component:

| u | Baseline | Added HP | HP replay |
|---|---:|---:|---:|
| .901 | 1.168834e-6 | 5.008904e-7 | 5.010940e-7 |
| .963 | -2.162467e-6 | -1.368906e-6 | -1.371822e-6 |
| .987 | 1.160656e-6 | 4.534395e-7 | 4.549323e-7 |
| .996 | 3.060871e-6 | -2.785369e-6 | -2.783895e-6 |
| .9993 | 3.021126e-6 | -6.266740e-6 | -6.271984e-6 |
| .99993 | 2.931271e-6 | -7.145838e-6 | -7.153162e-6 |
| .999993 | 2.920583e-6 | -7.238036e-6 | -7.245586e-6 |

The HP arm improves magnitudes at the three sampled angles inside the training
angle range, while worsening near-axis magnitudes beyond it. At.996 it reverses
sign but slightly reduces magnitude. This pattern supports an angular coverage
hypothesis; it does not prove causation or an all-angle trend.

| Radial offset | Max baseline rr magnitude | Max HP rr magnitude | Max HP replay difference | Max HP-baseline difference |
|---|---:|---:|---:|---:|
| .02 | 5.236080e-7 | 1.063417e-6 | 6.886182e-10 | 5.398093e-7 |
| 1e-5 | 3.056482e-6 | 7.232531e-6 | 7.542784e-9 | 1.014770e-5 |
| 1e-10 | 3.060871e-6 | 7.238036e-6 | 7.549256e-9 | 1.015862e-5 |

Observed replay variation is much smaller than the coverage-induced change on
these probes. It therefore does not explain the angular deterioration here.
Near-axis values appear to level off across the final sampled angles, and the
two smallest radial offsets have similar maxima. Neither finite trend proves
an axis/horizon limit or regularity. rr is a coordinate component, not an
invariant error norm; no physical interpretation is attached to its sign.

## Verification

90/110digit variants use complex steps1e-45/1e-55 and match exactly in saved
50digit rr, metric-part rr and source-part rr strings for all63 identity-matched
cases. Both numerical scan replays and the summary replay pass. Transformation
checks are below1.156e-70 and1.109e-90 respectively. This evaluates fixed double
coefficients, not an HP fit, and does not clear any failed fit replay.

## Next Bounded Control

Test near-axis equation coverage at fixed26/30 before changing the basis:
append angular layers u=.9963,.9996,.99996 over the existing48 radial nodes and
the three added radial nodes. Keep the previous108 HP rows and all old equations,
weights and boundaries unchanged. Check non-overlap with every existing
validation point, audit precision at radial/angular extremes, and evaluate on
the same retained maps as well as fresh probes. Do not tune layers repeatedly
to the best held-out score or treat fixed-degree improvement as convergence.
No qualified metric, ringdown prediction or new physics established.
