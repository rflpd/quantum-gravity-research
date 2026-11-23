# Actual two-mode join kernel sample

For the derived continuum Q=B*J B, evaluate its2x2 sampled Fourier kernel
at(κ,k)=(.7,.4),(1.3,.9), ell=.16. Source_grid contains only ket weights;
do not double them in Q. Include the factor2κ in each normal-derivative
leg and the spatial Gaussian factor. Use(source,transition)=(48,64),
(64,64),(96,64),(64,96). Require combined-norm changes<1e-6, Hermiticity
residual<1e-12, and nonnegative sampled eigenvalues up to roundoff.
Report delta C=-2sqrt2*C Q C with Cjj=1/(2E_j). These are continuum kernel
samples, not discrete normalized oscillator covariance or entropy values.
