# Nonuniform finite-contact prediction: prospective test

Keep the trace-free normal probe E=diag(1,-1), a(s)=s exp(-beta*s),
and source-weighted per-J_cos normalization. No fits or scheme changes.
The predicted heat-minus-radial finite part is
B=(6L-5)*p^2/(128pi), L=log2+EulerGamma/2. It is independent of beta,
since a'(0)=1 and the trace-free local difference only involves that jet.

Compute heat directly with the archived angular DN integrand and its
paired heat factor. Independently impose a radial lower cutoff epsilon
in the canonical bulk integral. For q=rplus+rminus+beta, that replaces
1/q^2 by f(q)=exp(-q*epsilon)*(1+q*epsilon)/q^2. There is no a' term or
radial integration-by-parts endpoint in this trace-free sector.
Subtract A log[1/(mu*cutoff)] in each prescription, A=3p^2/(64pi), mu1.

Stabilize the radial angular integral by dropping the exactly zero-mean
harmonic -2u^2*cos(2theta)*f(2u+beta). Compute f(q0)-f(q) using expm1 of
its log ratio; never subtract the large harmonics numerically.

Freeze p=.5,1,2 and beta1,3,5. Cutoffs .0001,.00003,.00001,.000003,
.000001,.0000003. Angular order96; finest order64 comparison.
Heat radial variable cutoff*u extends to10; radial-cutoff variable to40,
with splits at cutoff*p/2,cutoff*p,cutoff*beta,.1,1,5 and the endpoint.
Use epsrel1e-10 and absolute integrand tolerance1e-12*cutoff^2.

Gates: finest difference versus prediction<1e-6*p^2; finest angular
refinement<1e-8*p^2; last cutoff change of the difference<1e-6*p^2;
spread of the finest differences across beta<1e-6*p^2.
These are finite-cutoff comparisons, not certified extrapolated limits.
Tests independently compare the stabilized and direct angular integrals
at moderate momenta, check epsilon0 against archived DN angular formula,
and verify the incomplete radial Laplace integral by quadrature.

No total stationarity, metric identification or entropy claim is made by
passing this local scheme-conversion test. Preserve failed reports/gates.
