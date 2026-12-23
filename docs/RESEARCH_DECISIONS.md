# Physics research decisions

Keep the active choice first. Link the full evidence instead of duplicating it.

## 23 December 2026 — keep replication, retire tuning the order 40 example

**What worked.** [Calculations and assumptions](modular_bootstrap_december_20261223.md#follow-up-at-orders-40-and-200)
show a strict improvement from including spin at one fixed order, even
allowing extra levels. Two related numerical runs reached order 200.
Both shared a seed and equations. The published target was already known.

**What changed scientifically.** We can distinguish two finite mathematical
tests. No stronger overall bound or new physical prediction follows.
Order 100 without spin already beats our order 40 result. An internal
referee checked the implementation and separately tested endpoint signs,
with access to our construction. This leaves shared assumptions exposed.
Novelty and an independent derivation remain open.

**What to do next.** Before allocating a larger solver run, use one bounded
primary-source review to look for a directly comparable finite benchmark
and the best spin-sensitive result at the same assumptions. Record c,
order convention, vacuum terms, allowed spins, twist cut and uncertainty.
If comparable data exist, freeze the comparison rule and reproduce them.
Otherwise design a convergence test for the original c = 64 target with
the estimator fixed before opening a fresh tail. Do not tune it to match.
Keep the full replication milestone open. Reopen the spin branch if a
method could beat a stronger bound or establish a general result beyond
the example, with a prior-art check. Skip another parameter sweep alone.

## Failures that should change future choices

| Evidence | Change |
| --- | --- |
| [October strategy review](quantum_gravity_strategy_reassessment_20261024.md) found that computation outpaced the physical justification. | Identify the missing physical connection before scaling. |
| [October scope correction](holographic_bulk_replica_derivative_scope_amendment_20261030.md) found completed work listed again. | Search old decisions and identify the exact unresolved assumption. |
| [December sign correction](modular_bootstrap_december_20261223.md#can-these-fixed-nodes-and-weights-carry-spin) changed a diagnostic. | Derive a sensitive term by a second route. More digits cannot correct its sign. |
| This month's tiny improvement at fixed order leaves our strongest result untouched. | Separate computational success, scientific consequence and publication priority. |

The coordination review borrowed two practices from local project guidance.
Cyber separates implementation checks from performance. Pokémon records
prior exposure and preserves the first independent estimate. Fresh advisers
read their guidance. We did not reach the original project conversations.
