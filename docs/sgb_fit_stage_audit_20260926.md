# Fit Stage Audit

## Question

Where does the degree26 fit replay discrepancy first become visible? The prior
fixed-input contraction audit was too small to explain the interior discrepancy.
The previous status-only turn made no research progress; this batch executes
the next diagnostic rather than repeating that status.

## Method

`scripts/sgb_fit_stage_audit.py` runs the existing angular solver at degree26 in
two fresh, sequential Python processes. BLAS, OMP and MKL thread environment
settings are all one. A return-frame trace fingerprints retained intermediate
arrays without replacing the solver equations. Each run preserves its complete
fit report, coefficients, residual arrays, stage hashes, versions and log in
`data/derived/sgb-fit-stage-audit-v1/`. Exclusive directory creation prevents
accidental overwrites. Original fits and the historical failed replay remain.

## Results

- Constraints, nullspace, expanded operator, targets, frame weights, reduced
  matrix, RHS, component norms, design, normalized RHS and column norms match
  byte-for-byte after contiguous serialization.
- The first recorded differing array is the least-squares solution. Singular
  values match. Full coefficients and residuals subsequently differ.
- Maximum full-coefficient difference: 7.771561172376096e-16.
- Maximum raw residual-array difference: 9.556090953266594e-10.
- Run 1 exactly reproduces the original coefficients and passes the original
  row comparator. Its interior scaled maximum is 5.292172022871117e-8.
- Run 2 fails that comparator with interior scaled maximum
  5.2771611338527176e-8, exactly the previously recorded failing value.
- Both runs are retained. Neither tolerances nor original results were changed.

This reproduces both historical outcomes and localizes the first *recorded*
variation to the least-squares solution stage. It does not identify the cause
inside that stage. The transient `design / columns` array passed to lstsq was
not fingerprinted, nor were memory alignment, strides or backend dispatch.
Do not infer an LAPACK bug from these observations. Tiny coefficient variation
can materially affect this residual diagnostic; it is not evidence for physics.

## Verification

Both fit subprocesses completed successfully. The orchestrator explicitly
records the failed scientific-row comparison rather than treating it as a
successful replay. `--verify` recomputes the summary from saved artifacts and
checks hashes using the existing comparator; it passed. This command does not
rerun the fits or independently validate the spacetime solution.

## Next Batch

Capture the actual normalized lstsq inputs, layout and numeric backend details;
test coefficient-difference propagation using extended-precision evaluation on
the retained solutions. Separate solve-stage variability from contraction
roundoff before running the corrected radial-resolution sequence. No qualified
metric, ringdown prediction, or new physics has been established.
