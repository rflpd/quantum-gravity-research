# Native Factored Horizon Audit

## Method

Evaluate the legacy degree26 fit, the first factored fit, and its failed
replay at the true Kerr root using their native parameters. Do not expand
factored parameters back into legacy coefficients. Apply the existing
diagnostic nullness, surface-gravity and angular-velocity profiles using
native field jets. These profiles are not a refit or a global solution.

Probe u=.137,.731,.9999 at radial offsets1e-8 and1e-10 above the true
root. Transform the corrected mixed Ricci equation residual to ingoing
covariant components with the background Kerr Jacobian. Check the exact
ingoing background metric, tensor round trip and trace, and check all three
corrected horizon conditions. All checks pass; maximum recorded
boundary/roundtrip/trace error is5.589e-90 at90digits. Background-metric
identity is separately asserted below1e-50.

## Results

Signed corrected ingoing rr residual at offset1e-10:

| u | Old degree26 | Factored | Factored replay |
| --- | --- | --- | --- |
| .137 | 3.87309e-7 | 2.29044e-7 | 2.25448e-7 |
| .731 | -5.37334e-7 | -6.74424e-7 | -6.76454e-7 |
| .9999 | -3.42526e-7 | 7.60176e-7 | 7.62115e-7 |

The .137 angle improves; the other two worsen. Near the axis the
magnitude worsens about2.22-fold and the sign changes. Maximum replay
change is3.597e-9, smaller than the representation changes1.371e-7 to
1.103e-6. The failed fit replay is therefore not an adequate explanation
for this horizon regression. That failure still stands.

Raw factored horizon defects are larger than legacy defects on this grid.
At u=.9999, nullness=-9.951e-15, kappa variation=-1.149e-12, and H2-H4
variation=1.478e-14; the corresponding old values are-1.093e-16,
-5.816e-14 and-3.564e-15. Removing these defects diagnostically leaves
the nonzero residuals in the table, so boundary values alone are not the
remaining problem.

90/110-digit calculations (complex steps1e-45/1e-55) agree in all saved
40-significant-digit rr strings and all boundary data. Six old-fit rr
results match the previous legacy horizon audit to40digits. These are
same-implementation consistency checks, not independent physical review.
Full90-digit audit replay passes;110-digit initial evaluation is precision-
compared, but a separate110-digit replay was not run in this batch.
Nearby finite offsets giving similar results do not prove a horizon limit.
The components are chart-dependent, not invariant error norms.

## Next action

Before a new full radial sequence, test a numerical coordinate
preconditioner: orthonormalize the allowed factored subspace in the legacy
coefficient norm while retaining direct factored evaluation. This leaves
equations, samples, numeric weights and the allowed space unchanged, but
may reduce the worsened design conditioning. Audit that map and then run
a paired degree26 fit, replay, and identical fresh probes. Do not change
physical weights or select a best retry. Neither convergence nor a
qualified metric nor new physics has been established.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_horizon_residual.py --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_horizon_residual.py --digits 110 --verify
python3 scripts/sgb_factored_horizon_check.py
```

Artifacts: `data/derived/sgb-factored-horizon-residual-v1/`.
Helper: `scripts/sgb_native_horizon.py`.
Both precision reports and comparison report retain input/source hashes.
Original fit reports, failed replays and all prior controls are unchanged.
