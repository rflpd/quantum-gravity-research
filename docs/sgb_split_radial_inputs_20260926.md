# Radial Resolution Inputs

## Controlled sequence

Prepare radial degrees22and30 around the verified degree26 split-design
fit, keeping angular degree30, the same1989training points, physical
component weights and rcond1e-11. This batch prepares coordinate maps and
the261added equation expansions only; it does not produce the new full
design matrices or fits.

Use the exact same map construction: binary64 horizon null space and QR,
three extended-residual triangular-refinement steps, extended accumulation,
then retain extended and rounded maps. The same four full-map gates stay
at1e-8. Two preparation processes ran concurrently with8workers each.

## Map results

| Degree | Free coordinates | Rounded map error | Gram error | Horizon error | Span error |
| --- | --- | --- | --- | --- | --- |
| 22 | 1291 | 3.02784e-11 | 4.15124e-11 | 3.45542e-11 | 1.53229e-10 |
| 30 | 1795 | 1.46155e-10 | 1.93355e-10 | 2.00394e-10 | 6.42729e-10 |

Both extended and rounded maps pass. This confirms compatible numerical
coordinates, not physical field-equation accuracy or convergence.

## Added equation expansions

Each degree reuses the same frozen75-digit local operators and sources.
Multiply by that degree's binary64 factored basis at100digits, then round
the expanded equations to binary64, matching the established degree26
policy. Expansion shapes are261x8x1340and261x8x1844.

Verification reruns all four gates on the whole saved map, reconstructs
six prescribed map columns, and recomputes four added expansions at
indices0,107,108,260. It also checks input/source/artifact hashes. This is
not a second reconstruction of every map column and every expanded row.

The common-input check compares all261point coordinates and source targets
against degree26 exactly, checks finite expanded arrays, and recreates four
degree26expansions through the new degree-parameterized implementation.
Both degree verification runs pass. Common coverage and source targets
match degree26exactly; all four fresh degree26reference expansions also
match exactly. These checks do not establish convergence.

## Next batch

1. Build complete split-product designs for degrees22and30 with the same
   algorithms used for degree26, preserving the degree26reference.
2. Validate prescribed product and normalized solver rows against MP
   references, without changing the accuracy gates or physical weights.
3. Solve each retained design, save solve vectors, and recover native
   parameters at sufficient precision with the same70-digit agreement gate.
4. Replay fits and evaluate the identical fresh exterior and true-horizon
   residual probes, plus successive field/derivative differences.
5. Report every resolution outcome. Shrinking one maximum is not enough:
   look for consistent refinement across fields, derivatives and regions.

The earlier radial sequence failed convergence; improved arithmetic does
not erase that result or guarantee that this sequence will converge. No
new physics, observational discovery or qualified metric is claimed.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_inputs.py --n 22 --workers 8 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_inputs.py --n 30 --workers 8 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_split_radial_input_check.py
```

Artifacts: `data/derived/sgb-split-radial-inputs-v1/`, with separate degree
directories and common-input report. Old caches and all failed outcomes
remain unchanged.
