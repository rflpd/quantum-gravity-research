# Angular sequence with coefficient infinity conditions

## Controlled setup

Vary angular degree26/30/34 at fixed radial26. Use the density36 cache with
1728 training points, identical saved numeric component weights, coefficient
infinity and kappa constraints, Chebyshev remaining boundary nodes and
rcond1e-11. All used component-norm lists are asserted equal, including at26;
the old single-degree script's conditional normalization is not used here.
The fits run in three single-BLAS-thread workers. Free counts/ranks are
1347/1543/1739, all full rank. Degree30 reproduces the preceding reference
on initial construction.

Apply the same analytic horizon corrections for comparison, with common
three-angle/two-offset horizon probes and12 exterior residual probes. Compare
field/derivative differences on the separate common12-point field grid.

## Results

| Angular degree | Cached scaled corner max | Corrected exterior scaled max | Corrected horizon max at1e-10 |
|---|---:|---:|---:|
|26|2.17705e-6|2.80681e-7|1.01191e-4|
|30|7.14543e-7|1.42041e-7|2.93625e-6|
|34|1.41826e-6|2.15344e-7|9.13693e-6|

At u=.137, horizon rr magnitudes decrease2.78406e-6->7.47295e-7->4.15033e-7.
At u=.731, magnitudes decrease6.28701e-6->8.76204e-7->5.86210e-7, with sign
changes. But the near-axis point u=.9999 worsens from30 to34. Exterior and
cached corner maxima also worsen. Do not claim uniform residual convergence.

Successive corrected field differences decrease:

| Maximum difference |26->30|30->34|
|---|---:|---:|
|Field value|6.66834e-9|5.27369e-10|
|Radial derivative|7.82294e-8|1.11587e-8|
|Second radial derivative|8.19706e-6|3.01601e-6|
|Mixed derivative|1.69014e-6|4.89193e-7|
|Second angular derivative|8.20722e-7|2.00593e-7|

These coordinate-field differences are encouraging but cannot replace residual
tests. They are not invariant curvature-error estimates or metric qualification.

## Reproducibility failure and passing checks

The aggregate fit replay FAILED at the existing tolerance. Degree26's cached
interior scaled residual changed from5.292172022871117e-8 to
5.2771611338527176e-8, absolute difference1.50108890184e-10, exceeding the
atol1e-10/rtol1e-8 comparison. Only the first failing comparison is known.
Degree30 and34 individual fit replays passed. The aggregate replay did not
complete; do not describe the sequence as fully replay-passing.

`data/derived/sgb-coefficient-angular-sequence-v1/replay-failure.json` records
the command, exit status, values, tolerance and hash of the retained saved
degree26 report. No tolerance was relaxed, saved fit replaced, or further fit
retry selected to obtain a pass. This small variation does not by itself explain
the larger degree-dependent residual differences.

On the retained saved coefficients, infinity-boundary audit/manifest, both
horizon scans, the field comparison and all three exterior audit replays pass.
90/110digit signed horizon values agree at saved50-digit precision. The
coefficient infinity audit remains free of the large earlier between-node
leakage, though floating derivative errors remain. These checks do not rescue
the failed fit replay or establish convergence.

## Next batch

Repeat radial22/26/30 at fixed angular30 using coefficient infinity conditions,
the same dense cache and fixed numeric weights. The old radial sequence used
the defective infinity formulation and cannot settle this question. Compare
common corrected residuals and derivatives. Also localize the new fit replay
sensitivity with retained input/matrix/coefficient fingerprints or controlled
arithmetic tests; do not dismiss it or loosen tolerances. If refinement remains
nonmonotonic, audit actual training-node operator/source and solve precision
before further degree escalation. No physical discovery, QNM or qualified metric.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_sequence.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_boundary.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_diagnostic.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_exterior.py --lmax 26
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_exterior.py --lmax 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_coefficient_angular_exterior.py --lmax 34
```

Each accepts `--verify`; the sequence failure above is part of the record.
Separate outputs and hashes use `data/derived/sgb-coefficient-angular-*`.
Earlier scientific variants and failures remain intact.
