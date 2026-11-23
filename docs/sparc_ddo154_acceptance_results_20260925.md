# Smaller-Step Trial Results

The one frozen target-acceptance.99 trial completed all12chains and24000retained
draws. Three processes used four disjoint CPUslots each. Priors, starts, data,
warmup1000, retained2000perchain and qualification gates stayed fixed; fresh
predeclared seeds were used. This is not a matched-random-trajectory comparison.

## Outcomes

| GP model | Max rank Rhat | Min bulk ESS | Min tail ESS | Divergences | Depth fraction | Qualified |
|---|---:|---:|---:|---:|---:|---|
| NFW | 1.00227 | 1592 | 949 | 0 | 0 | Yes |
| Supplied pISO | 1.00739 | 425 | 194 | 16 | .000875 | **No** |
| Density-consistent pISO | 1.02200 | 260 | 180 | 40 | .0105 | **No** |

All chains passed BFMI>=.3. Final step sizes and inverse mass matrices were
saved and checked for positive steps/positive-definite metrics. No failed branch
received a physical posterior summary. No divergences were removed.

The supplied pISO branch's upper-length occupancy (log10 length>2.9) by chain
was [.013,0,.003,0]; density-consistent pISO [.011,0,.0015,0]. Unlike the first
pilot, some chains now visit this region. Uneven visits and failed diagnostics
make exploration of weakly constrained tails a concrete concern. This is not a
qualified estimate of the region's posterior probability.

NFW's qualified conditional result has log10(M200/Msun) median10.8700,
16th-84thpercentiles[10.1254,11.9915], and chi-square median8.6106. This is
descriptive within its fitted additive-GP model. It does not establish measured
noise covariance or a model preference. Do not compare it scientifically to the
two unqualified GP posteriors or compute evidence from their MAP objectives.

## Provenance and verification

Artifacts: `data/derived/sparc-ddo154-acceptance-v1/` contains pre-run protocol
and source hashes, starts/seeds/package versions, raw draws and diagnostics,
and per-chain final adaptation matrices/step sizes. Branch runtimes17.2,28.7,
31.7seconds including setup and checks. All source/sample hashes, draw shapes
(4,2000), finite saved arrays and adaptation positivity verified after execution.

The historical runner was archived BEFORE modification at
`data/derived/sparc-ddo154-posterior-v1/posterior_runner_before_acceptance_trial.py`.
It matches the original pilot hash. Resolve old runner hashes to this snapshot;
do not rewrite old manifests. The current worker accepts a target-acceptance
argument defaulting to the original.95 and records adaptation metadata.

Tests:56SPARC tests run in the main environment (55pass, one isolated-ArviZ
test skipped); both posterior-specific tests pass in the isolated environment.
The normalized likelihood/prior/tinygp checks ran again before sampling.
All sessions finished. No external review or new-physics finding.

## Decision and next work

Stop the acceptance-only strategy here, as preregistered. Do not increase target
acceptance again or silently extend these chains. Keep the two pISO GP comparisons
unqualified. Next specify a bounded independent sampler test that can examine
separated regions (for example, an existing nested-sampling implementation),
with the exact original prior transform and independent likelihood crosschecks.
Require its own budget/convergence diagnostics and repeated seeds; a library's
completion status alone is insufficient. This is not yet a selected/qualified
algorithm or an evidence result.

A neutral local review packet is prepared in
`sparc_piso_review_packet_20260925.md`; nothing has been sent externally. It
separates the algebraic/code discrepancy from the unresolved scientific impact.
