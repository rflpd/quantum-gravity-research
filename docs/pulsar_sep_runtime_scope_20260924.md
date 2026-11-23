# Runtime-input gate and baseline contract

Previous turn progressed: selected published statistics reproduced. This
batch inventories local tools and traces source time/error conventions.
No installation, network file acquisition, author execution or fitting.
One serial diagnostic,<=30CPU-seconds and1MiB output, immutable receipt.

Read released PL3GR-max-bestfit parameter file and residual NPZ; reconstruct
stored BAT coordinate by adding its decimal treference. Compare in index
order with raw selected site ToAs only to describe the implied correction;
this does not independently validate clocks, ephemeris or row identities.
Record source anchors, tools on PATH and package query results. Broad disk
searches are not proof a dependency is absent everywhere.

Proposed future baseline: one PL3GR-max-bestfit evaluation with fixed released
parameters and all12474 selected records. No fitting or posterior sampling.
Pin source commit/build flags, numeric types, runtime clocks/ephemeris/site
definitions and exact data selection. Preserve author archives; any build
patch must be separately versioned. Require matching record identity before
residual comparison; same count alone is insufficient.

Freeze a chi2-replay error budget0.02, below the reported~2.436 model contrast.
For reference whitened residual vector r with norm sqrt(chi2), sufficient
condition ||delta r|| <= 0.02/(sqrt(chi2+0.02)+sqrt(chi2)) bounds absolute
chi2 drift by0.02 via Cauchy-Schwarz. The bound assumes fixed identical
uncertainties and no refit. This is a chosen numerical acceptance criterion,
not detector sensitivity or a guarantee historical inputs can achieve it.
Report unaligned residuals and any separately phase-offset-aligned diagnostic;
do not silently fit away drift. Runtime/physics accuracy still requires
integration/interpolation refinement and derivative validation afterwards.

Before building, identify a reproducible Tempo2 source candidate and runtime
resource manifest. The author specifies an April2021 checkout, not a commit.
An independently selected historical commit is a reconstruction candidate,
not authenticated original provenance. Missing provenance prevents claims
of exact historical replay, not all meaningful diagnostic work.
