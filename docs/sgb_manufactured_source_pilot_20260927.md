# Direct manufactured-source pilot

## Construction

For the previously verified polynomial four-field target, explicitly construct
the complete covariant metric perturbation and differentiate its112metric-jet
entries symbolically. At each of the6frozen coverage pilot coordinates, use
exact rational arithmetic to evaluate these derivatives and the existing exact
tangent Ricci implementation. Retain the8selected mixed-Ricci source entries
as rational numbers. This artificial source is NOT computed as design A times
a target solver vector.

Coordinates preserve the existing binary64-rounded spin/radius/u policy.
The manufactured field is evaluated consistently at x=p/r for this radius,
not the slightly different original binary64 x. Coordinate rationals are saved.
The source is artificial, not the scalar-Gauss-Bonnet physical source.

## Checks and results

Compare the direct symbolic metric derivatives with production native field
jets composed through the production local metric map. Compare the exact
tangent source with the production MP complex-step Ricci calculation.
Use100/120working digits, steps1e-50/1e-60,60saved source digits, and the
prespecified1e-70relative error gates (denominator1+abs(reference)).

- All6points pass both gates at both precisions.
- All8source entries per point agree at60digits across both numerical
  precisions and the exact rational source.
- Maximum relative metric-jet discrepancy:2.3036512625199694e-91.
- Maximum relative source discrepancy:2.5837817743845662e-95.
- Full6point exact-source/numerical reconstruction replay passes exactly.

These paths differ in perturbation differentiation and directional-derivative
arithmetic, but share geometry and tensor conventions. This is not wholly
independent physical validation or full-grid accuracy certification.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_source_pilot.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_source_pilot.py --verify
```

Both exit0,6workers for6independent pilot coordinates. Artifacts:
`data/derived/sgb-manufactured-source-pilot-v1/`,6point records and report with
exact sources, both numerical precision pairs, error metrics and input hashes.
Source script:`scripts/sgb_manufactured_source_pilot.py`.

## Next

Check representation of the exact coefficient vector through the saved rounded
constrained map, retaining projection error rather than silently substituting
the projection for the true target. Build a direct source cache for the full
training grid, with exact controls and precision checks. Then fit the artificial
source through the unchanged production design and compare recovered fields
and fresh residuals against the known field. Preserve any failure.

This pilot is not an end-to-end fit or a physical solution. The target has zero
asymptotic charge and vanishing horizon jets, so further benchmarks may be
needed to exercise nonzero boundary data. The24reserved physical validation
coordinates remain untouched. No qualification or new physics.
