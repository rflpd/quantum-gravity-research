# Structural zero-mask contract

Derive exclusions BEFORE inspecting saved entry values. In primitive jets
the retained scalar kernel is linear in high variables (g2,a3), quadratic
in medium variables (g1,a2), with coefficients depending only on low
variables (g,a1). Thus a high-only direction has zero Hessian pairing with
any direction that does not affect low variables. Mapping the existing
linear profile ansatz gives metric orders0/1/2 as low/medium/high; EM orders
0..1/2/3 as low/medium/high. Lower classes may also affect higher jets.

On the static purely magnetic zero-perturbation background, time reflection
is a symmetry of the retained scalar contractions. Slot parity is nt+1 for
h0,p0 and nt otherwise. Opposite parities cannot pair in the Hessian.
Q does not mix parities. This is not a mask for generic nonzero perturbations,
electric/time-dependent backgrounds, or additional operators such as R^2,H^2.

The rules predict175 allowed and386 forbidden symmetric pairs. Preserve all
allowed pairs including empirically zero ones. Verify the386 exclusions
against each of the three saved node matrices. Use the first lexical witness
from each category medium-high,high-high,reflection-only,both, and a nonzero
p0,r diagonal control, at proper times .02 and12. Also check full finite
time-reflection transformations on the two existing six-field fixtures.

All relative excluded-entry and reflection errors<1e-30, normalizing by
the respective matrix norms or nonzero same-time control (never1). Require
control magnitude>1e-50.60digits,u12. Twelve tasks/twelve single-native-thread
workers,1MiB output,100GiB reserve; no broad grid or frozen dependency edits.
Save failures/hashes and refuse overwrite. An exact primitive-reflection test
must connect slot signs to tensor index signs, not just replay the mask.
No proper-time integral, constraint reduction, physical flux or discovery.
