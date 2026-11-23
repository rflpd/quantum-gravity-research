# Forward-Model Geometry Audit

No new fits. Use all four recombined diagnostic archives from the conditional
pilot, never pool repetitions. Select actual rows at inverse weighted empirical
logmass quantiles .16/.5/.84 plus the maximum-weight row, deduplicating.
These are diagnostic states from unqualified posteriors, not true parameter draws.

Write f(x)=1-atan(x)/x, c=R200/rc, x=r/rc,
R200=(G*M/(100H^2))^(1/3). For x<<1, f(x)=x^2/3+O(x^4).
Density-consistent Vh^2 approaches100H^2*c^2*r^2/(3f(c)), independent of M
at leading order. Literal supplied Vh^2 approachesG*M*c^2*r/(3R200^2*f(c)),
proportional to M^(1/3)*c^2/f(c). These limits concern radii inside a large core;
do not assume every posterior state lies there.

With k(x)=x*f'(x)/f(x), exact log Vh^2 derivatives w.r.t. log M are
(2-k(x))/3(density) or1-k(x)/3(literal); w.r.t.log c they are k(x)-k(c).
Apply baryonic dilution to total-speed derivatives. Check against two central
finite-difference steps1e-4/5e-5dex: maximum |difference|/(1+|analytic|)<1e-4.
Whiten the two-column mass/concentration Jacobian using the state's fixed GP
covariance and, separately, diagonal errors. Report singular values and weak
right-singular direction, not global posterior uncertainty. Other parameters
are fixed; omitting their freedom can overstate information.

Check large-core asymptotic expressions on9fixtures: c=3,10,30 and xmax=.1,.01,.001
over the observed radial grid, constructing M from those settings (potentially
outside the inference prior; fixtures only). Compare Vh^2 to direct evaluation;
relative error should not exceed .61*xmax^2+1e-7. Save exact fixtures and errors.

For normalized region probabilities p=softmax(log prior_mass+logZ_region), use
Jacobian J=diag(p)-p*p^T. Propagate nominal independent region logZ errors as
Cov(p)=J*diag(sigma_logZ^2)*J^T. Compare repetitions with sum of their covariances.
Report per-region difference divided by nominal combined error. This is a
first-order numerical diagnostic: reported errors have not been coverage-calibrated
and the original .03precision failure is not reclassified using this calculation.
