# Batch 4: Second-Mode Measurement

2026-09-15. Status: **BOUNDED FIT GRID AND KERR SENSITIVITY COMPLETE;
INDEPENDENT-MODE MEASUREMENT GATE NOT MET**, following renewed user approval.
All numerical jobs are finished. No new discovery, GR violation or
quantum-gravity claim. The wider research programme is not complete.

## Result

All 12 declared longer fits finished within their time limits. All six
Kerr-linked fits pass the sampling gates, but only one of six agnostic fits
passes; no start has an accepted agnostic two-seed pair. We therefore cannot
yet deliver a validated independent two-oscillation measurement for a GR test.
Sampling failure is not evidence that the second mode is absent, and does not
refute the published analysis reviewed in the configuration note.

The accepted primary Kerr pair supports a conditional robustness audit:
303,104 likelihood evaluations over all 8,192 draws and 37 controls. Processing
and noise stress controls have adequate importance overlap. Removing either
detector does not: those cases require fresh fits before interpretation.

The final [machine-readable summary][summary], [all-run diagnostics][diagnostics],
[prior/posterior plot][priorplot] and [sensitivity plot][sensitivityplot] retain
the distinction between numerical completion and scientific validation.

## Completed Gates

1. Verified the local archive and six selected configuration hashes; extracted
   6,304 bytes of INI files, with zero network acquisition.
2. Reviewed the mode definitions, priors, common input settings and exact
   start-time convention. Prepared only the declared observed/constant input
   groups at 8M, 10M and 12M, without inspecting new published posteriors.
3. Added an independently tested multimode likelihood retaining the original
   library prior and damping-order Jacobian. Eight new integration controls pass,
   including batched/detector controls and the exact coincident-mode limit.
   Full regression suites pass: 48 main + 13 ringdown + 6 native = 67 tests.
4. Both 10M pilots passed 37-point real-data likelihood/gradient/prior checks.
   Maximum likelihood-ratio discrepancies are 4.55e-9 (Kerr) and 1.05e-8
   (agnostic), below the unchanged 1e-7 threshold. Their short sampling chains
   did not meet the science convergence gate. Both had zero divergences and
   no tree-depth-limit hits; neither pilot is accepted as a measurement.

The [configuration review](physics_bridge_batch4_configuration_review.md)
records exact settings, the initial failed string-comparison check, corrected
semantic comparison, conditional-input caveats and pilot cost forecasts.

## Completed Fit Grid

The frozen comparison is two models x three starts x two seeds. Four-chain
jobs use disjoint physical-core groups among CPUs 0-15. Long runs remain
bounded at 1,800 seconds, with external timeout/grace. No automatic extension
or undeclared additional modes. Every run directory has source snapshots,
checksums, initialization, progress and terminal diagnostics or failure state.

Each longer run has four chains, 512 warmup steps and 1,024 retained draws per
chain. Seeds 1/2 below are 2026091501/2026091502. The unchanged per-seed gates
are Rhat <= 1.01, bulk and tail ESS >= 400, and zero divergences.

| Model | Start | Seed | Max Rhat | Min bulk ESS | Min tail ESS | Divergences | Gate |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Kerr 220+221 | 8M | 1 | 1.00142 | 3423.5 | 2324.6 | 0 | Pass |
| Kerr 220+221 | 8M | 2 | 1.00053 | 2694.6 | 1751.5 | 0 | Pass |
| Kerr 220+221 | 10M | 1 | 1.00317 | 1350.3 | 695.1 | 0 | Pass |
| Kerr 220+221 | 10M | 2 | 1.00243 | 1500.0 | 1079.9 | 0 | Pass |
| Kerr 220+221 | 12M | 1 | 1.00284 | 1099.8 | 723.1 | 0 | Pass |
| Kerr 220+221 | 12M | 2 | 1.00434 | 848.1 | 463.4 | 0 | Pass |
| Agnostic two | 8M | 1 | 1.00506 | 769.7 | 465.7 | 6 | Fail |
| Agnostic two | 8M | 2 | 1.00278 | 1072.8 | 774.2 | 1 | Fail |
| Agnostic two | 10M | 1 | 1.00369 | 1479.6 | 735.6 | 0 | Pass |
| Agnostic two | 10M | 2 | 1.00772 | 456.1 | 208.1 | 0 | Fail |
| Agnostic two | 12M | 1 | 1.01095 | 496.4 | 142.1 | 0 | Fail |
| Agnostic two | 12M | 2 | 1.04582 | 121.1 | 35.9 | 1 | Fail |

