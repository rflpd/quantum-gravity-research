# Frozen pISO Nested Refinement

No new galaxies or priors. Preserve previous runner and results. First repeat
two analytic mixture controls with random-slice sampling (rslice,slices5),
200live points,seeds10021/10022,cap100000,otherwise previous control gates.
If they pass, run both pISO GP models, two seeds10021/10022 each,800live points,
multi bounds,rslice5,dlogz.02,maxcall600000. Four independent processes,BLAS1.

Real per-run gates: remaining-logZ estimate<.02,reported final error<.2,
calls<600000,weightESS>=2000. Save raw weights,likelihoods,logvol/evidence traces,
warnings,hashes and environment. A cap or failed control is not a numerical pass.

Refined-seed agreement: all16/50/84percentiles of allfiveparameters must differ
by <=.15 of their mean16-84width. LogZ difference <=max(.5,3combinederrors).
Upper-length mass (loglength>2.9) difference <=max(.001,.5*meanmass). The .001
floor means this test does NOT calibrate rare probabilities below that level.

Apply the same full-quantile and tail gates separately to each refined run versus
each earlier400live-point run. Label refined-seed stability and earlier-rule
agreement separately. Do not retroactively change the earlier pilot's thresholds
or silently average incompatible samples. Do not call a method-dependent tail
stable just because the central median agrees. No repeated cap increase if this
bounded crosscheck fails; classify which estimates remain robust/unqualified.
