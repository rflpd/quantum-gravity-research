# Full Refined Map and Paired Fit

## Full-map gate

Constructed all1543 allowed coordinates from the fixed binary64 null space
and QR factors, with three extended-residual triangular-refinement steps
and longdouble accumulation. Sixteen worker processes handle independent
column blocks. Saved both extended and rounded-binary64 maps.

Every full-map gate passes the unchanged1e-8 threshold:

| Metric | Extended | Rounded |
| --- | --- | --- |
| Map error | 8.55174e-11 | 8.55265e-11 |
| Gram error | 1.15968e-10 | 1.16061e-10 |
| Horizon constraint error | 1.22800e-10 | 1.23281e-10 |
| Null-space projection error | 6.17092e-10 | 6.17206e-10 |

Verification repeats all gates on the saved map, verifies its hash, and
reconstructs six prescribed columns exactly. It passes. This is not a
fresh reconstruction of every saved column on verification.

## Controlled fit

The rounded map replaces only the allowed-coordinate basis in the unchanged
factored degree26 fit implementation. Same1728+261 points, operators,
numeric weights, expansion policy and rcond. Parameters remain native
factored parameters. No post-fit horizon corrections in cached metrics.

| Metric | Unconditioned factored fit | Refined-map fit |
| --- | --- | --- |
| Rank/free | 1543/1543 | 1543/1543 |
| Scaled design condition | 6.86045e7 | 2.48976e7 |
| Cached interior max | 4.36682e-9 | 1.32680e-8 |
| Cached corner max | 1.45057e-6 | 2.60080e-5 |

Full fit replay passes with the unchanged comparison tolerance. This
contrasts with the failed unconditioned factored fit replay, but does not
make the new fit more accurate. Both cached residual measures worsen.

Fresh raw probes also worsen relative to the unconditioned factored fit.
At x=.0003,u=.934635 the residual changes1.09410e-7->2.12660e-7;
at x=.9993,u=.997 it changes1.61390e-7->5.14565e-6. The same12 points
are evaluated at90/110digits, without horizon corrections in either arm.

After native diagnostic horizon corrections, signed ingoing rr at true-root
offset1e-10 is:

| u | Unconditioned factored | Refined-map fit |
| --- | --- | --- |
| .137 | 2.29044e-7 | -1.64065e-6 |
| .731 | -6.74424e-7 | -2.80228e-6 |
| .9999 | 7.60176e-7 | -3.11550e-7 |

Two angles worsen; the near-axis angle improves. Original/replay corrected
rr strings are identical on this grid. All90/110 exterior residual vectors,
horizon rr strings and boundary data match to the saved40significant digits.
The full90-digit exterior diagnostic replay passes. A separate horizon
diagnostic replay has not been run this batch; precision agreement is not
the same claim. Component errors are chart-dependent, not invariant norms.

## Interpretation

Passing coordinate-map gates and a smaller condition number do not imply
more accurate residuals. The large parameter-coordinate entries remain,
so cancellation during design assembly and parameter recovery is a
plausible contributor, not an established diagnosis. Do not adopt this
fit as the new best physical metric or change weights to hide the failure.

Next instrument a retained replay to save solve vectors, then compare
selected design rows and parameter recovery against extended or arbitrary-
precision contractions while freezing the accepted map and operators.
Existing fit reports do not save the intermediate solve vectors. This separates assembly/recovery
error from the remaining equation-fit error before another expensive fit.
Preserve the unconditioned and preconditioned outcomes, including failures.
No resolution convergence, qualified metric or new physics.

## Artifacts and reproduction

Maps: `data/derived/sgb-refined-coordinate-map-v1/`.
Fits and probes: `data/derived/sgb-refined-precondition-fit-v1/`.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refined_coordinate_map.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refined_precondition_diagnostics.py --mode exterior --digits 90 --verify
python3 scripts/sgb_refined_precondition_check.py
```

Fit and replay were run using `sgb_refined_precondition_fit.py`, initially
without then with `--verify`; both reports use exclusive creation. Do not
overwrite the saved replay to repeat it. Original rejected-map scripts and
failed gates remain unchanged. Dependencies and input hashes are retained.