Every run has terminal status `COMPLETED`; that status does not mean its
sampling gate passed. No timeout, missing job or undeclared retry occurred.
The two short pilots also remain in the diagnostics and are not measurements.

`scripts/run_gw250114_multimode_queue.py` scheduled the remaining eight jobs
after the initial four, using fixed CPU groups and no retries. Its logs and
four `FINISHED_QUEUE` allocation records are under
`multimode_queue_20260915T051213970133Z` in the derived reference directory.
The permanent v1 lock prevents accidental duplicate execution; it is not a
live-process indicator. Do not delete it to repeat a failed fit silently.

## Conditional Kerr Constraints

At the primary 10M start, pooling the two accepted seeds gives the following
5th, 50th and 95th percentiles. These are credible intervals conditional on
the model, priors, released inputs and fixed nuisance treatment.

| Parameter | 5th percentile | Median | 95th percentile |
| --- | --- | --- | --- |
| f220 (Hz) | 241.93 | 251.82 | 261.53 |
| f221 (Hz) | 233.53 | 245.04 | 256.17 |
| g220 (1/s) | 198.48 | 256.74 | 318.73 |
| g221 (1/s) | 598.59 | 777.14 | 972.49 |

Both frequencies and decay rates are tied to the same fitted Kerr mass/spin.
The decay-rate correlation is 0.999936; the frequency correlation is 0.93108.
Their narrow intervals are not independent measurements of four black-hole
properties and cannot test the relations imposed to obtain them. Positive
amplitude-scale support is also not a detection statistic. The final summary
includes normalized-prior comparisons, seed differences and covariance for
all three accepted Kerr pairs; it deliberately withholds combined agnostic
constraints because their gates fail. No Bayes factors were calculated.

## Provenance And Start Controls

An additional provenance audit found that three start/detector comparisons
use different decimation phases, displaced by one native 16 kHz sample
(61.03515625 microseconds) from the nearest primary 4 kHz grid. Only the
12M H1 comparison has exact overlapping samples (2,455, all bit-identical).
All ACF arrays match. This is consistent with the library's target-dependent
roll before downsampling, not an unexplained physical time shift. Both the
initial strict audit and its reviewed explanation are retained in
`multimode_provenance_20260915T051547523716Z` and
`multimode_provenance_20260915T051755410994Z`.

The design-function AST differs only by two explicitly matched logging
warnings in unused branches; the calculation matches the pinned source.
Start-time sensitivity includes both this sampling-grid choice and the
amplitude-reference prior choice. A pure common-grid/time-cut control remains
open. The sampler's progress saver was updated to checkpoint the transition
to sampling immediately; earlier jobs only saved it with the first draw block.
This logging-only change does not alter the model, draws or frozen configuration.

## Completed Robustness Audit

The [primary Kerr audit][audit] evaluated all 8,192 retained draws, not just
a selected subset: five covariance choices times seven strain variants, plus
two detector-removal controls. Its independent Gaussian preflight discrepancy
was 4.71e-9, below 1e-7. Four workers finished 303,104 evaluations in 246.87 s.

Largest absolute PSIS-reweighted mean shift in baseline posterior standard
deviations, across both seeds and all six frequency/decay/scale parameters:

| Conditional control group | Maximum absolute shift |
| --- | --- |
| Remaining mismatch and arithmetic variants | 0.0000544 SD |
| FFT length variants | 0.0158 SD |
| Predeclared +/-10% noise standard-deviation stress | 0.1047 SD |

All 70 processing/noise seed-case combinations have adequate importance
overlap under the declared checks. These are conditional stress tests, not
full calibration, raw-pipeline uncertainty bounds or independent observations.
The +/-10% noise range is a stress choice, not a measured uncertainty.

