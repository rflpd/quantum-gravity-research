# Six-Point Coverage Pilot

## Controlled Experiment

Previous batch made progress by finding substantial double-assembly error at
proposed horizon-adjacent points. This batch compares fixed radial26/angular30:
baseline, six added double-assembled points, and those same points assembled
and expanded into the frozen binary64 basis at high precision before rounding.
All old training rows, weights, nullspace/boundary constraints and holdouts stay
unchanged. Added points are x=.9923,.9967,.9987 crossed with u=.137,.947, disjoint
from the existing cache. Only48 scalar equations are appended; this is sparse
coverage, not a full angular-layer test.

Scripts: `sgb_coverage_pilot.py` (failed construction retained),
`sgb_coverage_pilot_v2.py`, and `sgb_coverage_pilot_exterior.py`.
Results: `data/derived/sgb-coverage-pilot-v2/` and
`data/derived/sgb-coverage-pilot-exterior-v1/`.

## Preserved Construction Failure

The first attempt required exact binary64 equality of80/100digit expanded
matrices and failed before fitting. Its unchanged script and failure record
remain in the v1 paths. V2 explicitly records exact-equality failures and tests
absolute agreement below1e-30 instead. Measured differences are below7.918e-77;
the failed bitwise test therefore concerned extremely tiny entries, not a
disagreement near the residual scale. This is a revised construction criterion,
not a pass of the original test. Existing fit-replay tolerances were not changed.

Expanded entry rounding errors are at most5.622e-11 absolute, while double versus
HP assembly/expansion differs by up to2.327e-7 absolute. These are entry metrics,
not bounds on fitted residuals. Nullspace reduction and solves still use double
precision; basis entries and old cached equations also remain double.

## Results

| Arm | Cached interior max | Cached corner max | Fresh corrected exterior max |
|---|---:|---:|---:|
| Baseline | 6.381047e-8 | 7.145428e-7 | 1.420413e-7 |
| Added double rows | 6.509755e-8 | 7.507617e-7 | 3.070811e-8 |
| Added HP rows | 6.394495e-8 | 7.271777e-7 | 3.125068e-8 |

All ranks are1543. The fresh12probe exterior maximum improves about4.6x and4.5x
in the added-row arms. Similar improvements in both arms support coverage as
a contributor on these probes; improved assembly alone is not responsible for
the common gain. Cached metrics do not improve consistently. This mixed result
does not establish convergence or justify selecting whichever arm has the
smallest individual error.

## Verification

Baseline reproduces the prior radial26/angular30 reference under the unchanged
comparator. Artifact hashes verify, and all three90digit fresh exterior audits
and their numerical replays pass, including correction identities and linearity
checks. The pilot `--verify` only checks hashes; the added-arm fits have not yet
been replayed. No claim of full pipeline reproducibility follows. Earlier failed
fits remain failed and retained. No metric qualification or physics discovery.

## Next Batch

Replay both added-arm solves from saved expanded rows without overwriting either
outcome, and evaluate their corrected near-horizon behavior at the common angles
with90/110digit precision checks. This tests whether the exterior improvement
trades off against near-axis horizon errors. Only then consider full angular
layers with accuracy checks at angular extremes; do not infer all-angle coverage
from these six points or call one fixed-degree improvement convergence.
