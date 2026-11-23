# Paired optimization control

Previous turn: progress (inactive truefreq branch and partial EOP sensitivity).
One predeclared alternate optimization:unchanged Nutimo core/driver rebuilt
at-O1 instead of-O2, same compiler installation and serial Tempo2 libraries.
Source archive/library hashes checked;50C/C++source/header files match across
work directories. All14build commands match except-O2->-O1 on compilations.
Eight compile workers maximum; no source patches, downloads or global installs.
Build68560terminal0; one fixed evaluation21367terminal0,18.009s.

New executable SHA256d4390fc04c36ab5efdcefa647a06561bdf4a0b5b6b80d34a945b4160bf05af74
differs from baseline executable, but residual TSV AND run log are byte-identical.
All12474indices, site times, frequencies, pulse turns and errors match.
Chi2 remains15511.792842967905; reference drift-0.09341502678 and norm0.2346268
still fail the frozen reproduction gates. No best-chi2 selection occurred.

Artifacts:.tools/pulsar-nutimo-o1-v1; build receipt/logs under derived
pulsar-sep-nutimo-o1-build-v1; evaluation/comparison under pulsar-sep-o1-control-v1.
Scripts:pulsar_sep_nutimo_o1_build.py,pulsar_sep_o1_run.py,pulsar_sep_o1_audit.py.

Conclusion limited to this optimization contrast at fixed inputs. It does
not exclude compiler-version, math-library, Boost-version, undefined-behavior
or architecture effects. No further automatic compiler-flag sweep: this
control is closed. No new physical result; full goal active, no running jobs.

## Next bounded reference

The remaining upstream numerical question needs an independently implemented
time-integration method at fixed initial conditions and force parameters.
Existing core uses Boost.Odeint bulirsch_stoer_dense_out with long-double
states (AllTheories3Bodies.h:52). First inspect the actual integration call
and force evaluator interface, then scope a short segment with captured
initial state and exact output epochs. Compare an established alternate
stepper and original stepper against each other at common precision/input;
do not rewrite gravitational equations or globally replace value_type.
This would test integration method sensitivity, not independently validate
the force law. Predeclare wall/output budgets and acceptance quantities,
including position/velocity propagation into timing, before execution.
Do not immediately rerun a full8year trajectory or reopen solved arithmetic
components. If interface blocks this, document concrete cost rather than
another unbounded implementation project. Calibration/provenance uncertainty
still exists, and no original-author residual identity is newly established.

Verification:46pulsar tests pass in15.123s (70239terminal0), including exact
build-command/source-scope checks and independent comparison replay.
