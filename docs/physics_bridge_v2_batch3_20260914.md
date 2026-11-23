# Revision 2: Posterior Sensitivity And CPU Scaling

2026-09-14. Approval: **"lets go"**, following the
[second batch](physics_bridge_v2_batch2_20260914.md). The frozen protocol and
cumulative acquisition allowance are unchanged. **This bounded batch is
complete; the ten-step programme is not. No discovery claim.**

## Question And Result

Do the remaining processing and floating-point differences materially change
the conditional single-mode GW250114 posterior?

Across the declared controls, reweighting estimates that the remaining
odd-input mismatch and covariance-arithmetic changes shift parameter means by
at most **6.95e-5 posterior standard deviations**, including their combinations.
That is **0.00695% of a posterior standard deviation**, not an error bound on
the underlying physical theory. Both independent sampler seeds give comparable
effects. The numerical discrepancies that failed strict reproduction tests
are therefore small relative to this model's statistical uncertainty in the
explored posterior, not evidence of new physics.

Removing the odd-length FFT behavior is a separate, larger intervention:
the frequency mean shifts by about **-0.34 Hz**, or **-0.095 posterior standard
deviations**. This is still small relative to the approximately 3.6 Hz posterior
standard deviation, but it must be recorded as a processing systematic.
No installed software, raw observation or released result was overwritten.
These input interventions hold the released covariance fixed; they are not a
full reprocessing of both signal and noise into a newly calibrated analysis.

## Declared Experiment

Configuration: `config/gw250114_sensitivity_audit_v1.json`, written before the
posterior evaluation. This is a development diagnostic, not a discovery
threshold amendment or a holdout test.

- All 8,192 retained draws from the two converged 4-chain validation runs.
- Three covariance arithmetic variants: squared scale, literal scale, and
  factor physical covariance before rescaling.
- Seven input cases: released strain plus integer/peak windows, each with
  even input, odd implicit inverse length, and odd explicit inverse length.
- Full factorial grid: 21 cases per draw, **172,032 likelihood evaluations**.
- Both seeds analyzed separately; no thinning, parameter-based selection,
  changed prior, fitted time shift or new noise regularization.

The batched calculation reuses each covariance triangular solve across all
seven strain cases. It preserves the shared Gaussian quadrature prior across
detectors. Before posterior evaluation it matches six sets of independent
SciPy likelihood ratios at all 37 prior development points, with maximum error
**9.09e-10**, below the unchanged 1e-7 numerical tolerance. Small synthetic
data/covariance grid tests also compare the batched expression to the independent
Gaussian implementation.

