# Reusable Added-Point Operators

## Purpose

Previous batch made progress by confirming the wider-map improvement of axis
coverage while preserving the failed baseline replay. This batch prepares a
fixed-coverage resolution test without repeating geometry assembly at every
polynomial degree. No grid, fit, model or boundary condition changes occur.

`scripts/sgb_added_local_cache.py` recomputes local operators and sources at all
261 added points (108 radial plus153 angular) using100digits and complex
step1e-45. It serializes the8x24 local operator and8-component source at75
significant digits, rather than saving only degree-specific expanded equations.
Sixteen process workers share initialized geometry functions within each worker.

Outputs: `data/derived/sgb-added-local-cache-v1/local-operators.npz` and
`report.json`. Compressed cache size:1,915,701bytes. Prior caches remain intact.

## Validation

Every serialized operator was read back and expanded into the frozen binary64
radial26/angular30 basis at high precision before rounding to double. All261
expanded matrices and target vectors match their previous saved HP counterparts
exactly. Maximum local-operator serialization error is4.983e-70 absolute.

Input reports and all their recorded hashes were checked before assembly.
Unique coverage count261 is asserted. `--verify` checks all artifact hashes and
reassembles seven prespecified point indices (0,35,107,108,150,215,260) from
geometry, comparing serialized operators/targets exactly. All seven checks pass.
These are fresh same-implementation reassemblies, not independent scientific
review. The verifier does not regenerate all261 rows.

Exact expansion agreement establishes compatibility with existing26/30 rows,
not physical accuracy or general precision independence. Earlier80/100digit
checks remain the precision controls for those rows. Old1728 training rows
still use the double cache; nullspaces and solves also remain double precision.

## Next Batch

Expand this fixed local cache for radial22 and30 at angular30, retaining the
validated26 reference. Run the three covered fits with unchanged numeric
weights, boundary formulation and training/validation separation. Retain any
reference/replay failures, then compare corrected exterior/horizon residuals
and field derivatives. Only a demonstrated refinement trend can support a
convergence claim; the recent fixed-degree gains are not one. No qualified
metric, ringdown prediction or new physics established.
