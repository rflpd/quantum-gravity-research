# Revision 3: Matched Layout Benchmark

2026-09-15. User approved the bounded sampler comparison after the table audit.
This prospectively specified experiment does not reopen the failed repair v1.
Its permanent lock and both unlaunched long-run records remain untouched.

## Frozen Design

Use the same prior-preserving two-mode target, released development inputs,
10M start, NUTS settings and all physical/new/old latent diagnostics. Split the
master PRNG key into four explicit keys. A four-device process receives the
batch of keys; each one-chain process receives its respective key. All chains
start at the same declared physical values. Continue each chain from its own
last RNG and sampler state across chunks, without repeating keys.

The source of the installed NumPyro `MCMC.run` accepts batched keys without a
further split and only splits a scalar key when `num_chains > 1`. Its single-chain
branch bypasses pmap. Snapshot the installed MCMC/HMC source and versions.
Check these semantics on a known standard-normal target before real pilots:
same chain-ordered initial/final keys and discrete steps/divergences, maximum
absolute sample difference <=1e-9. Failure blocks both real-data pilots.

Fixed order: pmap then four independent processes, first for the synthetic
control and then for the real pilot. Layouts run sequentially on physical CPUs
0-3; four process chains run concurrently with disjoint single-core affinities.
Inner numerical threads = 1. This uses four of the 32 logical CPUs because the
comparison measures scheduling overhead for the same four chains, not scaling
with the number of chains. No claim of full-machine utilization.

Control seed 2026091530: 64 warmup, 64 draws/chain, chunk 32, <=120 s/layout.
Real paired seed 2026091531: 256 warmup, 128 draws/chain, chunk 64, <=900 s/layout.
Batch watchdog <=2160 s, then <=10 s termination grace. No retries, replacement
seeds or additional long runs. A worker failure/timeout stops the remaining
batch and retains partial products. The synthetic control is a software test,
not an injection or new observational measurement.

This new 256-step warmup is matched BETWEEN layouts; comparison with the old
128-step repair is not a controlled warmup experiment. One fixed-order paired
seed cannot establish machine-wide performance or separate all thermal/cache/
background-load effects. Real NUTS paths can separate through floating-point
branching even with identical keys and targets; report their differences,
do not require posterior draws to be numerically identical as a physics gate.

## Measurements And Decisions

Each worker repeats the 37-point likelihood/gradient and three independent
Gaussian/matched-density checks before warming up. Record compile-inclusive
warmup, sampling, startup/preflight and end-to-end time; aggregate worker CPU
time and sum of worker peak RSS (a conservative proxy, not simultaneous RSS).
Publish raw draws and the minimum bulk/tail ESS per execution hour. Retain
diagnostics for f, g, g_unit, g_latent and a_scale, without pruning sites.

Rhat <=1.01, bulk/tail ESS >=400, zero divergences stay unchanged. Neither
layout is an independent validation seed for the other. Faster throughput or
a pilot sampling pass does not satisfy the two-independent-seed requirement.
Per-layout 512-warmup/1024-draw forecasts linearly scale each worker's measured
phases, keeping startup/preflight costs; process-layout forecast uses the
slowest worker. These extrapolations include compilation and are conservative,
not measured long-run costs. They do not authorize any longer fit.

No new observations, held-out inspection, altered priors, injection calibration
or alternative-gravity fit. Existing cumulative acquisition and disk rules stay
in force. Save source snapshots, input hashes, logs and partial outputs locally.

## Execution

Started after the design was frozen. Run configuration verification with
`.venv/bin/python scripts/benchmark_gw250114_layouts.py`. Run the bounded batch
with `.tools/ringdown/bin/python scripts/benchmark_gw250114_layouts.py --execute`.
The permanent `multimode_layout_benchmark_v1.lock` prevents accidental reruns.

Artifact: `data/derived/gw250114-reference/multimode_layout_v1_20260915T094929681652Z/`.
Configuration SHA256:
`643085fc4f7f6e11e3bb642d605cdb93faa2ea1b20393719101d6c7fcdce0573`.
Runner at launch SHA256:
`08d8e98cc7f022b28eeb26e323ebe01e2cfa9c6043083938f3a6163cd7e21f15`.

Prelaunch tests: 73 main + 22 ringdown passed. An initial main-environment
unit test exposed an ArviZ import preceding input validation; the guard was
moved before that fitting-only import. The initial failure log and successful
rerun are retained. This happened before any synthetic or real sampling trial.
Native timing tests were not rerun for this sampler-only change.

## Terminal Results

