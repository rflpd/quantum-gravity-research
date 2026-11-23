# Arbitrary-Precision Parameter Recovery

## Controlled intervention

Recovered all1592 native parameters from captured binary64 T and
alpha=solution/columns. The division remains frozen binary64, as in the
previous contraction audit. Each dot product is evaluated at80 and100
decimal digits using16 workers. All70-significant-digit output strings
agree, and a full all-parameter replay passes. Maximum change from the
original binary64 parameter recovery is1.49022e-13.

The decimal strings remain authoritative through native field-jet and
residual evaluation. This is recovery only, not a refit or a restoration
of precision lost in the original design or solve.

## Fresh probes

Same12 raw exterior probes and six corrected true-horizon probes as
before, now evaluated at90/110digits with complex steps1e-45/1e-55.
All saved40-significant-digit residual vectors/rr strings agree. Input and
source hashes pass. Horizon boundary identities, ingoing background metric
and tensor round-trip checks pass.
Both full90-digit exterior and horizon diagnostic replays pass. Separate
110-digit diagnostic replays were not run; those initial runs were compared
against the90-digit results as stated above.

The raw near-horizon exterior residuals improve substantially:

| x,u | Original recovery | Arbitrary-precision recovery |
| --- | --- | --- |
| .9993,.934635 | 5.15623e-7 | 3.26634e-8 |
| .9993,.997 | 5.14565e-6 | 6.08047e-7 |

Far-field and middle-radius changes are small and mixed. At
x=.0003,u=.934635,2.12660e-7 becomes2.12697e-7; at the same x and
u=.997,3.36708e-7 becomes3.36644e-7.

After diagnostic horizon corrections, signed ingoing rr at offset1e-10:

| u | Original recovery | Arbitrary-precision recovery |
| --- | --- | --- |
| .137 | -1.64065e-6 | -1.97843e-6 |
| .731 | -2.80228e-6 | -2.78216e-6 |
| .9999 | -3.11550e-7 | -1.38894e-6 |

Thus two of three corrected angles worsen. Accurate parameter recovery
removes one arithmetic error but does not produce a globally improved
metric. The earlier raw/cache improvement cannot be promoted into a
convergence or horizon-regularity claim. Raw exterior and corrected
ingoing horizon components are different diagnostics, not interchangeable
norms. Finite offsets are not a horizon-limit proof.

## Next action

Audit the captured emitted design rows at arbitrary precision, including
the map contraction, column normalization and frozen alpha division.
Distinguish direct arithmetic defects from the indirect change in a
least-squares solution before rebuilding any design matrix. Retain the
recovery-only result as a control; do not select the numerically fortunate
original rounding because one corrected angle looked smaller.

No high-precision solve, convergence, qualified black-hole metric or new
physics has been established.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_mp_recovery.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_mp_recovery_probes.py --mode exterior --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_mp_recovery_probes.py --mode horizon --digits 90 --verify
python3 scripts/sgb_mp_recovery_check.py
```

Artifacts: `data/derived/sgb-mp-recovery-v1/`. Reports record hashes,
precision and scope. All fit, replay, map failure and contraction-control
artifacts remain unchanged.
