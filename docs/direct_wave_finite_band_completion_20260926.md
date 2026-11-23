# Finite Raw Band Extended To [-2,2]

## Execution And Scope

The preceding turn made progress by resolving the outer-negative frequency
impact check. This batch extends frequency coverage, not a quantum-gravity model.

New Gauss32/64 panels: [-2,-1.65], [-1.65,-1.3], [1.7,2]. Reused the existing
[1.3,1.7] positive panel without rerunning it. Base is the saved nominal
[-1.3,1.3] response, including the qualified central-frequency estimate.
All three source-startup durations (30,60,90M), spin .7, m=2 and raw curvature
normalization remain unchanged. No new observations or downloads.

288 new jobs completed with 16 concurrent workers, one BLAS/OpenMP thread
per child. Verified 576 new source arrays and 288 angular inputs, plus 192
reused source arrays and 96 angular inputs. Four angular-module unit tests pass.

## Impact Budget

All five tested time intervals pass the unchanged 0.001 impact criterion
for all three startup durations. For each interval the calculation adds the
L2 norms of individual bands' coarse-to-fine differences and their discrete
source-resolution-change envelopes. It does not permit cancellation between
bands to conceal an error. Denominator: interval L2 norm of the previous
[-1.3,1.3] response.

Late 320..400M:

| Startup | Combined addition / previous response | Sum of band resolution changes / previous response |
| --- | --- | --- |
| 30M | 7.39498e-5 | 7.97379e-4 |
| 60M | 6.97409e-5 | 5.15991e-5 |
| 90M | 6.95853e-5 | 9.77975e-6 |

The worst measured impact is 0.07974%, below 0.1% but not negligibly below it.
The baseline finite-band addition is 0.006974% of the previous late response.
The resolution change can exceed the addition: its smallness is not a claim
that each tiny contribution has high relative accuracy.

## Failures And Limits Retained

Every new frequency case (288) exceeds the strict 1e-8 relative source-sampling
threshold; maximum 3.05383e-5. The reused panel retains 45 such failures.
Late quadrature changes relative to individual additions are also large:
baseline negative outer 28.42, negative inner 11.87, positive outer .742,
and reused positive inner .111. These are failed relative checks, not passes.

Only the declared total-impact criterion passes. Discrete resolution-change
envelopes do not bound the true continuum error. No claim is made about
frequencies outside [-2,2], uniform pointwise error, other angular modes,
detector strain, physical source uncertainty, or independent waveform accuracy.
In particular, all these runs use the same source implementation, so shared
systematic errors remain possible despite numerical agreement.

## Next Decision

Proceed to observer reconstruction using the saved frequency-dependent polar
angular eigenfunction. An equatorial observer can use the recorded s0 values
without new radial integrations. Specify theta=pi/2 and phi=0, and apply the
full-sphere factor s0/sqrt(2*pi) under the frequency integral. Retain a separate
version with the stored reference Gaussian exp[-(omega/2)^2]. Do not multiply
by the radial response a second time, introduce an extra 1/(2*pi), or label
this single l=m=2 contribution a complete all-mode signal.

Re-evaluate numerical impact after angular weighting/filtering, since existing
unweighted checks are not automatically transferable. Keep raw, angular-weighted
and Gaussian-filtered outputs separate. Then seek a like-for-like independently
implemented physical benchmark before anomaly tests. Matching the finite
frequency range alone is not a reproduction of the paper. No discovery.

## Reproduce

```sh
.venv/bin/python scripts/direct_wave_finite_band_completion.py
.tools/direct-wave/bin/python -m unittest discover -s tests -p test_direct_wave_angular_gate.py
```

Immutable output `data/derived/direct-wave-finite-band-completion-v1` retains
job records, dependency hashes, all band transforms, interval checks and strict
failure counts. The runner refuses overwrite; a fresh reproduction needs a new
versioned output path. Old completed output remains unchanged. All jobs terminal.
