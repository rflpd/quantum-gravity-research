# Fixed Response Derivative Controls

October 9, 2026. Previous goal turn: progress. Full goal remains ACTIVE.
This implements the outstanding controls in the fixed-response review,
without rewriting that accepted report or asserting integrated closure.

Use the same D=compact_pair.BOX, actual real compact source and full
stationary tensor continuation. Sample the center and all six face
centers, at each of eps=.12,.08,.04. These seven probes are NOT a uniform
slab bound or a substitute for controls on actual integration nodes.

For each probe save R0, covariant first jet and L R0, from:
1. six-face response, source order28, probe1024, step.001 (reference);
2. six-face response, source order20, probe1024, step.001;
3. six-face response, source order28, probe768, step.001;
4. six-face response, source order28, probe1024, step.002;
5. independent volume response, source order28, probe1024, step.001.

For each field/jet/operator compare each changed row with the reference,
using that reference tensor's Frobenius norm (floor1e-20). Every comparison
must be <1e-4 for its gate. At the reference compute normalized trace and
divergence from the saved fields/jets; require each <1e-5. Retain every
failed point and comparison. No regulator limit, threshold relaxation or
further grid escalation is part of this batch. Failure directs the next
integration method; it is not a physical discrepancy. Full replay must
regenerate source nodes and all derivatives. Unit tests must exercise
each saved tensor and prevent value agreement masking derivative error.
