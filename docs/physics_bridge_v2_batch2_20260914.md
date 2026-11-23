# Revision 2: Processing And Sampler Batch

2026-09-14. User approval: **"next batch approved"**. This is the next bounded
execution of [revision 2](physics_bridge_next_steps_v2.md), following the
[first milestone](physics_bridge_v2_milestone_20260914.md).

**Status: this bounded batch complete; the ten-step programme remains incomplete.**
No new black hole, GR violation or quantum-gravity discovery. The work below
uses the already inspected GW250114 development event. Mercury, theory fits,
null ensembles and held-out observations were not advanced in this batch.

## Processing Finding

The dominant native/reference strain mismatch is reproduced by an odd-length
inverse-FFT convention in the conditioning path. This is a local mechanistic
processing result, not proof of the private input files used by the authors.

With a real input of length N, `rfft` returns `floor(N/2)+1` coefficients.
Without an explicit output length, `irfft` returns `2*floor(N/2)` samples.
This is N for even input and N-1 for odd input. NumPy documents this behavior
and the need to pass the original length for an odd-length reconstruction.
Source: [NumPy irfft documentation](https://numpy.org/doc/stable/reference/generated/numpy.fft.irfft.html).

The pinned ringdown source calls `np.fft.irfft(cond_data_fd)` without `n`, then
decimates the result while retaining the original timestamps. This is not a
NumPy defect. It is a caller-level length/timestamp issue for odd inputs.
Local source: `data/raw/physics-bridge-references/ringdown-source-dee4418/ringdown/data.py`,
`Data.condition`; full commit `dee4418be70f4b1d644486b1a791fd0d991238ac`.

For an isolated Fourier mode, the reconstructed signal is proportional to
`cos(2*pi*k*j/(N-1))`, instead of `cos(2*pi*k*j/N)`. Keeping the old timestamps
advances its effective position by `j/(N-1)` native samples, approximately half
a sample at the midpoint. At 16384 Hz that is **30.517578125 microseconds**.
The amplitude factor N/(N-1) is also included in the synthetic regression test.
This is a time warp across the long input, not a universal constant time delay.

Before this controlled experiment, cross-spectral phase diagnostics suggested
about 30.5 microseconds in both detectors. Saved 200-1800 Hz descriptive median
values are 30.559 microseconds for each detector. A short, nonstationary
cross-spectrum is not a physical propagation-delay measurement.

Twelve controls used both detectors, integer/peak-centered 634-second windows,
and three inverse-length cases. The odd cases add exactly one native sample.
All final analysis sample epochs match the released reference exactly.

| Integer-origin control | H1 whitened mismatch RMS | L1 whitened mismatch RMS |
| --- | ---: | ---: |
| Even input, implicit inverse length | 0.18977494 | 0.17913199 |
| Odd input, implicit inverse length | 0.000065716 | 0.000061302 |
| Odd input, explicit original length | 0.18977494 | 0.17913199 |

Reproducing the odd-length convention reduces mismatch by about 2,888 times
in H1 and 2,922 times in L1. The peak-origin odd results are 0.000075816 and
0.000072207; both explicit-length controls return to the even-input baseline.
No fitted time shift was used in these controls. The isolated explicit-length
test does not patch installed ringdown or modify any original observation.

Evidence:
`data/derived/gw250114-reference/fft_length_20260914T155849650790Z/fft_length_audit.json`.
Every detector/control NPZ has recorded hashes, sample counts and quality flags.
No exact raw-recovery claim: a small residual, input provenance, original
dependency environment and calibration uncertainty remain unresolved.

## Numerical Sensitivity

The three first sampler attempts all failed preflight before sampling,
including the original library implementation. The new helper used `1e-42`
where the earlier profile used `(1e-21)**2`. Their binary float64 values differ
by one ULP, a relative perturbation of 2.220446049250313e-16. The corrected
helper preserves the earlier arithmetic; failed runs and their original source
snapshots remain intact. Matching arithmetic does not prove precision robustness.

Estimated covariance 1-norm condition numbers are **3.73e12 for H1** and
**2.21e13 for L1**. Relative Cholesky residuals are only about 2.5e-16 and
3.3e-16, respectively. Backward-stable factorization can still have appreciable
forward sensitivity with such ill-conditioned matrices.

An independent SciPy audit evaluates the same 37 development parameter points:

| Controlled change | Largest log-likelihood-ratio difference from reference |
| --- | ---: |
| Literal covariance scale `1e-42` instead of the squared scale | 0.00228128 |
| Factor physical covariance first, then divide factor by `1e-21` | 0.00081315 |
| Even native-input conditioning | 2.79779981 |
| Odd native-input, implicit inverse length | 0.00099228 |
| Odd native-input, explicit inverse length | 2.79780087 |

Ratios are relative to the same first parameter point, removing constant
density offsets. These maxima are neither posterior-wide bounds nor event
significances. The residual odd-input mismatch is much smaller but remains
above the 1e-7 software-equivalence tolerance. That tolerance was not loosened.
No arbitrary diagonal noise, eigenvalue cutoff or covariance replacement was
introduced to force agreement.

Evidence and spectra:
`data/derived/gw250114-reference/numerics_20260914T160538561108Z/numerics_audit.json`.

## Sampler Audit

Configuration: `config/gw250114_reference_sampler_audit_v1.json`.
The original uniform mass, spin and amplitude-hyper-scale priors are retained.
The amplitude hyper-scale is expressed in units of 1e-21 strain; its upper
bound remains physically 1e-19. The model has one marginalized Kerr 220 mode.
Mass, spin, hyper-scale and derived frequency/decay rate are compared; posterior
predictive quadratures are not sampled for this computational audit.

Three matched four-chain pilots use 128 warmup and 128 retained draws per
chain, target acceptance 0.9 and maximum tree depth 9. The original library,
whitened triangular-solve algebra and cached inverse must first pass the
37-point likelihood-ratio and gradient checks plus joint prior/density checks.
Cached inverse is experimental, not the preferred numerical method.

Two longer whitened runs use seeds 2026091404 and 2026091405, 512 warmup and
1024 retained draws per chain. Initial centers differ between seeds; chains
within a seed share a center but have independent random keys. The convergence
gate remains Rhat <= 1.01, bulk/tail ESS >= 400 and zero divergences for each seed.

All five post-correction runs completed inside their runtime limits:

| Run | Wall seconds | Warmup + compilation | Sampling seconds | Min bulk ESS / CPU-hour |
| --- | ---: | ---: | ---: | ---: |
| Original library pilot | 821.08 | 666.71 | 135.49 | 472 |
| Whitened pilot | 191.32 | 134.17 | 44.48 | 2,563 |
| Cached inverse pilot | 268.37 | 212.54 | 44.18 | 1,512 |
| Whitened validation seed 04 | 423.79 | 195.59 | 214.47 | 7,044 |
| Whitened validation seed 05 | 440.85 | 215.76 | 211.15 | 7,718 |

The whitened pilot was **4.29 times faster end to end**, 3.05 times faster in
the sampling phase and used 4.77 times less total CPU time than the library
pilot. These are measured matched-pilot results, not a universal speed ratio.
The cached inverse did not improve sampling appreciably and had more setup
cost; retain the triangular-solve path. Peak process RSS was roughly 2.6-2.7 GiB.
CPU-hour efficiencies include setup and short-run ESS uncertainty; longer-run
values benefit from amortization and do not measure a further kernel speedup.

All three short pilots fail at least one full convergence threshold and are
not accepted as converged posteriors. Both longer seeds pass separately:

| Whitened run | Retained draws | Max Rhat | Min bulk ESS | Min tail ESS | Divergences |
| --- | ---: | ---: | ---: | ---: | ---: |
| Seed 2026091404 | 4 x 1024 | 1.000987 | 2700.94 | 1877.92 | 0 |
| Seed 2026091405 | 4 x 1024 | 1.001433 | 3068.05 | 2031.54 | 0 |

No trajectory reached the configured tree limit. The 8,192 total retained
draws are correlated MCMC samples, not 8,192 independent observations.

Six posterior-mean comparisons cover all pilot implementation pairs, the two
validation seeds and each validation seed against the published posterior.
Every comparison passes the declared four-combined-MCSE development check.
The maximum standardized difference is 2.008 MCSE; the two validation seeds
differ by at most 0.389 MCSE. Same-seed implementation comparisons can have
correlated Monte Carlo errors, and a mean check is not a full distribution
equivalence proof. The released posterior is the same event and processed
data, not independent confirmation.

For orientation, validation seed 04 gives the following conditional Kerr
220-model posterior, with 5th/50th/95th percentiles:

| Quantity | 5% | Median | 95% |
| --- | ---: | ---: | ---: |
| Remnant mass, solar masses | 65.51 | 72.72 | 79.27 |
| Dimensionless spin | 0.6018 | 0.7376 | 0.8234 |
| Mode frequency, Hz | 238.45 | 244.61 | 250.21 |
| Decay rate, 1/second | 189.53 | 220.95 | 259.40 |

This corresponds to about 4.5 ms decay time. Frequency and decay rate are
derived from mass and spin in the same model; they are not extra independent
constraints or a new consistency test. These results reuse the companion 10M
benchmark, not the earlier 10.5M comparison or provisional native-data fits.

Full run inventory, errors, hashes, timings, quantiles and comparisons:
`data/derived/gw250114-reference/sampler_comparison_20260914T161202919641Z/comparison.json`.
It includes all three failed preflights, not only successful runs. Individual
directories are recorded there under `inventory[].path`.

Cost forecast: two simultaneous four-chain validation runs finished in about
7.4 minutes. At that measured two-run concurrency, 32 equally costly fits
would require roughly two hours and 12-13 CPU-hours. This is a planning
estimate, not a null/injection benchmark: different data, adaptation, waveform
models, rebuilding covariance and greater concurrency can change the cost.
Scaling to eight four-chain jobs on all 32 logical CPUs has not been measured.

## Decisions And Next Work

Revision 2 step 2 now has a reproducible mechanism for the dominant raw-input
mismatch, but its exact-recovery/calibration gate remains open. Step 3 has
passed fixed-point checks, matched-pilot comparisons and two-seed sampling
checks on the released processed inputs. Precision robustness and layout
benchmarks remain incomplete. No other programme step is marked complete.

1. Quantify posterior sensitivity to the residual raw mismatch and covariance
   arithmetic, using all retained development draws or independently rerun
   chains as warranted. The present 37-point audit is not a posterior-wide bound.
2. Resolve the remaining native-input provenance and noise-treatment issue.
   Evaluate a precision-convergence method without silently changing the noise
   model; no arbitrary regularization to make the test pass.
3. Benchmark 4/8/16/32-CPU scheduling with the now-tested likelihood and memory
   budget. Then revisit the finite null/injection pilot only after its gates.
4. Resume measured joint-mode/pre-merger information and theory-reach work when
   the baseline is sufficiently validated. A single Kerr mode cannot by itself
   break the mass/spin/new-physics degeneracy or establish quantum gravity.

## Verification And Limits

**41 main Python tests, 4 ringdown integration tests and 6 native Tudat tests
pass.** New controls cover odd/even FFT lengths, the predicted time warp,
likelihood/gradient/prior agreement, changed-reference rejection, and exact
chunked-versus-unbroken sampling continuation on a synthetic normal model.

Logs are under `data/verification/`, named `research_tests_*batch2_20260914.log`.
Numerical logs use `gw250114_*batch2*20260914.log`. Sampler outputs retain source
snapshots, commands, versions, seed, input/protocol hashes, chain arrays,
diagnostics, CPU/wall times and failed preflights. The checkpoint includes the
new sampler configuration explicitly.

Four-chain jobs use disjoint CPU sets 0-3, 4-7 and 8-11; FFT controls use 12-15.
Inner BLAS/OpenMP threads are capped at one. The 4/8/16/32-layout benchmark is
not complete; this does not claim optimal use or saturation of all 32 CPUs.
No new remote observation files or source bundles were downloaded. Counted
cumulative acquisitions remain 2,109,626,330 bytes plus disclosed metadata
overhead. About 136 GiB is free, above the 100 GiB reserve.

All batch numerical sessions finished; no active background search is implied.
The frozen protocol remains
`ad3b5b3b23b043369e072920ee943b2cc84a2bda12965df975f77fadac0dfc8e`.
No paid services, file deletion, publication, external outreach or held-out-data
inspection. These results improve measurement trustworthiness; they do not
identify a theory bridging GR and quantum mechanics.

## Reproduction

Run from `/home/rfl/jwst`. Do not run mutually overlapping CPU layouts together.

```bash
.tools/ringdown/bin/python scripts/audit_gw250114_fft_length.py
.tools/ringdown/bin/python scripts/audit_gw250114_numerics.py
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant library --cpus 0,1,2,3 --seed 2026091404
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant cached --cpus 8,9,10,11 --seed 2026091404
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 4,5,6,7 --seed 2026091404
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 4,5,6,7 --seed 2026091404 --validation
.tools/ringdown/bin/python scripts/sample_gw250114_reference.py --variant whitened --cpus 8,9,10,11 --seed 2026091405 --validation
.tools/ringdown/bin/python scripts/compare_gw250114_samplers.py
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -v
.tools/ringdown/bin/python -m unittest discover -s tests/ringdown -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .tools/tudat/bin/python -m unittest discover -s tests/tudat -v
.venv/bin/python scripts/checkpoint_research.py
```

For strict timeboxing, actual sampler launches additionally used GNU `timeout`
with 930-second pilot and 1830-second validation outer limits, TERM and a
15-second forced-stop grace period. Internal limits are 900/1800 seconds and
save STOPPED metadata when Python receives the timeout signal. External hard
termination can still interrupt a checkpoint; always inspect final run status.
