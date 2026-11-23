# Manufactured-field representation diagnostic

## Construction

Solved T z = c in least squares, where T is the saved rounded n26,L30
constrained map and c is the unchanged exact dyadic manufactured coefficient
vector. Used SciPy gelsy with cond1e-11. This is a representation diagnostic,
not a fit to the artificial source. Both the original target and projected
field are retained. The source benchmark must continue to use the exact target.

Rank1543 equals the number of map columns. Recovered1592projected coefficients
at100/120digits agree at70digits; there are no80digit discrepancies here.
Native jets at the18inspected coordinates agree at40digits between90/110digits.
Exact-target jets reproduce the previous field artifact. Full solve, recovery,
and field-evaluation replay matches the saved solution and report exactly.

## Measured projection error

Maximum coefficient discrepancy:1.2764161306999267553e-14.
Maximum absolute field/derivative differences over18points and4fields:

| Quantity | Difference |
| --- | --- |
| Value | 2.1263823131388214e-14 |
| r | 2.4301253164775071e-12 |
| u | 3.4968232163725381e-12 |
| rr | 4.4761477801198211e-10 |
| ru | 1.1442163493751861e-9 |
| uu | 9.4169187909959004e-10 |

This observed projection is close in coefficients but has larger derivative
errors. It is not an invariant norm, rigorous representation lower bound,
irreducible error floor, or guarantee that another algorithm cannot improve
the representation. No physical error budget is inferred from these values.
No acceptance threshold was introduced retrospectively.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_representation.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_manufactured_representation.py --verify
```

Both exit0. Recovery uses32workers. Artifacts in
`data/derived/sgb-manufactured-representation-v1/`: original and replay
`projection.npz` arrays, `report.json`, and `replay.json`, retaining all recovery
records and pointwise native jets. Replay files use exclusive creation, not
overwriting. Source/input hashes are checked.

## Next

Build the direct manufactured-source cache over the full2313point training grid,
using the exact target rather than this projection. Preserve the direct metric
derivative construction and exact pilot controls, and compare numerical
precisions before fitting. In the eventual fit comparison, report target versus
projected versus fitted fields separately, so projection error is not hidden.

The artificial field has vanishing horizon data and zero charge; passing it
alone cannot establish general boundary accuracy. No sourced benchmark fit,
qualified physical solution, new physics, or continuum convergence is claimed.
The24reserved physical-validation coordinates remain untouched.
