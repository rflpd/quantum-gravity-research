# Actual-interval scalar lifting horizon protocol

For fixed Y, set R=tan(pi/8), x0=R*tanh(Y), z0=R/cosh(Y) and
(t,z,x)=(R*p,z0,x0)/(1+p). This is an affine future horizon ray.
Verify its null geodesic equation and the boundary-leg denominator
K=(a+b*p)^(-3/2)/sqrt(2*pi), with
a=(R^2-2*x0*u_x+u_x^2+u_y^2)/z0,
b=(u_x^2+u_y^2-R^2-2i*R*u_y)/z0.

Compute psi and its first two p derivatives by independently smearing
each scalar leg. h_sc,pp=-2*psi''. At Y=0,.5, ell=.02, compare direct
integral p=0..infinity using p=v/(1-v), Gauss32 and48, to 2psi'(0).
Use source24x48 and Hermite24; refine the endpoint separately to
source32x64 and Hermite32. Require integral/endpoint and independent
quadrature relative differences <1e-4; source/heat endpoint refinements
<1e-4. Record tails 2psi'(8),2psi'(16) and require the second smaller.
Record endpoint ell=.04,.02,.01 and require the finest smaller in
absolute value than coarsest. Do not fit a convergence exponent.

Analytic tail proof must use cap support and Gaussian moment bounds,
not finite numerical truncation. Fixed Y only: no uniform transverse
integration, full tensor inverse or physical QES displacement claim.
