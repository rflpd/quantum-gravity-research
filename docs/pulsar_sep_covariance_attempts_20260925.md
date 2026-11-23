# Covariance instrumentation attempts rejected

No scientific covariance result was obtained in this batch. Preserve both
attempts and do not treat their partial outputs as evidence for or against GR.

## Source evidence

The active integrator3 RHS in AllTheories3Bodies.cpp:581-691 forms pairwise
distances, unit separation vectors, velocity norms and dot products, with
scalar masses and scalar Gg/gammabar/betabar couplings. This structure is
consistent with rotational covariance; a numerical native check remains due.
The initial-state path includes a PSB-to-SSB rotation (Parameters.cpp:2185-2190),
so an SSB z-axis rotation is not the correct oman comparison. The diagnostic
uses Rodrigues rotation about (cosRA*cosDEC,sinRA*cosDEC,sinDEC).

## Rejected implementations

1. covariance-v1 failed compilation: Fittriple privately inherits Integrateur.
   An external driver cannot access x0/states/RHS through this class.
2. covariance-v2 moved the check inside a separate copy of the timing member
   function. Compile and link succeeded, but evaluation aborted withSIGABRT
   (returncode-6): `double free or corruption (!prev)`.

The diagnostic introduced `auto p = model.parameters`. Parametres owns raw
parameters_ini and fitparams_names pointers and frees them in its destructor
(Parameters.h:284-293), without an explicit copy constructor. The implicit
copy aliases ownership. Its destruction invalidates the original model's
allocations. This is an error in OUR diagnostic's use of the released class,
not evidence that an ordinary author workflow or gravity calculation fails.

Neither attempt passed the required residual-byte control. The44KiB partial
covariance.tsv in v2 is unqualified and MUST NOT be analyzed as a result.
Original source and all baseline/perturbation outputs remain untouched;
the failed executables were separate processes, so their memory corruption
did not affect the main workspace process or prior frozen data.

## Safe next action

Do not repeat implicit copies or disable ownership destructors. Separate the
initial-state check from the RHS check. For initial states, use the four
existing parameter shifts in independent processes and capture native x0,
or explicitly save/load a separately owned parameter state with a verified
roundtrip. For RHS covariance, operate only on copied numeric state vectors,
not copied Parametres objects. Preserve the same rotations,17epochs and
1e-12 block tolerance; require unchanged zero output before accepting any
result. The original physics protocol is frozen; version the corrected
implementation and its execution record separately. No jobs remain running.
