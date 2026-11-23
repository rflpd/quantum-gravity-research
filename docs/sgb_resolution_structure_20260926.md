# Residual Localization And Coefficient Tails

All1989 normalized fitted equations were evaluated in extended precision
for each frozen degree22/26/30 solve, then multiplied by the saved component
norms. These are stored-matrix residuals, not fresh tensor evaluations.
Separate coefficient summaries use the saved decimal parameters and the
native A/B/C/E layout. Full diagnostic replay passes exactly.

## Residual Localization

The worst scaled training residual is the mixed component(1,2) at all
three degrees, always at compact radial coordinate x=.9967:

| Degree | Index | u | Scaled maximum |
| --- | --- | --- | --- |
| 22 | 1798 | .9858079820731671 | 6.481409726e-8 |
| 26 | 1983 | .9963 | 6.631227421e-8 |
| 30 | 1780 | .43604216581217475 | 6.136626948e-8 |

The108 added radial points contribute the largest regional normalized
residual L2 at each degree, despite being far fewer than the1728 original
points. Region sizes are reported; sums are not averages or per-point
comparisons. All component maxima/locations and regional summaries are
retained, not just the worst entries.

## Basis Tails

For each block, sum absolute coefficients over angular/radial indices.
The last-three angular-mode L1 fraction for E grows from2.03087e-9 to
2.57478e-9 to5.01955e-9 across radial degrees22/26/30. Its corresponding
radial fractions are7.84072e-10,1.23019e-9,7.89911e-10. The other blocks
also lack a uniform tail reduction across this sequence.

These small representation-dependent coefficient fractions are not field
or derivative error bounds. Derivatives can amplify high-order terms,
and noisy coefficients or conditioning can resemble truncation effects.
The result motivates a controlled test, not a conclusion that angular
resolution is insufficient.

## Next Controlled Test: Fixed Radial Degree26

Before seeing new outcomes, fix angular degrees26,30,34 with degree30
as the existing reference. Keep the1989 points, operator/source inputs,
component weights, basis conventions, cutoff1e-11, split arithmetic and
parameter recovery policy unchanged. Change angular degree only.

1. Build degree26/34 angular maps and added expansions. Require existing
   map gates and confirm the angular30 implementation reproduces reference
   arrays where applicable. Do not relax map gates on failure.
2. Build and replay full designs; apply exact-entry and fitted-action
   checks with their established gates. Save all failures and rank losses.
3. Recover parameters at100/120 digits, replay fits, then compare fresh
   raw exterior and diagnostic corrected-horizon residuals at90/110.
4. Compare native fields/derivatives in the same decimal-coordinate
   convention. Include fresh uninspected validation points, selected and
   recorded before solving; existing probes remain regression controls,
   not independent discovery validation.
5. If angular refinement also fails to stabilize the fields/residuals,
   do not continue enlarging the basis blindly. Investigate conditioning,
   input sensitivity under refitting or boundary formulation with separately
   controlled experiments. No qualified metric without convergence.

The angular experiment is planned, not yet built or run in this batch.
It is an implementation/model-validation test, not new physics.

## Artifacts

`scripts/sgb_resolution_structure.py` and
`data/derived/sgb-resolution-structure-v1/report.json` retain complete
per-component residuals, coefficient tail sequences and source/input hashes.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_resolution_structure.py --verify
```

This completed successfully. Previous negative results and all fits remain
unchanged. No new fit, qualified metric or new physics in this batch.
