# Bounded Orbit-Stepper Comparison

## Question and Method

Does a separate integration algorithm agree with the original orbit routine
over a short segment from exactly the same initial state?

The versioned instrumented AllTheories3Bodies.cpp inserts a diagnostic after
force-global initialization and before backward integration. On its first
call only, it compares the existing Boost Bulirsch-Stoer dense-output stepper
with controlled Boost Runge-Kutta-Fehlberg 7/8. Both use the actual x0,
dt0, tolint, native long-double type and rhs_GR_nbody force function.
Sixteen equally spaced epochs cover one physical day. RK steps land at each
epoch; BS uses its native dense interpolation. Thus the comparison includes
BS interpolation as well as stepper differences, and is not a pure isolated
comparison of local truncation errors.

The implementation fixes this scope before evaluation: at most 100000 total
step attempts, 600 seconds for evaluation, and 128 MiB output budget checked
after each command. Source archive and staged-input hashes are verified.
Only the instrumented object is rebuilt. Original sources remain unchanged.
Force scratch globals are shared, so the diagnostic runs serially.

## Results

- 288 finite component comparisons: 18 components at 16 epochs.
- Maximum position-component difference: 4.621793908e-6 metres.
- Maximum velocity-component difference: 3.480118776e-10 metres/second.
- Position-component difference divided by c: 1.541664503e-5 ns.
  This is a scale conversion, not a computed timing-residual difference.
- Full subsequent baseline residual TSV is byte-identical to the frozen run.
- Build, link and evaluation completed successfully; no active process remains.
- Regression suite: 47 pulsar tests passed in 15.044 seconds. These verify
  diagnostic artifacts and existing audits, not acceptance of the physics model.

Receipts, exact hexadecimal states, patched source, patch and command logs:
`data/derived/pulsar-sep-orbit-compare-v1/`.
Runner: `scripts/pulsar_sep_orbit_compare.py` and its `.inc` insertion.
Audit: `scripts/pulsar_sep_orbit_audit.py`; exact hexadecimal values are parsed
at 100 decimal digits and physical units/epochs independently checked.

## Interpretation and Next Decision

This is short-segment agreement between independent stepping algorithms,
not independent force-law validation. Shared initial conditions, arithmetic,
force implementation and possible common biases remain. It neither bounds
eight-year accumulation nor resolves the original 19 ns reproduction mismatch.
It is not evidence for a GR deviation or a new quantum-gravity model.

Do not repeat short-segment checks or tune tolerances. Next assess one
bounded long-baseline paired orbit comparison at fixed checkpoints, preserving
the actual force/state initialization and covering backward as well as forward
epochs. Record initial states and physical parameters explicitly for replay.
Use the current result to budget that test, not to authorize a parameter fit
or relax the frozen reproduction acceptance criteria. Full research goal active.