**COMPLETED_BOUNDED_BENCHMARK.** All ten worker processes exited zero (five
synthetic workers, five real-data workers), with no timeout or retry. Four
task layouts completed in 538.29 seconds including controls and assessments.
Both real pilots saved 128 draws for each of four chains. No longer fit was
launched. All jobs are finished; no background search remains active.

The Gaussian control gave identical sample and sample-stat archives across
layouts, with zero maximum sample discrepancy and matching initial/final keys
and discrete records. Every real worker passed the same 37-point preflight:
maximum likelihood-ratio error 1.04961e-8, gradient error 1.93553e-9,
independent Gaussian difference 4.55e-13, matched joint-density error 2.56205e-9.
These pass the unchanged likelihood/gradient tolerances. Input/source hashes
and all ten aggregate artifacts passed an additional terminal `sha256sum -c`
check; logs are in `data/verification/research_v3_layout_*integrity_20260915.log`.

| Metric | Four-device pmap | Four independent processes |
| --- | ---: | ---: |
| Measured layout execution wall time | 248.078 s | 275.609 s |
| Additional assessment wall time | 1.914 s | 0.090 s |
| Sum of worker CPU time | 767.377 s | 984.482 s |
| Sum of worker peak RSS | 2,572,336 KiB | 7,193,412 KiB |
| Maximum Rhat | 1.02113 | 1.04552 |
| Minimum bulk ESS | 184.90 | 269.93 |
| Minimum tail ESS | 109.04 | 189.13 |
| Divergences / tree-limit fraction | 0 / 0 | 0 / 0 |
| Sampling gate | FAIL | FAIL |
| Estimated minimum ESS per execution hour | 1,582.36 | 2,470.43 |
| Conservative longer-run forecast | 791.682 s | 825.627 s |

The pmap phases were 18.952 s preflight, 174.696 s compile-inclusive warmup,
52.701 s sampling. The process chains' warmups ranged from 148.054 to 209.679 s,
and sampling from 40.206 to 61.334 s. Each independent worker used its pinned
single core; pmap used the same four physical cores. The RSS sum is not a
measurement of simultaneously resident private memory and double-counts some
shared pages. It is still a useful conservative resource proxy.

Both gates fail on physical coordinates as well as original latent variables.
For example, pmap g[1] has Rhat 1.02067 and tail ESS 115.55; process g[1] has
Rhat 1.03918 and g[0] has tail ESS 189.13. Dropping g_latent cannot fix this.
Retained CSVs contain all ten parameter diagnostics. Short nonconverged ESS
estimates are exploratory, not a count of trustworthy scientific measurements.

## Interpretation And Next Decision

Separate processes took 11.1% longer and a larger resource proxy in this pair.
Their minimum-ESS-per-hour estimate is 1.56 times pmap's, but their Rhat is worse
and neither layout converged. Thus there is no demonstrated winner in reliable
scientific throughput, and no basis for claiming that changing scheduling fixes
the sampling problem or that using all 32 logical CPUs would do so.

Although the real runs shared initial/final random keys, sources and initial
physical states, their step records and sample trajectories did NOT match.
Maximum absolute sample-coordinate difference was 1215.2 across heterogeneous
parameter units; this is not a physical discrepancy or useful normalized effect
size. Floating-point-sensitive NUTS branching is a plausible explanation, not
a cause isolated by this benchmark. The identical toy trajectories do not prove
identical real-data trajectories. This comparison therefore does not isolate
scheduling overhead from all changes in adaptation and numerical paths.

The new forecasts, about 13.2 and 13.8 minutes, are under the 30-minute target
ceiling. This is a useful new cost assessment, not a measured longer fit or a
convergence prediction. The older repair's 2524.52-second forecast remains
historically valid for its different seed/warmup pilot, and its permanent
NOT_RUN_COST_GATE records are not reopened. We cannot attribute the improvement
over that pilot specifically to warmup length, random seed or scheduling.

Recommendation for the next separately frozen experiment: retain the existing
pmap layout provisionally (simpler implementation, lower measured wall/CPU/RSS
cost here; NOT an established statistical-performance winner), and test two
longer, independently seeded primary runs within their per-run cost limits.
Declare seeds, initial states, total CPU allocation, fixed 512/1024 schedule,
stopping rules and provenance before launch. Preserve all previous failed
trials. Do not combine the paired benchmark layouts as independent seeds.
Neither of those new longer runs is configured, authorized by this benchmark,
or started. The measurement/calibration/injection gates still precede any GR
test; no new observation, alternate-theory fit or new physics in this batch.
