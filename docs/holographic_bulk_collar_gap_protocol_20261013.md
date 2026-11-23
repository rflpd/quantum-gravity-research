# Local divergent collar at the preparation surface

Previous turn verified the heat outer remainder and regulator-order
contact. This batch separates its LOCAL divergent collar from its
NONLOCAL finite remainder at the actual time-zero surface.

Use the actual preparation: zc=exp(-s-.5+i phi),0<s<2,
w=i(zc-1)/(zc+1)=x+i eta, and both reflected caps. Exact support has
|eta|>=delta=tanh(.25). Reconstruct the plane density via
J_plane=Omega*exp(-s-1/s-1/(2-s))/(2pi),
Omega=2|zc|/|1+zc|^2. Verify its quadrature weights against source_grid.

The retained local divergent PBH vector is X=chi(z)*xi_div,
xi_div^z=z sigma, xi_div^i=-z^2 partial_i sigma/2,
sigma=-pi sqrtpi J_plane/(2sqrt2 ell). Do not smooth J again here:
the rest of the EXACT heat coefficient belongs in xi_rem.

Symbolically derive all components of z^2 Lie_X g for Euclidean AdS3,
including chi' normal/mixed terms. Prove from the support inequality that
X and every finite jet vanish on an open strip about eta=0 for all
finite positive ell and any smooth radial chi. This gives zero DIRECT
local charge contribution at the time-zero RT surface, conditional on
the same local zero continuation and variations preserving the gap.
It does not establish a global Lorentzian response or its modular contour.

Gates: symbolic gap inequality and full Lie tensor identities exact;
source-density weights relative L1 error<1e-11 on grids32x64,64x128;
density exactly zero on |eta|<=delta/2 samples; nonlocal completion
sigma_b at (x,eta)=(.2,0) must have magnitude>1e-5 with relative
source-grid refinement<1e-7. The last is a negative control against
incorrectly dropping the entire boundary completion.

Retain all Euclidean source/reference contacts. Obtain internal analytic
review of the local surface-charge inference, not just support arithmetic.
