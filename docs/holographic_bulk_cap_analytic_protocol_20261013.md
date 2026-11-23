# Cap preparation in analytic energy graph norms

Use the existing cap filter and gap d=tanh(.25), ket centers by<=-d.
For alpha<d/2 and integer m>=0, test the norm of E^m exp(alpha E)
times v_b,ell and its difference from v_b,0 in L2(dE dk), with
rho=sqrt(E²-k²)/pi on E>|k|. The proposed uniform norm bound squared
is Gamma(2m+3)/(2(d-2alpha)^(2m+3)). Analytic Gaussian Taylor estimates
predict norm difference O(ell²), not only unweighted strong convergence.

Implement cap legs with log-CDF for the full plateau and direct transition
quadrature; do not allow overflow in exp(E²ell²/2)*CDF. Scale amplitudes
by exp(dE/2) before the energy integral. Use generalized Gauss-Laguerre
weight x^(2m+2) exp(-x), x=(d-2alpha)E, and second-kind Chebyshev for
k/E. Compare orders64/96 in energy,48/72 in momentum,96/144 in cap
transition. Cases m0,1, alpha=d/8,d/4, by=-d,-1.5d, ell=.02,.01,.005.
Require all norms below the analytic bound; relative refinement of squared
difference norms<1e-5; finest/coarser difference-norm ratio<.4. Ratios
are numerical consistency checks, not proof of the infinite-energy bound.

The proof must retain explicit finite constants Cj=sup|chi^(j)| and
justify Gaussian Taylor bounds. Source integration and symmetric Fock
tensor square must be addressed analytically. No inference about infinite
modular boosts, pointwise stress, metric derivatives or order-G entropy.
Save exclusive report, hashes/replay and focused tests. Independent review.
