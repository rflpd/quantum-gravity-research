# Actual-cap infrared gauge diagnostic

Keep the conformal-boundary candidate, ell=.16, actual filtered cap source.
At external P=0 compute the Cartesian coefficient
C0=C integral d^2u/(2*pi)^2 W(0,u)/(2|u|)*(I-n*n).
Use radial/angular/source/transition/cutoff configurations
(16,48,24,96,192), (24,64,24,96,192), (24,64,32,96,192),
(24,64,24,128,192), (24,64,24,96,96).
Require combined-norm changes <1e-4 and reflection residual <1e-10.
Record diagonal anisotropy separately with a refinement-based uncertainty
estimate; call it resolved only if its magnitude exceeds10 times the sum
of refinement changes. That is not a certified integration error bound.

If nonzero anisotropy survives, the full homogeneous tangential gauge
epsilon scales1/p rather than bounded as in the older isotropic model.
Do not silently transfer that older plane-Hs gauge estimate to this source.
Test Lie derivative components independently with symbolic differentiation.
A proposed regular representative must retain normal components of the
cutoff vector. Fixed-radial cutoff of the full1/p vector fails planeL2;
removing only the growing sigma term fails deep tensorH1. Preserve these
failed alternatives. Assess a cutoff F(pz) of epsilon, supported away from
pz=0, by analytic Sobolev estimates rather than finite Fourier sampling.
No physical state, proper gauge, replica or entropy claim follows alone.
