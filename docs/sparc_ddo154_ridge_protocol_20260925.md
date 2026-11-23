# Finite Literal-pISO Ridge Check

Use every literal state with xmax<.2 in the already frozen geometry diagnostic;
four states meet this exploratory condition. No new posterior selection or fit.
At each, preserve B=log10(M)/3+2log10(c)-log10(f(c)), f(c)=1-atan(c)/c.
Try fixed mass steps [-.5,-.25,.25,.5]dex; solve for logc within original[0,3]
by bracketed root finding. Enforce original logmass[8,14]. A missing root is a
prior boundary stop, never permission to clip or extrapolate parameters.
Report the exact mass interval along B permitted by both original priors.

For valid steps, retain M/L and GP parameters unchanged, compare full exact
total-speed predictions, maximum absolute and relative speed changes, and
deltaV^T C^-1 deltaV with fixed GP covariance and separately diagonal errors.
Also report actual normalized loglikelihood changes, not an optimized likelihood.
Neither quadratic curve separation is a confidence level or discovery statistic.
Check |B_new-B_old|<1e-10. Keep all predictions, permitted steps and boundary
stops, input hashes and source hashes. No sampling, prior change or mass inference.

Purpose: determine whether finite mass changes can remain nearly invisible in
this radial window and whether an assumed prior truncates the derived direction.
Do not infer whole-posterior prior sensitivity from four local paths, and do not
extend the literal-model conclusion to the density-consistent formula.
