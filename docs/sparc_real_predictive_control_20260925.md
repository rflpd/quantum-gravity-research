# First Real Predictive Control

## Scope and provenance

UGC07089 was selected before this calculation as the existing numerical control,
not by searching observed predictive probabilities. The frozen shape statistic
and priors are unchanged. Nine retained radii are used; the absent bulge is not
given an artificial free parameter. This is a conditional, selected-design check,
not a generative survey likelihood or an independent holdout.

Run: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv/bin/python -m scripts.sparc_real_predictive_control`

Artifacts: `data/derived/sparc-real-predictive-control-v1/design.json` (written
before inference) and `results.json`. The design retains the exact data, metadata,
membership, source receipts, implementation and protocol hashes, refinement
orders and acceptance gates. Source receipt checks passed before computation.
Previous result files were not overwritten.

## Result

- Posterior predictive shape-tail probability: **0.9461878427167557**.
- Conditioned log denominator: **-28.313831728060507**.
- Conditioned log numerator: **-28.369145892462534**.
- Stellar/amplitude/angle orders: 64/64/128, 128/128/256, 256/128/512.
- Maximum successive log-integral change: 4.974e-14; probability unchanged
  at reported precision.
- Difference from previously qualified physical-angle denominator: 5.684e-14.
- All predefined numerical gates pass. Valid prior mass is one to roundoff.

The observed shape mismatch is not unusually large under this conditional
baseline. A large tail probability is not the probability the model is true,
proof of GR, or evidence of new physics. It can also reflect conservative
posterior predictive checking or noise assumptions. No catalogue ranking or
sigma conversion has been made.

## Implementation and verification

The amplitude quadrature now optionally accumulates the frozen chi-square
survival-weighted numerator alongside its existing denominator. Both receive
the same positive-force domain normalization, which cancels in their ratio.
Signed components are retained; invalid total forces are excluded from the
explicit conditioned domain, not clipped. A zero resolved domain or nonfinite
tail integral raises an error instead of yielding a reportable probability.

All **45 SPARC tests pass**, including agreement with the earlier two-component
synthetic implementation, absent-bulge/signed-gas denominator consistency, and
empty-domain rejection. These checks do not qualify fixed quadrature across
arbitrary force-domain boundaries or establish observational accuracy.

One small control does not benefit from 32 processes. No jobs remain running.

## Next bounded batch

1. Cross-check this real numerator with adaptive stellar integration, including
   omitted-tail bounds, before expanding real-data use.
2. Predeclare and quantify sensitivity to correlated velocity errors on paired
   synthetic curves. The current independent-error assumption is not validated
   by a numerically stable integral.
3. Keep the eight policy-pending and three unresolved numerical cases visible.
   Do not silently remove them or restart the capped bulge cubature unchanged.

The broad quantum-gravity goal remains open. This batch establishes one usable
real-data diagnostic, not a bridge between theories or a discovery.
