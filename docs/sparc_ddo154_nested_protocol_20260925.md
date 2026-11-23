# Bounded Independent Sampler Protocol

Freeze before running. dynesty3.0.0 in isolated posterior environment. Use the
existing normalized SciPy likelihood; supply its likelihood ONLY, not posterior.
Transform independent unit coordinates to massUniform[8,14], concentration
Uniform[0,3], diskNormal(-.3,.2), varianceUniform[-4,5], lengthUniform[-2,3].
No clipping/stellar truncation. Same12points and physical conventions.

First run two seeds(10001,10002) on a two-separated-Gaussian likelihood over
Uniform[-10,10], weights.3/.7, means-3/+3, widths.2/.5. Known evidence is1/20
to negligible tail error. Require logZ error<.3 and recovered left-mode mass
within.08 of.3. Use200live points, multi bounds, rwalk25, dlogz.05,maxcall100000.

If controls pass, run NFW/suppliedpISO/density-consistentpISO GP with seeds
10011,10012 each,400live points,multi bounds,rwalk25,dlogz.05,maxcall200000
per run. Six processes,one BLAS thread; cheap12point likelihoods do not warrant
an additional nested pool. Save all weighted points, logweights, loglikelihoods,
logZ/error traces, calls, warnings and pre-live-addition remaining-evidence
estimate. Actual calls may slightly exceed dynesty's soft cap; record this and
fail runs reaching the cap. Do not silently raise caps or prune modes.

Per-run requirements: remaining-logZ estimate<.05, totalcalls<cap,
reported logZerror<.25, normalized-weightESS>=1000 for real cases (>=300 control).
These are diagnostics, not rigorous missed-mode bounds. Per-model cross-seed
requirements: logZ difference<=max(.5,3combined reported errors); every parameter
median difference <=.15 of the mean16-84percentile width; upper-length occupancy
difference<.01. If zero width, require exact median equality.

Also compare qualified NFW median parameters with the passing NUTS run using
the same.15width rule. Record any disagreement, rather than retuning settings.
Only passing paired branches receive provisional numerical qualification.
No Bayes factors, new-physics significance or external-validation claims.
