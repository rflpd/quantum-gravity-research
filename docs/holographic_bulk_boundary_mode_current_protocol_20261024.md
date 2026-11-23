# Canonical action check for the boundary-mode completion

2026-10-24. Exact symbolic derivation, one process, no numerical campaign.
Preserve all outputs in a new directory. Do not edit the preceding
radial-contact algebra report.

The preceding check used the primary paper's displayed P-tensor with a
literal antisymmetrization and prefactor 1/kappa. Its zero-current result
is independent of an overall factor, but its nonzero normalization has
not yet been translated to the canonical EH action. This calculation
derives the current directly from that action rather than assuming the
translation.

With coordinates (t,z,x), g=z^-2 diag(-1,1,1), kappa=8piG, use the
Einstein-Hilbert density and its canonical potential

```
L_EH=sqrt(-g)(R+2)/(2kappa),
Theta^a[h]=sqrt(-g)/(2kappa)
 (g^ac g^bd-g^ab g^cd) nabla_b h_cd.
```

For field-independent tangent components h1,h2 compute
J^a=delta_h2 Theta^a[h1]-delta_h1 Theta^a[h2], retaining variation of
the volume, both inverse metrics, and both connection terms. This is
the declared current orientation. Report its relation to the P-tensor
implementation rather than imposing equality with its old prefactor.

For a single boundary chirality u=t+x set
zeta_f=(f/2+z^2 f''/4, z f'/2, f/2-z^2 f''/4).
Use conjugate Fourier modes f=exp(+/- i k u), k>0, and h=Lie_(chi(z)zeta_f)g,
with an arbitrary smooth real chi. Retain every normal metric component.
The intended admissible cutoff is one near z=0 and zero at sufficiently
large z. Fourier modes are formal densities; finite-norm statements
require suitable wave packets.

Required outputs are the exact current density as a functional of chi,
its radial integral when only endpoint terms survive, the uncut chi=1
result, and the independent Brown-York surface charge. Derive the latter
from the normalizable FG coefficient and the AdS counterterm, recording
normal orientation and the charge convention. Compare with the boundary
scalar parametrization sigma=-f'/(2sqrt(kappa)) and state any discrepancy.
A discrepancy is a candidate failure or convention issue to resolve,
not permission to change the pole coefficient.

This checks the physical free boundary-mode normalization. It does not
construct the interacting constrained mixed leg, the modular branch
gluing, the wedge RT charge, or the complete entropy correction.
