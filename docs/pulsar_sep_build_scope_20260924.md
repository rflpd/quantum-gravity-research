# Isolated baseline build preparation

Clock snapshot comparison passes over the full data interval; exact author
runtime identity remains unknown. Stop general clock/history searches.

Acquire Tempo2 candidate commit f9fd985de1bf923afe2f98fd9207a291abf4f5e2
and its recursive git tree. Observed tree828blobs,185074396bytes total,
including171931154runtimebytes. Cap256MiB downloaded and256MiB expanded,
100GiB free reserve plus2GiB build allowance. One serial connection,30s
request timeout,600s download wall budget. Verify every regular-file blob
against the pinned tree; handle symlinks as link-text blobs, never follow them
while auditing. No author code/build scripts executed in acquisition.

Reconstruction inputs: publication-date five-clock snapshot described by
pulsar-sep-clock-history-v1/checks.json, verified Nutimo source archive,
PL3GR-max-bestfit parfile, supplied Tempo2 DE430 parfile and12474 selected
timing rows. Use an isolated .tools/pulsar-reconstruction-v1 prefix with no
system/global installs. Do not execute the supplied monolithic installer.
Version any compatibility/build patch separately; preserve original archives.

Next bounded build pilot: inspect configure dependencies and stage verified
source/runtime, then compile a minimal fixed-parameter residual evaluator,
not an optimizer/MCMC suite. Up to8 compile workers with native numerical
threads1;30min total wall limit,2GiB generated output ceiling and100GiB free
floor. Capture logs and dependency identities. If missing libraries require
acquisition, pin/package-budget them explicitly rather than apt-upgrading
the system. A passed build is not passed science.

After runtime route/row identity checks, exactly one PL3 evaluation is the
baseline target. Acceptance remains the frozen chi2 drift0.02/whitened norm
criterion in pulsar_sep_runtime_scope_20260924.md. No parameter refit or
clock adjustment to force agreement. Failed reproduction remains a result
to diagnose; no new-physics claim follows from it.
