# Physical mode projection and variational identity: results

Date: 2026-09-19. Classification: PROGRESS, known-physics calibration.
No new force, quantum-gravity theory, observation, full corrected scattering
prediction or novelty has been established. The user's standing instruction
is to continue bounded research without routine approval questions.

## What changed

`scripts/nled_mode_projection.py` implements the physical ell=2,m=0
odd-metric/even-electromagnetic magnetic-hole mode across the sphere.
It accepts independent local derivatives of all four gauge-fixed functions
h0,h1,p0,p1. Coordinate jets, angular normalization, U(1) gauge additions,
Bianchi identity and the off-equator weak-curvature action limit are tested.
Earlier frozen general-jet and magnetic-action code was not changed.

An independent inverse-block derivation gives the sphere-integrated Maxwell
quadratic coefficient. Direct differentiation of the four-dimensional action
matches it for both real Euclidean and real Lorentzian metrics. The metric
volume term is retained; omitting it would double the metric-squared term.
This is a regression control, not a discovered deviation from known physics.
The derivative-free nonlinear electromagnetic and Einstein-Hilbert actions
have NOT yet been reduced in this module.

## Frozen numerical batch and replay

Contract: `nled_mode_projection_contract_20260919.md`.
Derivation: `nled_mode_projection_derivation_20260919.md`.
Config: `config/discovery_nled_mode_projection_v1.json`, SHA256
`d293bf308877d9a57447d3c346a10f567caea448672714024a7b1ab0c9f2746c`.

Six radius/charge cases, two signatures, two angular rules: 24 actual
worker processes, each reporting one native thread. Each task tests all
15 upper-triangle entries of the five-variable Hessian, or 360 entries per
run. Coordinates are (h0,h1,p0,p1,q), q=p0,r-p1,tau.

| Run | Primary | Exact replay |
| --- | --- | --- |
| File in data/derived/nled-mode-projection-v1 | projection_20260919T125814692758Z.json | projection_20260919T125847206747Z.json |
| SHA256 | 15ea872189ae12311a66e3eb44779a4941b77c4bca3b6d8c087676b87b7f3f93 | 4a44987c9390d469d4a5d0e18cccbe62a187b80d5c2432872088a4af2df8e39d |
| Bytes | 47638 | 47634 |
| Seconds | 3.9553041940089315 | 3.947191698011011 |

Maximum normalized reference discrepancy at working precision:
1.425474512049171e-50. Angular-rule results are identical at the stored
45 significant digits. This is an exactly integrable angular calibration,
not a 45-digit error bound for an unknown loop observable. Scientific replay
matches after removing only created_utc, elapsed_seconds and worker_timings.
Receipt: `data/verification/discovery_nled_mode_projection_comparison_20260919.log`.

At r=1.5,eta=0.5,chi=7, the Euclidean H00=130.6666666667,
H02=84, H22=27, H44=2.25. Negative chi reverses the cross terms only;
zero chi removes the magnetic couplings. The radial block changes sign
for the Lorentzian action as required by the explicit Maxwell Wick check.
These dimensionless charge-absorbed coefficients are NOT fluxes or direct
observables. Eta and chi are independent off-shell algebra inputs here.

## Verification and retained failure

Nine original preflight tests passed in 16.794 seconds. The first parallel
launch then failed before calculating any Hessian: a worker imported the
uninstalled threadpoolctl package. No installation or science output followed.
The repair uses existing environment thread controls and actual proc thread
counts; a worker-path regression test was added. The formulas and numerical
contract are unchanged. Ten repaired preflight tests passed in 17.220 seconds.
The failed launch and exact before/after hashes are retained in
`nled_mode_projection_environment_amendment_20260919.md`.

The main suite passed 458 tests in 116.202 seconds. The subsequently added
three variational-identity tests passed in 1.646 seconds. This is 461 distinct
tests across two invocations, not a claimed single 461-test invocation.
Separate native/ringdown environments were not rerun.

The additional auditor `scripts/audit_nled_mode_projection.py` uses explicit
Fraction/Decimal matrix coefficients, without importing production code,
NumPy or mpmath. Its receipt in `data/index/nled_mode_projection_audit_v1.json`
checks both full stored matrices (1200 entries), dependencies, exact replay,
resource claims and nonclaims. It is independent coefficient arithmetic,
not independent external scientific replication.

## Efficient insertion route advanced, but not completed

`nled_variational_identity_20260919.md` proves the exact cross-model Green
identity including changes to kinetic P, derivative-coupling B and potential
C matrices, with both endpoints explicit. Tests cover the off-shell identity,
its finite-interval integral and on-shell matrix-exponential solutions.
Thus the proposed insertion route is mathematically checked for that specified
second-order operator class. The full black-hole action has not yet been
shown to reduce to that class, and no actual corrected scattering coefficient
has been computed from the identity.

## Next work

Step 3 of `research_plan_20260919.md` is partly complete: physical jets and
the Maxwell part are checked. Do not label the complete physical quadratic
action complete. Continue with Einstein-Hilbert plus the nonlinear matter
baseline and the diffeomorphism/constraint check before inserting the full
curvature kernel. New detailed gate: `nled_mode_gravity_next_gate_20260919.md`.
Step 6 also has a checked general identity, not a completed black-hole test.
Steps 4-5 and 7-10 remain open.

Keep the background/tadpole contribution, gauge-coupling and gravitational
normalizations, proper-time endpoints, boundary action, horizon mapping,
analytic continuation, order reduction and unknown Wilson coefficients.
No density ratio or known classical calibration supplies a full EFT bound
or distinguishes a microscopic quantum-gravity theory.

No additional acquisition: counted total remains 2,181,846,815 bytes.
No installs, paid work, observations, external author code, deletion, outreach
or public release. All source, failure, calculation and restart artifacts
remain local. A checkpoint is a local snapshot, not an off-machine backup.
