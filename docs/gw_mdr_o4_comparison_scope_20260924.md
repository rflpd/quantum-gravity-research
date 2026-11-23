# Frozen O4a Alpha-Zero Comparison

## Source Contract

[Paper II, section 3.1 and Table 5](https://dcc.ligo.org/public/0198/P2500066/009/paperII.pdf)
uses group-velocity dispersion, physical signed A0 and a flat A0 prior after
reweighting. The default waveform is IMRPhenomXPHM. Its cumulative alpha-zero
reference is q05=-0.96, q95=0.42 in 1e-21 peV^2, P(A0<0)=0.717.
The table uses 1e-45 eV^2, equivalent to our units. This is not the mass prior.

[Paper I v1, sections 2 and 3.1-3.3](https://arxiv.org/pdf/2603.19019v1)
reports corrected O4a calibration priors, reweighted older MDR calibration,
and window-likelihood corrections by posterior reweighting. Calibration is
modeled with Gaussian-prior spline coefficients and marginalized. It also
describes the SpinTaylor waveform convention. These are authors' method
statements, not an independent verification of their implementation.

[Catalog introduction v13, cosmology section](https://dcc.ligo.org/public/0195/P2400293/013/GWTC-4.0_introduction_v13.pdf)
specifies flat LCDM, H0=67.9 km/s/Mpc, Omega_m=0.3065,
Omega_Lambda=0.6935. We do not recalculate redshift or reweight cosmology.
Exact per-event production configuration and shared systematic covariance are
not established by one-dimensional released grids. Gate status:
CONDITIONAL_RELEASE_COMPARISON, not independent likelihood certification.

## Fixed Protocol Before New Values

Use only the frozen membership JSON: 43 old, 40 new, 83 cumulative. No
exponent scan, mass conversion, additional exclusions, alternative-waveform
substitution or Bayes factor. A deviation cannot establish a theory bridge.

Verify archive hash and membership; read selected members in one streaming
pass. Require finite two-row grids, increasing x, nonnegative density,
positive integral, and support across zero. Retain all individual integrals,
hashes and endpoint diagnostics. Flag integral errors >0.01 for qualification
failure rather than silently excluding the event.

For each group, multiply linearly interpolated densities on their common
support using summed logs. No floors or extrapolation. Use union knots plus
zero, then midpoint refinement. Require quantile change <1e-4 in scaled A0,
CDF change <1e-5, product endpoint/peak <1e-6. Preserve original support;
source KDE support is not automatically the prior support.

Run existing analytic Gaussian/rescaling/permutation controls. Compare old
quantiles against baseline to 1e-4 and CDF to 1e-5. Compare cumulative
endpoints to the published reference within 0.02 and CDF within 0.005,
as in the earlier baseline reproduction. Failures are numerical/qualification
issues, not evidence of new physics. Repeat exact offline replay.

Report q05/50/95 and CDF at zero for all three groups. Posterior CDF is not a
p-value. Period-difference inference and any discovery statistic require a
separate explicit protocol; do not infer a tension from interval overlap.
Bound this run to 10 CPU-min and 50 MiB generated output, one native thread,
no acquisitions. Retained source total remains 4,036,657,091 bytes.
