# Bounded convergence ladder closed without qualification

Previous turn: progress (paired parser/numerical controls). Five additional
fixed-parameter runs completed, first3concurrent then2concurrent, native
threads1. No changes to physical parameters, sources, clocks or calibration.
Sessions54239and20040terminal0. Inputs/logs/hashes/comparisons retained under
data/derived/pulsar-sep-convergence-v1 and pulsar-sep-convergence-final-v1.
Scripts with matching names and *_audit.py reproduce the diagnostics.

Integration tolerance at fixed interpsteps250: about1e-16 ->1e-17 ->1e-18.
Successive whitened changes0.01875619 then0.00463126, ratio0.2469. The final
change remains above frozen budget8.0291e-5. No further tolerance tightening:
the next decade1e-19 is near/below the unit-scale epsilon of64-bit-mantissa
long double. This is a reason for a precision assessment, not proof that
the integrator's dimensional local error estimate cannot ever be smaller.

Interpolation density at original tolerance:250 ->500 ->1000 ->2000.
Successive whitened changes0.03583933,0.02436657,0.00326245. Final ratio0.1339
and final change40.63times budget. Changes shrink but do not certify the
remaining error. No Richardson extrapolation or convergence order assumed.
interpsteps also affects dt0 in Fittriple-init.cpp, so this control is not
isolated from the integrator's step sequence.

Joint tolerance1e-18 and interpsteps1000 has whitened reference difference
0.23718609; at2000 it is0.23693091. Final joint chi2=15511.763277397307,
reference drift=-0.12298060. Both fail frozen acceptance. Nonadditivity at
the1000level (joint minus separate shifts) has norm0.02801844, so independent
additive numerical-error estimates are not justified by these runs.
All emitted row indices, site times, frequencies, pulse turns, errors and
saved BAT coordinates remain unchanged. No data selection/weight change.

## Decision

Stop automatic tolerance/interpolation refinement. The predeclared ladder
is exhausted, and neither numerical qualification nor published reproduction
has passed. Keep all levels; never select minimum chi2 as new physics or
loosen tolerance retrospectively. Calibration uncertainty remains separate.
This does not disprove published science or GR; the chosen runtime/toolchain
is a reconstruction rather than authenticated author environment.

Next bounded task: assess precision/reference implementation cost before
another physical inference. Inspect scalar types and precision bottlenecks
in orbit integration, interpolation, phase subtraction and output; identify
whether a higher-precision core can share fixed barycentric inputs without
changing the Tempo2 ABI. Price one isolated benchmark and compatibility test,
not a wholesale blind type substitution. Also distinguish the conditional
local norm gate from an error tolerance justified for a proposed observable;
do not change the existing reproduction verdict when choosing future tests.
No discovery/constraint. No active jobs. Full goal remains active.

Verification:37pulsar tests pass in13.491s (25684terminal0), including hashes,
all five new comparisons and both successive-step audits. Passing the audit
does not establish scientific convergence.
