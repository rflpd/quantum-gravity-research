# Known-source fit exposes numerical recovery error

## Fit policy and outcome

Used the unchanged18504x1543production design, constrained map, column scales,
target rounding, component weights and NumPy lstsq cutoff1e-11. Only the RHS
was replaced with the independently constructed artificial source. Its60digit
targets round to exactly the same binary64 numbers as its exact rational
targets. The known coefficients are read for error reporting only after solving.

Fit rank1543. Initial normalized training maximum4.656359525984957e-11.
Maximum coefficient error1.2941853615529416e-7, versus1.276e-14for the earlier
direct map projection. Initial100/120recovery agrees at70digits, with3080digit
discrepancies retained. Both solves/recoveries are retained, but the exact solve
replay FAILS with report mismatch. No attempt was made to choose a best run.

## Fresh known-field diagnostic

At18previously inspected decimal coordinates, evaluate exact target, projected
target, original fit and replay fit. Report native field/derivative errors and
fresh L[candidate-target]. Linearity makes the latter the artificial equation
error; no physical scalar source is used. Both90/110working precisions agree
at40digits. Full diagnostic replay reproduces all records exactly.

| Maximum sampled error | Projection | Original fit | Replay fit |
| --- | --- | --- | --- |
| Field value | 2.126e-14 | 2.737e-8 | 2.737e-8 |
| r derivative | 2.430e-12 | 2.651e-7 | 2.651e-7 |
| u derivative | 3.497e-12 | 5.870e-8 | 5.870e-8 |
| rr derivative | 4.476e-10 | 6.498e-5 | 6.498e-5 |
| ru derivative | 1.144e-9 | 2.718e-5 | 2.718e-5 |
| uu derivative | 9.417e-10 | 1.178e-5 | 1.178e-5 |
| Frame-scaled equation | 2.0835904526606895e-7 | 3.224140307339057e-6 | 3.2241462656584624e-6 |

Maxima can occur at different points/components. These are coordinate-dependent
finite-sample diagnostics, not invariant bounds. No post-hoc benchmark accuracy
threshold is introduced. Passing precision replay does not mean passing physical
accuracy or undo the failed solve replay.

The known polynomial target exhibits numerical recovery errors of similar
equation-error scale to the target physical fits. This shows that a complicated
physical source is not required to produce the observed numerical limitation.
It does not identify a unique cause or prove errors are identical in origin.

## Reproduction and retained artifacts

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_fit.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_fit_diagnostic.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_fit_diagnostic.py --verify
```

Exit statuses0,1,0,0. Recovery32workers, diagnostics18workers. Fit artifacts in
`data/derived/sgb-manufactured-fit-v1/`: RHS, both solves, both recovery records,
original report and failed replay report. Diagnostics and18point records in
`data/derived/sgb-manufactured-fit-diagnostic-v1/`. No original file overwritten.

## Next discriminating measurement

Compute the exact target's discrete equation defect before solving: compare
expanded production rows applied to the exact coefficients with the direct
source at matching coordinates. Separately measure the defect of the rounded-map
projection. Retain signed basis, coordinate, local-operator and normalization
contributions where needed. This can distinguish inconsistency in the discrete
problem from subsequent least-squares error amplification; do not simply add
resolution or fit the source constructed as A*z.

Reserved24physical-validation points remain untouched. No benchmark accuracy
qualification, physical metric qualification, continuum convergence or new
physics. This is evidence about the numerical method, not a failure of GR.
