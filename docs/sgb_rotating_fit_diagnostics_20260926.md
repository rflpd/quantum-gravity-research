# Rotating Fit Diagnostics

## Scope

24 controlled fits reuse the frozen pilot's 60 training and 20 off-grid points
at spin 0.85. No new observations, source implementation, or physics claim.
The preceding sampled derivative/cache audit passed; the original rotating
pilot remains unqualified.

Run `env OPENBLAS_NUM_THREADS=1 python3 scripts/sgb_rotating_fit_diagnostics.py`.
Use `--verify` for exact report replay. Coefficients, per-component residuals,
ranks, conditions, and input/script hashes are retained in
`data/derived/sgb-rotating-fit-diagnostics-v1/report.json`.

## Controlled Changes

- Degrees (4,4) and (6,6).
- Original tt/tphi/rr/uu equations; those plus ru; or all eight potentially
  nonzero mixed components, including ur/phiphi/phit.
- Per-row operator norm or one RMS operator-row norm per component over the
  training points. Neither is an invariant physical weighting.
- Original necessary boundary constraints or those plus constant first-order
  surface gravity. Its constant value remains free.

Surface-gravity rows use the original pilot's formula, sampled at 2*lmax+7
positive angular locations. Constancy is checked at a different 31-point grid
spanning negative and positive angles. This is not a new independent derivation
of that formula or a proof of full horizon regularity.

## Results

The original two fits reproduce their stored residuals and coefficients within
explicit numerical regression tolerances. All 24 systems have full column rank.
Adding surface-gravity constraints reduces free coefficients from 38 to 34 at
degree 4 and from 82 to 77 at degree 6.

Selected maximum absolute off-grid mixed-Ricci residuals:

| Equations / weighting / kappa | Degree 4 | Degree 6 |
| --- | ---: | ---: |
| Original / row norm / free | 4.84801 | 3.84054 |
| Original / row norm / constant | 2.70386 | 2.19391 |
| All / row norm / constant | 1.40722 | 0.240066 |
| All / component RMS / constant | 1.33416 | 0.296700 |
| All / component RMS / free | 0.675472 | 0.220727 |

Constant-kappa cases have angular peak-to-peak variation at most 1.71e-13;
this reflects an imposed constraint, not an independent physical prediction.
The lowest residual case without that constraint retains variation 0.0221.
Component-RMS weighting can worsen conditioning substantially (up to 334821).
Scaled training RMS values are not directly comparable between different
weightings, nullspaces or equation sets.

## Decision

DIAGNOSTIC_ONLY. Residuals remain substantial. The equations and weighting
affect the result; enforcing constant kappa alone does not resolve the failure.
Two simultaneous radial/angular orders do not establish convergence. Fitting
all nonzero components removes withheld-component validation, though off-grid
checks remain. Some mixed components are algebraically related, so fitting all
of them also changes effective weighting rather than adding eight independent
equations. Repeated use of the same test points makes these development tests,
not a fresh final validation set.

Next: separately refine radial and angular resolution, using a denser training
grid and newly assembled off-grid points, with the constant-kappa all-component
row-norm setup as a diagnostic reference (not a qualified or final method).
Check sensitivity to component weighting and recover the known static limit
before any attempt at ringdown predictions. No observational inference or new
physics is supported by this batch.
