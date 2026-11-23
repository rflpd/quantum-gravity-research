# DDO154 Bounded Impact Protocol

Frozen before optimization. Use all12CDS-verified DDO154 points, no RAR cuts.
Fit three mean models: NFW control, literal ancillary pISO, and density-consistent
pISO. Each has diagonal and additive squared-exponential GP error branches.
Fix geometry and H0=73, use Astropy G like the ancillary source. Preserve its
squared gas convention for literal comparability; verify gas is nonnegative
for this curve and bulge absent. Stellar mass multiplies squared disk speed.

Parameters are log10 mass, concentration, disk M/L, and (GP only) kernel variance
and length. Bounds: mass[8,14], concentration[0,3], variance[-4,5], length[-2,3].
Disk log M/L prior Normal(-.3,.2); numerical optimization box[-3,2] is NOT a
replacement for the Gaussian prior. Flag box-edge solutions. Retain full
Gaussian likelihood determinant and prior density normalization.

Use16Sobol starts per branch (seed9701, disk starts prior quantiles), L-BFGS-B,
maxiter2000,maxfun20000,ftol1e-12,gtol1e-7. All96outcomes saved, up to32workers
and BLAS1. Record success, objective, parameters, iterations and boundary flags.
Report best successful candidate, count within.001logposterior of it, and best
failed candidate if any. Require at least4successful starts within.001 for
repeatability; this is NOT proof of a global optimum or posterior convergence.

Compare pointwise velocities to the three reviewed ancillary pure halo functions
before interpretation (NFW/literal agreement, corrected ratio), and normalized
likelihood to SciPy's multivariate Gaussian. Any failed gate must stay visible.

Compare best-fit curves, chi-square and parameter shifts descriptively only.
MAP objectives across models are not Bayes factors; GP reduced chi-square is
not a discovery statistic. This batch cannot establish the paper's posterior
conclusions or a new physical result. No unbounded sampler runs.
