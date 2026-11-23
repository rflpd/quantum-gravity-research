# Whole-horizon scalar correction protocol

Retain the fixed affine p normalization from the preceding horizon
result. Prove a bound uniform in Y and p on cap-supported leg derivatives,
then use Gaussian Taylor with polynomial moments to obtain
|h_sc,pp| <= C G ell^2 R^3 sech(Y)^3 (1+p)^(-5).
This would control the absolute integral with measure dp dY, not merely
the signed endpoint at fixed Y. Verify g_YY=1 and g_pY=0.

Numerically integrate the signed endpoint 2psi'(0,Y) over all Y using
u=tanh(Y). Factor out z0^3, so Gauss-Chebyshev second-kind weights
apply to sqrt(1-u^2). Use orders16 and24, source24x48, Hermite24,
ell=.04,.02,.01. Refine source to32x64 and Hermite32 at ell=.02.
Require relative quadrature, source and heat refinements <1e-4;
finest signed integral smaller than coarsest. Record normalized endpoint
2psi'(0)/(ell^2*z0^3) at Y=0,2,4,8; those samples do not prove a bound.

Do not claim an absolute-norm numerical rate from signed integrals;
the absolute estimate must be established analytically. No physical
tensor inverse, surface-weighted charge or QES/entropy claim follows.
