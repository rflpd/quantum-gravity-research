# Factored Horizon Compatibility

## Purpose

Before fitting the new infinity/axis-factored representation, check that
imposing the remaining horizon conditions preserves the legacy allowed
polynomial space. This is a compatibility test, not a field-equation solve.

`sgb_factored_map.py` constructs the map from factored parameters into
legacy Chebyshev/Legendre coefficients using polynomial multiplication.
The constant c is retained. This map is for constraints and comparison;
final physical evaluation must use the unexpanded factored representation.

The remaining rows enforce horizon nullness, constant angular velocity,
and the existing coefficient-space constant-surface-gravity conditions.
The horizon remains compact x=1 to match the prior experiment. The tiny
difference between its binary64 radius and the true Kerr root has NOT
been removed or silently folded into this comparison.

## Results

All null spaces use the unchanged rcond=1e-11. The transformed horizon
rows are normalized after mapping. An orthonormal basis of the mapped
new null space is projected into the old null space and vice versa.

| n,L | Parameters | Horizon rank | Old/new free | Max projection error, both directions | Legacy constraint leakage |
| --- | --- | --- | --- | --- | --- |
| 6,6 | 80 | 13 | 67/67 | 7.779e-14 | 2.606e-14 |
| 22,30 | 1340 | 49 | 1291/1291 | 4.601e-11 | 3.405e-11 |
| 26,30 | 1592 | 49 | 1543/1543 | 6.871e-11 | 1.503e-10 |
| 30,30 | 1844 | 49 | 1795/1795 | 1.611e-10 | 2.025e-10 |

The coefficient map is additionally checked with a fixed-seed parameter
vector at three exterior points against direct 80-digit factored jets.
Maximum componentwise error divided by 1+abs(reference) is 1.3114e-10
over the working resolutions. This checks map implementation, not the
accuracy of a fitted metric. All comparisons pass the prespecified 1e-8
gate; finite errors are retained rather than labeled exact equality.
Full numerical replays at n22/26/30 all pass with the existing comparison
tolerances and matching dependency hashes.

## Next Experiment

Build the equation design matrix by evaluating the factors directly, not
by expanding into the cancellation-prone old coefficients. Retain the
same 1728 original and 261 added points, cached local operators and fixed
numeric component weights. Begin with degree26 as the retained reference.
Save factored parameters as the authoritative solution. Evaluate fresh
far-field, interior, axis-adjacent and true-horizon probes before deciding
whether to extend to the full degree22/26/30 sequence.

Do not infer convergence from equal parameter counts. The remaining
horizon constraints and solve are still floating-point operations, and
the changed basis may alter conditioning. Prior fit replay failures remain
unresolved and must not be erased. No metric qualification or new physics.

## Reproduction

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_horizon_audit.py --n 22 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_horizon_audit.py --n 26 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_horizon_audit.py --n 30 --verify
```

Reports: `data/derived/sgb-factored-horizon-audit-v1/degree-{n}.json`.
Each includes dependency hashes and scalar diagnostics. New reports use
exclusive creation; none of the existing fits were changed.
