# Exact Pilot Zero Checks

All98 mismatched pilot entries (14/18/18/14/18/16 per point) evaluate to
exact zero using rational directional derivatives of the mixed Ricci
tensor at the six specified binary64-rational coordinates. The mismatches
are confined to local jet columns12/13/14, the H3 value/r/u entries.

The exact tangent routine uses rational metric jets and the inverse
variation -g_inverse h g_inverse, propagating value/derivative pairs
through the stationary Ricci formula. No complex step or magnitude
threshold is used. Exact background and perturbation jets are evaluated
by symbolic substitution.

## Guard Failure And Corrected Path

The first exact checker used the existing compiled NumPy perturbation
map. Its rational-input assertion failed because that compiled path
introduced floating constants. No zero result was accepted from that
attempt. The original script remains intact; v2 constructs the map from
symbolic expressions and substitutes rational coordinates directly.

## Nonzero Controls

For columns12/13/14, all six nonzero selected components at each pilot
point (36 controls total) match both100/120-digit complex-step results at
75 serialized digits. Exact rational values are retained. Both the exact
zero audit replay and nonzero-control replay pass exact report equality.
These controls support the new tangent implementation locally; they do
not independently certify every tensor component, perturbation or point.

## Scope

This establishes pointwise exact zeros at the six pilot coordinates,
not a symbolic identity over all spacetime. It supports cancellation
noise as the reason for the pilot's precision-string failures. Original
complex-step values/failures remain retained; no entries were silently
thresholded and no fit was run.

## Artifacts

- `scripts/sgb_exact_tangent_ricci.py`: rational tangent implementation.
- `scripts/sgb_pilot_exact_zeros.py`: initial compiled-map guard failure.
- `scripts/sgb_pilot_exact_zeros_v2.py`: symbolic rational input audit.
- `scripts/sgb_exact_tangent_controls.py`: nonzero controls.
- `data/derived/sgb-pilot-exact-zeros-v2/report.json` and
  `data/derived/sgb-exact-tangent-controls-v1/report.json`: retained checks,
  exact nonzero values and provenance hashes.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_pilot_exact_zeros_v2.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_exact_tangent_controls.py --verify
```

Both completed successfully. Next either prove the relevant identities
symbolically or certify the affected columns pointwise across all324
proposed training coordinates before applying exact zero replacements
in a new operator-cache variant. Retain raw complex-step values and
nonzero controls. Pilot zeros alone do not authorize a global mask.
No physical discovery or qualified metric in this batch.
