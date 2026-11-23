# Gravitational constraints: results

Date2026-09-20. User approved continuation. Classification: PROGRESS in
known-physics verification. No quantum-gravity discovery, observed anomaly,
novel theory or full corrected scattering result has been established.

## Completed work

The classical Einstein-Maxwell bulk constraint check now passes. Three
formulations agree: direct four-dimensional Lorentzian field equations,
the retained source's six unreduced mode equations, and automatic Euler
variation of a compact six-field gauge-invariant quadratic action.

The angular metric field G and angular electromagnetic field s are restored.
Both Noether identities are checked without imposing the perturbation
equations. The source's gauge-fixed h0,h1,p0,p1 variables are recovered by
G=s=0, with the angular equations accounted for by the identities.
The RN relation eta=kappa^2*chi^2/2 is enforced at gauge coupling one.
Previous frozen mode, jet, action and scattering files are unchanged.

Derivation: `nled_gravity_constraint_derivation_20260920.md`.
Contract: `nled_gravity_constraint_contract_20260920.md`.
Implementation: `scripts/nled_gravity_constraints.py`.
Config SHA256: `676b1af564a745d9227eefa8582cf04ccfa8025e21b89a0dd5dbf7ff979cf850`.

## Parallel calculation and replay

Two radii,two angles,two charge signs,two profile families,two precisions
(50/70 digits):32 actual workers, each reporting one native thread.
No fake saturation or extra downloads. Both runs finished normally.

| Run | Primary | Replay |
| --- | --- | --- |
| File in data/derived/nled-gravity-constraints-v1 | constraints_20260920T152153865909Z.json | constraints_20260920T152245208562Z.json |
| SHA256 | deb7d3ec3bed7ca27dc988c99ad20e2fbd293f1de2a2374fd0b01013eeb9acf2 | c10759e0e56f039b351aaf04681c381535ca5ea26b6e68049089561e8a59de54 |
| Bytes | 135648 | 135649 |
| Seconds | 1.8781747589819133 | 1.9201665899599902 |

Largest normalized source/action/tensor discrepancy:1.0195e-50.
Largest absolute pure-gauge residual:1.0504e-51. Precision pairs agree at
the stored45 significant digits. Replay is scientifically exact excluding
only created_utc, elapsed_seconds and worker_timings. These are precision
checks of known classical algebra, not extraordinary experimental accuracy
or a numerical uncertainty bound on an uncomputed quantum observable.

Deliberately changing the gravitational coupling by1% while keeping f fixed
produces background residuals at least5.5555e-4 and pure-gauge residuals at
least4.7960e-6. Omitting the magnetic contribution to the angular gauge
shift gives residuals at least6.6488e-3. All exceed the frozen1e-8 negative
control threshold; none is claimed as new physics.

## Independent arithmetic and geometric audit

`scripts/audit_nled_gravity_constraints.py` independently differentiates the
compact action on paper into canonical momenta and evaluates those formulas
with Fraction/Decimal. It checks768 Euler entries across both runs, both
gauges and all cases, without using the production numerical differentiation
or source-equation evaluator for that oracle. Maximum normalized storage
rounding difference:4.177e-45.

The same audit also compares the intentionally off-shell pure-gauge response
with its explicit Lie derivative in16 cases at70 digits. Largest absolute
discrepancy:1.133e-71. The nonzero control is thus the expected transformation
of a nonzero background residual, not a violation of covariance. This uses
the production tensor linearizer against a separately derived geometric
oracle; it is not independent external scientific replication.

Audit receipt: `data/verification/discovery_nled_gravity_constraints_independent_20260920.log`.
Replay receipt: `data/verification/discovery_nled_gravity_constraints_comparison_20260920.log`.
Hash inventory: `data/index/nled_gravity_constraints_audit_v1.json`.

## Tests and physical-current cross-check

Nine initial preflight tests passed in0.776s;11 expanded tests passed in2.813s.
The expanded checks cover every one of the52 local derivative-jet basis
directions at an additional calibration point, including third-derivative
directions that must cancel from the lower-order field equations. They also
test the restored tensor harmonic normalization, both Noether identities,
primitive coordinate derivatives and the actual worker path.

The full main suite passed472 tests in120.282s. Three subsequently added
classical flux tests passed in0.058s:475 distinct tests across two invocations,
not one475-test invocation. No tests or science launches failed this turn.
Separate native/ringdown environments were not rerun.

`nled_classical_flux_identity_20260920.md` derives the classical bulk action's
period-averaged total current in master variables. The mixed metric/electric
terms cancel and give

```
P = j*(j-2)*omega/4 * Im(R^* R_x + E^* E_x), j=6.
```

For asymptotic outgoing waves this recovers the previously checked equal
channel weights j*(j-2)*omega^2/4. Twelve finite-radius local Cauchy-data
checks differentiate the bulk action for its momenta, reconstruct the
constraints from the RN equations, and agree with the identity. Individual
channel currents exchange energy; only the total is conserved in the
coupled region. No global scattering solve was performed in this audit.

## What remains open

This closes the classical bulk constraint substep, not all of step3 of the
approved research plan. Equality with the raw Einstein-Hilbert angular
density INCLUDING total derivatives and boundary action remains unproved.
The nonlinear two-invariant matter baseline, full curvature/gradient mode
action, induced background correction, proper-time integration, order
reduction and corrected flux are not yet complete. The new current check
does not supply a full EFT error bound or identify quantum gravity uniquely.

Next: `nled_full_correction_next_gate_20260920.md`. Do not expand this
classical calibration grid or count it as another discovery attempt.
No new retained sources or observations; counted acquisition remains
2,181,846,815bytes. No installs, paid services, author-code execution,
deletion, outreach or public release. Results and failures from earlier
turns remain local. The broad research objective remains unfinished.
