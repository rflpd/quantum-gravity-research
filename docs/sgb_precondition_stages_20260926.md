# Coordinate-Map Construction Diagnosis

## Evidence-led follow-up

The rejected coefficient-norm preconditioner was not rescued by merely
reevaluating its final matrix products in longdouble. This batch changes
the construction of selected columns while retaining the same binary64
null space Z and QR factors Q,R of MZ. No field-equation fit is run.

Selection is prescribed by the original map: three largest map-error
columns, three largest horizon-constraint-error columns, plus first,
middle and last controls. Their union is0,771,1539,1540,1541,1542.

For each selected column j:

1. Solve Rv=e_j in binary64.
2. Apply three iterative-refinement corrections, evaluating residuals and
   accumulating corrections in63-bit-mantissa longdouble; correction
   solves remain binary64.
3. Form t=Zv with longdouble accumulation, preserving longdouble output.
4. Compare Mt with Q[:,j] and check the horizon rows times t.

## Result

| Column | Original map error | Reconstructed map error | Reconstructed horizon error |
| --- | --- | --- | --- |
| 0 | 2.149e-16 | 1.976e-16 | 2.597e-15 |
| 771 | 2.490e-13 | 3.972e-14 | 6.142e-14 |
| 1539 | 2.156e-8 | 3.382e-11 | 6.300e-11 |
| 1540 | 5.159e-8 | 8.552e-11 | 1.228e-10 |
| 1541 | 1.953e-8 | 2.654e-11 | 4.684e-11 |
| 1542 | 1.067e-8 | 1.597e-11 | 3.614e-11 |

At the worst original column, the map error falls about603-fold. This
is a selected-column construction result, not a new fit or convergence.
It does not establish a passing full Gram matrix or the accuracy after
rounding reconstructed columns back to binary64.

## Signed decomposition

For original column t0 and reconstructed inverse column v, the map error
is decomposed into:

```
M*t0 - Q*e = M*(t0-Z*v) + (M*Z*v-Q*(R*v)) + Q*(R*v-e)
```

Signed vectors are saved in `signed-components.npz`, ordered total,
construction difference, factorization contribution, refined triangular
contribution, closure. Their maxima must not be added as if signed sums.
Maximum closure error is1.216e-13 with longdouble arithmetic.
The full selected-column audit replay passes; all saved signed-component
arrays are exactly equal on that replay.

The construction-difference term dominates the original worst errors.
This term includes changes to the solve arrangement, iterative refinement
and accumulation; it does NOT isolate those three effects individually.
Remaining selected errors largely match the frozen QR factorization term.
The improved construction is therefore worth a full-map test, but cannot
yet replace the rejected candidate.

## Next gate

Construct the entire map with the tested method, preferably in independent
column blocks using bounded workers. Test both preserved-extended and
rounded-binary64 variants against the original full-map, Gram, horizon
and span tolerance1e-8. Preserve either failure. Only a passing candidate
may be used for the paired fit and unchanged residual probes. Earlier
failed fit replay and horizon regression remain unresolved.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_precondition_stage_audit.py --verify
```

Artifacts: `data/derived/sgb-precondition-stage-audit-v1/`.
Source hashes are retained in the report. The original candidate, failed
gate evidence and all fit outcomes remain unchanged. No new physics.
