# Ownership-safe covariance checks passed

The v3 correction uses independent processes for the zero and four existing
oman shifts; only numeric state vectors are copied inside each force-law
check. No Parametres objects are copied. Earlier failed v1/v2 attempts remain
unchanged and their partial output was not used.

All five residual files AND native parameter maps are byte-identical to
their frozen nuisance-batch counterparts. Initial states from the independent
processes agree with Rodrigues rotations of the zero initial state about
the actual SSB sky axis. Maximum relative block difference:1.3791274e-15.

RHS(Rx) versus R RHS(x) passes at17 fixed stored trajectory samples and four
angles per case, across five cases (340 vector comparisons,680 blocks).
Maximum relative block difference:2.3206395e-18. The frozen acceptance
threshold for each position/velocity or velocity/acceleration block was1e-12.
Saved21-digit decimal values were analyzed as longdouble. All captures are
finite, shape/order checked, and paired to original residual/native records.

This is local numerical evidence for the expected rotational symmetry of
the active model, NOT new physics. It does not certify the full trajectory,
timing model, derivative matrix, or historical published-residual match.
The earlier held-out residual rotation check remains a recorded failure.

## Why integration is a separate question

The pinned Boost1.55 default_error_checker applies componentwise relative
error scaling and a maximum reduction (controlled_runge_kutta.hpp:78-85).
Bulirsch-Stoer uses that checker for step and interpolation control. Such
componentwise criteria need not be invariant under rotations even when the
force law is. Therefore RHS covariance alone does not imply that separately
integrated rotated trajectories have identical numerical errors. This is
a reason to test a common trajectory, not proof of the cause of the earlier
subnanosecond timing mismatch. No tolerance/compiler sweep is proposed.

## Next controlled experiment

Freeze a shared-baseline-trajectory rotation control for the SAME four oman
shifts. Require a true no-op zero path with byte-identical baseline output.
Only rotate position/velocity states about the verified sky axis; retain
the observer, proper-motion vectors, pulse counts, error model and complete
delay/phase calculation. Audit all stored derivatives and interpolation
inputs that require consistent rotation before implementing the control.
Keep the ordinary independently integrated cases as comparisons.

This experiment must not be called a validated replacement derivative until
its full timing-level checks pass. Retain initialization differences, native
scale mapping and actual weighted centering in the error account. Preserve
all failing controls and avoid fitting the historical residual mismatch.

Artifacts: `data/derived/pulsar-sep-covariance-v3/` holds the frozen corrected
protocol, instrumented source, compile/link logs, five paired captures and
SHA-256 receipts. Scripts: `pulsar_sep_covariance_v3.py` and matching `.inc`.
No evaluator processes remain. Scientific objective remains open.
Verification: all85 pulsar SEP regression tests passed in37.473seconds,
including preserved-failure checks and complete v3 hash/numerical replay.
