# Actual-source physical nonuniform quantum trace

Previous turn PROGRESS: physical AdS graph DN variation derived and tested.
This batch evaluates both source heat-leg variations and the physical DN
variation for omega=cos(p*x), p=1, zeta=.04, ell=.16,.08,.04. Hold scalar
J, cap filters and reference zeta normalization fixed. Work with the
declared DN finite part; arbitrary contact transport is not yet completed.

For a source centered at bx=0, f=h_ell(x)*q(y), q=chi_-(y-distance)h_ell(y).
Source-centered y coordinates are used throughout. Define qdot=(1-y^2/ell^2)q.
The Fourier heat derivative is a divided difference of the exponential:
deltaH(k,l)=(|k|^2+|l|^2)*(exp(-a|k|^2)-exp(-a|l|^2))/(|l|^2-|k|^2)
times omega_hat(k-l), a=ell^2/2. The coincident limit is evaluated smoothly.
Since omega depends only on x, deltaH_kx(y)=A(kx)h_ell(y)+B(kx)(-h_ell''(y)),
where A=.5 sum_sign (kx^2+(kx+sign*p)^2) E and B=sum_sign E.

Compute the two heat legs as2 Re<f,D chi deltaH_b>. Compute DN weight
and shape separately from pairs kx=t-p/2, lx=t+p/2, with Gaussian product
exp[-ell^2*(t^2+p^2/4)], coefficients-(r+s)/2 and-zeta*(r*s-k.l).
The response for a source at bx is this real profile response times
cos(p*bx); the sine term vanishes by x parity. Integrate using the original
source grid and2*weights for reflected caps. Never replace that weighted
source by total mass or coherently superpose scalar legs.

Freeze fine y period64/grid32768, position table513 cosine-spaced nodes,
source128/256; compare period32/grid16384, nested257-node table and
source96/192. Transverse positive momenta in u=ell*kx use Gaussian
quadrature on sorted distinct intervals with endpoints0,ell*p/2,ell*p,4,10,
orders96/144 per interval. Integrands beyond10 have Gaussian suppression;
this is a declared truncation, not an infinite-domain certified bound.

Gates fixed before production:
- All3 response components source refinement<1e-6 and table<1e-5.
- All3 transverse96/144 differences<1e-5 and y-domain32/64<5e-4.
- p=0 uniform limit matches saved actual-source [V,-F,0] to relative1e-5
  for heat and weight; shape absolute<1e-10.
- For ell=.16,distance=.3, compare both DN components to an independent
  real-space2D FFT on side4*pi, grid4096 with analytic profile gradients,
  omega=cos(x): each relative difference<1e-2. This is a box/control check,
  not a precise full-plane standard or a test of heat variation.

Store components, source Fourier weight, identity-subtracted response,
all refinements and provenance. Do not infer renormalization from small
raw component errors. Preserve failures and run fresh report replay.
Unit tests cover divided differences, p0 transverse kernels and a direct
heat-kernel derivative control. All FFT grids are even.
