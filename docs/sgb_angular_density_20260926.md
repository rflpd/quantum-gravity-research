# Angular training-density control

## Setup and provenance

Increase angular training nodes24->36, keeping48 radial nodes, generating
interval [.01,.99], radial degree26/angular degree30, saved26/26 component
weights, constraints and rank cutoff unchanged. The actual quadrature nodes
shift with the count; the generating interval and rule do not. Total training
points increase1152->1728. Assemble the new cache with16 single-threaded workers.

Copy the prior25 interior and16 corner holdout operators/targets exactly.
Assert their array equality, radial-node equality, scalar hash and input-cache
hash. Eight spot reassemblies span inner/outer and angular locations plus two
holdouts; all match exactly. This is not full independent cache regeneration.
New code, scalar, cache and predecessor hashes are recorded. The source model
and old scientific variants are unchanged.

## Results

| Diagnostic |24 angular nodes|36 angular nodes|
|---|---:|---:|
|Condition number|5.40936e6|5.40952e6|
|Rank/free coefficients|1543/1543|1543/1543|
|Cached interior scaled max|6.86676e-7|6.89226e-7|
|Cached corner scaled max|8.59225e-6|8.71293e-6|
|Fresh corrected exterior scaled max|4.34959e-6|4.34810e-6|
|Corrected rr at u=.9999,offset1e-10|5.91760937e-4|5.91776967e-4|

The corrected exterior maximum improves by only about0.034%, while the cached
corner maximum worsens by about1.4%. The corrected near-axis horizon residual
is slightly worse, not appreciably reduced. The other two horizon angles show
small mixed changes; all six signed comparisons are saved.

Thus this density increase does not cure the high-degree residual problem.
It does not rule out effects of radial density, coverage, another sampling
rule, or all possible discretization errors. It does argue against repeatedly
adding angular points with this same rule as the next default action.

## Verification

Cache provenance/spot replay, fit replay, both90/110digit horizon replays,
the twelve-point fresh exterior replay and the aggregate comparison replay
passed unchanged checks. Signed horizon residual/metric/source values agree
at saved50-digit precision between steps1e-45/1e-55 and90/110digits.
Holdouts remain unfitted, and numeric component weights are asserted equal.
These tensor-component errors are not physical observables or invariant norms.
No convergence, qualified metric, QNM prediction or new physics is established.

## Next bounded batch

Stop increasing this angular density absent new evidence. Audit remaining
asymptotic boundary constraints between collocation nodes and in coefficient
space, because sampled small residuals have already hidden boundary leakage
elsewhere. In parallel or subsequently, evaluate source/operator accuracy on
representative actual training nodes and propagate measured perturbations
through the fixed solve. Separate a boundary-conditioning cause from arithmetic
noise before committing to a much more expensive high-precision global fit.
Any change must retain the same independent corrected holdouts and failures.

## Reproduction

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_cache.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_fit.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_horizon.py --digits 90
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_horizon.py --digits 110
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_exterior.py --lmax 30
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_angular_density_comparison.py
```

Each accepts `--verify`. Outputs live in `data/derived/sgb-angular-density-*`:
cache, fit, horizon and exterior directories. The comparison report is in the
fit directory. A cache verification uses spot reassembly and hashes, not a
second full assembly. All prior baseline reports remain intact.
