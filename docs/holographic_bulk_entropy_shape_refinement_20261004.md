# Shape Refinement and Stress Improvement Controls

October 4, 2026. Supplement frozen after the12-gate entropy-shape report
and its full replay. Its last two transverse configurations changed both
Y quadrature and cutoff; this supplement varies those separately. It
does not modify the original report or reinterpret its combined change.

Use reference(Y order128,limit8,horizon order192,shell32,source96).
Vary one axis at a time: Y order192; cutoff10; horizon order128;
shell24; source64. Compare BOTH the radius derivative and V.delta s
integral, each below1e-6 relative. The finite-difference/spatial controls
remain in the earlier report; no new precision target is sought.

Separately check the possible minimal-versus-improved stress ambiguity.
The fixed-background scalar equation admits a conformal-action rewriting
with xi=1/8, but this does not change our minimally coupled gravity theory.
On an affine null horizon the rewriting is

```text
T_improved,vv = T_minimal,vv - xi partial_v^2 phi^2.
```

With the endpoint decay explicitly retained, integration by parts in the
null boost generator gives a compensating2pi xi phi^2(cut) boundary term.
Its cut derivative is2pi xi partial_v phi^2(cut). Compute that derivative
from the canonical scalar pairs, independently of H[F]. Test the actual
identity s_improved+s_contact=s_minimal, and the predicted actual-state
fractions1/3 and2/3, below1e-7 relative. Dropping the contact must fail
at least1e-2. This is an operator-representation control, not adding a
nonminimal Wald term to the chosen minimal theory or proving the full
interacting matter/surface form.

Preserve all failed reports. Use at most28independent numerical workers
and4review workers; nested BLAS1. The physical arbitrary-shape and
renormalization qualifications must survive even if all gates pass.
