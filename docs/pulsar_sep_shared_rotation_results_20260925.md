# Shared-trajectory control stopped at invariant guard

Status: FAILED, preserved. Compilation and linking succeeded; the native
process exited92 on the first shifted case. No rotated residual was produced
or accepted. The zero residual is byte-identical to the frozen baseline.
The numeric cache accounting was165219152bytes, within512MiB. The baseline
was integrated once; no unsafe parameter copies were introduced.

The failed guard combines exact equality of captured grid/force/unit/observer
invariants and equality of trajectory sizes. Its log does not distinguish
which element differed. Do NOT report a particular field as measured changed.

Source inspection finds an important limitation of the proposed splice:
Fittriple-init.cpp:549-564 recalculates length and timescale from initial
position/velocity norms, then derives internal time coordinates and initial
step size. Even rotation-covariant physical states need not produce identical
rounded internal units across separately initialized shifts. This is a
plausible explanation, not a demonstrated diagnosis of exit92. Other guarded
fields or trajectory shape must not be excluded without evidence.

The frozen protocol requires exact invariants, so proceeding with this
cache would have violated the experiment's assumptions. We did not relax
the guard, pin scales afterward, change steps, or fit an extra correction.
The expected-covariance result remains valid on its own limited terms;
it never promised bit-identical adaptive integration coordinates.

## Outcome and stopping rule

Close this shared-trajectory qualification attempt under the frozen failure
policy. No held-out sine/cosine comparison can be computed for this run.
The original nuisance qualification and historical reproduction remain
failed. No full projection, gravity constraint, or new physics follows.

The local numerical evidence is still useful: analytic RN_PL columns have
independent checks and sampled integration invariance; physical initial-state
and RHS rotation covariance pass; native weak-direction derivatives can be
contaminated by tens-of-picoseconds arithmetic. None of these facts resolves
the independent ~18.5ns published-residual reproduction discrepancy.

Next research action is an evidence-level review of the existing project
benchmarks and theory-to-observable targets, selecting a separately
reproducible likelihood/control before another discovery search. Do not
launch another compiler, tolerance, step-size, cache-normalization or
instrumentation variant automatically. Reopening this constraint path needs
a new scientific justification and an explicitly dimensionally consistent
trajectory design or stronger released-state provenance, not a softer gate.

Artifacts: `data/derived/pulsar-sep-shared-rotation-v1/checks.json`, generated
source, build logs and native3.log, baseline outputs and first-shift metadata.
The audit script refuses this failed run. Two targeted protocol/failure tests
passed in0.021seconds. Full suite not rerun for this addition; preceding
full run passed85tests. No evaluator processes remain. Full research goal
stays active; this is a closed local attempt, not completion of that goal.
