# Physical finite-wall shape derivative: frozen protocol

Previous turn PROGRESS: declared uniform metric derivative, explicit radial
finite-part prescription and local UV coefficient. Now keep the bulk
exactly AdS and deform the cutoff graph Z=zeta+epsilon*h(x,y). This induces
g0=zeta^2*gamma=(zeta/Z)^2(I+grad Z grad Z), so h=-zeta*omega gives
delta g0=2*omega*I. Fix O_zeta=-sqrt(2*pi)*zeta^(-3/2)*pi_ren using the
reference zeta, not the position-dependent Z. Work at first shape order.

For the upper Euclidean domain and outward DN operator G_Z, the proposed
shape variation is deltaG=D*h*D+div(h*grad), D=|partial|. Transport scalar
normal covariance into g0 half densities; the finite-part effective
operator is M_sqrt(Z/zeta)*G_Z,half*M_sqrt(Z/zeta) at first order. Hence

```
deltaD_eff=-zeta*(D*omega*D+div(omega*grad))-.5*(omega*D+D*omega).
```

Test by independently solving harmonic boundary collocation: modes
exp(i*k.x-|k|*(z-zeta)), evaluated on the deformed graph, and their exact
graph normal derivatives. Do not use the proposed derivative to construct
the finite-epsilon operator. Period2*pi grids9,13,17; wall=.04;
omega=cos(x)+.2*sin(y)+.15*cos(x+y), h=-wall*omega;
test field cos(x)+.3*sin(2*y)+.2*cos(x-y).
Steps1e-3,5e-4. Boundaries remain positive; all matrix solves checked.

Pre-production gates:
1. Finest central-difference action relative error<1e-5; decreasing or
   both step errors<1e-7.
2. Grid13/17 analytic derivative action RMS difference<1e-10, using
   the same resolved trigonometric coefficients (compare Fourier modes).
3. Uniform omega=1 derivative matches -D acting on the test field<1e-6.
4. Induced-metric first derivative agrees with2*omega*I<1e-6.
5. Omitting scalar/measure weight or using product-metric sqrt(-Delta)
   instead changes this nonuniform action by>1e-3 relative.
6. Fine low-mode projected derivative self-adjointness error<1e-10;
   finite graph collocation solve residual<1e-10.

Treat zero Fourier mode by bounded constant harmonic extension for this
periodic algebra control. This is not a full physical infrared vacuum or
the actual source quantum trace. Main continuum result is the first
variation, not finite-deformation agreement of all local contact terms.
Save exclusive report/provenance and full replay. Unit tests cover the
uniform limit, Fourier coefficient and induced geometry. No gate tuning.
