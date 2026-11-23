# Full-Plane Numerical and First-Derivative Controls

Preserve the original pilot. At Q=K=48,R=10, source64/projection768,
radial192, rerun the base. Refine eta integration192->384. Separately
split positive q and k at1 using32 inner nodes and the old outer orders
(q128,k96). Also run both splits, then inner48/outer(q160,k128).
Use symmetric reflected q nodes. Each numerical response change against
baseline must be below0.001. Report joint-to-fine change separately.

Independently attempt an absolute q-tail certificate using first
derivatives, the bounded-form constant Cstar and both-cap mass<261.
The cap sigmoid has |dchi/dt|<=8, hence |dchi/dy|<=16/GAP.
Gaussian norms give ||h'||<=||G||*(16/GAP+1/(sqrt(2)*ell)).
Thus a conservative absolute response bound is

    Cstar*261/ell^2 * (16/GAP+1/(sqrt(2)*ell))/Q.

Require this bound below0.001 times the base response magnitude.
This gate assesses sufficiency of THIS certificate only. A failure
does not establish a large actual tail or rule out sharper certificates.
Do not replace this bound by a sampled derivative maximum.
