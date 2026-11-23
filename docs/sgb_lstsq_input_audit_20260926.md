# Actual Least-Squares Input Audit

## Batch

The preceding coefficient-propagation batch made progress: it separated
coefficient sensitivity from residual-evaluation roundoff. This batch captures
the exact transient normalized matrix and RHS passed to NumPy lstsq, with
before/after hashes, strides, contiguity, alignment flag and address modulo64.
Two fresh sequential fit processes are retained under
`data/derived/sgb-fit-stage-audit-v2/`; the runner is
`scripts/sgb_lstsq_input_audit.py`. Original solver math is unchanged.

## Results

- Actual matrix (13824 by1347) and RHS values match byte-for-byte across runs.
- Both are unchanged by lstsq. Both matrices are C-contiguous, strides
  (10776,8), address modulo64=16. RHS stride8 and modulo64=16 also match.
- All recorded fit-stage arrays, coefficients and residuals match exactly.
- Both runs reproduce the previously failing interior scaled maximum
  5.2771611338527176e-8. Both fail comparison to the original saved row.
- These two runs therefore do NOT identify the cause of the variation seen
  between the two less-instrumented v1 runs. Instrumentation itself changes
  allocations; absent variation in this pair does not establish general
  determinism or implicate a particular library bug.
- Loaded numerical libraries include the system ATLAS libblas.so.3.10.3 and
  liblapack.so.3.10.3, plus SciPy wrappers. Full NumPy/SciPy configuration,
  Python versions and platform metadata are retained in stages.json.

## Thread-Control Qualification

OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS were set to1. These
are recorded settings, not measurements of the loaded ATLAS runtime. Earlier
single-thread descriptions should be read with this limitation. A check for
threadpoolctl found that it is not installed; no packages were changed.

## Verification and Next Decision

Both fit processes exit zero, but each comparison to the original scientific
row is explicitly recorded as failed. Saved-artifact summary `--verify` passes;
that check does not rerun or qualify the fits. No tolerances changed, and all
historical outcomes remain available. No new physics or qualified metric.

Avoid repeatedly running the same setup until it happens to pass. Next use a
bounded controlled solver comparison (same exact normalized inputs, independently
specified LAPACK driver), record actual runtime/backend details, and evaluate
the resulting coefficient and held-out residual spread. Keep this numerical
uncertainty distinct from resolution convergence. The corrected radial sequence
remains required before any metric qualification or ringdown prediction.
