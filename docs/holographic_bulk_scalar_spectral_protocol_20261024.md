# Prospective free scalar spectral pilot

2026-10-24. Follow the [derivation](holographic_bulk_scalar_spectral_argument_20261024.md).
Keep ell=.16, epsilon=.04, Rc=.4 and the original cap. No regulator,
interaction, reference normal ordering or source coefficient is fitted.

1. Evaluate wc by the analytic transform of the exponential times piecewise
   quintic cutoff. Compare against direct order96 radial cosine quadrature
   at nu=0,1,5,20,80,160. Absolute disagreement threshold 1e-10.
2. Compare C_w(r) from the mass spectral K0 integral against independent
   double radial Dirichlet integration at r=.1,.3,1. Use radial orders48/72;
   relative tolerance 1e-7, positive covariance required. Adaptive quadrature
   error estimates are diagnostics, not certified enclosures.
3. Use every one of the 128 source8 centers in the ket, at t=0 and
   (z,x)=(.1,0),(.4,.2),(1,-.3). Spectral rules use E panels of width2
   on [0,256], with orders12/18 and theta orders96/160. Cap Laplace
   orders64/96. Compare four jets (field,z,x,time) against the saved-method
   RefinedPreparation source8/order16/radial36 Euclidean y=0 evaluation,
   converting its y derivative by i. Gate 5e-5 in maximum absolute jet
   difference divided by maximum reference-jet magnitude per location.
   Rule refinement gate 1e-6 using the same normalization. These are sampled
   tests, not an integrated state or response certificate.
4. Check spectral finite values, negligible forbidden real/imaginary parts
   at t=0 (<1e-10 on the same scale), exact use of all ket centers, and
   unchanged input hashes. Preserve any failed result without loosening its
   thresholds or overwriting its script; create a separate diagnostic if
   needed. Independent mathematical review remains a separate condition.

One process, BLAS threads1; no dense production. The positive-gap bound
justifies exponential energy convergence, but the pilot's finite-cutoff
error is not claimed certified. No real-time gravitational response or
entropy coefficient is evaluated.
