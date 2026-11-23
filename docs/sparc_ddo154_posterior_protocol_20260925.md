# Frozen DDO154 Posterior Pilot

Use the full12verified points and six branches of the optimization protocol.
Keep original mass/concentration/kernel uniform priors and disk Normal(-.3,.2),
without the optimizer's finite stellar box. No geometry fitting or sample cuts.
This is an independently implemented likelihood using the published NumPyro
sampler, not a claim to reproduce the complete original runtime or posterior.

Each branch:4chains,1000warmup,2000retained draws, dense-mass NUTS,
target_accept=.95,max_tree_depth=10, seeds9801..9806. Start one chain at its
best successful optimization result and select three other successful endpoints
by farthest-point distance in parameter-range-scaled space. If endpoints coincide,
the same location may remain; random seeds differ. Move exact uniform-boundary
starts inward by1e-4 of parameter width. Save starts before sampling.

Run six branch processes, each restricted to four distinct available CPUs and
four local JAX devices (24CPUslots total). This avoids six independently
oversubscribed JAX runtimes. BLAS/OMP threads1. No adaptive extension of chains
in this batch. Save all raw draws, sampler diagnostics, timing, versions and
failed jobs. No restart on mere observation timeout.

Before sampling, compare normalized log likelihood and prior with the existing
SciPy implementation at fixed interior points for all six branches (absolute
tolerance1e-7). Compare GP Gaussian likelihood to tinygp at the same points.

Qualification: all sampled parameters rank-normalized Rhat<1.01; bulk and tail
ESS>=400; zero divergences; every chain BFMI>=.3; fraction at num_steps>=1023
<.01. Retain diagnostics even if a gate fails. For GP lengths report fraction
above log10(length)=2.9 and per-chain occupancy, not just median/mean. These
are finite diagnostics, not a guarantee of exploring every mode.

Only qualified branches can support descriptive posterior summaries; all
model comparisons remain provisional until each compared branch qualifies.
No posterior odds/Bayes factors from MAP values, no new-physics significance,
no generalization to other galaxies or inferred measurement covariance.