Raw importance weights are proportional to
`exp(log L_control(theta) - log L_reference(theta))`. Priors are identical, so
they cancel. Normalized raw and Pareto-smoothed weights are both saved. We use
ArviZ's existing PSIS implementation, with relative MCMC efficiency estimated
from the minimum baseline bulk ESS divided by the number of retained draws.
Methods: [Vehtari et al., JMLR 2024](https://www.jmlr.org/papers/v25/19-556.html)
and [ArviZ PSIS API](https://python.arviz.org/en/v0.22.0/api/generated/arviz.psislw.html).
The installed ArviZ version is recorded in the output; no package was upgraded.

Mean changes use the same draws on both sides. Paired mean-shift MCSEs use the
influence series `N*w*(theta - weighted_mean) - (theta - baseline_mean)` with
ArviZ's autocorrelation-aware mean MCSE calculation. This is a delta-method
Monte Carlo diagnostic. The PSIS counterpart conditions on the fitted weights;
it does not propagate every uncertainty in the fitted tail model. Weighted
quantiles use midpoint cumulative probability interpolation consistently for
both baseline and controls.

## Quantitative Checks

At fixed reference covariance:

| Control | Seed 04 frequency mean change | Seed 05 frequency mean change |
| --- | ---: | ---: |
| Integer even input | -0.335745 Hz | -0.342679 Hz |
| Integer odd, implicit inverse | +0.000121934 Hz | +0.000124605 Hz |
| Peak odd, implicit inverse | -0.000135406 Hz | -0.000138630 Hz |

For the even-input change the paired Monte Carlo standard errors are 0.00932
and 0.01117 Hz. For integer odd-input residuals they are 0.00000346 and
0.00000416 Hz. These are uncertainties in the estimated **shift**, not the
physical posterior uncertainty or a significance for new gravity.

At fixed released strain, changing only the covariance arithmetic shifts any
parameter mean by at most 3.50e-5 standard deviations. The largest remaining
combined effect is the integer odd-input/literal-covariance frequency shift,
6.95e-5 standard deviations.

Across both seeds and all cases, the largest finite Pareto k is 0.127; no case
triggers the declared 0.7 warning. Constant baseline weights have no tail fit
and are labeled explicitly. The minimum raw importance-weight ESS fraction is
0.9905. **This is weight concentration, not autocorrelation-adjusted posterior
ESS.** It does not convert correlated draws into independent observations.

Raw versus smoothed mean changes differ by at most 6.65e-5 standard deviations
over the whole control grid. The records retain both rather than selecting the
more reassuring result. Low Pareto k and well-distributed weights support this
local sensitivity calculation but cannot exclude unseen posterior support.

Completed evidence:
`data/derived/gw250114-reference/sensitivity_20260914T163412554077Z/sensitivity.json`.
It includes source/config hashes, original posterior hashes, versions, all
control summaries, worker telemetry and hashes of likelihood/weight arrays.
The run took **46.80 wall seconds** with four workers on CPUs 12-15 and inner
numerical threads capped at one. This speed is for evaluating existing draws,
not generating new converged chains or conducting 172,032 independent tests.

The first attempt failed before posterior evaluation because h5py does not
support NumPy-style `None` indexing directly on a dataset. Reading the epoch
array before expanding its axis fixed it. The failed attempt and source
snapshot remain in `sensitivity_20260914T163246072535Z/`. No result was erased.

## CPU Experiment

Local topology is **16 physical cores, 32 logical CPUs**, with CPU n and n+16
sharing a physical core. The saved `lscpu` output is
`data/verification/gw250114_cpu_topology_batch3_20260914.log`.

The declared layouts use 4, 8, 16 and 32 chains on equally many logical CPUs,
128 warmup and 128 retained draws per chain, the same seed, model, prior and
preflight gates. Work therefore increases with chain count: this measures
throughput, not a fixed-workload latency speedup. Layouts run one at a time;
the posterior sensitivity job finishes before the eight-CPU layout starts.
Background activity and thermal/memory effects are not a controlled laboratory.

The sampler only gained a `--layout-benchmark` output-purpose flag; its
likelihood, settings and numerical gates did not change. Layout outputs have
a separate `layout_` prefix so earlier sampler comparisons do not silently
mix unequal chain counts. Source snapshots are retained per run.

The four-CPU repeat is array-identical for every posterior variable to the
earlier whitened pilot. All four layouts completed within their time limits:

| CPUs/chains | Retained draws | Wall seconds | Draws / wall second | Min bulk ESS / wall hour | Min bulk ESS / CPU-hour |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 512 | 154.06 | 3.32 | 9,637 | 3,170 |
| 8 | 1024 | 174.98 | 5.85 | 15,769 | 2,829 |
| 16 | 2048 | 226.60 | 9.04 | 23,621 | 2,276 |
| 32 | 4096 | 364.45 | 11.24 | 26,918 | 1,110 |

| CPUs/chains | Warmup + compilation seconds | Sampling seconds | Max Rhat | Min tail ESS | Sampling gate |
| --- | ---: | ---: | ---: | ---: | --- |
| 4 | 111.14 | 31.13 | 1.011308 | 230.01 | Fail |
| 8 | 118.93 | 45.03 | 1.007293 | 550.96 | Pass for this one pilot |
| 16 | 155.04 | 60.55 | 1.010462 | 867.08 | Fail |
| 32 | 273.38 | 80.61 | 1.013287 | 1888.38 | Fail |

All runs have zero divergences and no recorded tree-limit hits. The 16-CPU
Rhat is above 1.01; do not round it into a pass. Passing an eight-chain pilot
once is not the longer two-seed validation established for four chains.

The 32-thread layout was fastest for raw retained-draw throughput, but improved
that metric by only **24.4% over 16 physical cores**, and minimum bulk ESS per
wall hour by **14.0%**. Its total logical-thread CPU time was 8,841 s versus
2,352 s for 16 cores. CPU time is not an energy measurement or monetary bill.
The four-chain pilot had the best measured ESS per CPU-hour. Peak process RSS
was about 2.63-2.68 GiB across layouts; memory capacity was not exhausted.

Mean leapfrog counts per retained sample change with layout: 5.36, 6.59, 7.13
and 7.61. The same root seed does not produce matched chain trajectories when
split across differing chain counts. Recorded leapfrog-step throughput is
also saved. One measurement per layout, stochastic adaptation, cold compilation
and uncontrolled background activity limit causal performance claims.

The 32-chain result reports all 32 JAX devices and a 32-CPU affinity. A live
process snapshot records roughly 27 logical CPUs busy on average during
warmup. Runtime pools contain additional idle threads; this does not mean
155 CPUs performed simultaneous work. All numerical jobs are now terminal.

Decision: retain the validated longer four-chain/two-seed method for science
development, initially scheduling independent jobs on disjoint physical cores.
Eight CPUs is a promising per-fit option but needs the same longer two-seed
checks before promotion. Use 32 threads when wall-time throughput warrants the
measured efficiency tradeoff, not to meet an occupancy target. Concurrent
independent-event jobs and vectorized-chain scheduling were not benchmarked.

Verified summary and figure:
`data/derived/gw250114-reference/batch3_summary_20260914T165120510598Z/summary.json`
and `sensitivity_and_scaling.png` in the same directory.

## Next Scientific Inputs

Metadata indexing of the existing companion archive found these result
families: `220` (31 results), `220+221` (42), `220+221+222` (21), `220+440` (21),
and `agnostic` (21). Six result/configuration pairs have rounded folder epochs
within one microsecond of the existing 10M benchmark. These names are archive
labels, not new detections or verified priors.

Index: `data/index/gw250114_multimode_metadata_v1.json`. It records the source
manifest hash, archive hash from that manifest, member sizes and the metadata
selection rule. No new result or configuration contents were extracted or
inspected. Next review these small configurations, check exact target/noise/
prior compatibility and test an additional identifiable mode without another
bulk acquisition.

## Scientific Scope

This is materially stronger than comparing 37 points alone: every saved draw
was evaluated and both seeds were checked. It supports proceeding with
development-level model-information studies while carrying the measured
processing systematic. It does **not** establish exact private-input
reconstruction, arbitrary-precision convergence, complete calibration
marginalization, noise-model adequacy, additional-mode identifiability or a GR
violation. Statistical stability under three arithmetic choices is not proof
that float64 found an exact mathematical answer.

The original 1e-7 software agreement criterion remains unchanged. Raw recovery
still does not meet it, and no end-to-end replication claim is made. A different
noise estimator, time alignment or regularization would be an explicitly
different analysis, not a performance optimization. No alternative gravity
family was fitted, and no held-out event or Mercury arc was inspected.

The highest-value scientific next target is a second identifiable black-hole
constraint, with start-time and noise controls, rather than treating one Kerr
mode's mass/spin-derived frequency and damping as independent evidence. The
remaining baseline/decision-rule gates still apply before alternative-gravity
searches and validation-data use.

## Verification And Handoff

**48 main tests, 5 ringdown integration tests and 6 native tests pass: 59 total.**
New tests cover importance normalization, a known Gaussian tilt, quantiles,
paired influence behavior, invalid inputs, partition/control-order guards and
batched likelihood agreement. All selected scripts compile. The evidence figure
was rendered and visually inspected.

After the sensitivity run, configuration/partition and output-shape guards
were added without changing the numerical algebra. Executed source snapshots
remain in the run directory; the checkpoint also preserves the guarded current
source. Historical output hashes are not overwritten to represent later code.

Logs: `data/verification/*batch3*20260914.log`. Full chain arrays, the failed
sensitivity preflight, all weights/likelihoods, versions and hashes are retained
locally. All batch numerical sessions finished. No new remote observations were
acquired: counted cumulative acquisitions remain 2,109,626,330 bytes plus the
previously disclosed metadata overhead. Resource and held-out rules are unchanged.

## Reproduction

```bash
.tools/ringdown/bin/python scripts/audit_gw250114_posterior_sensitivity.py
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 0,1,2,3 --chains 4 --seed 2026091404 --layout-benchmark
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 0,1,2,3,4,5,6,7 --chains 8 --seed 2026091404 --layout-benchmark
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 --chains 16 --seed 2026091404 --layout-benchmark
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31 --chains 32 --seed 2026091404 --layout-benchmark
.venv/bin/python scripts/index_gw250114_multimode_metadata.py
.tools/ringdown/bin/python scripts/summarize_gw250114_batch3.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -v
.tools/ringdown/bin/python -m unittest discover -s tests/ringdown -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python -m unittest discover -s tests/tudat -v
.venv/bin/python scripts/checkpoint_research.py
```

Use disjoint CPU allocations or sequential execution. Layouts have the same
900-second internal and 930-second outer limits as the pilot, with a 15-second
termination grace period. The sensitivity audit used a 900-second outer limit.
No new observation downloads, paid services, external outreach or deletion.