Both seeds warn for both detector-removal cases (four warnings total).
Maximum PSIS k is 0.878 for H1-only and 0.869 for L1-only; minimum raw-weight
ESS fractions are 0.0125 and 0.0197 respectively. Apparent parameter shifts
from those cases must not be called detector tension. Importance-weight
concentration ESS is not MCMC autocorrelation ESS. Fresh single-detector
fits are required. The agnostic audit was not launched because its primary
two-seed sampling gate failed.

## Resources And Verification

The longest fit took 888.60 s, within the 1,800 s limit. The 12 longer jobs
used 30,605.84 aggregate CPU seconds (8.50 CPU hours), not elapsed wall time.
Their 49,152 retained draws include failed runs; only 24,576 belong to accepted
two-seed Kerr pairs. Repeated draws are not additional observations.

Four four-chain fits used physical cores 0-15. The independent robustness
audit overlapped on logical CPUs 16-19, reaching an allocation of 20 logical
CPUs within the 32-CPU ceiling. Those four CPUs share physical cores with a
fit group; this is not a controlled parallel-speed benchmark. Numerical-library
thread counts were capped at one. All fit, queue and audit jobs are finished.

All 67 tests pass: 48 main, 13 ringdown and six native timing tests. Logs:
`data/verification/research_tests_batch4_main_20260915.log`,
`research_tests_batch4_ringdown_v3_20260915.log` and
`research_tests_batch4_native_20260915.log` in the same directory. Earlier
test logs, failed attempts, input arrays, source snapshots and hashes remain
available. The frozen comparison, sensitivity grid and protocol hashes are
unchanged. No additional bulk download or raw deletion; 136 GiB remain free.

## Decision And Next Gates

Steps 1-2 of the approved batch are complete. Step 3's entire finite grid is
complete, but the agnostic acceptance gate is not met. Step 4 is partial:
Kerr prior/covariance summaries and processing/noise checks are complete;
agnostic identifiability and trustworthy detector-only comparisons are open.
Step 5's conditional 32-realization injection pilot was not launched. For
step 6 the present decision is **no-go for alternative-gravity fitting**, not
a conclusion that the second mode does not exist or cannot be measured.

1. Diagnose agnostic sampling geometry using retained diagnostics; declare
   and test any reparameterization with the same physical prior and Jacobian.
   Preserve this v1 failure record and forecast a new finite budget before
   further fits. Do not loosen convergence gates or add modes to get a pass.
2. Separate start-time effects with declared common-grid and common-epoch
   amplitude-prior controls. Current starts mix data windows, decimation phase
   and the prior's amplitude reference epoch.
3. Run separately specified fresh single-detector fits; do not promote the
   poor-overlap reweighted outputs into constraints.
4. Only after an accepted independent-mode measurement and frozen recovery
   rule, run the conditional injection pilot and calibrate a consistency test.
   No alternative-gravity fit, held-out observation or discovery threshold has
   been introduced. Mercury's baseline and the broader theory goal stay open.

## Local Entry Points

- `config/gw250114_multimode_v1.json`: frozen comparison and sampling settings.
- `config/gw250114_multimode_sensitivity_v1.json`: descriptive robustness grid.
- `data/index/gw250114_multimode_configs_v1.json`: configuration provenance.
- `data/index/gw250114_multimode_inputs_v1.json`: common processed inputs.
- `scripts/sample_gw250114_multimode.py`: bounded preflight and sampling.
- `scripts/summarize_gw250114_multimode.py`: all-run gate-aware summary.
- `scripts/audit_gw250114_multimode_sensitivity.py`: gated importance audit.

All data remain local. The prior 10 GiB acquisition ceiling, 100 GiB free-disk
reserve and frozen protocol are unchanged. No raw data deleted.

[summary]: ../data/derived/gw250114-reference/multimode_summary_20260915T054913600269Z/summary.json
[diagnostics]: ../data/derived/gw250114-reference/multimode_summary_20260915T054913600269Z/run_diagnostics.csv
[priorplot]: ../data/derived/gw250114-reference/multimode_summary_20260915T054913600269Z/prior_posterior.png
[sensitivityplot]: ../data/derived/gw250114-reference/multimode_summary_20260915T054913600269Z/sensitivity.png
[audit]: ../data/derived/gw250114-reference/multimode_sensitivity_20260915T053236483503Z_kerr_220_221/summary.json
