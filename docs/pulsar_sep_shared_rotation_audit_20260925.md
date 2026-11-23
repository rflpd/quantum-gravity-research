# Shared-trajectory timing-path audit and frozen protocol

## Audited data flow

The pinned current source calls Initialize at Fittriple-compute.cpp:41.
Inside motion_changed, it calls Integrate_Allways at line80, then converts
every state into physical sp/si/so position and velocity arrays at83-100.
The active three-body path uses all18 components, with extrashift0.

Shapiro/aberration and Einstein delays are then recalculated through
Delays_Brut_nogeometric, and their splines are newly constructed. Geometric
delays use those physical arrays and fixed Tempo observer/proper-motion
vectors. Therefore a rotation inserted BEFORE state-to-physical conversion
reaches all active downstream delay calculations; rotating only geometric
delay values or only pulsar positions would be incomplete.

There is a separate RA/DEC-change path when motion_changed is false; it must
not be used by this experiment. Native oman shifts must use the ordinary
motion_changed path, with each new rotated trajectory copied from the
untouched zero cache, not cumulatively rotated from the previous case.

The legacy derivatives/retro_derivatives arrays are declared in the integrator
header, but are not consumed or populated by the inspected active integration
and timing code. Fittriple-init.cpp:180 sets roemer_second_order=-1. The new
control must assert this mode, not assume a disabled derivative path in all
possible models. Current integration stores complete numeric state vectors
at the fixed ts nodes. These are the cache boundary, not partial delay arrays.

## Frozen experiment

Machine-readable contract:
`data/derived/pulsar-sep-shared-rotation-protocol-v1/protocol.json`.
Source hashes bind the audit to the inspected versions and previous controls.
The experiment is FROZEN_NOT_EXECUTED. No numerical result is claimed.

Use one model instance and one initial integration, then four fixed native
oman perturbations. Save numeric states only, never Parametres objects.
Exact grid, force coefficients, units and observer invariants are required;
the initial-state rotation discrepancy must meet the existing1e-12 gate.
The zero path must leave baseline output bytes unchanged. Subsequent outputs
must preserve all row/pulse/error/BAT identities and native parameter shifts.

Retain the entire delay, implicit emission-time, noise, phase and actual
weighted-centering pipeline. Reapply the SAME held-out sine/cosine odd/even
1% comparison, and report vectors against the original independently
integrated cases. No retuning or fitting the published residual mismatch.

Bounds: five posterior calls, one worker/native thread,300seconds evaluation
timeout,512MiB numeric cache cap,128MiB output cap,8GiB available RAM and100GiB
free disk reserves. If this qualification fails, preserve it and close this
attempt rather than automatically refine integration tolerances or step sizes.
A pass would motivate a separately specified derivative qualification, not
automatically turn the original failed experiment into a success.

Verification: one protocol/source-hash regression test passed. The preceding
full suite passed85tests; it was not rerun for this contract-only addition.
No evaluator process was started. Next action is implement this frozen control.
