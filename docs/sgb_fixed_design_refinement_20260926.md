# Frozen-Design Residual Corrections

## Experiment

At degrees26 and30, hold the complete binary64 normalized matrix A and
rhs y fixed. Starting from the saved solve, perform exactly three steps:
extended-precision residual r=y-Az; binary64 least-squares correction
delta=lstsq(A,r,rcond1e-11); extended accumulation z=z+delta. Retain every
iterate and correction; no selection based on diagnostic performance.

The gradient diagnostic is max(abs(A.T r)), evaluated in extended
precision. Sixteen prescribed residual entries are checked against80-digit
mpmath sums at every step. Worst sampled residual evaluation errors are
2.529e-19 (degree26) and4.175e-19 (degree30). These are spot checks, not
full-vector error bounds or a proof of the exact least-squares optimum.

## Observed Results

| Degree | Quantity | Initial | Step3 |
| --- | --- | --- | --- |
| 26 | residual L2 | 1.111811595e-12 | 1.075756221e-12 |
| 26 | residual maximum | 3.030722525e-13 | 3.186251209e-13 |
| 26 | gradient maximum | 1.198164885e-13 | 5.909111268e-19 |
| 30 | residual L2 | 1.350492065e-12 | 1.232891923e-12 |
| 30 | residual maximum | 2.804671344e-13 | 2.807545068e-13 |
| 30 | gradient maximum | 2.291927596e-13 | 3.471572236e-18 |

Step3 solver-vector max changes:4.645827126e-11 and1.220834826e-10.
The sampled arithmetic errors are much smaller than residual entries, but
this alone cannot bound the effect on sensitive solution directions.
Reduced L2 and gradient do not imply a reduced maximum residual or better
continuum equations. No physical parameters were recovered in this batch.

## Replay Failure Retained

Degree26 full replay passes exact equality of all arrays and report.
Degree30 replay exits1 at line75: exact equality of the saved arrays fails.
Printed scalar diagnostics match the original run, but that is weaker
than array equality. The failing replay's in-memory arrays were not saved,
so the differing entries cannot be localized from this run. Do not claim
degree30 replay passed, loosen equality, or rerun until a pass appears.

Next instrument a separate replay artifact that retains every observed
array and per-array difference, including failures, then determine whether
the difference affects iterates, corrections or columns. Original reports
and scripts remain untouched. Degree30 refinement remains unqualified.

## Artifacts

Script: `scripts/sgb_fixed_design_refinement.py`.
Outputs: `data/derived/sgb-fixed-design-refinement-v1/degree-{26,30}/`,
each with report.json (source/input/archive hashes) and states.npz
(four extended solution vectors, three binary64 corrections, column scales).

Commands already executed:

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_design_refinement.py --n 26
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_design_refinement.py --n 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_design_refinement.py --n 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_fixed_design_refinement.py --n 30 --verify
```

The final command failed as described above. The experiment identifies
remaining solve stationarity error on the frozen matrices, but does not
establish that it caused the failed radial convergence. A separately
verified recovery and fresh physical residual comparison are still needed.
No qualified metric or new physics.
