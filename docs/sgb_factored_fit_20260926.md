# First Factored Refit

## Controlled change

Degree26,L30 fit in factored coordinates, using the same 1728 original
training points plus 261 added points, local operators, numeric component
weights, and rcond=1e-11. Horizon constraints remain compact x=1. New
parameters are authoritative; no conversion to old coefficients for probes.

`sgb_factored_basis.py` evaluates factors directly in binary64. It agrees
with the high-precision evaluator on fixed-seed vectors at five prescribed
points for n6/22/26/30; maximum relative jet error is 1.232e-12. Added local
operators retain their 75-digit serialization and are multiplied by the
new binary64 basis at 100 digits, then rounded to binary64, matching the
prior expansion arithmetic policy. Sixteen workers built these 261 rows.

## Fit outcome

| Quantity | Prior degree26 | Factored degree26 |
| --- | --- | --- |
| Rank/free | 1543/1543 | 1543/1543 |
| Column-scaled design condition | 1.30870e7 | 6.86045e7 |
| Cached interior scaled max | 6.58272e-8 | 4.36682e-9 |
| Cached corner scaled max | 5.55682e-7 | 1.45057e-6 |

Full fit replay FAILED the unchanged comparison tolerance: the corner
maximum changed from 1.4505691368202354e-6 to 1.4816166218574154e-6.
The replay uses the saved added expansion; it is not a fresh assembly.
Both parameter sets and all diagnostics are retained in `replay.json`.
No tolerance relaxation or selection of the better retry was performed.

## Fresh residual probes

Twelve prescribed points, six radii and two angles. Both arms use raw
fits WITHOUT analytic horizon corrections, so this is not the earlier
horizon-corrected comparison. Frame_r4 is neither an invariant norm nor
a true-horizon regular tetrad.

At u=.9346353082573287:

| x | Old raw | Factored raw |
| --- | --- | --- |
| .03 | 2.49252e-8 | 2.05864e-9 |
| .003 | 9.28703e-6 | 5.51594e-8 |
| .0003 | 1.15714e-3 | 1.09410e-7 |
| .239 | 8.39030e-9 | 1.02044e-9 |
| .769 | 2.68693e-9 | 9.95739e-10 |
| .9993 | 1.22075e-7 | 1.46883e-7 |

At u=.997 the farthest residual falls from 7.03315e-4 to 1.57604e-7,
but near-horizon x=.9993 worsens from 5.77830e-9 to 1.61390e-7.
The 90/110-digit runs agree in every saved 40-significant-digit component
of both fits' residual vectors, using steps1e-45/1e-55. High-precision
evaluation does not make the fit or its input coefficients high precision.
The full 90-digit probe replay passes. Four fresh added-row expansions
(indices0,107,108,260) match the saved matrices and targets exactly; source
hash checks pass. Fit parameter replay differences reach 1.810e-15 and
the fit replay remains FAILED. A passing evidence audit does not override it.

## Interpretation and next action

There is a substantial distant-error reduction in the original fitted
solution when infinity conditions are structural. This is a numerical
result, not a physical departure from GR. It comes with poorer solve
conditioning, worse horizon-adjacent errors, and a failed fit replay.
No global improvement, convergence or qualified metric is established.

Next audit true-horizon nullness, angular velocity and surface gravity
directly from factored parameters, including both saved fit outcomes.
Evaluate any diagnostic horizon corrections using these native jets;
do not expand to the legacy coefficients and reintroduce infinity leakage.
Quantify replay sensitivity separately from boundary and truncation errors
before launching the full radial sequence.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_basis_audit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_fit_probes.py --digits 90 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_fit_check.py
```

Fit command was `python3 scripts/sgb_factored_fit.py`, then the same command
with `--verify`, with the single-thread environment above. Outputs use
exclusive creation, including the failed replay: do not overwrite them
to rerun. First-run fit and probes, fit replay, expansion cache, and evidence
checks live in `data/derived/sgb-factored-fit-v1/`. Source/input hashes are
recorded. Scripts and all prior fits are retained locally.
